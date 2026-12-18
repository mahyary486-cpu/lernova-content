# -*- coding: utf-8 -*-
import math
from om_svg import *

FIGS = {}          # id -> svg text (written to figures/<id>.svg by om_build_math9.py)
def reg(i, s): FIGS[i] = s; return i

# ---------------- parametric figures used by the question banks ----------------
def fig_numberline(k, op):
    """x > k, x >= k, x < k, x <= k on a number line."""
    i = "om-nl-%s-%s" % ({">": "gt", "≥": "ge", "<": "lt", "≤": "le"}[op], str(k).replace("-", "m"))
    if i in FIGS: return i
    x0, x1, y = 30, 330, 120; step = (x1 - x0) / 10.0
    px = lambda v: x0 + (v - (k - 5)) * step
    b = arrow(x0 - 10, y, x1 + 12, y, INK, 2)
    for v in range(k - 5, k + 6):
        b += L(px(v), y - 5, px(v), y + 5, INK, 1.5) + T(px(v), y + 22, str(v).replace("-", "−"), 11, "#57606a")
    right = op in (">", "≥")
    b += arrow(px(k), y, (x1 + 12) if right else (x0 - 10), y, BLUE, 5)
    b += C(px(k), y, 7, BLUE if op in ("≥", "≤") else "#ffffff", BLUE, 2.5)
    b += T(180, 60, "x %s %s" % (op, str(k).replace("-", "−")), 20, BLUE)
    return reg(i, svg(b))

def fig_area(a, b):
    i = "om-am-%d-%d" % (a, b)
    if i in FIGS: return i
    wx, hx = 140, 80; wa = 14 * a + 14; hb = 14 * b + 14; x0, y0 = 60, 40
    o = R(x0, y0, wx, hx, FILL_B, BLUE) + R(x0 + wx, y0, wa, hx, FILL_G, GREEN) + R(x0, y0 + hx, wx, hb, FILL_G, GREEN) + R(x0 + wx, y0 + hx, wa, hb, FILL_O, ORANGE)
    o += T(x0 + wx / 2, y0 + hx / 2 + 5, "x²", 16, BLUE) + T(x0 + wx + wa / 2, y0 + hx / 2 + 5, "%dx" % a if a > 1 else "x", 14, GREEN)
    o += T(x0 + wx / 2, y0 + hx + hb / 2 + 5, "%dx" % b if b > 1 else "x", 14, GREEN) + T(x0 + wx + wa / 2, y0 + hx + hb / 2 + 5, str(a * b), 14, ORANGE)
    o += T(x0 + wx / 2, y0 - 8, "x", 13) + T(x0 + wx + wa / 2, y0 - 8, str(a), 13) + T(x0 - 10, y0 + hx / 2 + 5, "x", 13, INK, "end") + T(x0 - 10, y0 + hx + hb / 2 + 5, str(b), 13, INK, "end")
    return reg(i, svg(o))

def fig_tri(a, b, c, unknown):
    """right triangle, legs a (vertical) and b (horizontal), hypotenuse c; unknown in 'a','b','c'."""
    i = "om-tri-%d-%d-%d-%s" % (a, b, c, unknown)
    if i in FIGS: return i
    s = 150.0 / max(a, b); x0, y0 = 80, 200; ww, hh = b * s, a * s
    o = P([(x0, y0), (x0 + ww, y0), (x0, y0 - hh)], FILL_B, INK) + rightmark(x0, y0, 1, -1)
    lab = lambda k, v: "?" if unknown == k else str(v)
    o += T(x0 - 10, y0 - hh / 2 + 4, lab("a", a), 15, RED if unknown == "a" else BLUE, "end")
    o += T(x0 + ww / 2, y0 + 20, lab("b", b), 15, RED if unknown == "b" else BLUE)
    o += T(x0 + ww / 2 + 12, y0 - hh / 2 - 6, lab("c", c), 15, RED if unknown == "c" else BLUE, "start")
    return reg(i, svg(o))

