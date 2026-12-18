# -*- coding: utf-8 -*-
"""Small SVG toolkit for the Oman figures. Style = the US figures of the repo (white card, 360x240).
Labels use only Latin letters, digits and math symbols (the app's SVG renderer shapes Arabic text poorly)."""
import math
INK, BLUE, GREEN, RED, ORANGE, PURPLE, GRID = "#1f2328", "#1f6feb", "#1a7f37", "#d1242f", "#d9730d", "#8250df", "#e1e4e8"
FILL_B, FILL_G, FILL_O = "#e8f0ff", "#e6f6ea", "#fff1e0"
PAL = [BLUE, ORANGE, GREEN, PURPLE, RED]
W, H = 360, 240
f1 = lambda v: ("%.1f" % v).rstrip('0').rstrip('.') if abs(v - round(v)) > 1e-9 else str(int(round(v)))
def esc(s): return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def svg(body, w=W, h=H):
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><rect width="%d" height="%d" rx="10" fill="#ffffff"/>%s</svg>' % (w, h, w, h, w, h, body)
def T(x, y, s, size=12, fill=INK, anchor="middle"):
    return '<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s">%s</text>' % (f1(x), f1(y), size, fill, anchor, esc(s))
def L(x1, y1, x2, y2, c=INK, w=2, dash=None):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (f1(x1), f1(y1), f1(x2), f1(y2), c, w, (' stroke-dasharray="%s"' % dash) if dash else "")
def C(cx, cy, r, fill="none", stroke=INK, w=2):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (f1(cx), f1(cy), f1(r), fill, stroke, w)
def R(x, y, w, h, fill="none", stroke=INK, sw=2):
    return '<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (f1(x), f1(y), f1(w), f1(h), fill, stroke, sw)
def P(pts, fill="none", stroke=INK, w=2):
    return '<polygon points="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (" ".join("%s,%s" % (f1(a), f1(b)) for a, b in pts), fill, stroke, w)
def PATH(d, fill="none", stroke=INK, w=2):
    return '<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (d, fill, stroke, w)
def arrow(x1, y1, x2, y2, c=INK, w=2):
    a = math.atan2(y2 - y1, x2 - x1); s = 8
    h = [(x2, y2), (x2 - s * math.cos(a - .4), y2 - s * math.sin(a - .4)), (x2 - s * math.cos(a + .4), y2 - s * math.sin(a + .4))]
    return L(x1, y1, x2 - 4 * math.cos(a), y2 - 4 * math.sin(a), c, w) + P(h, c, c, 1)
def rightmark(x, y, dx, dy, s=10):
    return P([(x + dx * s, y), (x + dx * s, y + dy * s), (x, y + dy * s)], "none", INK, 1.5)

class Plot:
    def __init__(s, xmin, xmax, ymin, ymax, left=40, top=14, w=300, h=200, xs=1, ys=1, grid=True):
        s.x0, s.x1, s.y0, s.y1, s.l, s.t, s.w, s.h = xmin, xmax, ymin, ymax, left, top, w, h
        s.xs, s.ys, s.grid = xs, ys, grid
    px = lambda s, x: s.l + (x - s.x0) / (s.x1 - s.x0) * s.w
    py = lambda s, y: s.t + s.h - (y - s.y0) / (s.y1 - s.y0) * s.h
    def axes(s, xl="x", yl="y", xt=True):
        o = ""
        x = math.ceil(s.x0 / s.xs) * s.xs
        while x <= s.x1 + 1e-9:
            if s.grid: o += L(s.px(x), s.py(s.y0), s.px(x), s.py(s.y1), GRID, 1)
            x += s.xs
        y = math.ceil(s.y0 / s.ys) * s.ys
        while y <= s.y1 + 1e-9:
            if s.grid: o += L(s.px(s.x0), s.py(y), s.px(s.x1), s.py(y), GRID, 1)
            y += s.ys
        ax = s.py(0) if s.y0 <= 0 <= s.y1 else s.py(s.y0); ay = s.px(0) if s.x0 <= 0 <= s.x1 else s.px(s.x0)
        o += arrow(s.px(s.x0), ax, s.px(s.x1) + 8, ax, INK, 1.5) + arrow(ay, s.py(s.y0), ay, s.py(s.y1) - 8, INK, 1.5)
        o += T(s.px(s.x1) + 13, ax + 4, xl, 12, INK, "start") + T(ay + 10, s.py(s.y1) - 6, yl, 12, INK, "start")
        x = math.ceil(s.x0 / s.xs) * s.xs
        while x <= s.x1 + 1e-9:
            if xt and abs(x) > 1e-9: o += T(s.px(x), ax + 13, f1(x), 9, "#57606a")
            x += s.xs
        y = math.ceil(s.y0 / s.ys) * s.ys
        while y <= s.y1 + 1e-9:
            if abs(y) > 1e-9: o += T(ay - 5, s.py(y) + 3, f1(y), 9, "#57606a", "end")
            y += s.ys
        return o
    def line(s, m, c, col=BLUE):
        pts = []
        for x in (s.x0, s.x1):
            pts.append((x, m * x + c))
        (xa, ya), (xb, yb) = pts
        # clip to y-range
        def at(y): return (y - c) / m if m else None
        if m:
            lo, hi = sorted([at(s.y0), at(s.y1)])
            xa2, xb2 = max(xa, lo), min(xb, hi)
            xa, xb = xa2, xb2
        if xa >= xb: return ""
        return L(s.px(xa), s.py(m * xa + c), s.px(xb), s.py(m * xb + c), col, 2.5)
    def dot(s, x, y, lab=None, col=RED, dx=8, dy=-8, anchor="start"):
        o = C(s.px(x), s.py(y), 4, col, col, 1)
        if lab:
            lab = lab.replace("-", "−")
            if s.py(y) + dy < s.t + 14: dy = 20            # keep the label inside the plot
            tx, ty = s.px(x) + dx, s.py(y) + dy
            w = len(lab) * 6.2 + 6; bx = tx - 3 if anchor == "start" else tx - w + 3
            o += '<rect x="%s" y="%s" width="%s" height="14" rx="3" fill="#ffffff" fill-opacity="0.85"/>' % (f1(bx), f1(ty - 11), f1(w))
            o += T(tx, ty, lab, 11, col, anchor)
        return o
