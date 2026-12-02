#!/usr/bin/env python3
"""GPT-5.6 Sol attacks on open graph-theory conjectures (hard euro budget in spend.json)."""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATALOG = ROOT / "catalog"
ATTACKS = ROOT / "attacks"
SPEND_PATH = ATTACKS / "spend.json"
LEDGER_PATH = ATTACKS / "ledger.jsonl"
LOCK_PATH = ATTACKS / "spend.lock"
QUEUE_PATH = CATALOG / "queue.json"
RANKING_PATH = CATALOG / "ARXIV_OPEN_DIFFICULTY_RANKING.md"
RESULTS_PATH = ROOT / "RESULTS.md"

# Restored by mlelarge/graph-conjectures#3; not yet in the difficulty ranking.
RECOVERED_UNRANKED_IDS = (
    "2308.15387__02",
    "2308.15387__03",
    "2308.15387__04",
    "2309.04460__01",
    "2309.04460__02",
    "2309.04460__03",
)

_THREAD_LOCK = threading.Lock()
_PRINT_LOCK = threading.Lock()
_CATALOG_INDEX: dict[str, dict] | None = None

MODEL = "gpt-5.6-sol"
CORPUS = "arxiv"
# Directories whose finished attacks also count as done, so a second leg of a
# campaign writing to a new directory does not redo the first leg's work.
DONE_DIRS: list[Path] = []
SERVICE_TIER = "flex"
SITE_ARXIV = "https://graph-theory-ai.github.io/graph-conjectures/arxiv/{id}/"
SITE_OPG = "https://graph-theory-ai.github.io/graph-conjectures/op/{slug}/"
ARXIV_ABS = "https://arxiv.org/abs/{arxiv_id}"
ARXIV_HTML = "https://arxiv.org/html/{arxiv_id}"

# USD per token. Reasoning tokens bill as output. Long tier applies to the whole
# request once the prompt exceeds `long_threshold` tokens.
MODEL_PRICES = {
    # gpt-5.6-sol promo rates through 2026-11-21.
    "gpt-5.6-sol": {
        "input": 4.00 / 1_000_000,
        "cached_input": 0.40 / 1_000_000,
        "output": 20.00 / 1_000_000,
        "long_input": 8.00 / 1_000_000,
        "long_cached": 0.80 / 1_000_000,
        "long_output": 30.00 / 1_000_000,
        "long_threshold": 272_000,
    },
    # developers.openai.com/api/docs/pricing, checked 2026-09-16.
    "gpt-6-astra": {
        "input": 10.00 / 1_000_000,
        "cached_input": 1.00 / 1_000_000,
        "output": 50.00 / 1_000_000,
        "long_input": 20.00 / 1_000_000,
        "long_cached": 2.00 / 1_000_000,
        "long_output": 75.00 / 1_000_000,
        "long_threshold": 272_000,
    },
    # developers.openai.com/api/docs/pricing, checked 2026-11-30. No Flex row.
    "gpt-6.2-astra": {
        "input": 8.00 / 1_000_000,
        "cached_input": 0.40 / 1_000_000,
        "output": 40.00 / 1_000_000,
        "long_input": 16.00 / 1_000_000,
        "long_cached": 0.80 / 1_000_000,
        "long_output": 60.00 / 1_000_000,
        "long_threshold": 272_000,
    },
}

# Multiplies every rate. Batch and flex are half price, fast/priority double.
# Flex is the default tier: these sweeps are batch jobs with no latency
# requirement, and it halves the bill for identical output.
TIER_MULTIPLIER = {"default": 1.0, "flex": 0.5, "batch": 0.5, "priority": 2.0}

# Models without Flex get the discounted background completion windows instead
# (pricing page + guides/background, checked 2026-11-30): background=true,
# background_options.completion_window "8h" (40% off) or "2h" (30% off),
# service_tier "default". The user's rule: 8h unless told otherwise.
WINDOW_MODELS = {"gpt-6.2-astra", "gpt-6.2-sol", "gpt-6.1-terra", "gpt-6-luna"}
WINDOW_FACTOR = {"8h": 0.6, "2h": 0.7}
WINDOW: str | None = None
# Optional wall-clock deadline (epoch seconds, --deadline): every call must finish
# before it, so the window is chosen per call from the time left (see choose_window).
DEADLINE: float | None = None
# Per-call reserve floor from the command line; overrides the wallet's
# conservative_max_usd_per_call (lets a wallet block an older process that
# still reads that field, while this one keeps working).
RESERVE_FLOOR_USD: float | None = None
# Hard cutoff (epoch seconds, --cutoff; with --deadline it defaults to deadline + 50 min): a call still
# queued or running then is cancelled, so nothing can be billed after it (OpenAI's billing month ends at
# 00:00 UTC). A completion window is a target, not a guarantee.
CUTOFF: float | None = None
CANCEL_WAIT_S = 900
_UNSET = object()


class UnsettledCall(RuntimeError):
    """A response we gave up on and could not see end: its reserve must stay held."""


def choose_window():
    """The completion window for a call started now: "8h", "2h", None (standard) or "stop".

    Without --deadline this is the configured WINDOW. With it, the cheapest window
    whose target completion (plus 30 min margin) still falls before the deadline;
    standard rates in the last stretch (a pro call takes ~15-40 min); "stop" when
    not even that fits.
    """
    if DEADLINE is None or MODEL not in WINDOW_MODELS:
        return WINDOW
    left = DEADLINE - time.time()
    if left >= 8.5 * 3600:
        return "8h"
    if left >= 2.5 * 3600:
        return "2h"
    if left >= 3600:
        return None
    return "stop"

# Built-in web_search tool: $10 per 1K calls (pricing page, 2026-11-30); the
# search content tokens are billed as model tokens and are already in `usage`.
# The window discount is documented for token rates only, so the per-call fee
# is counted at full price.
WEB_SEARCH_USD_PER_CALL = 0.01
# Our own catalog site must not come back as "literature" (self-contamination,
# see verification_astra/SUMMARY.md). GitHub cannot be blocked as a domain
# without also losing github.com/openai/math, so our repos are excluded in the
# prompt instead.
WEB_SEARCH_BLOCKED = ["graph-theory-ai.github.io"]
# Corpora whose prompt asks for a fresh status check, so the call gets web_search.
WEB_CORPORA = {"more_open", "landmark"}

PRICE = MODEL_PRICES[MODEL]

INSTRUCTIONS = """\
You are a research mathematician attacking an open graph-theory conjecture.

Rules:
- Work at the level of a careful Combinatorica / JCTB referee.
- A complete proof or an explicit counterexample is the goal. A precise
  partial result (special case, complexity classification, tighter bound)
  is an acceptable fallback. "I tried and here is why it is hard" is also
  acceptable — do not invent a proof.
- Do not reduce the claim to another unproven conjecture.
- Do not cite papers you have not verified exist. If literature status is
  uncertain, say so.
- Computational checks of small cases are welcome if they are fully specified.
- Never claim a theorem is proved unless every case is covered and you would
  be willing to submit the argument to a journal.

Output format, in this order:
1. A single fenced JSON block with exactly these keys:
   {
     "verdict": "proved" | "disproved" | "partial" | "no_progress" | "already_resolved" | "ill_posed",
     "confidence": "low" | "medium" | "high",
     "one_line": "<one sentence>",
     "would_publish": false,
     "caveats": "<short>"
   }
   `would_publish` is true only if you would actually submit this as a paper.
2. Then a full mathematical writeup (statement, argument, gaps).
"""


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_dotenv() -> None:
    path = ROOT / ".env"
    if not path.exists():
        return
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        os.environ.setdefault(key.strip(), val.strip().strip('"').strip("'"))


class _TextExtractor(HTMLParser):
    skip = {"script", "style", "nav", "footer", "header"}

    def __init__(self) -> None:
        super().__init__()
        self._skip = 0
        self.parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in self.skip:
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in self.skip and self._skip:
            self._skip -= 1
        if tag in {"p", "div", "li", "h1", "h2", "h3", "h4", "tr", "br"}:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self._skip:
            self.parts.append(data)


def html_to_text(html: str) -> str:
    p = _TextExtractor()
    p.feed(html)
    text = re.sub(r"[ \t]+", " ", "".join(p.parts))
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def http_get(url: str, timeout: int = 60) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Graph-Theory-Auto/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


class SpendLock:
    """Process + thread exclusive lock around spend.json and claim files."""

    def __enter__(self):
        _THREAD_LOCK.acquire()
        LOCK_PATH.parent.mkdir(parents=True, exist_ok=True)
        self.fh = open(LOCK_PATH, "a+")
        fcntl.flock(self.fh.fileno(), fcntl.LOCK_EX)
        return self

    def __exit__(self, exc_type, exc, tb):
        try:
            fcntl.flock(self.fh.fileno(), fcntl.LOCK_UN)
            self.fh.close()
        finally:
            _THREAD_LOCK.release()
        return False


def log(msg: str) -> None:
    with _PRINT_LOCK:
        print(msg, flush=True)


def load_spend() -> dict:
    data = json.loads(SPEND_PATH.read_text())
    data.setdefault("budget_eur", 250.0)
    data.setdefault("usd_per_eur", 1.158)
    data.setdefault("eur_per_usd", 1.0 / data["usd_per_eur"])
    data.setdefault("safety_margin_eur", 5.0)
    data.setdefault("conservative_max_usd_per_call", 3.5)
    data.setdefault("spent_usd", 0.0)
    data.setdefault("spent_eur", 0.0)
    data.setdefault("reserved_usd", 0.0)
    data.setdefault("in_flight", 0)
    data.setdefault("n_calls", 0)
    data.setdefault("n_attacks", 0)
    data.setdefault("stopped", False)
    return data


def save_spend(data: dict) -> None:
    SPEND_PATH.parent.mkdir(parents=True, exist_ok=True)
    SPEND_PATH.write_text(json.dumps(data, indent=2) + "\n")


