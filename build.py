#!/usr/bin/env python3
"""Build the page that gets published, with a copy of the schedule inside it.

People who open the link without signing in to Claude can't read the saved
schedule, so the published page carries a copy (the "snap" block) plus its own
source (the "tpl" block). The owner's page uses the source to publish a fresh
copy after edits; this script makes the first one.

Usage:
    python3 build.py snapshot.json            # writes dist/index.html
    python3 build.py snapshot.json out.html

snapshot.json holds the shared data only, never private notes or availability:
    {"at": "2026-12-20T18:00:00Z",
     "staff": ["Tina", ...],
     "days": {"2026-12-24": {"shifts": [...], "closed": false, "note": ""}},
     "reqs": {"<id>": {"name": "Bella", "days": [...]}}}
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def mark(block_id):
    return '<script type="application/json" id="%s">null</script>' % block_id


def block(block_id, value):
    text = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/json" id="%s">%s</script>' % (
        block_id, text.replace("<", "\\u003c"))


def pack(raw):
    """Keep only what the team view shows, in the page's own order."""
    days = {}
    for k in sorted(raw.get("days", {})):
        d = raw["days"][k] or {}
        shifts = [{"name": s.get("name", ""), "type": s.get("type", "reg"),
                   "start": s.get("start", ""), "end": s.get("end", ""),
                   "note": s.get("note", "")} for s in d.get("shifts", [])]
        days[k] = {"shifts": shifts, "closed": d.get("closed") is True,
                   "note": d.get("note", "")}
    reqs = {}
    for i in sorted(raw.get("reqs", {})):
        r = raw["reqs"][i] or {}
        reqs[i] = {"name": r.get("name", ""), "days": r.get("days", [])}
    out = {"staff": list(raw.get("staff", [])), "days": days, "reqs": reqs}
    if raw.get("at"):
        out = {"at": raw["at"], **out}
    return out


def build(src, snap):
    for b in ("snap", "tpl"):
        if src.count(mark(b)) != 1:
            sys.exit("index.html must contain exactly one empty %s block" % b)
    html = src.replace(mark("snap"), block("snap", pack(snap)), 1)
    return html.replace(mark("tpl"), block("tpl", src), 1)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    with open(os.path.join(HERE, "index.html"), encoding="utf-8") as f:
        src = f.read()
    with open(sys.argv[1], encoding="utf-8") as f:
        snap = json.load(f)
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "dist", "index.html")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(build(src, snap))
    print("wrote", out)


if __name__ == "__main__":
    main()
