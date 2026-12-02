#!/usr/bin/env python3
"""Keep the campaign wallet honest about calls the attack script gave up on.

attack.py stops waiting for a background response after its client timeout (window + 1 h), logs
`Sol call resp_... exceeded ...` in `<id>/error.txt` and RELEASES that call's reserve, but it does not
cancel the request on OpenAI. A completion window is a target, not a guarantee, so the response may still
finish later and be billed, invisible to the wallet, while the released money has already gone to new calls.

This watchdog runs beside the sweeps and, for every such timeout:
  1. puts the reserve back at once (reserved_usd += hold, in_flight += 1, under the same flock as attack.py),
     so the sweeps cannot spend it;
  2. keeps polling the response: if it completes, its real cost goes to spend.json and the ledger, and its
     output is saved as `<id>/late_output.md` + `<id>/late.json` (a late result is still a result);
  3. at the cutoff (default 00:35 CET = the sweep's deadline 23:45 + 50 min, before OpenAI's billing month
     ends at 01:00 CET) it cancels what is still pending and records whatever usage the cancelled response
     reports;
  4. at the same cutoff it also cancels the calls the running sweeps are still waiting for (response ids
     taken from their logs): those processes predate attack.py's own --cutoff, and they record the
     cancelled response's cost themselves when their poll sees it end.

Usage: python scripts/late_watchdog.py attacks_landmark [--cutoff 2026-11-30T23:30+01:00] [--until ...]
"""
from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import json
import os
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, os.path.expanduser("~/.claude/skills/openai-api/scripts"))
import oai  # noqa: E402  (user-level key reader)
from openai import OpenAI  # noqa: E402

# gpt-6.2-astra per token (standard; long context above 272K input), times the window factor
RATE = {"in": 8e-6, "cached": 0.4e-6, "out": 40e-6}
LONG = {"in": 16e-6, "cached": 0.8e-6, "out": 60e-6}
FACTOR = {"8h": 0.6, "2h": 0.7, None: 1.0}
HOLD = {"8h": 3.70, "2h": 4.31, None: 6.16}   # attack.py's per-call reserve for each window
TIMEOUT_RE = re.compile(r"Sol call (resp_[0-9a-f]+) exceeded")


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def log(msg: str) -> None:
    print(f"{now().isoformat(timespec='seconds')} {msg}", flush=True)


class Wallet:
    def __init__(self, d: Path):
        self.spend, self.ledger, self.lock = d / "spend.json", d / "ledger.jsonl", d / "spend.lock"

    def _locked(self, fn):
        with open(self.lock, "a+") as fh:
            fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
            try:
                s = json.loads(self.spend.read_text())
                out = fn(s)
                self.spend.write_text(json.dumps(s, indent=2) + "\n")
                return out
            finally:
                fcntl.flock(fh.fileno(), fcntl.LOCK_UN)

    def hold(self, usd: float) -> None:
        def f(s):
            s["reserved_usd"] = round(s.get("reserved_usd", 0.0) + usd, 6)
            s["in_flight"] = int(s.get("in_flight", 0)) + 1
        self._locked(f)

    def settle(self, held: float, rec: dict) -> None:
        def f(s):
            s["reserved_usd"] = round(max(s.get("reserved_usd", 0.0) - held, 0.0), 6)
            s["in_flight"] = max(int(s.get("in_flight", 0)) - 1, 0)
            s["spent_usd"] = round(s["spent_usd"] + rec["usd"], 6)
            s["spent_eur"] = round(s["spent_usd"] * s["eur_per_usd"], 6)
            s["n_calls"] = s.get("n_calls", 0) + 1
            with self.ledger.open("a") as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        self._locked(f)