def fig_circle(r, show="r"):
    i = "om-circle-%d-%s" % (r, show)
    if i in FIGS: return i
    cx, cy, R_ = 180, 120, 80
    o = C(cx, cy, R_, FILL_B, INK) + C(cx, cy, 3, INK, INK, 1) + T(cx - 6, cy + 16, "O", 12)
    if show == "r": o += L(cx, cy, cx + R_, cy, BLUE, 2.5) + T(cx + R_ / 2, cy - 8, "r = %d" % r, 14, BLUE)
    else: o += L(cx - R_, cy, cx + R_, cy, GREEN, 2.5) + T(cx, cy - 8, "d = %d" % (2 * r), 14, GREEN)
    return reg(i, svg(o))

def fig_cyl(r, h):
    i = "om-cyl-%d-%d" % (r, h)
    if i in FIGS: return i
    cx, top, bot, rx, ry = 160, 60, 190, 70, 18
    o = '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" stroke="%s" stroke-width="2"/>' % (cx, bot, rx, ry, FILL_B, INK)
    o += R(cx - rx, top, 2 * rx, bot - top, FILL_B, "none", 0) + L(cx - rx, top, cx - rx, bot, INK) + L(cx + rx, top, cx + rx, bot, INK)
    o += '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="#cfe0ff" stroke="%s" stroke-width="2"/>' % (cx, top, rx, ry, INK)
    o += L(cx, top, cx + rx, top, BLUE, 2.5) + T(cx + rx / 2, top - ry - 6, "r = %d" % r, 13, BLUE)
    o += L(cx + rx + 18, top, cx + rx + 18, bot, GREEN, 2.5) + T(cx + rx + 26, (top + bot) / 2 + 4, "h = %d" % h, 13, GREEN, "start")
    return reg(i, svg(o))

def fig_ladder(a, b, c):
    i = "om-ladder-%d-%d-%d" % (a, b, c)
    if i in FIGS: return i
    s = 150.0 / max(b, a); x0, y0 = 90, 205; ww, hh = a * s, b * s
    o = L(x0, y0, x0 + 200, y0, "#8b949e", 3) + L(x0, y0, x0, y0 - 175, "#8b949e", 5)
    o += L(x0 + ww, y0, x0, y0 - hh, ORANGE, 4) + rightmark(x0, y0, 1, -1)
    o += T(x0 + ww / 2, y0 + 20, "%d" % a, 14, BLUE) + T(x0 - 8, y0 - hh / 2, "?", 16, RED, "end") + T(x0 + ww / 2 + 10, y0 - hh / 2 - 8, "%d" % c, 14, ORANGE, "start")
    return reg(i, svg(o))

def fig_iso(a, h, c):
    i = "om-iso-%d-%d-%d" % (a, h, c)
    if i in FIGS: return i
    s = 150.0 / max(a * 2, h) ; cx, y0 = 180, 200
    o = P([(cx - a * s, y0), (cx + a * s, y0), (cx, y0 - h * s)], FILL_B, INK) + L(cx, y0, cx, y0 - h * s, RED, 2, "5,4") + rightmark(cx, y0, 1, -1, 9)
    o += T(cx, y0 + 20, "2a = %d" % (2 * a), 13, BLUE) + T(cx + 5, y0 - h * s * 0.25, "h = ?", 12, RED, "start") + T(cx - a * s / 2 - 8, y0 - h * s / 2 - 6, str(c), 14, ORANGE, "end")
    return reg(i, svg(o))

def fig_composite(w, l):
    i = "om-comp-%d-%d" % (w, l)
    if i in FIGS: return i
    k = 12.0; x0, y0 = 120, 70; ww, hh = min(w * k, 110), min(l * k, 100)
    o = R(x0, y0 + 40, ww, hh, FILL_B, INK) + PATH("M %s %s A %s %s 0 0 1 %s %s Z" % (f1(x0), f1(y0 + 40), f1(ww / 2), f1(ww / 2), f1(x0 + ww), f1(y0 + 40)), FILL_O, INK)
    o += T(x0 + ww / 2, y0 + 40 + hh + 18, "%d" % w, 14, BLUE) + T(x0 - 8, y0 + 40 + hh / 2 + 4, "%d" % l, 14, BLUE, "end") + T(x0 + ww / 2, y0 + 40 - ww / 4 + 4, "½ circle", 11, ORANGE)
    return reg(i, svg(o))