def usd_to_eur(usd: float, spend: dict) -> float:
    return usd * spend["eur_per_usd"]


def remaining(spend: dict) -> dict:
    spent_eur = spend["spent_usd"] * spend["eur_per_usd"]
    reserved_usd = spend.get("reserved_usd", 0.0)
    reserved_eur = reserved_usd * spend["eur_per_usd"]
    usable = spend["budget_eur"] - spend["safety_margin_eur"]
    committed_eur = spent_eur + reserved_eur
    return {
        "budget_eur": spend["budget_eur"],
        "spent_usd": round(spend["spent_usd"], 6),
        "spent_eur": round(spent_eur, 6),
        "reserved_usd": round(reserved_usd, 6),
        "reserved_eur": round(reserved_eur, 6),
        "in_flight": spend.get("in_flight", 0),
        "safety_margin_eur": spend["safety_margin_eur"],
        "usable_eur": usable,
        "remaining_eur": round(spend["budget_eur"] - spent_eur, 6),
        "remaining_usable_eur": round(usable - committed_eur, 6),
        "stopped": bool(spend.get("stopped")),
        "stop_reason": spend.get("stop_reason"),
        "n_calls": spend.get("n_calls", 0),
        "n_attacks": spend.get("n_attacks", 0),
    }


def tier_mult(window=_UNSET) -> float:
    w = WINDOW if window is _UNSET else window
    if w:
        return WINDOW_FACTOR[w]
    return TIER_MULTIPLIER.get(SERVICE_TIER, 1.0)


def price_usd(input_tokens: int, output_tokens: int, cached_tokens: int = 0, window=_UNSET) -> float:
    mult = tier_mult(window)
    long_ctx = input_tokens > PRICE["long_threshold"]
    uncached = max(input_tokens - cached_tokens, 0)
    if long_ctx:
        return mult * (
            uncached * PRICE["long_input"]
            + cached_tokens * PRICE["long_cached"]
            + output_tokens * PRICE["long_output"]
        )
    return mult * (
        uncached * PRICE["input"]
        + cached_tokens * PRICE["cached_input"]
        + output_tokens * PRICE["output"]
    )


def hard_ceiling_usd(max_output_tokens: int, assumed_input: int = 30_000, window=_UNSET) -> float:
    """Worst-case bill if the call fills max_output_tokens (short-context rates)."""
    return price_usd(assumed_input, max_output_tokens, window=window)


def reserve_amount(max_output_tokens: int, spend: dict, window=_UNSET) -> float:
    floor = (RESERVE_FLOOR_USD if RESERVE_FLOOR_USD is not None
             else spend.get("conservative_max_usd_per_call", 3.5))
    return max(floor, hard_ceiling_usd(max_output_tokens, window=window) * 1.15)


def try_reserve(max_output_tokens: int, window=_UNSET) -> tuple[bool, float, dict]:
    """Atomically reserve worst-case USD for one in-flight call."""
    with SpendLock():
        spend = load_spend()
        amount = reserve_amount(max_output_tokens, spend, window)
        rem = remaining(spend)
        if spend.get("stopped"):
            return False, amount, rem
        need_eur = usd_to_eur(amount, spend)
        if rem["remaining_usable_eur"] < need_eur:
            # Only latch stopped when nothing in flight can free reserve.
            # Otherwise leftover after cheap actuals would be stranded.
            if int(spend.get("in_flight", 0)) == 0:
                spend["stopped"] = True
                spend["stop_reason"] = (
                    f"preflight refused: remaining usable €{rem['remaining_usable_eur']:.2f} "
                    f"< reserve €{need_eur:.2f} (${amount:.2f})"
                )
                save_spend(spend)
                rem = remaining(spend)
            return False, amount, rem
        spend["reserved_usd"] = round(spend.get("reserved_usd", 0.0) + amount, 6)
        spend["in_flight"] = int(spend.get("in_flight", 0)) + 1
        save_spend(spend)
        return True, amount, remaining(spend)


def release_reserve(amount: float) -> dict:
    with SpendLock():
        spend = load_spend()
        spend["reserved_usd"] = round(max(spend.get("reserved_usd", 0.0) - amount, 0.0), 6)
        spend["in_flight"] = max(int(spend.get("in_flight", 0)) - 1, 0)
        save_spend(spend)
        return remaining(spend)


def record_call(record: dict, reserved: float, *, consume_inflight: bool = True) -> dict:
    with SpendLock():
        spend = load_spend()
        spend["spent_usd"] = round(spend["spent_usd"] + record["usd"], 6)
        spend["spent_eur"] = round(spend["spent_usd"] * spend["eur_per_usd"], 6)
        if consume_inflight:
            spend["reserved_usd"] = round(max(spend.get("reserved_usd", 0.0) - reserved, 0.0), 6)
            spend["in_flight"] = max(int(spend.get("in_flight", 0)) - 1, 0)
        spend["n_calls"] = spend.get("n_calls", 0) + 1
        spend["n_attacks"] = spend.get("n_attacks", 0) + 1
        rem = remaining(spend)
        if rem["remaining_usable_eur"] <= 0:
            spend["stopped"] = True
            spend["stop_reason"] = (
                f"usable budget exhausted: spent €{rem['spent_eur']:.4f} "
                f"/ €{spend['budget_eur']:.2f} (margin €{spend['safety_margin_eur']:.2f})"
            )
            rem = remaining(spend)
        save_spend(spend)
        LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
        with LEDGER_PATH.open("a") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
        return rem


def parse_ranking() -> list[dict]:
    rows: list[dict] = []
    for line in RANKING_PATH.read_text().splitlines():
        if not line.startswith("|"):
            continue
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        # Complete Ranking columns: Rank | Score | Tier | Lean | Status | Review | Record | Paper | …
        if not parts or not parts[0].isdigit() or len(parts) < 8:
            continue
        if not parts[2].isdigit():
            continue
        rec_id = parts[5].strip().strip("`")
        rows.append(
            {
                "rank_hardest": int(parts[0]),
                "score": float(parts[1]),
                "tier": int(parts[2]),
                "lean": parts[3],
                "status": parts[4],
                "id": rec_id,
                "title_md": parts[6],
                "paper": parts[7],
                "source": "arxiv",
                "url": SITE_ARXIV.format(id=rec_id),
            }
        )
    # Attack easiest first (lowest score / highest rank_hardest).
    rows.sort(key=lambda r: (r["tier"], r["score"], -r["rank_hardest"]))
    rows = [r for r in rows if r["status"] in {"open", "partial"}]
    extras: list[dict] = []
    idx = catalog_index()
    ranked_ids = {r["id"] for r in rows}
    for rec_id in RECOVERED_UNRANKED_IDS:
        if rec_id in ranked_ids:
            continue
        rec = idx.get(rec_id)
        if not rec:
            continue
        extras.append(
            {
                "rank_hardest": 0,
                "score": 1.0,
                "tier": 1,
                "lean": "prove",
                "status": "open",
                "id": rec_id,
                "title_md": rec.get("title") or rec_id,
                "paper": rec.get("paper_title") or "",
                "source": "arxiv",
                "url": SITE_ARXIV.format(id=rec_id),
            }
        )
    return extras + rows


def catalog_index() -> dict[str, dict]:
    """Map catalog ids (`arxiv_id__NN`) to records from arxiv_conjectures.json."""
    global _CATALOG_INDEX
    if _CATALOG_INDEX is not None:
        return _CATALOG_INDEX
    path = CATALOG / "arxiv_conjectures.json"
    data = json.loads(path.read_text())
    by_arxiv: dict[str, list[dict]] = {}
    for rec in data:
        by_arxiv.setdefault(rec["arxiv_id"], []).append(rec)
    out: dict[str, dict] = {}
    for arxiv_id, recs in by_arxiv.items():
        for i, rec in enumerate(recs):
            out[f"{arxiv_id}__{i:02d}"] = rec
    _CATALOG_INDEX = out
    return out


_OPG_ROWS: list[dict] | None = None


def opg_index() -> dict[str, dict]:
    """Map OpenProblemGarden slugs to their catalog/problems.json records."""
    data = json.loads((CATALOG / "problems.json").read_text())
    return {rec["slug"]: rec for rec in data}


def opg_records() -> list[dict]:
    """OpenProblemGarden rows, easiest-looking first.

    OPG has no difficulty ranking, so we order by the two proxies it does carry:
    problems flagged accessible to undergraduates first, then by ascending
    importance stars (Low, Medium, High, Outstanding), then by slug. The order
    only matters if the budget runs out before the corpus does.
    """
    global _OPG_ROWS
    if _OPG_ROWS is not None:
        return _OPG_ROWS
    rows = []
    for rec in opg_index().values():
        imp = rec.get("importance") or {}
        subj = rec.get("subject_path") or []
        rows.append(
            {
                "id": rec["slug"],
                "tier": imp.get("stars"),
                "score": float(imp.get("stars") or 0),
                "lean": None,
                "status": "open",
                "title_md": rec.get("title") or rec["slug"],
                "paper": rec.get("canonical_url") or "",
                "source": "opg",
                "url": SITE_OPG.format(slug=rec["slug"]),
                "importance": imp.get("label"),
                "undergrad": bool(rec.get("accessible_to_undergrads")),
                "subject": subj[-1]["label"] if subj else "",
            }
        )
    rows.sort(key=lambda r: (not r["undergrad"], r["score"], r["id"]))
    _OPG_ROWS = rows
    return rows


# Where a retry sweep looks for finished attacks to reconsider, and which
# corpus each directory's ids belong to.
RETRY_SOURCES = (("attacks", "arxiv"), ("attacks_opg", "opg"))