def cost(resp, window) -> tuple[float, dict]:
    u = getattr(resp, "usage", None)
    if u is None:
        return 0.0, {}
    d = u.model_dump() if hasattr(u, "model_dump") else dict(u)
    inp, out = d.get("input_tokens") or 0, d.get("output_tokens") or 0
    cached = (d.get("input_tokens_details") or {}).get("cached_tokens") or 0
    r = LONG if inp > 272_000 else RATE
    searches = sum(1 for it in (resp.output or []) if getattr(it, "type", None) == "web_search_call")
    usd = ((inp - cached) * r["in"] + cached * r["cached"] + out * r["out"]) * FACTOR[window] + 0.01 * searches
    return usd, {"input_tokens": inp, "output_tokens": out, "cached_tokens": cached, "web_search_calls": searches}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("attacks_dir")
    ap.add_argument("--cutoff", default="2026-12-01T00:35+01:00", help="cancel what is still pending")
    ap.add_argument("--until", default="2026-12-01T03:00+01:00", help="exit (after the sweeps are done)")
    ap.add_argument("--poll", type=int, default=120)
    a = ap.parse_args()
    d = Path(a.attacks_dir)
    w = Wallet(d)
    cutoff, until = dt.datetime.fromisoformat(a.cutoff), dt.datetime.fromisoformat(a.until)
    state_p = d / "late_watchdog.json"
    state = json.loads(state_p.read_text()) if state_p.exists() else {}   # rid -> {...}
    client = OpenAI(api_key=oai.api_key(), timeout=120)
    ended: set[str] = set()   # response ids from the sweep logs already seen terminal
    log(f"watchdog on {d}, cutoff {cutoff.isoformat()}, until {until.isoformat()}, {len(state)} known")

    while True:
        # 1. new client timeouts -> hold their reserve again
        for err in d.glob("*/error.txt"):
            m = TIMEOUT_RE.search(err.read_text())
            if not m or m[1] in state:
                continue
            rid, pid = m[1], err.parent.name
            try:
                win = json.loads((err.parent / "meta.json").read_text()).get("completion_window")
            except Exception:  # noqa: BLE001
                win = "8h"
            held = HOLD.get(win, HOLD[None])
            w.hold(held)
            state[rid] = {"id": pid, "window": win, "held": held, "done": False, "seen": now().isoformat()}
            state_p.write_text(json.dumps(state, indent=1) + "\n")
            log(f"TIMEOUT {pid} {rid} (window {win}): held ${held:.2f} again")

        # 2. follow the held ones
        for rid, st in state.items():
            if st["done"]:
                continue
            try:
                resp = client.responses.retrieve(rid)
                if resp.status in ("queued", "in_progress") and now() >= cutoff:
                    log(f"CUTOFF {st['id']} {rid}: cancelling ({resp.status})")
                    resp = client.responses.cancel(rid)
                    time.sleep(5)
                    resp = client.responses.retrieve(rid)
            except Exception as exc:  # noqa: BLE001
                log(f"  poll {rid} failed: {exc}")
                continue
            if resp.status in ("queued", "in_progress"):
                continue
            usd, usage = cost(resp, st["window"])
            rec = {"when": now().isoformat(), "id": st["id"], "model": "gpt-6.2-astra", "response_id": rid,
                   "status": resp.status, "usd": round(usd, 6), "usage": usage,
                   "note": "late: finished after attack.py's client timeout (late_watchdog)"}
            w.settle(st["held"], rec)
            pdir = d / st["id"]
            (pdir / "late.json").write_text(json.dumps(rec, indent=2) + "\n")
            if getattr(resp, "output_text", None):
                (pdir / "late_output.md").write_text(resp.output_text)
            st.update(done=True, status=resp.status, usd=round(usd, 6))
            state_p.write_text(json.dumps(state, indent=1) + "\n")
            log(f"SETTLED {st['id']} {rid}: {resp.status} ${usd:.4f} (held ${st['held']:.2f} released)")

        # 3. at the cutoff, cancel what the live sweeps are still waiting for
        if now() >= cutoff:
            rids = set()
            for lg in d.glob("*.log"):
                if lg.name != "late_watchdog.log":
                    rids |= set(re.findall(r"resp_[0-9a-f]{20,}", lg.read_text(errors="replace")))
            for rid in sorted(rids - ended - set(state)):
                try:
                    r = client.responses.retrieve(rid)
                    if r.status in ("queued", "in_progress"):
                        client.responses.cancel(rid)
                        log(f"CUTOFF live call {rid}: cancelled ({r.status}); its sweep records the cost")
                    else:
                        ended.add(rid)
                except Exception as exc:  # noqa: BLE001
                    log(f"  cutoff {rid} failed: {exc}")

        if now() >= until and all(s["done"] for s in state.values()):
            log("until reached, nothing pending: exit")
            return
        if now() >= until + dt.timedelta(hours=6):
            log("hard stop 6 h after --until with pending entries: exit (check late_watchdog.json)")
            return
        time.sleep(a.poll)


if __name__ == "__main__":
    main()