def fig_line(m, c, pts=None):
    """y = m x + c drawn on a 1:1 grid [-5,5]; two lattice points are marked."""
    i = "om-line-%s-%s" % (str(m).replace("-", "m"), str(c).replace("-", "m"))
    if i in FIGS: return i
    p = Plot(-5, 5, -5, 5, left=70, top=10, w=220, h=220)
    o = p.axes() + p.line(m, c, BLUE)
    cand = [x for x in (0, 1, -1, 2, -2, 3, -3) if -5 <= m * x + c <= 5][:2] if pts is None else pts
    for x in cand: o += p.dot(x, m * x + c, "(%d, %d)" % (x, m * x + c))
    return reg(i, svg(o))

def fig_two_lines(m1, c1, m2, c2, xs, ys):
    i = "om-x-%s-%s-%s-%s" % tuple(str(v).replace("-", "m") for v in (m1, c1, m2, c2))
    if i in FIGS: return i
    p = Plot(-5, 8, -5, 8, left=70, top=10, w=220, h=220)
    o = p.axes() + p.line(m1, c1, BLUE) + p.line(m2, c2, ORANGE) + p.dot(xs, ys, "?", RED, 8, -8)
    return reg(i, svg(o))

def fig_bar(vals, labels=None):
    i = "om-bar-" + "-".join(map(str, vals))
    if i in FIGS: return i
    n = len(vals); labels = labels or "ABCDEF"[:n]; top = max(vals); step = 5 if top <= 30 else 10
    ymax = int(math.ceil(top * 1.12 / float(step)) * step)
    p = Plot(0, n + 1, 0, ymax, left=50, top=14, w=290, h=170, xs=1, ys=step)
    o = p.axes("", "", False)
    bw = 290.0 / (n + 1) * 0.6
    for k, v in enumerate(vals):
        x = p.px(k + 1); o += R(x - bw / 2, p.py(v), bw, p.py(0) - p.py(v), PAL[k % 5], INK, 1) + T(x, p.py(v) - 5, str(v), 12, INK) + T(x, p.py(0) + 28, labels[k], 13, INK)
    return reg(i, svg(o))

def fig_pie(vals, labels=None):
    i = "om-pie-" + "-".join(map(str, vals))
    if i in FIGS: return i
    n = len(vals); labels = labels or "ABCDEF"[:n]; tot = float(sum(vals)); cx, cy, r = 130, 120, 90; a0 = -math.pi / 2; o = ""
    for k, v in enumerate(vals):
        a1 = a0 + 2 * math.pi * v / tot; lg = 1 if a1 - a0 > math.pi else 0
        o += PATH("M %s %s L %s %s A %s %s 0 %d 1 %s %s Z" % (f1(cx), f1(cy), f1(cx + r * math.cos(a0)), f1(cy + r * math.sin(a0)), r, r, lg, f1(cx + r * math.cos(a1)), f1(cy + r * math.sin(a1))), PAL[k % 5], "#ffffff", 2)
        am = (a0 + a1) / 2; o += T(cx + r * .62 * math.cos(am), cy + r * .62 * math.sin(am) + 5, labels[k], 15, "#ffffff")
        o += R(250, 55 + 32 * k, 16, 16, PAL[k % 5], PAL[k % 5], 0) + T(274, 68 + 32 * k, "%s = %d" % (labels[k], v), 14, INK, "start")
        a0 = a1
    o += T(255, 55 + 32 * n + 16, "total = %d" % sum(vals), 13, "#57606a", "start")
    return reg(i, svg(o))

def fig_dots(vals):
    i = "om-dots-" + "-".join(map(str, vals))
    if i in FIGS: return i
    lo, hi = min(vals) - 1, max(vals) + 1; x0, x1, y = 30, 330, 170; st = (x1 - x0) / float(hi - lo)
    o = arrow(x0 - 8, y, x1 + 12, y, INK, 2)
    for v in range(lo, hi + 1): o += L(x0 + (v - lo) * st, y - 4, x0 + (v - lo) * st, y + 4, INK, 1.5) + T(x0 + (v - lo) * st, y + 20, str(v), 11, "#57606a")
    cnt = {}
    for v in vals: cnt[v] = cnt.get(v, 0) + 1; o += C(x0 + (v - lo) * st, y - 12 - (cnt[v] - 1) * 20, 8, BLUE, BLUE, 1)
    return reg(i, svg(o))

