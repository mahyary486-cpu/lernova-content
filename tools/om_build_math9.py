#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Writes the Oman (OM) Grade 9 Mathematics files: banks/, summaries/, details/ and tools/om_math9_part.json.
Run from the repo root:  python3 tools/om_build_math9.py   (safe to run again: same output every time)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from om_lib import build_bank
import om_math9_bank as B, om_math9_lessons as L, om_figs as FG
import re

for d in ("banks", "summaries", "details", "figures"): os.makedirs(os.path.join(ROOT, d), exist_ok=True)
w = lambda rel, txt: open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(txt)
chapters = []
for cid, title, lessons in L.CHAPTERS:
    w("banks/%s.txt" % cid, build_bank(cid, B.BANKS[cid]))
    summ, ls = {}, []
    for nn, lt, summary, detail in lessons:
        summ[lt] = summary
        lid = "%s-%s" % (cid, nn)
        w("details/%s.md" % lid, detail)
        ls.append({"id": lid, "title": lt})
    w("summaries/%s.json" % cid, json.dumps(summ, ensure_ascii=False, indent=1) + "\n")
    chapters.append({"id": cid, "title": title, "lessons": ls})
# figures: write every SVG that a lesson or a question refers to, fail if one is missing
used = set()
for rel in [p for p in os.listdir(os.path.join(ROOT, "banks")) if p.startswith("om-")]:
    used |= set(re.findall(r"\[\[fig:([A-Za-z0-9_\-]+)", open(os.path.join(ROOT, "banks", rel), encoding="utf-8").read()))
for rel in [p for p in os.listdir(os.path.join(ROOT, "details")) if p.startswith("om-")]:
    used |= set(re.findall(r"\[\[fig:([A-Za-z0-9_\-]+)", open(os.path.join(ROOT, "details", rel), encoding="utf-8").read()))
missing = used - set(FG.FIGS)
if missing: sys.exit("Missing figure(s): %s" % sorted(missing))
for old in [p for p in os.listdir(os.path.join(ROOT, "figures")) if p.startswith("om-")]: os.remove(os.path.join(ROOT, "figures", old))
for i in sorted(used): w("figures/%s.svg" % i, FG.FIGS[i])
print("figures written: %d" % len(used))
part = {"grades": [{"grade": 9, "country": "OM", "subject": "Mathematics", "chapters": chapters}]}
w("tools/om_math9_part.json", json.dumps(part, ensure_ascii=False, indent=1) + "\n")
print("OM grade 9 Mathematics: %d chapters, %d lessons" % (len(chapters), sum(len(c["lessons"]) for c in chapters)))