# Outcomes worth a second, stronger attempt. `partial` and `unknown` mean the
# problem is still open and the first model got somewhere or nowhere; a claimed
# resolution that failed the referee pass means the problem is still open too,
# and the referee report says exactly what broke. `already_resolved`,
# `ill_posed` and referee-confirmed resolutions are not open problems.
RETRY_VERDICTS = {"partial", "unknown", "no_progress"}
RETRY_REVIEW_VERDICTS = {"FATAL_ERROR", "MAJOR_GAP", "UNVERIFIABLE"}


def review_index() -> dict[str, str]:
    """Map catalog id -> adversarial referee verdict, when the pass has run."""
    path = ROOT / "verification" / "verdicts.json"
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return {}
    return {e["id"]: e.get("review_verdict") for e in data.get("verdicts", [])}


def retry_records() -> list[dict]:
    """Finished attacks that are still open, most promising first.

    Ordering, best first:
      1. a claimed resolution the referee pass rejected -- a full proof was
         within reach and the report says where it failed;
      2. `partial` at high confidence, easiest first;
      3. everything else still open (lower confidence, then `unknown`).
    """
    reviews = review_index()
    rank = {r["id"]: r for r in parse_ranking()}
    opg_rank = {r["id"]: r for r in opg_records()}
    rows: list[dict] = []
    for dirname, source in RETRY_SOURCES:
        root = ROOT / dirname
        if not root.exists():
            continue
        for path in sorted(root.iterdir()):
            vpath = path / "verdict.json"
            if not path.is_dir() or not vpath.exists():
                continue
            try:
                v = json.loads(vpath.read_text())
            except json.JSONDecodeError:
                continue
            rec_id = path.name
            review = reviews.get(rec_id)
            verdict = v.get("verdict")
            if review in RETRY_REVIEW_VERDICTS:
                band = 0
            elif verdict in RETRY_VERDICTS:
                band = 1 if v.get("confidence") == "high" and verdict == "partial" else 2
            else:
                continue  # resolved, already known, or ill-posed: not open
            base = (rank.get(rec_id) or opg_rank.get(rec_id) or {})
            rows.append(
                {
                    "id": rec_id,
                    "tier": base.get("tier"),
                    "score": float(base.get("score") or 9.0),
                    "lean": base.get("lean"),
                    "status": "open",
                    "title_md": base.get("title_md") or rec_id,
                    "paper": base.get("paper") or "",
                    "source": source,
                    "url": base.get("url")
                    or (SITE_ARXIV.format(id=rec_id) if source == "arxiv"
                        else SITE_OPG.format(slug=rec_id)),
                    "retry_of": str(path.relative_to(ROOT)),
                    "prior_verdict": verdict,
                    "prior_confidence": v.get("confidence"),
                    "prior_model": v.get("model"),
                    "review_verdict": review,
                    "band": band,
                }
            )
    rows.sort(key=lambda r: (r["band"], r["score"], r["id"]))
    return rows


MORE_OPEN_PATH = CATALOG / "more_open_2026_11.json"
PAPER_CACHE = ROOT / ".cache" / "papers"


def more_open_index() -> dict[str, dict]:
    data = json.loads(MORE_OPEN_PATH.read_text())
    return {it["id"]: it for it in data["items"]}


def more_open_records() -> list[dict]:
    """Candidate open problems imported from upstream's November 2026 list.

    No difficulty ranking exists for them; they keep the list's order (by arXiv
    id, i.e. oldest paper first).
    """
    rows = []
    for it in more_open_index().values():
        rows.append(
            {
                "id": it["id"],
                "tier": None,
                "score": None,
                "lean": None,
                "status": "candidate",
                "title_md": it["label"],
                "paper": it["paper_title"],
                "source": "more_open",
                "url": it["abs_url"],
            }
        )
    return rows


LANDMARK_PATH = CATALOG / "landmark_2026_12.json"


SECOND_SUFFIX = "__b"


def landmark_index() -> dict[str, dict]:
    data = json.loads(LANDMARK_PATH.read_text())
    return {it["id"]: it for it in data["items"]}


def landmark_item(rec_id: str) -> dict:
    return landmark_index()[rec_id.removesuffix(SECOND_SUFFIX)]


def landmark_records() -> list[dict]:
    """Important unsolved problems (Bondy–Murty + OpenProblemGarden), in the import's priority order."""
    rows = []
    items = sorted(landmark_index().values(), key=lambda x: x["rank"])
    # After every problem has had one attempt: an independent second attempt on the
    # top band (Bondy–Murty, OPG Outstanding/High), same prompt, id `<id>__b`.
    second = [dict(it, id=it["id"] + SECOND_SUFFIX) for it in items if it["band"] == 0]
    for it in items + second:
        rows.append(
            {
                "id": it["id"],
                "tier": it["band"],
                "score": it["tractability"],
                "lean": (it.get("upstream_scores") or {}).get("lean"),
                "status": it["review"]["status"],
                "title_md": it["title"] or it["id"],
                "paper": it["importance"],
                "source": "landmark",
                "url": it.get("canonical_url") or "",
            }
        )
    return rows


def corpus_records() -> list[dict]:
    if CORPUS == "landmark":
        return landmark_records()
    if CORPUS == "more_open":
        return more_open_records()
    if CORPUS == "opg":
        return opg_records()
    if CORPUS == "retry":
        return retry_records()
    return parse_ranking()


def attacked_ids() -> set[str]:
    done = set()
    for root in [ATTACKS, *DONE_DIRS]:
        if not root.exists():
            continue
        for p in root.iterdir():
            if p.is_dir() and (
                (p / "verdict.json").exists() or (p / "skipped.json").exists()
            ):
                done.add(p.name)
    return done


def pid_alive(pid: int) -> bool:
    if not pid:
        return False
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def is_busy(path: Path) -> bool:
    if (path / "verdict.json").exists() or (path / "skipped.json").exists():
        return True
    claimed = path / "claimed.json"
    if not claimed.exists():
        return False
    try:
        data = json.loads(claimed.read_text())
    except Exception:
        return False
    return pid_alive(int(data.get("pid") or 0))


def claim_next() -> dict | None:
    """Pick the next easiest complete record and mark it claimed."""
    with SpendLock():
        done = attacked_ids()
        for rec in corpus_records():
            if rec["id"] in done:
                continue
            dest = ATTACKS / rec["id"]
            if dest.exists() and is_busy(dest):
                continue
            dest.mkdir(parents=True, exist_ok=True)
            (dest / "claimed.json").write_text(
                json.dumps({"id": rec["id"], "pid": os.getpid(), "when": utc_now()}, indent=2)
                + "\n"
            )
            return rec
        return None


def cmd_queue(args: argparse.Namespace) -> None:
    rows = corpus_records()
    # catalog/queue.json is the canonical arXiv queue; only a plain arXiv run
    # writing to the default directory may replace it.
    if CORPUS == "arxiv" and ATTACKS == ROOT / "attacks":
        QUEUE_PATH.write_text(json.dumps(rows, indent=2) + "\n")
    done = attacked_ids()
    pending = [r for r in rows if r["id"] not in done]
    n = args.n or 15
    label = {"opg": "OpenProblemGarden", "retry": "still-open earlier attempts",
             "more_open": "candidate (more-open, Nov 2026)",
             "landmark": "important unsolved (Bondy–Murty + OPG)"}.get(
        CORPUS, "open/partial arXiv")
    print(f"{len(rows)} {label} records; {len(done)} attacked; {len(pending)} pending")
    print(f"first {n}:")
    for r in pending[:n]:
        if CORPUS == "retry":
            why = r.get("review_verdict") or f"{r.get('prior_verdict')}/{r.get('prior_confidence')}"
            print(f"  band {r['band']}  {r['score']:.2f}  {why:16} {r['id'][:24]:26} {r['paper'][:46]}")
        elif CORPUS == "landmark":
            print(f"  {r['paper'][:22]:22} tract {r['score'] or '-'}  {r['status']:8} {r['id'][:56]}")
        elif CORPUS == "more_open":
            print(f"  {r['id']:18} {r['title_md'][:40]:40}  {r['paper'][:50]}")
        elif CORPUS == "opg":
            flag = "ugrad" if r.get("undergrad") else "     "
            print(f"  {r.get('importance') or '?':11} {flag}  {r['id'][:58]:58}  {r.get('subject') or ''}")
        else:
            print(
                f"  tier {r['tier']}  {r['score']:.2f}  {r['status']:8}  {r['id']:22}  {r['paper'][:60]}"
            )


def fetch_opg_dossier(rec: dict) -> dict:
    page_url = rec["url"]
    try:
        page_text = html_to_text(http_get(page_url))
    except Exception as exc:  # noqa: BLE001
        page_text = f"(failed to fetch {page_url}: {exc})"
    cat = opg_index().get(rec["id"]) or {}
    refs = []
    for ref in (cat.get("references") or [])[:20]:
        line = html_to_text(ref.get("raw_html") or "").strip()
        if line:
            refs.append(f"- {line}")
    return {
        "id": rec["id"],
        "url": page_url,
        "source": "opg",
        "arxiv_id": None,
        "page_text": page_text[:20000],
        "abstract": "",
        "tier": rec.get("tier"),
        "score": rec.get("score"),
        "lean": None,
        "status": rec.get("status"),
        "paper": cat.get("canonical_url") or "",
        "catalog_title": cat.get("title") or rec.get("title_md") or "",
        "importance": (cat.get("importance") or {}).get("raw")
        or (cat.get("importance") or {}).get("label"),
        "posted": cat.get("posted_at"),
        "authors": ", ".join(a.get("label", "") for a in (cat.get("authors") or [])),
        "subject": " » ".join(x.get("label", "") for x in (cat.get("subject_path") or [])),
        "statement_text": (cat.get("statement_text") or "")[:8000],
        "context_text": (cat.get("discussion_text") or "")[:6000],
        "references_text": "\n".join(refs)[:4000],
    }


