#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Registers the Oman (OM) grades/chapters/lessons in index.json (entries with country == "OM" only)
and adds OM to school_years.json if missing. Run from the repo root: python3 tools/om_index.py"""
import glob, json, os, sys
ROOT = os.getcwd()
PARTS = sorted(glob.glob(os.path.join(ROOT, "tools", "om_*_part.json")))
IDX = os.path.join(ROOT, "index.json")
if not PARTS or not os.path.exists(IDX): sys.exit("Run from the repo root (index.json and tools/om_*_part.json needed).")

def load_fmt(path, default):
    raw = open(path, encoding="utf-8").read(); data = json.loads(raw)
    for indent in (1, 2, 4, None):
        for ea in (False, True):
            for nl in ("\n", ""):
                kw = {"indent": indent, "ensure_ascii": ea}
                if indent is None: kw["separators"] = (",", ":")
                if json.dumps(data, **kw) + nl == raw: return data, (kw, nl)
    print("Warning: unknown formatting of %s (diff may be large)" % os.path.basename(path)); return data, default

data, fmt = load_fmt(IDX, ({"indent": 2, "ensure_ascii": False}, "\n"))
grades = data["grades"]; changed = 0
for p in PARTS:
    for new in json.load(open(p, encoding="utf-8"))["grades"]:
        pos = [i for i, g in enumerate(grades) if g.get("country") == "OM" and g.get("grade") == new["grade"] and g.get("subject") == new["subject"]]
        om_all = [i for i, g in enumerate(grades) if g.get("country") == "OM"]
        order = list(grades[om_all[0]].keys()) if om_all else ["grade", "country", "subject", "chapters"]
        entry = {k: new[k] for k in order if k in new}; entry.update({k: v for k, v in new.items() if k not in entry})
        if pos:
            if grades[pos[0]] != entry: grades[pos[0]] = entry; changed += 1
        else:
            grades.insert((max(om_all) + 1) if om_all else len(grades), entry); changed += 1
if changed:
    open(IDX, "w", encoding="utf-8", newline="\n").write(json.dumps(data, **fmt[0]) + fmt[1])
print("index.json: %d change(s). OM entries: %s" % (changed, [(g["grade"], g["subject"], len(g["chapters"])) for g in grades if g.get("country") == "OM"]))

SY = os.path.join(ROOT, "school_years.json")
if os.path.exists(SY):
    sy, f2 = load_fmt(SY, ({"indent": 1, "ensure_ascii": False}, "\n"))
    if "OM" not in sy:
        sy["OM"] = {"name": "Oman", "start": "08-24", "span": 2, "contentYear": "2026-2027"}
        open(SY, "w", encoding="utf-8", newline="\n").write(json.dumps(sy, **f2[0]) + f2[1]); print("school_years.json: OM added")