def fig_sqgrid(n):
    i = "om-sq-%d" % n
    if i in FIGS: return i
    u = 150.0 / n; x0, y0 = 105, 45; o = ""
    for r_ in range(n):
        for c_ in range(n): o += R(x0 + c_ * u, y0 + r_ * u, u, u, FILL_B, BLUE, 1)
    return reg(i, svg(o))

# ---------------- static lesson figures ----------------
def lesson_figs():
    # 01-01 powers ladder
    o = ""
    for k in range(5):
        x = 16 + k * 68; o += R(x, 90, 50, 46, FILL_B, BLUE) + T(x + 25, 112, "2^%d" % k, 13, BLUE) + T(x + 25, 130, "= %d" % 2 ** k, 12)
        if k < 4: o += arrow(x + 52, 113, x + 66, 113, GREEN, 2) + T(x + 59, 104, "x2", 9, GREEN)
    o += arrow(60, 160, 300, 160, GREEN, 2) + T(180, 180, "each step to the right: multiply by 2", 12, "#57606a")
    reg("om-powers-ladder", svg(o))
    # 01-02 scientific notation: moving the decimal point
    o = ""
    for k, d in enumerate("4500"): o += R(70 + k * 40, 100, 36, 44, FILL_B, BLUE) + T(88 + k * 40, 130, d, 22)
    o += T(232, 134, ".", 26) + PATH("M 232 96 Q 170 40 110 94", "none", ORANGE, 2.5) + P([(110, 98), (104, 88), (117, 90)], ORANGE, ORANGE, 1) + T(170, 60, "3 places", 13, ORANGE)
    o += T(180, 190, "4500 = 4.5 x 10^3", 17, GREEN)
    reg("om-sci-notation", svg(o))
    # 01-03 square root: 3x3 grid
    o = ""
    for r_ in range(3):
        for c_ in range(3): o += R(110 + c_ * 40, 50 + r_ * 40, 40, 40, FILL_B, BLUE, 1.5)
    o += T(170, 40, "3", 15, GREEN) + T(98, 124, "3", 15, GREEN, "end") + T(235, 120, "area = 3² = 9", 14, INK, "start") + T(235, 142, "side = √9 = 3", 14, GREEN, "start")
    reg("om-square-root", svg(o))
    # 02-01 balance scale
    o = L(180, 200, 180, 90, INK, 4) + L(150, 205, 210, 205, INK, 5) + L(60, 90, 300, 90, INK, 4) + C(180, 88, 7, INK, INK, 1)
    for x, t, c in ((100, "2x + 3", BLUE), (260, "11", ORANGE)):
        o += L(x - 35, 90, x - 45, 130, "#8b949e", 1.5) + L(x + 35, 90, x + 45, 130, "#8b949e", 1.5) + PATH("M %d 130 L %d 130 L %d 148 L %d 148 Z" % (x - 48, x + 48, x + 38, x - 38), FILL_B if c == BLUE else FILL_O, c, 2) + T(x, 120, t, 16, c)
    o += T(180, 40, "2x + 3 = 11   →   x = 4", 16, GREEN)
    reg("om-balance", svg(o))
    # 02-02 number lines are parametric (fig_numberline)
    fig_numberline(2, ">"); fig_numberline(-1, "≤"); fig_numberline(3, "<")
    # 02-03 rectangle perimeter word problem
    o = R(90, 50, 180, 90, FILL_B, BLUE) + T(180, 40, "w + 5", 16, BLUE) + T(80, 100, "w", 16, GREEN, "end") + T(180, 175, "P = 2(w + w + 5) = 4w + 10", 14, INK) + T(180, 200, "area = w × (w + 5)", 14, "#57606a")
    reg("om-rect-word", svg(o))
    # 03-01 area model (x+3)(x+2)
    fig_area(3, 2)
    # 03-02 difference of squares: a=5, b=2 (units of 20 px)
    u = 20; o = R(20, 50, 5 * u, 5 * u, FILL_B, BLUE) + R(20 + 3 * u, 50, 2 * u, 2 * u, "#ffd8d8", RED) + T(20 + 2.5 * u, 44, "a", 14, BLUE) + T(20 + 4 * u, 50 + u + 5, "b", 13, RED) + T(70, 175, "a² − b²", 16, INK)
    o += T(155, 108, "=", 24, INK) + R(205, 80, 7 * u, 3 * u, FILL_G, GREEN) + T(205 + 3.5 * u, 74, "a + b", 13, GREEN) + T(197, 80 + 1.5 * u + 5, "a − b", 13, GREEN, "end") + T(255, 175, "(a − b)(a + b)", 16, GREEN)
    reg("om-diff-squares", svg(o))
    # 03-03 trinomial area model (x+3)(x+4)
    fig_area(3, 4)
    # 04-01 y = 2x + 1 with rise/run
    p = Plot(-3, 5, -3, 7, left=70, top=10, w=240, h=220, xs=1, ys=1)
    o = p.axes() + p.line(2, 1) + p.dot(0, 1, "(0, 1)", RED, -8, 20, "end") + p.dot(1, 3, "(1, 3)", RED, 8, -8)
    o += L(p.px(0), p.py(1), p.px(1), p.py(1), GREEN, 2.5) + L(p.px(1), p.py(1), p.px(1), p.py(3), ORANGE, 2.5) + T(p.px(1.1), p.py(1) + 14, "run = 1", 11, GREEN, "start") + T(p.px(1) + 6, p.py(2) + 4, "rise = 2", 11, ORANGE, "start")
    reg("om-line-slope", svg(o))
    # 04-02 parallel lines
    p = Plot(-5, 5, -5, 5, left=70, top=10, w=220, h=220); o = p.axes() + p.line(1, 1, BLUE) + p.line(1, -3, ORANGE) + T(p.px(1.2), p.py(3.2), "y = x + 1", 11, BLUE, "start") + T(p.px(0.4), p.py(-3.7), "y = x − 3", 11, ORANGE, "start")
    reg("om-parallel", svg(o))
    # 04-03 intersection and rental graph
    fig_two_lines(2, 1, -1, 7, 2, 5)
    p = Plot(0, 5, 0, 50, left=50, top=14, w=290, h=190, xs=1, ys=10); o = p.axes("n", "C", False) + L(p.px(0), p.py(5), p.px(5), p.py(45), BLUE, 2.5)
    for n in range(0, 6): o += p.dot(n, 8 * n + 5, None, RED)
    o += T(p.px(0.6), p.py(40), "C = 8n + 5", 14, BLUE, "start") + p.dot(3, 29, "(3, 29)", RED, 8, 16)
    reg("om-rental", svg(o))
    # 05-01 pythagoras with squares on the sides (3-4-5)
    x0, y0, k = 130, 120, 14
    A = (x0, y0); B = (x0 + 4 * k, y0); Cc = (x0, y0 - 3 * k)
    o = P([A, B, Cc], "#ffffff", INK) + rightmark(x0, y0, 1, -1, 9)
    o += R(x0 - 3 * k, y0 - 3 * k, 3 * k, 3 * k, FILL_B, BLUE, 1.5) + T(x0 - 1.5 * k, y0 - 1.5 * k + 5, "9", 15, BLUE)
    o += R(x0, y0, 4 * k, 4 * k, FILL_G, GREEN, 1.5) + T(x0 + 2 * k, y0 + 2 * k + 5, "16", 15, GREEN)
    nx, ny = 3 * k, -4 * k
    o += P([B, Cc, (Cc[0] + nx, Cc[1] + ny), (B[0] + nx, B[1] + ny)], FILL_O, ORANGE, 1.5) + T(B[0] + nx / 2 - (B[0] - Cc[0]) / 2, (B[1] + Cc[1]) / 2 + ny / 2 + 5, "25", 15, ORANGE)
    o += T(x0 - 1.5 * k, y0 + 4 * k + 28, "a² = 9, b² = 16, c² = 25", 12, "#57606a", "start") + T(268, 100, "a² + b² = c²", 15, INK, "start") + T(268, 124, "9 + 16 = 25", 14, GREEN, "start")
    reg("om-pythagoras", svg(o))
    # 05-02 circle parts
    cx, cy, r_ = 150, 120, 80
    o = C(cx, cy, r_, FILL_B, INK) + C(cx, cy, 3, INK, INK, 1) + T(cx - 8, cy + 16, "O", 12) + L(cx, cy, cx + r_ * .7, cy - r_ * .7, BLUE, 2.5) + T(cx + 45, cy - 55, "r", 14, BLUE, "start") + L(cx - r_, cy, cx + r_, cy, GREEN, 2) + T(cx - 70, cy + 16, "d = 2r", 13, GREEN, "start")
    o += T(300, 100, "C = 2πr", 15, ORANGE) + T(300, 130, "A = πr²", 15, PURPLE)
    reg("om-circle-parts", svg(o))
    # 05-03 cylinder and triangular prism
    fig_cyl(3, 10)
    bx, by = 70, 195; bw, bh, dx, dy = 120, 80, 60, -34; ap = (bx + 35, by - bh)
    o = P([(bx, by), (bx + bw, by), ap], FILL_B, INK)
    o += L(bx + bw, by, bx + bw + dx, by + dy) + L(ap[0], ap[1], ap[0] + dx, ap[1] + dy) + L(ap[0] + dx, ap[1] + dy, bx + bw + dx, by + dy) + L(bx, by, bx + dx, by + dy, INK, 1.5, "4,3") + L(bx + dx, by + dy, bx + bw + dx, by + dy, INK, 1.5, "4,3") + L(bx + dx, by + dy, ap[0] + dx, ap[1] + dy, INK, 1.5, "4,3")
    o += L(ap[0], ap[1], ap[0], by, RED, 1.5, "4,3") + T(bx + bw / 2, by + 20, "b", 14, BLUE) + T(ap[0] - 6, by - bh / 2 + 4, "h", 14, RED, "end") + T(bx + bw + dx / 2 + 12, by + dy / 2 + 16, "L", 14, GREEN, "start") + T(250, 50, "V = ½ b h × L", 14, INK)
    reg("om-prism", svg(o))
    # 06-01 central tendency dot plot
    fig_dots([9, 12, 14, 15, 15])
    # 06-02 bar and pie
    fig_bar([10, 6, 4, 20]); fig_pie([10, 6, 4, 20])
    # 06-03 probability scale + tree
    o = L(40, 110, 320, 110, "#8b949e", 6)
    for x, t in ((40, "0"), (180, "1/2"), (320, "1")): o += C(x, 110, 7, BLUE, BLUE, 1) + T(x, 140, t, 15)
    o += L(40, 110, 180, 110, RED, 6) + L(180, 110, 320, 110, GREEN, 6) + C(40, 110, 7, BLUE, BLUE, 1) + C(180, 110, 7, BLUE, BLUE, 1) + C(320, 110, 7, BLUE, BLUE, 1)
    o += T(110, 85, "unlikely", 12, RED) + T(250, 85, "likely", 12, GREEN) + T(40, 80, "impossible", 11, "#57606a") + T(320, 80, "certain", 11, "#57606a")
    reg("om-prob-scale", svg(o))
    o = ""
    pts = {"s": (30, 120), "r1": (140, 60), "b1": (140, 180), "r2": (270, 30), "b2": (270, 90), "r3": (270, 150), "b3": (270, 210)}
    edges = [("s", "r1", "3/8", RED), ("s", "b1", "5/8", BLUE), ("r1", "r2", "2/7", RED), ("r1", "b2", "5/7", BLUE), ("b1", "r3", "3/7", RED), ("b1", "b3", "4/7", BLUE)]
    for a, b, t, c in edges:
        o += L(pts[a][0], pts[a][1], pts[b][0] - 14, pts[b][1], "#8b949e", 1.5) + T((pts[a][0] + pts[b][0]) / 2 - 4, (pts[a][1] + pts[b][1]) / 2 - 6, t, 11, c)
    for k_, lab, c in (("r1", "R", RED), ("b1", "B", BLUE), ("r2", "R", RED), ("b2", "B", BLUE), ("r3", "R", RED), ("b3", "B", BLUE)):
        o += C(pts[k_][0], pts[k_][1], 12, "#ffffff", c, 2) + T(pts[k_][0], pts[k_][1] + 5, lab, 13, c)
    reg("om-prob-tree", svg(o))

lesson_figs()