def fetch_retry_dossier(rec: dict) -> dict:
    """A retry reuses the first attempt's prompt and adds what came of it."""
    src = Path(rec["retry_of"])
    if not src.is_absolute():
        src = ROOT / src
    prior_prompt = ""
    ppath = src / "prompt.md"
    if ppath.exists():
        prior_prompt = ppath.read_text()
    prior_writeup = ""
    opath = src / "output.md"
    if opath.exists():
        prior_writeup = opath.read_text()[:60000]
    referee = ""
    rpath = ROOT / "verification" / f"{rec['id']}.md"
    if rpath.exists():
        referee = rpath.read_text()[:30000]
    return {
        "id": rec["id"],
        "url": rec["url"],
        "source": "retry",
        "origin": rec.get("source"),
        "arxiv_id": None,
        "page_text": "",
        "abstract": "",
        "tier": rec.get("tier"),
        "score": rec.get("score"),
        "lean": rec.get("lean"),
        "status": rec.get("status"),
        "paper": rec.get("paper"),
        "catalog_title": rec.get("title_md"),
        "prior_prompt": prior_prompt,
        "prior_writeup": prior_writeup,
        "prior_model": rec.get("prior_model"),
        "prior_verdict": rec.get("prior_verdict"),
        "prior_confidence": rec.get("prior_confidence"),
        "review_verdict": rec.get("review_verdict"),
        "referee_report": referee,
    }


