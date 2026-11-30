#!/usr/bin/env python3
"""Import the upstream list of open problems missing from the catalog into this project's catalog.

Source: `list-more-open-to-check-2026-nov.md` of mlelarge/graph-conjectures (added by its PR #27,
2026-11-23): open problems posed or quoted in the papers of the arXiv corpus that the catalog does not
have as records. Upstream has not turned them into records, and we do not touch upstream: this script
writes them into OUR catalog as a separate corpus, `catalog/more_open_2026_11.json`, for `attack.py
--corpus more_open`. Statement fidelity and current status are NOT checked here; the attack prompt asks
the model to check both (see attack.py, build_more_open_prompt).

Usage: python3 scripts/import_more_open.py PATH/TO/graph-conjectures
Ids are `<arxiv_id>__mNN` (NN = position of the item within its paper's section), so they cannot
collide with upstream's `<arxiv_id>__NN` record ids.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIST_NAME = "list-more-open-to-check-2026-nov.md"
OUT_MD = ROOT / "catalog" / "more_open_2026_11.md"
OUT_JSON = ROOT / "catalog" / "more_open_2026_11.json"

ITEM = re.compile(r"^- \*\*(?P<label>.+?)\*\* \((?P<attr>.+?)\): (?P<stmt>.+)$")
DROPPED = re.compile(r"^- arXiv:(?P<arxiv>\d{4}\.\d{4,5}), \*\*(?P<label>.+?)\*\*: (?P<note>.+)$")


def main(upstream: Path) -> None:
    src = upstream / LIST_NAME
    commit = subprocess.run(["git", "-C", str(upstream), "rev-parse", "HEAD"],
                            capture_output=True, text=True, check=True).stdout.strip()
    recs = json.loads((upstream / "data" / "arxiv_conjectures.json").read_text())
    by_name = {}
    for corpus in ("arxiv_conjectures.json", "problems.json", "bondy_murty_conjectures.json",
                   "others_conjectures.json"):
        for r in json.loads((upstream / "data" / corpus).read_text()):
            if r.get("name"):
                by_name[r["name"]] = {**r, "context_text": r.get("context_text") or r.get("discussion_text")}
    paper = {}
    for r in recs:
        paper.setdefault(r["arxiv_id"], r)

    text = src.read_text()
    body, _, dropped_part = text.partition("\n## Dropped as solved after the paper")
    items, missing_related = [], set()
    for sec in re.split(r"\n## arXiv:", body)[1:]:
        head, *lines = sec.split("\n")
        arxiv_id, _, title = head.partition(" — ")
        arxiv_id = arxiv_id.strip()
        p = paper.get(arxiv_id, {})
        n = 0
        for line in lines:
            m = ITEM.match(line)
            if not m:
                continue
            attr, _, rel = m["attr"].partition("; related:")
            related = []
            for name in re.findall(r"`([^`]+)`", rel):
                r = by_name.get(name)
                if r is None:
                    missing_related.add(name)
                    related.append({"name": name})
                    continue
                related.append({"name": name, "arxiv_id": r.get("arxiv_id"), "title": r.get("title"),
                                "statement_text": r.get("statement_text"),
                                "context_text": r.get("context_text")})
            items.append({
                "id": f"{arxiv_id}__m{n:02d}",
                "arxiv_id": arxiv_id,
                "label": m["label"].strip(),
                "attributed_to": attr.strip(),
                "statement_text": m["stmt"].strip(),
                "related": related,
                "paper_title": p.get("paper_title") or title.strip(),
                "paper_authors": p.get("paper_authors") or [],
                "published": p.get("published"),
                "abs_url": f"https://arxiv.org/abs/{arxiv_id}",
            })
            n += 1
    dropped = [m.groupdict() for line in dropped_part.split("\n") if (m := DROPPED.match(line))]

    # The list says "What remains: 413 problems from 169 papers"; refuse to write a partial parse.
    stated = re.search(r"What remains: (\d+) problems from (\d+) papers", text)
    n_papers = len({i["arxiv_id"] for i in items})
    if stated and (int(stated[1]), int(stated[2])) != (len(items), n_papers):
        sys.exit(f"parsed {len(items)} items from {n_papers} papers, list says {stated[1]} from {stated[2]}")

    shutil.copyfile(src, OUT_MD)
    OUT_JSON.write_text(json.dumps({
        "source": f"https://github.com/mlelarge/graph-conjectures/blob/{commit}/{LIST_NAME}",
        "source_commit": commit,
        "note": ("Candidate open problems, not upstream catalog records. Statement fidelity and current "
                 "status are unverified; the attack prompt asks the model to check both."),
        "items": items,
        "dropped_as_solved": dropped,
    }, indent=1, ensure_ascii=False) + "\n")
    print(f"{len(items)} items from {n_papers} papers, {len(dropped)} dropped-as-solved notes -> {OUT_JSON}")
    if missing_related:
        print(f"warning: {len(missing_related)} related names not found upstream: {sorted(missing_related)[:5]}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
