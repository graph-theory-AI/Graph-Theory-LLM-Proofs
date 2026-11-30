#!/usr/bin/env python3
"""Build the `landmark` corpus: the important problems of the catalog that are still unsolved.

Two sources, both from mlelarge/graph-conjectures (read only, never modified):
  * Bondy–Murty Appendix A (`data/bondy_murty_conjectures.json`): classical conjectures, never attacked here;
  * OpenProblemGarden (`data/problems.json`): already attacked once or twice by gpt-6-astra, most left `partial`.

Excluded: problems the upstream review marks solved/disproved/unclear, problems resolved or implied by
github.com/openai/math (`data/openai_math_results.json`), and problems our own referee pass closed (CONFIRMED,
MINOR_GAPS or ALREADY_KNOWN in verification*/verdicts.json).

Each item carries the upstream literature review (dated: May-Sep 2026, so stale), its list of later work, the
upstream tractability scores (OPG partials only) and a short summary of our earlier attempts. The attack prompt
asks the model to re-check the status on the web before attacking.

Order (only matters if the budget runs out): Bondy–Murty and OPG Outstanding/High first, then OPG Medium and Low;
inside a band, higher upstream max(proof, disproof) tractability first.

Usage: python3 scripts/import_landmark.py PATH/TO/graph-conjectures
"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "catalog" / "landmark_2026_12.json"
CLOSED = {"CONFIRMED", "MINOR_GAPS", "ALREADY_KNOWN"}
BAND = {"Outstanding": 0, "High": 0, "Medium": 1, "Low": 2}


def load_reviews(d: Path, key: str) -> dict:
    out = {}
    for f in d.glob("*.json"):
        r = json.loads(f.read_text())
        out[r.get(key) or f.stem] = r
    return out


def review_block(r: dict) -> dict:
    return {
        "status": r.get("status"),
        "reviewed_at": r.get("reviewed_at"),
        "summary": r.get("summary") or "",
        "since_posted": [
            {k: s.get(k) for k in ("title", "authors", "year", "arxiv_id", "doi", "url", "kind", "claim")}
            for s in (r.get("since_posted") or [])
        ],
    }


def prior_attempts(slug: str) -> list[dict]:
    out = []
    for leg in ("attacks_opg", "attacks_retry"):
        p = ROOT / leg / slug / "verdict.json"
        if p.exists():
            v = json.loads(p.read_text())
            out.append({"leg": leg, "model": v.get("model"), "when": v.get("when"),
                        "verdict": v.get("verdict"), "confidence": v.get("confidence"),
                        "one_line": v.get("one_line"), "caveats": v.get("caveats")})
    return out


def main(up: Path) -> None:
    commit = subprocess.run(["git", "-C", str(up), "rev-parse", "HEAD"],
                            capture_output=True, text=True, check=True).stdout.strip()
    data = up / "data"
    openai = {r["id"]: r for r in json.loads((data / "openai_math_results.json").read_text())["results"]}
    closed = set()
    for p in ("verification/verdicts.json", "verification_astra/verdicts.json"):
        for v in json.loads((ROOT / p).read_text())["verdicts"]:
            if v["review_verdict"] in CLOSED:
                closed.add(v["id"])
    scores = {r["slug"]: r for r in csv.DictReader((data / "partial_problem_scores.csv").open())}

    items, dropped = [], []

    def keep(pid: str, status: str | None) -> bool:
        why = None
        if status not in ("open", "partial"):
            why = f"upstream status {status}"
        elif openai.get(pid, {}).get("relation") in ("resolves", "implies"):
            why = f"openai/math {openai[pid]['relation']}"
        elif pid in closed:
            why = "closed by our referee pass"
        if why:
            dropped.append({"id": pid, "why": why})
        return why is None

    bm_rev = load_reviews(data / "bondy_murty_reviews", "review_id")
    for b in json.loads((data / "bondy_murty_conjectures.json").read_text()):
        r = bm_rev.get(b["bm_id"], {})
        if not keep(b["bm_id"], r.get("status")):
            continue
        items.append({
            "id": b["bm_id"], "source": "bondy_murty", "name": b.get("name"), "title": b.get("title"),
            "importance": "Bondy–Murty Appendix A", "band": 0, "tractability": None,
            "attributed_to": b.get("attributed_to"), "attributed_year": b.get("attributed_year"),
            "statement_text": b.get("statement_text") or "", "context_text": b.get("context_text") or "",
            "review": review_block(r), "upstream_scores": None,
            "openai_math": openai.get(b["bm_id"], {}).get("one_line"), "prior_attempts": [],
        })

    opg_rev = load_reviews(data / "reviews", "slug")
    for p in json.loads((data / "problems.json").read_text()):
        slug = p["slug"]
        r = opg_rev.get(slug, {})
        if not keep(slug, r.get("status")):
            continue
        imp = (p.get("importance") or {}).get("label") or "Medium"
        sc = scores.get(slug)
        tract = max(int(sc["proof_score"]), int(sc["disproof_score"])) if sc else None
        items.append({
            "id": slug, "source": "opg", "name": p.get("name"), "title": p.get("title"),
            "importance": imp, "band": BAND.get(imp, 1), "tractability": tract,
            "attributed_to": ", ".join(a.get("label", "") for a in (p.get("authors") or [])),
            "attributed_year": (p.get("posted_at") or "")[:4],
            "statement_text": p.get("statement_text") or "", "context_text": p.get("discussion_text") or "",
            "canonical_url": p.get("canonical_url"),
            "review": review_block(r),
            "upstream_scores": ({k: sc[k] for k in ("lean", "proof_score", "disproof_score", "difficulty", "open_check")}
                                if sc else None),
            "openai_math": openai.get(slug, {}).get("one_line"), "prior_attempts": prior_attempts(slug),
        })

    # unscored problems (OPG `open`, Bondy–Murty) sit at a neutral 3 inside their band
    items.sort(key=lambda it: (it["band"], -(it["tractability"] or 3), it["source"] != "bondy_murty", it["id"]))
    for i, it in enumerate(items):
        it["rank"] = i + 1
    OUT.write_text(json.dumps({
        "source": f"https://github.com/mlelarge/graph-conjectures/tree/{commit}/data",
        "source_commit": commit,
        "note": "Important unsolved problems (Bondy–Murty + OpenProblemGarden). Upstream reviews are dated; "
                "the attack prompt asks the model to re-check the status.",
        "items": items, "dropped": dropped,
    }, indent=1, ensure_ascii=False) + "\n")
    by = {}
    for it in items:
        by[(it["source"], it["importance"])] = by.get((it["source"], it["importance"]), 0) + 1
    print(f"{len(items)} items -> {OUT}; dropped {len(dropped)}")
    for k, v in sorted(by.items()):
        print(f"  {k}: {v}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