def _eprint_tex(arxiv_id: str) -> str:
    """LaTeX source of an arXiv paper (e-print endpoint: a tar.gz, or a single gzipped .tex)."""
    import gzip
    import io
    import tarfile

    req = urllib.request.Request(f"https://arxiv.org/e-print/{arxiv_id}",
                                 headers={"User-Agent": "graph-theory-auto/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        blob = r.read()
    try:
        with tarfile.open(fileobj=io.BytesIO(blob), mode="r:*") as tar:
            texs = []
            for m in tar.getmembers():
                if m.isfile() and m.name.endswith(".tex") and m.size < 5_000_000:
                    texs.append(tar.extractfile(m).read().decode("utf-8", "replace"))
    except tarfile.ReadError:
        texs = [gzip.decompress(blob).decode("utf-8", "replace")]
    # main file (with \begin{document}) first, then the inputs
    texs.sort(key=lambda t: "\\begin{document}" not in t)
    text = "\n\n".join(texs)
    return re.sub(r"(?m)(?<!\\)%.*$", "", text)  # drop comments


def paper_text(arxiv_id: str) -> tuple[str, str]:
    """Full text of the source paper, cached under .cache/papers/. Returns (text, how)."""
    PAPER_CACHE.mkdir(parents=True, exist_ok=True)
    cache = PAPER_CACHE / f"{arxiv_id}.json"
    if cache.exists():
        d = json.loads(cache.read_text())
        return d["text"], d["how"]
    text, how = "", "none"
    try:
        html = http_get(ARXIV_HTML.format(arxiv_id=arxiv_id))
        t = html_to_text(html)
        if len(t) > 5000:
            text, how = t, "arxiv-html"
    except Exception:  # noqa: BLE001
        pass
    if not text:
        try:
            text, how = _eprint_tex(arxiv_id), "arxiv-latex-source"
        except Exception as exc:  # noqa: BLE001
            text, how = "", f"unavailable ({type(exc).__name__}: {exc})"
    if text:
        cache.write_text(json.dumps({"how": how, "text": text}))
    return text, how


_STOP = set("""about above after again against because before being below between could does doing
during each every further having into itself least more most other ours ourselves same should such
than that their theirs them then there these they this those through under until very what when where
which while whom with would every graph graphs vertex vertices edges number there""".split())


def paper_excerpt(text: str, label: str, statement: str, head: int = 15000, span: int = 16000) -> str:
    """The paper's opening (definitions) plus the region where the problem is stated.

    The region is found from the label's number ("Conjecture 2.3") when the text
    carries numbers (arXiv HTML), otherwise from the densest cluster of the
    statement's rarer words (LaTeX source has no numbers).
    """
    if len(text) <= head + span:
        return text
    pos = None
    m = re.search(r"(Conjecture|Problem|Question|Open [Pp]roblem)\s+(\d+(?:\.\d+)*)", label)
    if m:
        hit = re.search(rf"{m.group(1)}\s+{re.escape(m.group(2))}(?!\d)", text[head // 2:])
        if hit:
            pos = head // 2 + hit.start()
    low = text.lower()
    if pos is None and re.search(r"open (problem|question)|concluding|final remark|further|future", label, re.I):
        heads = list(re.finditer(r"\n\s*(?:\d+(?:\.\d+)*\s*)?(concluding remarks|open problems|open questions|"
                                 r"further (?:research|directions|questions)|final remarks|future (?:work|directions)"
                                 r"|questions and remarks|problems and remarks)", low))
        if heads:
            pos = heads[-1].start()
    if pos is None:
        # densest cluster of the statement's words, rarer words weighing more,
        # with a bonus where a problem is actually posed
        import math
        words = {w for w in re.findall(r"[a-z]{6,}", statement.lower()) if w not in _STOP}
        weight = {w: 1.0 / math.log(2 + low.count(w)) for w in words if w in low}
        best, step, win = -1.0, 1000, 3000
        for i in range(0, max(len(text) - win, 1), step):
            chunk = low[i:i + win]
            score = sum(v for w, v in weight.items() if w in chunk)
            score *= 1.3 if re.search(r"\b(conjecture|problem|question)\b", chunk) else 1.0
            if score > best:
                best, pos = score, i
    start = max(pos - span * 3 // 8, head)
    return (text[:head] + "\n\n[... omitted ...]\n\n" + text[start:start + span]
            + ("\n\n[... omitted ...]" if start + span < len(text) else ""))


def fetch_more_open_dossier(rec: dict) -> dict:
    it = more_open_index()[rec["id"]]
    text, how = paper_text(it["arxiv_id"])
    excerpt = paper_excerpt(text, it["label"], it["statement_text"]) if text else ""
    rel = []
    for r in it.get("related") or []:
        if r.get("statement_text"):
            rel.append(f"- `{r['name']}` ({r.get('title') or ''}): {r['statement_text'][:2500]}")
    return {
        "id": it["id"],
        "url": it["abs_url"],
        "source": "more_open",
        "arxiv_id": it["arxiv_id"],
        "page_text": "",
        "abstract": "",
        "status": "candidate",
        "paper": it["paper_title"],
        "authors": ", ".join(it.get("paper_authors") or []),
        "published": it.get("published"),
        "label": it["label"],
        "attributed_to": it["attributed_to"],
        "statement_text": it["statement_text"],
        "related_text": "\n".join(rel),
        "paper_how": how,
        "paper_chars": len(text),
        "paper_excerpt": excerpt,
    }


MORE_OPEN_TASK = """\
This problem comes from a list of open problems that were extracted automatically
from the source paper and restated in self-contained form. Neither the restatement
nor the problem's current status has been checked by a human. Your task has three
phases, in this order.

PHASE 1 - Fidelity. Compare the restated problem with what the paper actually says
(an excerpt of the paper is given below; open the arXiv page if you need more).
Decide whether the restatement is faithful. If it is not (a wrong quantifier, bound,
hypothesis or definition, or it states something the paper does not pose), write
the corrected statement and work on the paper's version from then on.

PHASE 2 - Status. Use web search to find out whether the problem has been solved,
disproved or advanced since the paper appeared: papers citing the source paper,
arXiv preprints, journal versions, and AI-produced results (for example
github.com/openai/math and papers crediting a language model). Open the source you
rely on; do not trust a search snippet alone. Ignore the graph-conjectures catalog
and the repositories github.com/graph-theory-AI/* and github.com/mlelarge/graph-conjectures:
they are our own catalog and attack archive, not literature.
- If it is already solved or disproved: set "verdict" to "already_resolved", cite
  the result precisely (authors, title, arXiv id or DOI, where in it), and stop
  after a short writeup. Do not re-prove it.
- If it was partially advanced: start Phase 3 from the current state of the art and
  say what is new relative to it.
- If you find nothing: say which searches you ran.

PHASE 3 - Attack the (possibly corrected) open problem as usual.
"""

MORE_OPEN_JSON_KEYS = """\
For this problem the JSON block must also contain these keys:
   "fidelity": "faithful" | "corrected" | "cannot_check",
   "statement_used": "<the statement you attacked, if corrected; else empty>",
   "status_check": "open" | "solved" | "disproved" | "partially_advanced" | "unclear",
   "status_sources": ["<authors, title, arXiv id or DOI>", ...]
"""


def build_more_open_prompt(d: dict) -> str:
    parts = [
        "Attack the following open graph-theory problem.",
        "",
        f"Catalog id: {d['id']}",
        f"Source paper: {d['paper']} by {d.get('authors') or '?'} (arXiv:{d['arxiv_id']}, {d['url']}, "
        f"first posted/published {d.get('published')})",
        f"Where in the paper: {d['label']}",
        f"Posed by: {d['attributed_to']}",
        "",
        MORE_OPEN_TASK,
        MORE_OPEN_JSON_KEYS,
        "=== Restated problem (unverified) ===",
        d["statement_text"],
    ]
    if d.get("related_text"):
        parts += ["", "=== Related problems already in the catalog (variants, special cases, strengthenings) ===",
                  d["related_text"]]
    parts += ["", f"=== Source paper excerpt ({d.get('paper_how')}, {d.get('paper_chars')} chars in full) ===",
              d.get("paper_excerpt") or "(paper text unavailable: open the arXiv page)"]
    return "\n".join(parts) + "\n"


LANDMARK_TASK = """\
This is an important open problem. Your task has two phases, in this order.

PHASE 1 - Status. The literature review below is dated (see its date) and may be
out of date: this field now moves within weeks, partly through AI-produced results.
Use web search to find out whether the problem has been solved, disproved or
advanced since that review: recent arXiv preprints, papers citing the key references,
and AI-produced results (for example github.com/openai/math and papers crediting a
language model). Open the source you rely on; do not trust a search snippet alone.
Ignore the graph-conjectures catalog and the repositories github.com/graph-theory-AI/*
and github.com/mlelarge/graph-conjectures: they are our own catalog and attack
archive, not literature.
- If it is now solved or disproved: set "verdict" to "already_resolved", cite the
  result precisely (authors, title, arXiv id or DOI, where in it), and stop after a
  short writeup. Do not re-prove it.
- If it was advanced: start Phase 2 from the current state of the art and say what
  is new relative to it.
- If you find nothing new: say which searches you ran.

PHASE 2 - Attack the problem. A full resolution is the goal; for a problem of this
standing, a precise new partial result (a new case, a better bound, a structural
reduction, a verified small-case computation) is a valuable outcome, provided it is
new relative to the literature you found. Earlier attempts by language models are
summarised below; they are unverified, and repeating them is not progress.

For this problem the JSON block must also contain these keys:
   "status_check": "open" | "solved" | "disproved" | "partially_advanced" | "unclear",
   "status_sources": ["<authors, title, arXiv id or DOI>", ...],
   "new_relative_to": "<the strongest prior result your answer improves on, or empty>"
"""


def fetch_landmark_dossier(rec: dict) -> dict:
    it = landmark_item(rec["id"])
    return {"id": rec["id"], "url": it.get("canonical_url") or "", "source": "landmark",
            "arxiv_id": None, "page_text": "", "abstract": "", "status": it["review"]["status"],
            "item": it}


def build_landmark_prompt(d: dict) -> str:
    it = d["item"]
    rv = it["review"]
    src = ("Bondy and Murty, Graph Theory (GTM 244), Appendix A: unsolved problems"
           if it["source"] == "bondy_murty" else f"OpenProblemGarden ({it.get('canonical_url')})")
    parts = [
        "Attack the following open graph-theory problem.",
        "",
        f"Catalog id: {it['id']}",
        f"Title: {it.get('title')}",
        f"Source: {src}; importance: {it['importance']}",
        f"Attributed to: {it.get('attributed_to') or '?'} ({it.get('attributed_year') or '?'})",
        "",
        LANDMARK_TASK,
        "=== Problem statement ===",
        it["statement_text"][:8000],
    ]
    if it.get("context_text"):
        parts += ["", "=== Context ===", it["context_text"][:6000]]
    parts += ["", f"=== Literature review (status `{rv['status']}`, as of {rv['reviewed_at']}) ===",
              rv["summary"] or "(none)"]
    for s in rv["since_posted"][:15]:
        ref = s.get("arxiv_id") and f"arXiv:{s['arxiv_id']}" or s.get("doi") or s.get("url") or ""
        parts.append(f"- {s.get('authors')} ({s.get('year')}), {s.get('title')} [{ref}] "
                     f"({s.get('kind')}): {s.get('claim')}")
    if it.get("openai_math"):
        parts += ["", "=== Related result in github.com/openai/math ===", it["openai_math"]]
    if it.get("prior_attempts"):
        parts += ["", "=== Earlier attempts by language models (unverified) ==="]
        for a in it["prior_attempts"]:
            parts.append(f"- {a['model']} ({(a.get('when') or '')[:10]}): verdict {a['verdict']} "
                         f"({a['confidence']}): {a['one_line']} Caveats: {a['caveats']}")
    return "\n".join(parts) + "\n"


def fetch_dossier(rec: dict) -> dict:
    if rec.get("source") == "landmark" or CORPUS == "landmark":
        return fetch_landmark_dossier(rec)
    if rec.get("source") == "more_open" or CORPUS == "more_open":
        return fetch_more_open_dossier(rec)
    if rec.get("retry_of"):
        return fetch_retry_dossier(rec)
    if rec.get("source") == "opg" or CORPUS == "opg":
        return fetch_opg_dossier(rec)
    page_url = rec["url"]
    try:
        page_html = http_get(page_url)
        page_text = html_to_text(page_html)
    except Exception as exc:  # noqa: BLE001
        page_text = f"(failed to fetch {page_url}: {exc})"
    m = re.search(r"(\d{4}\.\d{4,5})", rec["id"])
    arxiv_id = m.group(1) if m else None
    abstract = ""
    if arxiv_id:
        try:
            abs_html = http_get(ARXIV_ABS.format(arxiv_id=arxiv_id))
            abstract = html_to_text(abs_html)
            # keep the abstract block, not the whole arxiv chrome
            if "Abstract:" in abstract:
                abstract = "Abstract:" + abstract.split("Abstract:", 1)[1]
            abstract = abstract[:6000]
        except Exception as exc:  # noqa: BLE001
            abstract = f"(failed to fetch arXiv abs: {exc})"
    cat = catalog_index().get(rec["id"]) or {}
    return {
        "id": rec["id"],
        "url": page_url,
        "arxiv_id": arxiv_id,
        "page_text": page_text[:20000],
        "abstract": abstract,
        "tier": rec.get("tier"),
        "score": rec.get("score"),
        "lean": rec.get("lean"),
        "status": rec.get("status"),
        "paper": rec.get("paper"),
        "catalog_title": cat.get("title") or "",
        "statement_text": (cat.get("statement_text") or "")[:8000],
        "context_text": (cat.get("context_text") or "")[:4000],
    }


def build_opg_prompt(d: dict) -> str:
    parts = [
        "Attack the following open graph-theory problem.",
        "",
        f"Catalog id: {d['id']}",
        f"Source: OpenProblemGarden (importance: {d.get('importance') or 'unknown'})",
        f"Subject: {d.get('subject') or 'Graph Theory'}",
        f"Catalog page: {d['url']}",
        f"Original entry: {d.get('paper')}",
    ]
    if d.get("authors"):
        parts.append(f"Problem attributed to: {d['authors']} (posted {d.get('posted')})")
    parts += [
        "",
        "=== Problem statement (OpenProblemGarden) ===",
        f"Title: {d.get('catalog_title') or ''}",
        d.get("statement_text") or "(no statement text in the catalog JSON)",
    ]
    if d.get("context_text"):
        parts += ["", "=== Discussion / context (OpenProblemGarden) ===", d["context_text"]]
    if d.get("references_text"):
        parts += ["", "=== References listed by OpenProblemGarden ===", d["references_text"]]
    parts += ["", "=== Catalog page (statement + literature review) ===", d["page_text"]]
    return "\n".join(parts) + "\n"


def build_retry_prompt(d: dict) -> str:
    head = d.get("prior_prompt") or (
        f"Attack the following open graph-theory problem.\n\n"
        f"Catalog id: {d['id']}\nCatalog page: {d['url']}\n"
    )
    parts = [head.rstrip(), "", "=" * 72, "", "=== A PREVIOUS, UNVERIFIED ATTEMPT ==="]
    parts.append(
        f"The problem above was already attacked by `{d.get('prior_model')}`, which "
        f"reported verdict `{d.get('prior_verdict')}` at {d.get('prior_confidence')} "
        "confidence. That attempt is reproduced below."
    )
    if d.get("review_verdict"):
        parts.append(
            f"An adversarial referee then reviewed it and returned "
            f"`{d['review_verdict']}`, i.e. the claimed resolution did not stand, so "
            "the problem is still open."
        )
    parts += [
        "",
        "Treat it as a lead, not as an authority: it is unverified, it may be wrong "
        "in ways neither model noticed, and its framing may be the reason it "
        "stalled. Check anything you reuse, and say so if you discard it. Your task "
        "is the original problem, not a critique of this attempt. If you can finish "
        "what it started, do that; if a different route is better, take it.",
        "",
        "--- previous attempt ---",
        d.get("prior_writeup") or "(no writeup saved)",
    ]
    if d.get("referee_report"):
        parts += ["", "--- referee report on that attempt ---", d["referee_report"]]
    return "\n".join(parts) + "\n"


def build_prompt(dossier: dict) -> str:
    if dossier.get("source") == "landmark":
        return build_landmark_prompt(dossier)
    if dossier.get("source") == "more_open":
        return build_more_open_prompt(dossier)
    if dossier.get("source") == "retry":
        return build_retry_prompt(dossier)
    if dossier.get("source") == "opg":
        return build_opg_prompt(dossier)
    extracted = ""
    stmt = (dossier.get("statement_text") or "").strip()
    if stmt:
        ctx = (dossier.get("context_text") or "").strip()
        extracted = (
            "\n=== Extracted statement (catalog JSON) ===\n"
            f"Title: {dossier.get('catalog_title') or ''}\n"
            f"{stmt}\n"
        )
        if ctx:
            extracted += f"\nContext:\n{ctx}\n"
    return f"""Attack the following open graph-theory problem.

Catalog id: {dossier['id']}
Catalog status: {dossier.get('status')} (triage tier {dossier.get('tier')}, lean {dossier.get('lean')})
Catalog page: {dossier['url']}
Source paper: {dossier.get('paper')} (arXiv:{dossier.get('arxiv_id')})
{extracted}
=== Catalog page (statement + literature review) ===
{dossier['page_text']}

=== Source paper abstract / header ===
{dossier['abstract']}
"""


def parse_verdict(text: str) -> dict:
    default = {
        "verdict": "unknown",
        "confidence": "low",
        "one_line": "",
        "would_publish": False,
        "caveats": "no JSON block parsed",
    }
    if not text:
        return default
    blocks = re.findall(r"```json\s*(\{.*?\})\s*```", text, flags=re.S)
    if not blocks:
        m = re.search(r"\{[^{}]*\"verdict\"[^{}]*\}", text, flags=re.S)
        raw = m.group(0) if m else None
    else:
        raw = blocks[0]
    if not raw:
        return default
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return default
    default.update({k: data.get(k, default.get(k)) for k in default})
    for k in ("fidelity", "statement_used", "status_check", "status_sources", "new_relative_to"):
        if k in data:
            default[k] = data[k]
    return default


def usage_from_response(resp) -> dict:
    u = getattr(resp, "usage", None)
    if u is None:
        return {
            "input_tokens": 0,
            "output_tokens": 0,
            "cached_tokens": 0,
            "reasoning_tokens": 0,
            "total_tokens": 0,
        }
    if hasattr(u, "model_dump"):
        d = u.model_dump()
    elif isinstance(u, dict):
        d = u
    else:
        d = {
            "input_tokens": getattr(u, "input_tokens", 0) or 0,
            "output_tokens": getattr(u, "output_tokens", 0) or 0,
            "total_tokens": getattr(u, "total_tokens", 0) or 0,
            "input_tokens_details": getattr(u, "input_tokens_details", None),
            "output_tokens_details": getattr(u, "output_tokens_details", None),
        }
    cached = 0
    details_in = d.get("input_tokens_details") or {}
    if isinstance(details_in, dict):
        cached = details_in.get("cached_tokens") or 0
    reasoning = 0
    details_out = d.get("output_tokens_details") or {}
    if isinstance(details_out, dict):
        reasoning = details_out.get("reasoning_tokens") or 0
    return {
        "input_tokens": d.get("input_tokens") or 0,
        "output_tokens": d.get("output_tokens") or 0,
        "cached_tokens": cached,
        "reasoning_tokens": reasoning,
        "total_tokens": d.get("total_tokens") or 0,
    }


def _cancel_and_settle(client, rid: str, why: str):
    """Cancel a background response we stop waiting for and return it once it is terminal.

    Releasing the reserve without cancelling would leave a request that can still finish and be billed
    outside the wallet. A cancelled response still reports the tokens it used, so the caller records
    its real cost like any other call.
    """
    log(f"  ✗ {rid}: {why}; cancelling")
    try:
        client.responses.cancel(rid)
    except Exception as exc:  # noqa: BLE001 -- it may have just finished; the retrieve below tells
        log(f"  … cancel {rid} failed ({exc})")
    t0 = time.time()
    while time.time() - t0 < CANCEL_WAIT_S:
        try:
            resp = client.responses.retrieve(rid)
            if resp.status not in {"queued", "in_progress", "cancelling"}:
                log(f"  ✗ {rid}: now {resp.status}")
                return resp
        except Exception as exc:  # noqa: BLE001
            log(f"  … retrieve {rid} failed ({exc})")
        time.sleep(15)
    raise UnsettledCall(f"{rid}: {why}, and still not cancelled after {CANCEL_WAIT_S}s")


def call_sol(prompt: str, max_output_tokens: int, timeout_s: int, window=_UNSET, on_created=None):
    from openai import OpenAI

    client = OpenAI(timeout=timeout_s)
    instructions = INSTRUCTIONS
    if CORPUS in WEB_CORPORA:
        instructions = INSTRUCTIONS.replace(
            "with exactly these keys", "with these keys (plus the extra keys the task asks for)")
    kwargs = dict(
        model=MODEL,
        instructions=instructions,
        input=[{"role": "user", "content": prompt}],
        max_output_tokens=max_output_tokens,
        reasoning={"effort": "max", "mode": "pro", "summary": "auto"},
        store=True,
    )
    if CORPUS in WEB_CORPORA:
        kwargs["tools"] = [{"type": "web_search", "filters": {"blocked_domains": WEB_SEARCH_BLOCKED}}]
    win = WINDOW if window is _UNSET else window
    if win:
        kwargs["service_tier"] = "default"
        kwargs["extra_body"] = {"background_options": {"completion_window": win}}
    elif SERVICE_TIER != "default":
        kwargs["service_tier"] = SERVICE_TIER
    poll_s = 60 if win else 8
    last_exc: Exception | None = None
    for attempt in range(8):
        try:
            try:
                resp = client.responses.create(background=True, **kwargs)
                background = True
            except Exception as exc:  # noqa: BLE001
                if win:  # a window request only exists in background: never fall back to a sync call
                    raise
                log(f"background create failed ({exc}); retrying synchronously")
                resp = client.responses.create(**kwargs)
                background = False
            if background:
                rid = resp.id
                if on_created:
                    on_created(rid)
                t0 = time.time()
                while resp.status in {"queued", "in_progress"}:
                    if time.time() - t0 > timeout_s:
                        return _cancel_and_settle(
                            client, rid, f"exceeded {timeout_s}s (status={resp.status})")
                    if CUTOFF is not None and time.time() >= CUTOFF:
                        return _cancel_and_settle(
                            client, rid, f"hard cutoff reached (status={resp.status})")
                    time.sleep(poll_s)
                    try:
                        resp = client.responses.retrieve(rid)
                    except Exception as exc:  # noqa: BLE001 -- transient poll failure: the response lives on
                        log(f"  … {rid} poll failed ({exc}); retrying")
                        continue
                    if not win or int(time.time() - t0) % 1800 < poll_s:
                        log(f"  … {rid} status={resp.status}  {int(time.time()-t0)}s")
            return resp
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            msg = str(exc).lower()
            status = getattr(exc, "status_code", None)
            if status == 429 or "rate" in msg or "overloaded" in msg:
                delay = min(120, 15 * (2 ** attempt))
                log(f"rate limit ({exc}); sleep {delay}s then retry {attempt+1}/8")
                time.sleep(delay)
                continue
            raise
    raise last_exc or RuntimeError("Sol call failed")


def web_search_calls(resp) -> int:
    return sum(1 for item in (getattr(resp, "output", None) or [])
               if getattr(item, "type", None) == "web_search_call")


def dump_response(resp) -> dict:
    if hasattr(resp, "model_dump"):
        data = resp.model_dump()
    else:
        data = json.loads(resp.json()) if hasattr(resp, "json") else {"repr": str(resp)}
    # Drop bulky encrypted reasoning from the saved raw copy.
    out = []
    for item in data.get("output") or []:
        if isinstance(item, dict):
            item = dict(item)
            item.pop("encrypted_content", None)
        out.append(item)
    data["output"] = out
    return data


def cmd_spend(_: argparse.Namespace) -> None:
    rem = remaining(load_spend())
    print(json.dumps(rem, indent=2))


def select_records(args: argparse.Namespace) -> list[dict]:
    rows = corpus_records()
    by_id = {r["id"]: r for r in rows}
    done = attacked_ids()
    if args.id:
        if args.id in by_id:
            return [by_id[args.id]]
        # allow attacking an id not in the ranking (manual)
        return [
            {
                "id": args.id,
                "tier": None,
                "score": None,
                "lean": None,
                "status": "open",
                "title_md": args.id,
                "paper": "",
                "source": "arxiv" if re.match(r"\d{4}\.\d+", args.id) else "opg",
                "url": SITE_ARXIV.format(id=args.id)
                if re.match(r"\d{4}\.\d+", args.id)
                else SITE_OPG.format(slug=args.id),
            }
        ]
    pending = [r for r in rows if r["id"] not in done]
    limit = args.limit if args.limit is not None else (1 if args.next else 0)
    if not limit:
        raise SystemExit("specify --id, --next, or --limit N")
    return pending[:limit]


INCOMPLETE_MARKERS = (
    "full statement not available",
    "statement unavailable",
    "[full statement not available",
    "verbatim statement not available",
    "statement not available:",
    "statement truncated in source",
    "mathematical conclusion truncated",
    "remainder of condition not captured",
)


def looks_incomplete(text: str) -> bool:
    low = (text or "").lower()
    return any(m in low for m in INCOMPLETE_MARKERS)


def attack_one(rec: dict, max_out: int, timeout_s: int, force: bool = False) -> str:
    """Attack one record. Returns a short status tag."""
    out_dir = ATTACKS / rec["id"]
    out_dir.mkdir(parents=True, exist_ok=True)
    win = choose_window()
    if win == "stop":
        log(f"STOP {rec['id']}: too close to the deadline for any call")
        return "deadline"
    ok, reserved, rem = try_reserve(max_out, win)
    if not ok:
        log(f"STOP {rec['id']}: {rem.get('stop_reason')}")
        return "budget"
    log(
        f"attacking {rec['id']}  reserve ${reserved:.2f}  "
        f"spent €{rem['spent_eur']:.2f}  reserved €{rem['reserved_eur']:.2f}  "
        f"usable left €{rem['remaining_usable_eur']:.2f}"
    )
    try:
        dossier = fetch_dossier(rec)
        local_stmt = dossier.get("statement_text") or ""
        page_incomplete = looks_incomplete(dossier["page_text"])
        local_ok = bool(local_stmt.strip()) and not looks_incomplete(local_stmt)
        if (not force) and page_incomplete and not local_ok:
            (out_dir / "skipped.json").write_text(
                json.dumps(
                    {
                        "id": rec["id"],
                        "reason": "catalog statement incomplete",
                        "when": utc_now(),
                    },
                    indent=2,
                )
                + "\n"
            )
            release_reserve(reserved)
            log(f"skip {rec['id']}: catalog statement incomplete (no API call)")
            return "skip"
        prompt = build_prompt(dossier)
        (out_dir / "prompt.md").write_text(prompt)
        (out_dir / "meta.json").write_text(
            json.dumps(
                {
                    "record": rec,
                    "dossier_meta": {
                        k: dossier[k]
                        for k in dossier
                        if k not in {"page_text", "abstract", "paper_excerpt", "item"}
                    },
                    "started": utc_now(),
                    "model": MODEL,
                    "service_tier": "default" if MODEL in WINDOW_MODELS else SERVICE_TIER,
                    "completion_window": win,
                    "tools": ["web_search"] if CORPUS in WEB_CORPORA else [],
                    "corpus": CORPUS,
                    "reasoning": {"effort": "max", "mode": "pro"},
                },
                indent=2,
            )
            + "\n"
        )
        t0 = time.time()
        resp = call_sol(prompt, max_output_tokens=max_out, timeout_s=timeout_s, window=win,
                        on_created=lambda rid: (out_dir / "response_id.txt").write_text(rid + "\n"))
        elapsed = time.time() - t0
        usage = usage_from_response(resp)
        usage["web_search_calls"] = web_search_calls(resp)
        usd = price_usd(usage["input_tokens"], usage["output_tokens"], usage["cached_tokens"], window=win)
        usd += usage["web_search_calls"] * WEB_SEARCH_USD_PER_CALL
        spend = load_spend()
        text = getattr(resp, "output_text", None) or ""
        verdict = parse_verdict(text)
        (out_dir / "output.md").write_text(text or "")
        (out_dir / "usage.json").write_text(json.dumps(usage, indent=2) + "\n")
        (out_dir / "verdict.json").write_text(
            json.dumps(
                {
                    **verdict,
                    "id": rec["id"],
                    "model": MODEL,
                    "usd": round(usd, 6),
                    "eur": round(usd_to_eur(usd, spend), 6),
                    "elapsed_s": round(elapsed, 1),
                    "status": getattr(resp, "status", None),
                    "response_id": getattr(resp, "id", None),
                    "when": utc_now(),
                },
                indent=2,
            )
            + "\n"
        )
        try:
            (out_dir / "raw.json").write_text(json.dumps(dump_response(resp), default=str) + "\n")
        except Exception:
            pass
        call_rec = {
            "when": utc_now(),
            "id": rec["id"],
            "model": MODEL,
            "response_id": getattr(resp, "id", None),
            "status": getattr(resp, "status", None),
            "usd": round(usd, 6),
            "eur": round(usd_to_eur(usd, spend), 6),
            "usage": usage,
            "verdict": verdict.get("verdict"),
            "elapsed_s": round(elapsed, 1),
        }
        rem = record_call(call_rec, reserved)
        log(
            f"  DONE {rec['id']}  verdict={verdict.get('verdict')}  "
            f"${usd:.4f} (€{call_rec['eur']:.4f})  "
            f"in={usage['input_tokens']} out={usage['output_tokens']} "
            f"(reasoning={usage['reasoning_tokens']})  "
            f"spent €{rem['spent_eur']:.4f} / €{rem['budget_eur']:.2f}  "
            f"in_flight={rem['in_flight']}"
        )
        return verdict.get("verdict") or "unknown"
    except UnsettledCall as exc:
        # do NOT release: the request may still be billed; settle it by hand (response_id.txt)
        (out_dir / "error.txt").write_text(f"{utc_now()} {type(exc).__name__}: {exc} (reserve kept)\n")
        log(f"ERROR {rec['id']}: {exc}; reserve ${reserved:.2f} kept")
        return "error"
    except Exception as exc:  # noqa: BLE001
        release_reserve(reserved)
        (out_dir / "error.txt").write_text(f"{utc_now()} {type(exc).__name__}: {exc}\n")
        log(f"ERROR {rec['id']}: {exc}")
        return "error"


def cmd_prompt(args: argparse.Namespace) -> None:
    """Dry run: build the dossier and prompt for some records, make no API call."""
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    recs = select_records(args)
    for rec in recs:
        d = fetch_dossier(rec)
        prompt = build_prompt(d)
        (out / f"{rec['id']}.prompt.md").write_text(prompt)
        print(f"{rec['id']}: {len(prompt)} chars (~{len(prompt) // 4} tokens), paper via {d.get('paper_how')}")
    print(f"model {MODEL}, window {WINDOW}, tier {'default' if WINDOW else SERVICE_TIER}, "
          f"rate multiplier {tier_mult()}")


def cmd_run(args: argparse.Namespace) -> None:
    load_dotenv()
    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY missing in environment / .env")
    recs = select_records(args)
    if not recs:
        print("nothing to attack")
        return
    for rec in recs:
        tag = attack_one(
            rec,
            max_out=args.max_output_tokens,
            timeout_s=args.timeout,
            force=bool(args.id),
        )
        if tag in ("budget", "deadline"):
            break


def _unclaim(rec_id: str) -> None:
    claimed = ATTACKS / rec_id / "claimed.json"
    try:
        claimed.unlink()
    except FileNotFoundError:
        pass


def _sweep_worker(deadline: float, max_out: int, timeout_s: int) -> None:
    while time.time() < deadline:
        spend = load_spend()
        rem = remaining(spend)
        win = choose_window()
        if win == "stop":
            return
        need_eur = usd_to_eur(reserve_amount(max_out, spend, win), spend)
        if rem["remaining_usable_eur"] < need_eur:
            if rem["in_flight"] == 0:
                return
            time.sleep(20)
            continue
        if spend.get("stopped"):
            with SpendLock():
                s = load_spend()
                r = remaining(s)
                if r["remaining_usable_eur"] >= need_eur:
                    s["stopped"] = False
                    s["stop_reason"] = None
                    save_spend(s)
                elif r["in_flight"] == 0:
                    return
                else:
                    time.sleep(20)
                    continue
        rec = claim_next()
        if rec is None:
            return
        tag = attack_one(rec, max_out=max_out, timeout_s=timeout_s, force=False)
        if tag == "deadline":
            _unclaim(rec["id"])
            return
        if tag == "budget":
            _unclaim(rec["id"])
            time.sleep(10)
            continue


def _md_cell(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def collect_verdicts() -> list[dict]:
    rows: list[dict] = []
    if not ATTACKS.exists():
        return rows
    for path in sorted(ATTACKS.iterdir()):
        verdict_path = path / "verdict.json"
        if not path.is_dir() or not verdict_path.exists():
            continue
        try:
            data = json.loads(verdict_path.read_text())
        except json.JSONDecodeError:
            continue
        data["_id"] = path.name
        rows.append(data)
    return rows


def write_results_md(rows: list[dict] | None = None) -> Path:
    """Write RESULTS.md from on-disk verdicts. Safe to run during a sweep."""
    rows = rows if rows is not None else collect_verdicts()
    rank = {r["id"]: r for r in corpus_records()}
    done = attacked_ids()
    pending = [r for r in corpus_records() if r["id"] not in done]
    counts: dict[str, int] = {}
    publish: dict[str, int] = {}
    for row in rows:
        v = row.get("verdict") or "unknown"
        counts[v] = counts.get(v, 0) + 1
        if row.get("would_publish"):
            publish[v] = publish.get(v, 0) + 1
    order = [
        "proved",
        "disproved",
        "already_resolved",
        "partial",
        "ill_posed",
        "unknown",
        "no_progress",
    ]
    spend = load_spend()
    rem = remaining(spend)
    skipped = sorted(
        p.name
        for p in ATTACKS.iterdir()
        if p.is_dir() and (p / "skipped.json").exists() and not (p / "verdict.json").exists()
    )

    def section(title: str, verdict: str) -> str:
        items = [r for r in rows if r.get("verdict") == verdict]
        items.sort(key=lambda r: r.get("_id") or "")
        lines = [
            f"## {title} ({len(items)})",
            "",
            "| id | conf. | publish? | one line |",
            "| --- | --- | --- | --- |",
        ]
        for r in items:
            rec_id = r.get("_id") or r.get("id") or ""
            cat = rank.get(rec_id, {})
            url = cat.get("url") or SITE_ARXIV.format(id=rec_id)
            pub = "yes" if r.get("would_publish") else "no"
            lines.append(
                f"| [`{rec_id}`]({url}) · [artifact]({ATTACKS.name}/{rec_id}/) | "
                f"{_md_cell(str(r.get('confidence') or ''))} | {pub} | "
                f"{_md_cell(str(r.get('one_line') or ''))} |"
            )
        lines.append("")
        return "\n".join(lines)

    table_rows = []
    for key in order:
        if key in counts:
            table_rows.append(
                f"| {key} | {counts[key]} | {publish.get(key, 0)} |"
            )
    extra = sorted(set(counts) - set(order))
    for key in extra:
        table_rows.append(f"| {key} | {counts[key]} | {publish.get(key, 0)} |")

    pending_lines = [
        f"Queue records not yet attacked: **{len(pending)}** "
        f"(plus {len(skipped)} skipped without a model call).",
        "",
    ]
    if pending:
        pending_lines.append("| id | tier | score | paper |")
        pending_lines.append("| --- | ---: | ---: | --- |")
        for r in pending:
            pending_lines.append(
                f"| [`{r['id']}`]({r.get('url') or SITE_ARXIV.format(id=r['id'])}) | "
                f"{r.get('tier') if r.get('tier') is not None else ''} | "
                f"{r.get('score') if r.get('score') is not None else ''} | "
                f"{_md_cell(str(r.get('paper') or ''))} |"
            )
        pending_lines.append("")
    if skipped:
        pending_lines.append("Skipped without a call: " + ", ".join(f"`{s}`" for s in skipped))
        pending_lines.append("")

    attacks_dir = ATTACKS.name
    body = f"""# Results

Auto-generated from `{attacks_dir}/*/verdict.json` by `python attack.py summary`.
**These are unrefereed model self-reports.** A `proved` / `disproved` label is
not a theorem. `would_publish` is the model's own claim that it would submit
the writeup to a journal. When a writeup says that another author's work
contains an error or a gap, that is the model's statement: we have not checked
it and do not endorse it.

Catalog: [mlelarge/graph-conjectures](https://graph-theory-ai.github.io/graph-conjectures).
Model: `{MODEL}`, reasoning effort `max`, `mode=pro`. Ultra / 64-subagent
runs were not used.

## Counts

Finished attacks with a verdict: **{len(rows)}**.
Spend (promo ledger × prepaid FX): **€{rem['spent_eur']:.2f}** billed USD
**${rem['spent_usd']:.2f}** / budget €{rem['budget_eur']:.0f}
(safety margin €{rem['safety_margin_eur']:.0f}).

| verdict | n | would_publish |
| --- | ---: | ---: |
{chr(10).join(table_rows)}

{section("Claimed proofs", "proved")}
{section("Claimed counterexamples", "disproved")}
{section("Already resolved (model says the literature already closed it)", "already_resolved")}
{section("Ill-posed / no determinate statement as supplied", "ill_posed")}
## Coverage

The sweep queue is the easiest-first open/partial arXiv ranking ({len(rank)}
records, including a handful of questions restored after catalog extraction
fixes). Open Problem Garden entries were **not** attacked.

{"".join(line + chr(10) for line in pending_lines)}Generated {utc_now()}.
"""
    RESULTS_PATH.write_text(body)
    return RESULTS_PATH


def cmd_summary(_: argparse.Namespace) -> None:
    rows = collect_verdicts()
    path = write_results_md(rows)
    counts: dict[str, int] = {}
    for row in rows:
        v = row.get("verdict") or "unknown"
        counts[v] = counts.get(v, 0) + 1
    print(f"{len(rows)} verdicts -> {path}")
    for key in sorted(counts, key=lambda k: (-counts[k], k)):
        print(f"  {counts[key]:4d}  {key}")


def cmd_sweep(args: argparse.Namespace) -> None:
    load_dotenv()
    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("OPENAI_API_KEY missing in environment / .env")
    jobs = args.jobs
    hours = args.hours
    deadline = time.time() + hours * 3600
    rem = remaining(load_spend())
    log(
        f"SWEEP start jobs={jobs} hours={hours}  "
        f"spent €{rem['spent_eur']:.4f} / €{rem['budget_eur']:.2f}  "
        f"usable left €{rem['remaining_usable_eur']:.2f}"
    )
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        futs = [
            pool.submit(_sweep_worker, deadline, args.max_output_tokens, args.timeout)
            for _ in range(jobs)
        ]
        for fut in as_completed(futs):
            exc = fut.exception()
            if exc:
                log(f"worker crashed: {exc}")
    rem = remaining(load_spend())
    log(
        f"SWEEP done  spent €{rem['spent_eur']:.4f} / €{rem['budget_eur']:.2f}  "
        f"calls={rem['n_calls']} attacks={rem['n_attacks']}  "
        f"stop={rem.get('stop_reason')}"
    )
    if rem["spent_eur"] >= rem["budget_eur"] - rem["safety_margin_eur"]:
        print("DONE")
    else:
        print("DONE")


def configure(args: argparse.Namespace) -> None:
    """Apply the global --corpus/--model/--service-tier options.

    The OPG campaign keeps its own output directory, budget and ledger so it
    cannot disturb the arXiv/Sol artifacts already in `attacks/`.
    """
    global CORPUS, MODEL, PRICE, SERVICE_TIER, DONE_DIRS, WINDOW, DEADLINE, RESERVE_FLOOR_USD, CUTOFF
    global ATTACKS, SPEND_PATH, LEDGER_PATH, LOCK_PATH, RESULTS_PATH
    CORPUS = getattr(args, "corpus", None) or "arxiv"
    MODEL = getattr(args, "model", None) or {
        "opg": "gpt-6-astra", "more_open": "gpt-6.2-astra", "landmark": "gpt-6.2-astra"}.get(CORPUS, "gpt-5.6-sol")
    if MODEL not in MODEL_PRICES:
        raise SystemExit(f"no price table for model {MODEL!r}; add one to MODEL_PRICES")
    PRICE = MODEL_PRICES[MODEL]
    SERVICE_TIER = getattr(args, "service_tier", None) or "flex"
    if SERVICE_TIER not in TIER_MULTIPLIER:
        raise SystemExit(f"unknown service tier {SERVICE_TIER!r}")
    # Models without Flex: the discounted background window replaces it (8h by
    # default, per the user's rule); --window none means standard rates.
    win = getattr(args, "window", None) or "auto"
    if MODEL in WINDOW_MODELS:
        WINDOW = "8h" if win == "auto" else (None if win == "none" else win)
        if SERVICE_TIER == "flex":
            SERVICE_TIER = "default"  # flex does not exist on these models
        if WINDOW and SERVICE_TIER != "default":
            raise SystemExit(f"--window {WINDOW} needs the standard tier, not {SERVICE_TIER!r}")
    elif win not in ("auto", "none"):
        raise SystemExit(f"{MODEL} has no discounted background window")
    if getattr(args, "deadline", None):
        DEADLINE = datetime.fromisoformat(args.deadline).timestamp()
        CUTOFF = DEADLINE + 50 * 60
    if getattr(args, "cutoff", None):
        CUTOFF = datetime.fromisoformat(args.cutoff).timestamp()
    RESERVE_FLOOR_USD = getattr(args, "reserve_usd", None)
    if WINDOW and hasattr(args, "timeout"):
        args.timeout = max(args.timeout, (int(WINDOW[:-1]) + 1) * 3600)
    def _abs(value: str) -> Path:
        path = Path(value)
        return path if path.is_absolute() else ROOT / path

    if CORPUS == "opg":
        ATTACKS = ROOT / "attacks_opg"
    elif CORPUS == "more_open":
        ATTACKS = ROOT / "attacks_more_open"
    elif CORPUS == "landmark":
        ATTACKS = ROOT / "attacks_landmark"
    elif CORPUS == "retry":
        ATTACKS = ROOT / "attacks_retry"
    if getattr(args, "attacks_dir", None):
        ATTACKS = _abs(args.attacks_dir)
    stem = ATTACKS.name.removeprefix("attacks_")
    RESULTS_PATH = ROOT / ("RESULTS.md" if ATTACKS.name == "attacks"
                           else f"RESULTS_{stem.upper()}.md")
    ATTACKS.mkdir(parents=True, exist_ok=True)

    # A second leg of a campaign can share the first leg's wallet, so the whole
    # campaign is accounted against one budget.
    wallet = _abs(args.wallet) if getattr(args, "wallet", None) else ATTACKS
    wallet.mkdir(parents=True, exist_ok=True)
    SPEND_PATH = wallet / "spend.json"
    LEDGER_PATH = wallet / "ledger.jsonl"
    LOCK_PATH = wallet / "spend.lock"
    DONE_DIRS = [_abs(d) for d in (getattr(args, "done_dir", None) or [])]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--corpus", choices=["arxiv", "opg", "retry", "more_open", "landmark"], default="arxiv",
                        help="arxiv ranking (default), the OpenProblemGarden catalog, or "
                             "retry: still-open problems from earlier attacks, most promising first")
    common.add_argument("--model", help="override the model (default: sol for arxiv, gpt-6-astra for opg, "
                                        "gpt-6.2-astra for more_open)")
    common.add_argument("--attacks-dir", help="write attacks here (default: attacks/, or attacks_opg/ for --corpus opg)")
    common.add_argument("--wallet", help="directory holding spend.json/ledger.jsonl (default: the attacks dir)")
    common.add_argument("--done-dir", action="append", metavar="DIR",
                        help="also treat finished attacks in DIR as done; repeatable")
    common.add_argument("--window", choices=["auto", "8h", "2h", "none"], default="auto",
                        help="background completion window for models without Flex (gpt-6.2-*): "
                             "auto = 8h (40%% off); 2h = 30%% off; none = standard rates")
    common.add_argument("--deadline", help="ISO time with offset, e.g. 2026-11-30T23:45+01:00: every call must "
                        "finish before it; the window (8h, 2h, standard) is picked per call from the time left, "
                        "and no call starts when not even standard fits")
    common.add_argument("--cutoff", help="ISO time with offset: cancel every call still queued or running "
                        "then, so nothing is billed later (default with --deadline: deadline + 50 min)")
    common.add_argument("--reserve-usd", type=float,
                        help="per-call reserve floor, overriding the wallet's conservative_max_usd_per_call")
    common.add_argument("--service-tier", choices=sorted(TIER_MULTIPLIER), default="flex",
                        help="default flex: half the standard rate for the same model and "
                             "reasoning settings, which is the right trade for a batch sweep. "
                             "Pass --service-tier default for the standard tier, priority for double.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_spend = sub.add_parser("spend", parents=[common], help="print remaining budget")
    p_spend.set_defaults(func=cmd_spend)

    p_q = sub.add_parser("queue", parents=[common], help="rebuild easiest-first queue")
    p_q.add_argument("-n", type=int, default=15)
    p_q.set_defaults(func=cmd_queue)

    p_sum = sub.add_parser("summary", parents=[common], help="write RESULTS.md from on-disk verdicts")
    p_sum.set_defaults(func=cmd_summary)

    p_run = sub.add_parser("run", parents=[common], help="attack one or more conjectures")
    p_run.add_argument("--id", help="catalog id, e.g. 2402.10782__01")
    p_run.add_argument("--next", action="store_true", help="next unattacked easiest record")
    p_run.add_argument("--limit", type=int, help="max number of new attacks this invocation")
    p_run.add_argument("--max-output-tokens", type=int, default=128_000)
    p_run.add_argument("--timeout", type=int, default=10_800, help="seconds")
    p_run.set_defaults(func=cmd_run)

    p_pr = sub.add_parser("prompt", parents=[common], help="dry run: write prompts, no API call")
    p_pr.add_argument("--id")
    p_pr.add_argument("--next", action="store_true")
    p_pr.add_argument("--limit", type=int)
    p_pr.add_argument("--out", required=True, help="directory for the prompt files")
    p_pr.set_defaults(func=cmd_prompt)

    p_sw = sub.add_parser("sweep", parents=[common], help="parallel attacks until budget or time is gone")
    p_sw.add_argument("--jobs", type=int, default=24, help="concurrent Sol calls")
    p_sw.add_argument("--hours", type=float, default=5.0, help="wall-clock cap")
    p_sw.add_argument("--max-output-tokens", type=int, default=128_000)
    p_sw.add_argument("--timeout", type=int, default=10_800, help="seconds per call")
    p_sw.set_defaults(func=cmd_sweep)

    args = ap.parse_args()
    configure(args)
    args.func(args)


if __name__ == "__main__":
    main()
