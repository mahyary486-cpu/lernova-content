# -*- coding: utf-8 -*-
"""Shared helpers for the Oman (OM) content generators.
Questions are produced by small algorithms (one function per question type): every answer is
computed by Python, so it is correct by construction. Levels: E easy, M medium, H hard."""
import math, random
from fractions import Fraction
from decimal import Decimal

_SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
def sup(n): return str(n).translate(_SUP)
def pw(a, n): return "%s%s" % (a, sup(n))
def neg(s): return str(s).replace("-", "−")

def num(x):
    """Number -> text. Exact decimals stay decimals, other fractions become a/b."""
    f = Fraction(x).limit_denominator(10**6)
    if f.denominator == 1: return neg(f.numerator)
    d = f.denominator
    for p in (2, 5):
        while d % p == 0: d //= p
    if d == 1:
        s = format(Decimal(f.numerator) / Decimal(f.denominator), 'f')
        if '.' in s: s = s.rstrip('0').rstrip('.')
        return neg(s)
    return neg("%d/%d" % (f.numerator, f.denominator))

def fr(a, b=1):
    f = Fraction(a, b)
    return neg(f.numerator) if f.denominator == 1 else neg("%d/%d" % (f.numerator, f.denominator))

def lin(a, b, v='x'):
    if a == 0: return neg(b)
    s = ('' if a == 1 else '−' if a == -1 else neg(a)) + v
    if b > 0: s += " + %d" % b
    elif b < 0: s += " − %d" % (-b)
    return s

def qd(a, b, c, v='x'):
    t = []
    for co, p in ((a, v + '²'), (b, v), (c, '')):
        if co == 0: continue
        body = p if (p and abs(co) == 1) else (str(abs(co)) + p)
        t.append(('−' if co < 0 else '+', body))
    if not t: return '0'
    s = ('−' if t[0][0] == '−' else '') + t[0][1]
    for sg, body in t[1:]: s += " %s %s" % (sg, body)
    return s

def mk(rng, q, ans, wrongs, expl):
    """One bank line: question|A|B|C|D|answer index|explanation"""
    ans = str(ans); ws = []
    for w in wrongs:
        w = str(w)
        if w != ans and w not in ws: ws.append(w)
    if len(ws) < 3: raise ValueError("not enough distinct wrong options")
    opts = ws[:3]; p = rng.randrange(4); opts.insert(p, ans)
    line = "|".join([q] + opts + [str(p), expl])
    if line.count("|") != 6 or "\n" in line: raise ValueError("bad field")
    return line

def build_bank(cid, gens, per_level=10):
    """gens = {'E': [funcs], 'M': [...], 'H': [...]}; every function takes rng and returns
    (question, answer, wrong_options, explanation)."""
    lines, seen = [], set()
    for lv in "EMH":
        rng = random.Random("%s-%s" % (cid, lv)); got = 0; tries = 0; fs = gens[lv]
        while got < per_level:
            tries += 1
            if tries > 4000: raise RuntimeError("cannot fill %s %s" % (cid, lv))
            f = fs[(tries - 1) % len(fs)]
            try:
                q, a, w, e = f(rng)
                line = mk(rng, q, a, w, e)
            except (ValueError, ZeroDivisionError):
                continue
            if q in seen: continue
            seen.add(q); lines.append((lv, line)); got += 1
    head = "#" + "".join(l for l, _ in lines)
    return head + "\n" + "\n".join(x for _, x in lines) + "\n"
