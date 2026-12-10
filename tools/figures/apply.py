#!/usr/bin/env python3
"""Adds figures (SVG) and formulas (LaTeX) to the US lessons. Safe to run again.
Run from the content repo:  python3 tools/figures/apply.py
Markers used in the text:  [[fig:ID~alt text]]  \\( inline LaTeX \\)  \\[ display LaTeX \\]"""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.dirname(os.path.dirname(HERE))
from figs3 import F
from spec import FIG_MAP, FORMULAS, BANK_ADD

os.makedirs(os.path.join(ROOT, 'figures'), exist_ok=True)
for k, (alt, svg) in F.items():
    open(os.path.join(ROOT, 'figures', k + '.svg'), 'w', encoding='utf-8').write(svg)

done = skipped = 0
for lid in sorted(set(FIG_MAP) | set(FORMULAS)):
    p = os.path.join(ROOT, 'details', lid + '.md')
    if not os.path.exists(p):
        print('missing', p); continue
    t = open(p, encoding='utf-8').read()
    if '<!--fx-->' in t:
        skipped += 1; continue
    block = ['<!--fx-->']
    for fid in FIG_MAP.get(lid, []):
        block += ['## Figure', '[[fig:%s~%s]]' % (fid, F[fid][0]), '']
    if lid in FORMULAS:
        block += ['## Key formulas']
        for label, tex in FORMULAS[lid]:
            if label: block.append(label + ':')
            block.append('\\[ ' + tex + ' \\]')
        block.append('')
    parts = re.split(r'(?m)^(?=## )', t, maxsplit=2)
    if len(parts) >= 3:
        new = parts[0] + parts[1] + '\n'.join(block) + '\n' + parts[2]
    else:
        new = t.rstrip('\n') + '\n\n' + '\n'.join(block) + '\n'
    open(p, 'w', encoding='utf-8').write(new)
    done += 1

for ch, lines in BANK_ADD.items():
    p = os.path.join(ROOT, 'banks', ch + '.txt')
    if not os.path.exists(p):
        print('missing', p); continue
    t = open(p, encoding='utf-8').read()
    for ln in lines:
        key = ln.split('|')[0]
        if key in t: continue
        t = t.rstrip('\n') + '\n' + ln + '\n'
    open(p, 'w', encoding='utf-8').write(t)
print('figures', len(F), 'lessons updated', done, 'already done', skipped)
