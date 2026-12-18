# -*- coding: utf-8 -*-
import math
from fractions import Fraction
from decimal import Decimal
from om_lib import *
import om_figs as FG
fig = lambda i, alt, q: "[[fig:%s~%s]] %s" % (i, alt, q)

R = lambda rng, a, b: rng.randint(a, b)
cx = lambda a: ("x" if a == 1 else "%dx" % a)

# ======================= 01  القوى والجذور والصيغة العلمية =======================
def c1_e1(r):
    a, m, n = R(r,2,9), R(r,2,6), R(r,2,6)
    return ("اكتب %s × %s على صورة قوة واحدة." % (pw(a,m), pw(a,n)), pw(a,m+n),
            [pw(a,m*n), "%s%s" % (a*a, sup(m+n)), pw(a,m+n-1)],
            "عند ضرب قوتين لهما الأساس نفسه نجمع الأسس: %d + %d = %d." % (m,n,m+n))
def c1_e2(r):
    a = R(r,2,9)
    return ("ما قيمة %s؟" % pw(a,0), "1", ["0", str(a), "−1"], "أي عدد غير الصفر مرفوعًا للأس صفر يساوي 1.")
def c1_e3(r):
    n = R(r,3,15)
    return ("ما قيمة √%d؟" % (n*n), str(n), [str(n*n), str(2*n), str(n+1)], "%d × %d = %d، إذن الجذر التربيعي الموجب هو %d." % (n,n,n*n,n))
def c1_e4(r):
    a = R(r,2,6)
    return ("ما قيمة %s؟" % pw(a,3), str(a**3), [str(a*3), str(a**2), str(a**3+a)], "%s = %d × %d × %d = %d." % (pw(a,3),a,a,a,a**3))
def c1_e5(r):
    c = R(r,12,99)/10.0; k = R(r,2,6)
    val = int(round(c*10))*10**(k-1)
    return ("اكتب %d بالصيغة العلمية." % val, "%s × 10%s" % (num(Fraction(str(c))), sup(k)),
            ["%s × 10%s" % (num(Fraction(str(c))), sup(k+1)), "%s × 10%s" % (num(Fraction(str(c))*10), sup(k-1)), "%s × 10%s" % (num(Fraction(str(c))), sup(k-1))],
            "نضع الفاصلة بعد أول رقم غير صفري ونعدّ المنازل: العدد = %s × 10%s." % (num(Fraction(str(c))), sup(k)))
def c1_m1(r):
    a, m, n = R(r,2,5), R(r,2,5), R(r,2,4)
    return ("بسّط: (%s)%s" % (pw(a,m), sup(n)), pw(a,m*n), [pw(a,m+n), pw(a,m**n), pw(a,m*n+1)],
            "قوة القوة: نضرب الأسس: %d × %d = %d." % (m,n,m*n))
def c1_m2(r):
    a, n = R(r,2,9), R(r,2,5); m = n + R(r,1,5)
    return ("بسّط: %s ÷ %s" % (pw(a,m), pw(a,n)), pw(a,m-n), [pw(a,m+n), pw(a,m*n), pw(a,m//n if m//n not in (m-n,) else m-n+1)],
            "عند القسمة نطرح الأسس: %d − %d = %d." % (m,n,m-n))
def c1_m3(r):
    c = Fraction(R(r,11,99), 10); k = R(r,3,6)
    v = format(Decimal(c.numerator)/Decimal(c.denominator)*Decimal(10)**(-k), 'f')
    return ("اكتب %s بالصيغة العلمية." % v, "%s × 10%s" % (num(c), sup(-k)),
            ["%s × 10%s" % (num(c), sup(k)), "%s × 10%s" % (num(c), sup(-(k-1))), "%s × 10%s" % (num(c), sup(-(k+1)))],
            "العدد أصغر من 1، فالأس سالب: نحرّك الفاصلة %d منازل إلى اليمين." % k)
def c1_m4(r):
    a, n = R(r,2,5), R(r,2,3)
    return ("ما قيمة %s؟" % pw(a,-n), "1/%d" % a**n, ["−%d" % a**n, str(a**n), "−1/%d" % a**n],
            "%s = 1 ÷ %s = 1/%d." % (pw(a,-n), pw(a,n), a**n))
def c1_m5(r):
    k = R(r,3,12); N = R(r,k*k+1,(k+1)**2-1)
    return ("√%d تقع بين العددين الصحيحين:" % N, "%d و %d" % (k,k+1), ["%d و %d" % (k-1,k), "%d و %d" % (k+1,k+2), "%d و %d" % (k-2,k-1)],
            "%d² = %d و %d² = %d، و%d بينهما." % (k,k*k,k+1,(k+1)**2,N))
def c1_h1(r):
    a, b = R(r,2,9), R(r,2,9)
    if not 10 <= a*b < 100 or (a*b) % 10 == 0: raise ValueError
    m, n = R(r,2,6), R(r,2,6); c = Fraction(a*b,10)
    return ("احسب بالصيغة العلمية: (%d × 10%s) × (%d × 10%s)" % (a,sup(m),b,sup(n)), "%s × 10%s" % (num(c), sup(m+n+1)),
            ["%d × 10%s" % (a*b, sup(m+n)), "%s × 10%s" % (num(c), sup(m+n)), "%d × 10%s" % (a+b, sup(m+n))],
            "%d × %d = %d = %s × 10، ثم نجمع الأسس: %d + %d + 1 = %d." % (a,b,a*b,num(c),m,n,m+n+1))
def c1_h2(r):
    k, m = R(r,2,7), r.choice([2,3,5,6,7])
    return ("بسّط: √%d" % (k*k*m), "%d√%d" % (k,m), ["%d√%d" % (m,k), "%d√%d" % (k*k,m), "%d√%d" % (k+m,m)],
            "√%d = √(%d × %d) = %d√%d." % (k*k*m, k*k, m, k, m))
def c1_h3(r):
    a, b = R(r,2,6), R(r,2,6); c = R(r,1,a+b-1)
    return ("بسّط: (x%s × x%s) ÷ x%s" % (sup(a),sup(b),sup(c)), "x%s" % sup(a+b-c), ["x%s" % sup(a+b+c), "x%s" % sup(a*b-c), "x%s" % sup(a+b-c+1)],
            "نجمع في البسط ثم نطرح: %d + %d − %d = %d." % (a,b,c,a+b-c))
def c1_h4(r):
    a, k = R(r,2,5), R(r,3,5)
    return ("ما قيمة x التي تحقق %d^(x+1) = %d؟" % (a, a**k), str(k-1), [str(k), str(k+1), str(a*k)],
            "%d = %d^%d، إذن x + 1 = %d ومنه x = %d." % (a**k, a, k, k, k-1))
def c1_h5(r):
    d = R(r,2,4); q = R(r,2,9//d); m, n = R(r,6,9), R(r,2,4)
    return ("احسب بالصيغة العلمية: (%d × 10%s) ÷ (%d × 10%s)" % (d*q,sup(m),d,sup(n)), "%d × 10%s" % (q, sup(m-n)),
            ["%d × 10%s" % (q, sup(m+n)), "%d × 10%s" % (d*q, sup(m-n)), "%d × 10%s" % (q, sup(n-m))],
            "نقسم المعاملات: %d ÷ %d = %d، ونطرح الأسس: %d − %d = %d." % (d*q,d,q,m,n,m-n))
def c1_h6(r):
    a, m, n = R(r,2,4), R(r,2,3), R(r,2,3); k = R(r,1,m*n-1)
    return ("ما قيمة (%s)%s ÷ %s؟" % (pw(a,m), sup(n), pw(a,k)), str(a**(m*n-k)),
            [str(a**(m*n+k)), str(a**(m+n-k)) if m+n-k>=0 else "0", str(a*(m*n-k))],
            "(%s)%s = %s، ثم نقسم: أس النتيجة %d − %d = %d." % (pw(a,m),sup(n),pw(a,m*n),m*n,k,m*n-k))
G1 = {"E":[c1_e1,c1_e2,c1_e3,c1_e4,c1_e5], "M":[c1_m1,c1_m2,c1_m3,c1_m4,c1_m5], "H":[c1_h1,c1_h2,c1_h3,c1_h4,c1_h5,c1_h6]}

# ======================= 02  المعادلات والمتباينات الخطية =======================
def c2_e1(r):
    a, k = R(r,2,9), R(r,2,12)
    return ("حُلّ المعادلة: %dx = %d" % (a,a*k), "x = %d" % k, ["x = %d" % (a*a*k), "x = %d" % (k+a), "x = −%d" % k], "نقسم الطرفين على %d فنحصل على x = %d." % (a,k))
def c2_e2(r):
    a, b = R(r,2,15), R(r,17,40)
    return ("حُلّ المعادلة: x + %d = %d" % (a,b), "x = %d" % (b-a), ["x = %d" % (b+a), "x = %d" % (a-b), "x = %d" % (b*a)], "نطرح %d من الطرفين: x = %d − %d = %d." % (a,b,a,b-a))
def c2_e3(r):
    a, b = R(r,2,15), R(r,2,20)
    return ("حُلّ المعادلة: x − %d = %d" % (a,b), "x = %d" % (a+b), ["x = %d" % (b-a), "x = −%d" % (a+b), "x = %d" % (a*b)], "نجمع %d إلى الطرفين: x = %d + %d = %d." % (a,b,a,a+b))
def c2_e4(r):
    a, k, b = R(r,2,6), R(r,1,9), R(r,1,9); c = a*k+b
    return ("حُلّ المعادلة: %dx + %d = %d" % (a,b,c), "x = %d" % k, ["x = %d" % (c-b), "x = %d" % (c+b), "x = %d" % (k+1)], "نطرح %d: %dx = %d ثم نقسم على %d فنجد x = %d." % (b,a,c-b,a,k))
def c2_e5(r):
    a, b = R(r,2,9), R(r,10,25)
    return ("حُلّ المتباينة: x + %d > %d" % (a,b), "x > %d" % (b-a), ["x < %d" % (b-a), "x > %d" % (b+a), "x < %d" % (b+a)], "نطرح %d من الطرفين فيبقى اتجاه المتباينة كما هو: x > %d." % (a,b-a))
def c2_m1(r):
    a, k, b = R(r,2,6), R(r,1,9), R(r,1,6); c = a*(k+b)
    return ("حُلّ المعادلة: %d(x + %d) = %d" % (a,b,c), "x = %d" % k, ["x = %d" % (k+2*b), "x = %d" % (c-b), "x = %d" % (a*k)], "نقسم على %d: x + %d = %d، ومنه x = %d." % (a,b,k+b,k))
def c2_m2(r):
    a, t, b = R(r,2,6), R(r,2,9), R(r,1,9); c = t+b
    return ("حُلّ المعادلة: x/%d + %d = %d" % (a,b,c), "x = %d" % (a*t), ["x = %d" % t, "x = %d" % ((c+b)*a), "x = %d" % (c*a)], "نطرح %d: x/%d = %d، ثم نضرب في %d فنجد x = %d." % (b,a,t,a,a*t))
def c2_m3(r):
    a, k, b = R(r,2,6), R(r,1,12), R(r,1,9); c = a*k+b
    return ("حُلّ المتباينة: %dx + %d < %d" % (a,b,c), "x < %d" % k, ["x > %d" % k, "x < %d" % (c-b), "x ≤ %d" % k], "نطرح %d ثم نقسم على %d (عدد موجب): x < %d." % (b,a,k))
def c2_m4(r):
    a, k = R(r,2,6), R(r,2,8)
    return ("حُلّ المتباينة: −%dx > %d" % (a,a*k), "x < −%d" % k, ["x > −%d" % k, "x < %d" % k, "x > %d" % k], "عند القسمة على عدد سالب (−%d) ينعكس اتجاه المتباينة: x < −%d." % (a,k))
def c2_m5(r):
    a, b = R(r,1,6), R(r,8,25)
    return ("ما عدد الأعداد الصحيحة الموجبة التي تحقق x + %d ≤ %d؟" % (a,b), str(b-a), [str(b-a+1), str(b-a-1), str(b)], "x ≤ %d، فالأعداد هي 1, 2, …, %d وعددها %d." % (b-a,b-a,b-a))
def c2_h1(r):
    a, c, k, b = R(r,3,9), R(r,1,2), R(r,1,8), R(r,1,9)
    if a <= c: raise ValueError
    d = a*k+b-c*k
    return ("حُلّ المعادلة: %s = %s" % (lin(a,b), lin(c,d)), "x = %d" % k, ["x = −%d" % k, "x = %d" % (k+1), "x = %d" % (k-1)],
            "نجمع حدود x في طرف: %dx = %s، فنجد x = %d." % (a-c, neg(d-b), k))
def c2_h2(r):
    n = R(r,3,40); S = 3*n+3
    return ("مجموع ثلاثة أعداد صحيحة متتالية يساوي %d. ما أصغرها؟" % S, str(n), [str(n+1), str(n+2), str(n-1)], "نفرض الأعداد n, n+1, n+2: 3n + 3 = %d ومنه n = %d." % (S,n))
def c2_h3(r):
    w, a = R(r,4,20), R(r,2,9); P = 2*(2*w+a)
    return ("محيط مستطيل %d سم، وطوله يزيد على عرضه بمقدار %d سم. ما عرضه (بالسنتيمتر)؟" % (P,a), str(w), [str(w+a), str(2*w), str(w-a)],
            "2(w + w + %d) = %d ومنه 4w + %d = %d فنجد w = %d." % (a,P,2*a,P,w))
def c2_h4(r):
    s = R(r,5,20); T = 4*s
    return ("عمر أب يساوي ثلاثة أمثال عمر ابنه، ومجموع عمريهما %d سنة. كم عمر الابن؟" % T, str(s), [str(3*s), str(T//2), str(s+3)], "s + 3s = %d ومنه 4s = %d فيكون s = %d." % (T,T,s))
def c2_h5(r):
    a, b = R(r,1,6), R(r,1,9)
    return ("ما عدد الأعداد الصحيحة x التي تحقق −%d < x ≤ %d؟" % (a,b), str(a+b), [str(a+b+1), str(a+b-1), str(b)], "الأعداد من %s إلى %d، وعددها %d." % (neg(-(a-1)),b,a+b))
G2 = {"E":[c2_e1,c2_e2,c2_e3,c2_e4,c2_e5], "M":[c2_m1,c2_m2,c2_m3,c2_m4,c2_m5], "H":[c2_h1,c2_h2,c2_h3,c2_h4,c2_h5]}

# ======================= 03  المقادير الجبرية والتحليل =======================
def c3_e1(r):
    a, b = R(r,2,9), R(r,2,9)
    return ("بسّط: %dx + %dx" % (a,b), "%dx" % (a+b), ["%dx" % (a*b), "%dx²" % (a+b), str(a+b)], "نجمع المعاملين لأن الحدّين متشابهان: %d + %d = %d." % (a,b,a+b))
def c3_e2(r):
    a, b = R(r,2,9), R(r,2,9)
    return ("انشر: %d(x + %d)" % (a,b), "%dx + %d" % (a,a*b), ["%dx + %d" % (a,b), "%dx" % (a+b), "x + %d" % (a*b)], "نضرب %d في كل حدٍّ داخل القوس: %dx + %d." % (a,a,a*b))
def c3_e3(r):
    a, b, k = R(r,2,6), R(r,1,9), R(r,2,9)
    return ("إذا كان x = %d فما قيمة %s؟" % (k, lin(a,b)), str(a*k+b), [str(a+k+b), str(a*(k+b)), str(a*k-b)], "%d × %d + %d = %d." % (a,k,b,a*k+b))
def c3_e4(r):
    g, p, q = R(r,2,6), R(r,1,5), R(r,1,7)
    if math.gcd(p,q) != 1 or p == q: raise ValueError
    return ("حلّل إلى عوامل: %s" % lin(g*p,g*q), "%d(%s)" % (g, lin(p,q)), ["%d(%s)" % (g, lin(q,p)), "%d(%s)" % (p, lin(g,q)), "%d(%s)" % (g*p, lin(1,q))],
            "العامل المشترك الأكبر لـ %d و %d هو %d." % (g*p,g*q,g))
def c3_e5(r):
    a, b = R(r,2,9), R(r,1,9)
    return ("ما معامل x في المقدار %s؟" % lin(a,-b), str(a), [str(b), "−%d" % b, str(a-b)], "المعامل هو العدد المضروب في x، وهو %d." % a)
def _qprod(a1,b1,a2,b2): return (a1*a2, a1*b2+a2*b1, b1*b2)
def c3_m1(r):
    a, b = R(r,1,9), R(r,1,9); s, p = a+b, a*b
    return ("انشر: (x + %d)(x + %d)" % (a,b), qd(1,s,p), [qd(1,p,s), qd(1,s,s), qd(1,0,p)], "x² + %s + %s + %d = %s." % (cx(a),cx(b),p,qd(1,s,p)))
def c3_m2(r):
    a, b = R(r,1,8), R(r,2,9)
    if a == b: raise ValueError
    return ("حلّل إلى عوامل: %s" % qd(1,a+b,a*b), "(x + %d)(x + %d)" % (a,b), ["(x + %d)(x + %d)" % (a*b,a+b), "(x − %d)(x − %d)" % (a,b), "(x + %d)(x − %d)" % (a,b)],
            "نبحث عن عددين حاصل ضربهما %d ومجموعهما %d: هما %d و %d." % (a*b,a+b,a,b))
def c3_m3(r):
    k = R(r,2,12)
    return ("حلّل إلى عوامل: x² − %d" % (k*k), "(x − %d)(x + %d)" % (k,k), ["(x − %d)²" % k, "(x + %d)²" % k, "(x − %d)(x + 1)" % (k*k)], "فرق بين مربعين: a² − b² = (a − b)(a + b) مع a = x و b = %d." % k)
def c3_m4(r):
    g, p, q = R(r,2,6), R(r,1,4), R(r,1,7)
    if math.gcd(p,q) != 1: raise ValueError
    f = lambda c: ('x' if c == 1 else '%dx' % c)
    return ("حلّل تحليلًا كاملًا: %dx² + %dx" % (g*p,g*q), "%dx(%s)" % (g, lin(p,q)) , ["%d(%dx² + %dx)" % (g,p,q), "x(%dx + %d)" % (g*p,g*q), "%dx(%s)" % (g, lin(q,p))],
            "العامل المشترك الأكبر هو %dx." % g)
def c3_m5(r):
    a = R(r,2,9)
    return ("انشر: (x + %d)²" % a, qd(1,2*a,a*a), [qd(1,0,a*a), qd(1,a,a*a), qd(1,2*a,0)], "(x + %d)(x + %d) = x² + %dx + %d." % (a,a,2*a,a*a))
def c3_h1(r):
    p, r_, q, s = R(r,1,3), R(r,1,3), R(r,1,5), R(r,1,5)
    if p == r_ or q == s: raise ValueError
    A, B, C = _qprod(p,q,r_,s); right = (p,q,r_,s)
    show = lambda t: "(%s)(%s)" % (lin(t[0],t[1]), lin(t[2],t[3]))
    cands = [(p,s,r_,q), (p,-q,r_,-s), (p*r_,q,1,s), (p*r_,s,1,q)]
    ws = [show(c) for c in cands if _qprod(*c) != (A,B,C)]
    return ("حلّل إلى عوامل: %s" % qd(A,B,C), show(right), ws, "نبحث عن حدّين يعطيان %d عند الضرب و%d عند ضرب الطرفين في الوسط وجمعهما." % (C,B))
def c3_h2(r):
    a, b = R(r,1,9), R(r,1,9)
    if a == b: raise ValueError
    return ("انشر: (x − %d)(x + %d)" % (a,b), qd(1,b-a,-a*b), [qd(1,a+b,-a*b), qd(1,b-a,a*b), qd(1,a-b,-a*b)], "x² + %s − %s − %d = %s." % (cx(b),cx(a),a*b,qd(1,b-a,-a*b)))
def c3_h3(r):
    a, b = R(r,1,9), R(r,1,9)
    return ("حُلّ المعادلة: (x − %d)(x + %d) = 0" % (a,b), "x = %d أو x = −%d" % (a,b), ["x = −%d أو x = %d" % (a,b), "x = %d أو x = %d" % (a,b), "x = −%d أو x = −%d" % (a,b)],
            "إذا كان حاصل ضرب عاملين صفرًا فأحدهما صفر: x − %d = 0 أو x + %d = 0." % (a,b))
def c3_h4(r):
    p, k = R(r,2,6), R(r,2,9)
    if math.gcd(p,k) != 1: raise ValueError
    return ("حلّل إلى عوامل: %dx² − %d" % (p*p,k*k), "(%dx − %d)(%dx + %d)" % (p,k,p,k), ["(%dx − %d)²" % (p,k), "(%dx − %d)(%dx + %d)" % (p,k*k,p,k*k), "(%dx − %d)(x + 1)" % (p*p,k*k)],
            "(%dx)² − %d² = (%dx − %d)(%dx + %d)." % (p,k,p,k,p,k))
def c3_h5(r):
    x, y = R(r,1,9), R(r,1,9); s, p = x+y, x*y
    return ("إذا كان x + y = %d و xy = %d فما قيمة x² + y²؟" % (s,p), str(s*s-2*p), [str(s*s-p), str(s*s+2*p), str(s*s)], "x² + y² = (x + y)² − 2xy = %d − %d = %d." % (s*s,2*p,s*s-2*p))
G3 = {"E":[c3_e1,c3_e2,c3_e3,c3_e4,c3_e5], "M":[c3_m1,c3_m2,c3_m3,c3_m4,c3_m5], "H":[c3_h1,c3_h2,c3_h3,c3_h4,c3_h5]}

# ======================= 04  الدالة الخطية والمستقيم =======================
def _eq(m,c): return "y = %s" % lin(m,c)
def c4_e1(r):
    m, c = r.choice([-5,-4,-3,-2,2,3,4,5,6]), R(r,1,9)
    return ("ما ميل المستقيم %s؟" % _eq(m,c), neg(m), [str(c), neg(-m), neg(m+c)], "في الصيغة y = mx + c يكون الميل m هو معامل x.")
def c4_e2(r):
    m, c = R(r,2,7), R(r,-9,9)
    if c == 0 or c == m: raise ValueError
    return ("ما المقطع الصادي للمستقيم %s؟" % _eq(m,c), neg(c), [str(m), neg(-c), neg(m+c)], "المقطع الصادي هو c، أي قيمة y عندما x = 0.")
def c4_e3(r):
    m, c, k = R(r,2,6), R(r,1,9), R(r,1,8)
    return ("إذا كان %s فما قيمة y عندما x = %d؟" % (_eq(m,c), k), str(m*k+c), [str(m+k+c), str(m*(k+c)), str(m*k-c)], "y = %d × %d + %d = %d." % (m,k,c,m*k+c))
def c4_e4(r):
    m, x1, y1, dx = R(r,2,6), R(r,0,5), R(r,0,5), R(r,1,4)
    return ("ما ميل المستقيم المار بالنقطتين (%d, %d) و (%d, %d)؟" % (x1,y1,x1+dx,y1+m*dx), str(m), [neg(-m), str(m+1), "1/%d" % m],
            "الميل = التغير في y ÷ التغير في x = %d ÷ %d = %d." % (m*dx,dx,m))
def c4_e5(r):
    m, c, k = R(r,2,5), R(r,1,6), R(r,1,6); y = m*k+c
    return ("أي النقاط التالية تقع على المستقيم %s؟" % _eq(m,c), "(%d, %d)" % (k,y), ["(%d, %d)" % (k,y+1), "(%d, %d)" % (k,y-1), "(%d, %d)" % (k+1,y)], "نعوّض x = %d: y = %d × %d + %d = %d." % (k,m,k,c,y))
def c4_m1(r):
    m, k, y0 = R(r,2,5), R(r,1,5), R(r,1,12); c = y0-m*k
    if c == 0: raise ValueError
    return ("ما معادلة المستقيم الذي ميله %d ويمر بالنقطة (%d, %d)؟" % (m,k,y0), _eq(m,c), [_eq(m,-c), _eq(m,y0), _eq(m,y0+m*k)], "نعوّض في y = mx + c: %d = %d × %d + c ومنه c = %s." % (y0,m,k,neg(c)))
def c4_m2(r):
    m, x1, c = R(r,2,5), R(r,0,4), R(r,-6,6)
    if c == 0: raise ValueError
    y1 = m*x1+c; dx = R(r,1,3)
    return ("ما معادلة المستقيم المار بالنقطتين (%d, %d) و (%d, %d)؟" % (x1,y1,x1+dx,y1+m*dx), _eq(m,c), [_eq(m,-c), _eq(m,y1), "y = %s" % lin(1,c) if m != 1 else _eq(m,y1+1)],
            "الميل = %d، ثم نعوّض إحدى النقطتين لنجد c = %d." % (m,c))
def c4_m3(r):
    m, t = R(r,2,6), R(r,1,8); c = -m*t
    return ("ما المقطع السيني للمستقيم %s؟" % _eq(m,c), str(t), [neg(-t), neg(c), str(m)], "نضع y = 0: %s = 0 فنجد x = %d." % (lin(m,c), t))
def c4_m4(r):
    m, c = R(r,2,6), R(r,1,8)
    if m == c: raise ValueError
    return ("أي المستقيمات التالية يوازي المستقيم %s؟" % _eq(m,c), _eq(m,c+R(r,1,5)*r.choice([-1,1]) or c+1), [_eq(-m,c), _eq(c,m), _eq(m+1,c)],
            "المستقيمان المتوازيان لهما الميل نفسه، وهو %d." % m)
def c4_m5(r):
    q, b = R(r,2,6), R(r,2,4); a = q*b; c = R(r,1,20)
    return ("ما ميل المستقيم %dx + %dy = %d؟" % (a,b,c), "−%d" % q, [str(q), "−%d" % (q+1), "−%d" % a], "نكتبه y = −%dx + %s فيكون الميل −%d." % (q, num(Fraction(c,b)), q))
def c4_h1(r):
    p, q = R(r,1,5), R(r,2,6)
    if math.gcd(p,q) != 1 or p == q: raise ValueError
    return ("ما ميل المستقيم العمودي على مستقيم ميله %d/%d؟" % (p,q), "−%d/%d" % (q,p), ["%d/%d" % (q,p), "−%d/%d" % (p,q), "%d/%d" % (p,q)], "حاصل ضرب ميلي مستقيمين متعامدين يساوي −1، فالميل المطلوب هو −%d/%d." % (q,p))
def c4_h2(r):
    m1, m2 = R(r,1,5), R(r,-4,0)
    if m1 == m2: raise ValueError
    c1, xs = R(r,-5,5), R(r,1,6); ys = m1*xs+c1; c2 = ys-m2*xs
    return ("ما نقطة تقاطع المستقيمين %s و %s؟" % (_eq(m1,c1), _eq(m2,c2)), "(%d, %d)" % (xs,ys), ["(%d, %d)" % (ys,xs), "(%s, %d)" % (neg(-xs),ys), "(%d, %d)" % (xs+1,ys)],
            "نساوي الطرفين: %s = %s فنجد x = %d ثم y = %d." % (lin(m1,c1),lin(m2,c2),xs,ys))
def c4_h3(r):
    m, t = R(r,1,4), R(r,2,8); c = m*t
    return ("المستقيم y = −%s يقطع المحورين الإحداثيين. ما مساحة المثلث المحصور بينه وبين المحورين؟" % lin(m,-c) if False else
            "المستقيم y = %s يقطع المحورين الإحداثيين. ما مساحة المثلث المحصور بينه وبين المحورين؟" % lin(-m,c),
            num(Fraction(c*t,2)), [str(c*t), str(c+t), num(Fraction(c*t,4))], "المقطع الصادي %d والسيني %d، فالمساحة = ½ × %d × %d = %s." % (c,t,c,t,num(Fraction(c*t,2))))
def c4_h4(r):
    f, rt, n = R(r,2,10), R(r,2,8), R(r,3,12); C = f+rt*n
    return ("تؤجّر شركة سيارة برسم ثابت %d ريالات عمانية، ثم %d ريالات لكل يوم. إذا دفع زبون %d ريالًا عمانيًا فكم يومًا استأجرها؟" % (f,rt,C), str(n), [str(n+1), str(n-1), num(Fraction(C,rt))],
            "C = %d + %dn ومنه %d = %d + %dn فنجد n = %d." % (f,rt,C,f,rt,n))
def c4_h5(r):
    c, t = R(r,2,12), R(r,1,6)
    return ("ما ميل المستقيم المار بالنقطتين (0, %d) و (%d, 0)؟" % (c,t), fr(-c,t), [fr(c,t), fr(-t,c), fr(t,c)], "الميل = (0 − %d) ÷ (%d − 0) = %s." % (c,t,fr(-c,t)))
G4 = {"E":[c4_e1,c4_e2,c4_e3,c4_e4,c4_e5], "M":[c4_m1,c4_m2,c4_m3,c4_m4,c4_m5], "H":[c4_h1,c4_h2,c4_h3,c4_h4,c4_h5]}

# ======================= 05  الهندسة والقياس =======================
TRI = [(3,4,5),(5,12,13),(8,15,17),(7,24,25),(20,21,29)]
def _tri(r, small=False):
    a,b,c = r.choice(TRI[:2] if small else TRI); k = R(r,1,3) if c < 15 else 1
    return a*k,b*k,c*k
def c5_e1(r):
    a,b,c = _tri(r,True)
    return ("مثلث قائم الزاوية طولا ضلعيه القائمين %d سم و%d سم. ما طول وتره؟" % (a,b), "%d سم" % c, ["%d سم" % (a+b), "%d سم" % (c+1), "%d سم" % (c-1)], "c² = %d² + %d² = %d ومنه c = %d." % (a,b,a*a+b*b,c))
def c5_e2(r):
    k = R(r,2,12)
    return ("ما مساحة دائرة نصف قطرها %d سم؟ (اترك الإجابة بدلالة π)" % k, "%dπ سم²" % (k*k), ["%dπ سم²" % (2*k), "%dπ سم²" % k, "%dπ سم²" % (2*k*k)], "المساحة = πr² = π × %d² = %dπ." % (k,k*k))
def c5_e3(r):
    d = 2*R(r,2,12)
    return ("ما محيط دائرة قطرها %d سم؟ (بدلالة π)" % d, "%dπ سم" % d, ["%dπ سم" % (d//2), "%dπ سم" % (2*d), "%dπ سم" % (d*d)], "المحيط = π × القطر = %dπ." % d)
def c5_e4(r):
    l,w,h = R(r,2,12),R(r,2,9),R(r,2,8)
    return ("ما حجم متوازي مستطيلات أبعاده %d سم و%d سم و%d سم؟" % (l,w,h), "%d سم³" % (l*w*h), ["%d سم³" % (l+w+h), "%d سم³" % (2*(l*w+w*h+l*h)), "%d سم³" % (l*w*h+l)], "الحجم = الطول × العرض × الارتفاع = %d." % (l*w*h))
def c5_e5(r):
    b,h = 2*R(r,2,9), R(r,3,12)
    return ("ما مساحة مثلث قاعدته %d سم وارتفاعه %d سم؟" % (b,h), "%d سم²" % (b*h//2), ["%d سم²" % (b*h), "%d سم²" % (b+h), "%d سم²" % (b*h//4)], "المساحة = ½ × القاعدة × الارتفاع = ½ × %d × %d = %d." % (b,h,b*h//2))
def c5_m1(r):
    a,b,c = _tri(r)
    return ("في مثلث قائم الزاوية طول وتره %d سم وأحد ضلعيه القائمين %d سم. ما طول الضلع القائم الآخر؟" % (c,a), "%d سم" % b, ["%d سم" % (c-a), "%d سم" % (c+a), "%d سم" % (c*c-a*a)], "b² = %d² − %d² = %d ومنه b = %d." % (c,a,b*b,b))
def c5_m2(r):
    a,b,c = _tri(r,True); isr = lambda x,y,z: x*x+y*y==z*z
    ws = ["%d، %d، %d" % t for t in [(a,b,c+1),(a,b+1,c),(a+1,b,c+2)] if not isr(*t)]
    return ("أي مجموعة أطوال تمثل أضلاع مثلث قائم الزاوية؟", "%d، %d، %d" % (a,b,c), ws, "%d² + %d² = %d = %d²." % (a,b,a*a+b*b,c))
def c5_m3(r):
    k,h = R(r,2,6),R(r,2,10)
    return ("ما حجم أسطوانة نصف قطر قاعدتها %d سم وارتفاعها %d سم؟ (بدلالة π)" % (k,h), "%dπ سم³" % (k*k*h), ["%dπ سم³" % (2*k*h), "%dπ سم³" % (k*h), "%dπ سم³" % (2*k*k*h)], "V = πr²h = π × %d² × %d = %dπ." % (k,h,k*k*h))
def c5_m4(r):
    k = R(r,2,10); v = Fraction(314,100)*k*k
    return ("ما مساحة دائرة نصف قطرها %d سم؟ (π ≈ 3.14)" % k, "%s سم²" % num(v), ["%s سم²" % num(Fraction(314,100)*2*k), "%s سم²" % num(Fraction(314,100)*k), "%s سم²" % num(2*v)], "المساحة = 3.14 × %d² = %s." % (k,num(v)))
def c5_m5(r):
    b,h,L = 2*R(r,1,5),R(r,2,8),R(r,3,12); v = b*h*L//2
    return ("ما حجم منشور ثلاثي قاعدته مثلث قاعدته %d سم وارتفاعه %d سم، وطول المنشور %d سم؟" % (b,h,L), "%d سم³" % v, ["%d سم³" % (b*h*L), "%d سم³" % (b*h//2+L), "%d سم³" % (v//2)], "الحجم = مساحة القاعدة × الطول = ½ × %d × %d × %d = %d." % (b,h,L,v))
def c5_h1(r):
    a,b,c = _tri(r,True); x1,y1 = R(r,0,4),R(r,0,4)
    return ("ما المسافة بين النقطتين (%d, %d) و (%d, %d)؟" % (x1,y1,x1+a,y1+b), "%d" % c, ["%d" % (a+b), "%d" % (c+1), "%d" % (a*b)], "d² = %d² + %d² = %d ومنه d = %d." % (a,b,c*c,c))
def c5_h2(r):
    a,h,c = r.choice([(3,4,5),(5,12,13),(6,8,10),(12,16,20),(9,12,15)])
    return ("مثلث متطابق الضلعين طول كل من ضلعيه المتساويين %d سم وقاعدته %d سم. ما ارتفاعه؟" % (c,2*a), "%d سم" % h, ["%d سم" % (c-a), "%d سم" % (c+a), "%d سم" % (c*c-a*a)],
            "الارتفاع ينصّف القاعدة: h² = %d² − %d² = %d ومنه h = %d." % (c,a,h*h,h))
def c5_h3(r):
    a,b,c = r.choice([(5,12,13),(6,8,10),(9,12,15),(8,15,17),(12,16,20)])
    return ("سلّم طوله %d م يستند إلى حائط رأسي وقدمه تبعد %d م عن الحائط. ما ارتفاع النقطة التي يلامس عندها السلّم الحائط؟" % (c,a), "%d م" % b, ["%d م" % (c-a), "%d م" % (c+a), "%d م" % (c*c-a*a)], "h² = %d² − %d² = %d ومنه h = %d." % (c,a,b*b,b))
def c5_h4(r):
    k,h = R(r,2,6),R(r,2,12)
    return ("حجم أسطوانة %dπ سم³ ونصف قطر قاعدتها %d سم. ما ارتفاعها؟" % (k*k*h,k), "%d سم" % h, ["%d سم" % (k*h), "%d سم" % (k*h//2 if (k*h)%2==0 else k*h+1), "%d سم" % (k*k*h//2 if (k*k*h)%2==0 else h+k)], "πr²h = %dπ ومنه %d h = %d فنجد h = %d." % (k*k*h,k*k,k*k*h,h))
def c5_h5(r):
    w,l = 2*R(r,2,6),R(r,4,12); s = Fraction(w*w,8)
    return ("شكل مكوّن من مستطيل عرضه %d سم وطوله %d سم، ويُلحق بأحد عرضيه نصف دائرة قطرها %d سم. ما مساحة الشكل؟" % (w,l,w), "%d + %sπ سم²" % (w*l,num(s)), ["%d + %sπ سم²" % (w*l,num(Fraction(w*w,4))), "%d + %sπ سم²" % (w*l,num(Fraction(w*w,2))), "%d + %dπ سم²" % (w*l,w)],
            "نصف الدائرة: ½ × π × (%d)² = %sπ، ومساحة المستطيل %d." % (w//2,num(s),w*l))
G5 = {"E":[c5_e1,c5_e2,c5_e3,c5_e4,c5_e5], "M":[c5_m1,c5_m2,c5_m3,c5_m4,c5_m5], "H":[c5_h1,c5_h2,c5_h3,c5_h4,c5_h5]}

# ======================= 06  الإحصاء والاحتمال =======================
def _lst(r, n, lo=1, hi=20): return [R(r,lo,hi) for _ in range(n)]
def _ar(l): return "، ".join(map(str,l))
def c6_e1(r):
    l = _lst(r,5)
    if sum(l)%5: raise ValueError
    mu = sum(l)//5
    return ("ما الوسط الحسابي للأعداد: %s؟" % _ar(l), str(mu), [str(sum(l)), str(mu+1), str(mu-1)], "المجموع %d ÷ 5 = %d." % (sum(l),mu))
def c6_e2(r):
    l = _lst(r,5,1,30); s = sorted(l)
    return ("ما وسيط الأعداد: %s؟" % _ar(l), str(s[2]), [str(l[2]), str(s[1]), str(round(sum(l)/5))], "الترتيب التصاعدي: %s، والوسيط هو الأوسط: %d." % (_ar(s),s[2]))
def c6_e3(r):
    m = R(r,1,15); o = r.sample([x for x in range(1,16) if x != m],3); l = [m,m,m]+o; r.shuffle(l)
    return ("ما منوال الأعداد: %s؟" % _ar(l), str(m), [str(o[0]), str(o[1]), str(max(l))] if max(l) != m else [str(o[0]),str(o[1]),str(o[2])], "المنوال هو القيمة الأكثر تكرارًا، وهي %d (تكررت 3 مرات)." % m)
def c6_e4(r):
    l = _lst(r,6,2,40); rg = max(l)-min(l)
    return ("ما مدى الأعداد: %s؟" % _ar(l), str(rg), [str(max(l)), str(max(l)+min(l)), str(rg+1)], "المدى = أكبر قيمة − أصغر قيمة = %d − %d = %d." % (max(l),min(l),rg))
def c6_e5(r):
    a,b = R(r,1,9),R(r,1,9); n = a+b
    return ("في كيس %d كرات حمراء و%d كرات زرقاء. ما احتمال سحب كرة حمراء عشوائيًا؟" % (a,b), fr(a,n), [fr(b,n), fr(a,b), fr(1,n)], "الاحتمال = عدد الحالات المرغوبة ÷ جميع الحالات = %d/%d." % (a,n))
def c6_m1(r):
    n, mu = R(r,5,40), R(r,40,95); S = n*mu
    return ("مجموع درجات %d طالبًا في اختبار يساوي %d. ما متوسط الدرجات؟" % (n,S), str(mu), [str(S-n), str(mu+n), str(S//2)], "المتوسط = %d ÷ %d = %d." % (S,n,mu))
def c6_m2(r):
    l = _lst(r,6,1,40); s = sorted(l); md = Fraction(s[2]+s[3],2)
    return ("ما وسيط الأعداد: %s؟" % _ar(l), num(md), [str(s[2]), str(s[3]), num(Fraction(sum(l),6))], "الترتيب: %s، الوسيط = متوسط العددين الأوسطين %d و%d = %s." % (_ar(s),s[2],s[3],num(md)))
def c6_m3(r):
    l = _lst(r,4,5,30); m = R(r,10,25); x = 5*m-sum(l)
    if x < 1: raise ValueError
    return ("متوسط خمسة أعداد يساوي %d، وأربعة منها هي %s. ما العدد الخامس؟" % (m,_ar(l)), str(x), [str(m), str(5*m), str(x+m)], "المجموع الكلي = 5 × %d = %d، فالعدد الخامس = %d − %d = %d." % (m,5*m,5*m,sum(l),x))
def c6_m4(r):
    a,b = R(r,1,9),R(r,1,9); n = a+b
    return ("في كيس %d كرات حمراء و%d كرات زرقاء. ما احتمال ألا تكون الكرة المسحوبة حمراء؟" % (a,b), fr(b,n), [fr(a,n), "1", fr(b,a)], "احتمال الحدث المتمم = 1 − %s = %s." % (fr(a,n),fr(b,n)))
def c6_m5(r):
    q = r.choice([2,3,4,5,6,10]); p = R(r,1,q-1); n = q*R(r,5,20)
    return ("احتمال نجاح تجربة %s. إذا أُجريت التجربة %d مرة فكم مرة يُتوقع نجاحها؟" % (fr(p,q),n), str(n*p//q), [str(n), str(n//q), str(n*p)], "العدد المتوقع = الاحتمال × عدد المحاولات = %s × %d = %d." % (fr(p,q),n,n*p//q))
def c6_h1(r):
    mu1, mu2 = R(r,10,30), R(r,10,30); x = 6*mu2-5*mu1
    if mu1 == mu2 or x < 1: raise ValueError
    return ("متوسط خمسة أعداد %d. عند إضافة عدد سادس صار المتوسط %d. ما العدد المضاف؟" % (mu1,mu2), str(x), [str(mu2), str(5*mu2-6*mu1) if 5*mu2-6*mu1 > 0 else str(x+5), str(6*mu2)], "المجموع الجديد 6 × %d = %d والقديم 5 × %d = %d، والفرق %d." % (mu2,6*mu2,mu1,5*mu1,x))
def c6_h2(r):
    ways = {2:1,3:2,4:3,5:4,6:5,7:6,8:5,9:4,10:3,11:2,12:1}; s = R(r,2,12); w = ways[s]
    return ("يُرمى حجرا نرد متزنان معًا. ما احتمال أن يكون مجموع العددين الظاهرين %d؟" % s, fr(w,36), [fr(w+1,36), fr(1,36) if w != 1 else fr(2,36), fr(1,s)], "الحالات الممكنة 36، وعدد الحالات التي مجموعها %d هو %d، فالاحتمال %s." % (s,w,fr(w,36)))
def c6_h3(r):
    vs = [R(r,1,3)+i*R(r,1,2) for i in range(1)]
    base = R(r,1,4); vs = [base,base+1,base+2,base+3]; fq = [R(r,1,6) for _ in vs]; n = sum(fq); T = sum(v*f for v,f in zip(vs,fq))
    m = Fraction(T,n)
    if Fraction(m).denominator not in (1,2,4,5,10,20,25): raise ValueError
    return ("جدول تكراري: القيم %s وتكراراتها %s على الترتيب. ما الوسط الحسابي؟" % (_ar(vs),_ar(fq)), num(m), [num(Fraction(sum(vs),4)), str(T), num(Fraction(n,4))],
            "مجموع (القيمة × التكرار) = %d، ومجموع التكرارات = %d، والوسط = %s." % (T,n,num(m)))
def c6_h4(r):
    a,b = R(r,2,7),R(r,1,6); n = a+b
    return ("في كيس %d كرات حمراء و%d كرات زرقاء. سُحبت كرتان بالتتابع دون إرجاع. ما احتمال أن تكونا حمراوين؟" % (a,b), fr(a*(a-1),n*(n-1)), [fr(a*a,n*n), fr(a,n), fr((a-1),n)], "الاحتمال = %d/%d × %d/%d = %s." % (a,n,a-1,n-1,fr(a*(a-1),n*(n-1))))
def c6_h5(r):
    n = r.choice([3,4]); k = R(r,0,n); w = math.comb(n,k)
    return ("تُرمى قطعة نقد متزنة %d مرات. ما احتمال ظهور الصورة %d %s بالضبط؟" % (n,k,"مرة" if k != 0 else "مرات"), fr(w,2**n), [fr(w+1,2**n), fr(1,2**n) if w != 1 else fr(2,2**n), fr(k,n) if k else "1"], "عدد الحالات الكلية %d، وعدد الحالات المناسبة %d، فالاحتمال %s." % (2**n,w,fr(w,2**n)))
G6 = {"E":[c6_e1,c6_e2,c6_e3,c6_e4,c6_e5], "M":[c6_m1,c6_m2,c6_m3,c6_m4,c6_m5], "H":[c6_h1,c6_h2,c6_h3,c6_h4,c6_h5]}

# ======================= أسئلة تعتمد على أشكال (رسوم SVG في figures/) =======================
def f1_e(r):
    n = R(r,3,8)
    return (fig(FG.fig_sqgrid(n), "مربع مقسم إلى %d × %d مربعًا صغيرًا" % (n,n), "المربع الظاهر في الشكل مقسّم إلى مربعات صغيرة متطابقة. ما قيمة الجذر التربيعي لعدد المربعات الصغيرة؟"), str(n), [str(n*n), str(2*n), str(n+1)], "عدد المربعات %d × %d = %d، وجذره التربيعي %d." % (n,n,n*n,n))
def f1_m(r):
    n = R(r,3,8)
    return (fig(FG.fig_sqgrid(n), "مربع مقسم إلى %d × %d مربعًا صغيرًا" % (n,n), "يتكوّن الشكل من صفوف وأعمدة متساوية العدد. ما عدد المربعات الصغيرة كاملةً؟"), str(n*n), [str(2*n), str(n*n+n), str(n*n-1)], "العدد = %d × %d = %d²  = %d." % (n,n,n,n*n))
def f2_e(r):
    k, op = R(r,-4,6), r.choice([">","≥","<","≤"]); flip = {">":"<","≥":"≤","<":">","≤":"≥"}; swap = {">":"≥","≥":">","<":"≤","≤":"<"}
    return (fig(FG.fig_numberline(k,op), "خط أعداد يمثل المتباينة x %s %s" % (op,neg(k)), "أي متباينة يمثلها خط الأعداد في الشكل؟"), "x %s %s" % (op,neg(k)),
            ["x %s %s" % (flip[op],neg(k)), "x %s %s" % (swap[op],neg(k)), "x %s %s" % (flip[swap[op]],neg(k))],
            "الدائرة %s تعني أن العدد %s، والسهم يتجه %s." % ("المفتوحة" if op in "<>" else "المغلقة", "غير مشمول" if op in "<>" else "مشمول", "لليمين" if op in ">≥" else "لليسار"))
def f2_m(r):
    k = R(r,-4,6); op = r.choice([">","≥","<","≤"]); big = op in ">≥"
    v = (k+1 if op == ">" else k) if big else (k-1 if op == "<" else k)
    return (fig(FG.fig_numberline(k,op), "خط أعداد يمثل المتباينة x %s %s" % (op,neg(k)), "ما %s عدد صحيح يحقق المتباينة الممثلة في الشكل؟" % ("أصغر" if big else "أكبر")), neg(v),
            [neg(v+1 if big else v-1), neg(k if op in "<>" else (k+1 if big else k-1)), neg(v-1 if big else v+1)], "نقرأ المتباينة x %s %s فنجد أن %s عدد صحيح فيها هو %s." % (op,neg(k),"أصغر" if big else "أكبر",neg(v)))
def f3_e(r):
    a,b = R(r,1,6),R(r,1,6)
    return (fig(FG.fig_area(a,b), "مستطيل أبعاده x + %d و x + %d مقسم إلى أربعة أجزاء" % (a,b), "الشكل يمثّل مستطيلًا طوله x + %d وعرضه x + %d. ما مساحته الكلية؟" % (a,b)), qd(1,a+b,a*b), [qd(1,a*b,a+b), qd(1,0,a*b), qd(1,a+b,0)], "نجمع مساحات الأجزاء الأربعة: x² + %s + %s + %d." % (cx(a),cx(b),a*b))
def f3_m(r):
    a,b = R(r,2,8),R(r,2,8)
    return (fig(FG.fig_area(a,b), "نموذج المساحة للمقدار (x + %d)(x + %d)" % (a,b), "في نموذج المساحة الظاهر، ما مساحة الجزء الذي لا يحوي x (الجزء البرتقالي)؟"), str(a*b), [str(a+b), str(a*b+a), str(a*b-1)], "مساحته = %d × %d = %d." % (a,b,a*b))
def f3_h(r):
    a,b = R(r,1,7),R(r,2,8)
    if a == b: raise ValueError
    return (fig(FG.fig_area(a,b), "مساحة مستطيل مقسمة إلى أربعة أجزاء", "يمثّل الشكل مساحة المقدار %s. حلّله إلى عوامل." % qd(1,a+b,a*b)), "(x + %d)(x + %d)" % (a,b), ["(x + %d)(x + %d)" % (a*b,a+b), "(x − %d)(x − %d)" % (a,b), "(x + %d)(x + %d)" % (a+b,1)], "أبعاد المستطيل هي العاملان: x + %d و x + %d." % (a,b))
def f4_e(r):
    m,c = r.choice([-3,-2,-1,1,2,3]), R(r,-3,4)
    if c == 0: raise ValueError
    return (fig(FG.fig_line(m,c), "مستقيم على شبكة إحداثيات تقاطعه مع محور y عند %s" % neg(c), "ما المقطع الصادي للمستقيم الظاهر في الشكل؟"), neg(c), [neg(-c), neg(m), neg(c+1)], "المستقيم يقطع محور y عند النقطة (0, %s)." % neg(c))
def f4_m(r):
    m,c = r.choice([-3,-2,-1,1,2,3]), R(r,-3,3)
    return (fig(FG.fig_line(m,c), "مستقيم ميله %s ويمر بنقطتين معلّمتين" % neg(m), "اعتمادًا على النقطتين المعلّمتين، ما ميل المستقيم الظاهر؟"), neg(m), [neg(-m), neg(c), neg(m+1)], "الميل = التغير في y ÷ التغير في x = %s." % neg(m))
def f4_h(r):
    m,c = r.choice([-3,-2,-1,1,2,3]), R(r,-3,3)
    if c == 0: raise ValueError
    return (fig(FG.fig_line(m,c), "مستقيم على شبكة إحداثيات مع نقطتين معلّمتين", "ما معادلة المستقيم الظاهر في الشكل؟"), "y = %s" % lin(m,c), ["y = %s" % lin(m,-c), "y = %s" % lin(-m,c), "y = %s" % lin(c,m) if c != m else "y = %s" % lin(m+1,c)], "الميل %s والمقطع الصادي %s، فالمعادلة y = %s." % (neg(m),neg(c),lin(m,c)))
def f4_h2(r):
    m1,m2 = R(r,1,3),R(r,-3,-1); c1,xs = R(r,-3,3),R(r,1,3); ys = m1*xs+c1; c2 = ys-m2*xs
    if not (-5 <= ys <= 8 and -5 <= c2 <= 8): raise ValueError
    return (fig(FG.fig_two_lines(m1,c1,m2,c2,xs,ys), "مستقيمان متقاطعان عند النقطة المعلّمة بعلامة الاستفهام", "المستقيمان y = %s و y = %s يتقاطعان في النقطة المعلّمة بالشكل. ما إحداثيا هذه النقطة؟" % (lin(m1,c1),lin(m2,c2))), "(%d, %d)" % (xs,ys), ["(%d, %d)" % (ys,xs), "(%s, %d)" % (neg(-xs),ys), "(%d, %d)" % (xs+1,ys)], "نساوي: %s = %s فنجد x = %d ثم y = %d." % (lin(m1,c1),lin(m2,c2),xs,ys))
def f5_e(r):
    a,b,c = _tri(r,True)
    return (fig(FG.fig_tri(a,b,c,"c"), "مثلث قائم الزاوية ضلعاه القائمان %d و %d والوتر مجهول" % (a,b), "ما طول الوتر في المثلث القائم الزاوية الظاهر في الشكل (الأطوال بالسنتيمتر)؟"), str(c), [str(a+b), str(c+1), str(c-1)], "c² = %d² + %d² = %d ومنه c = %d." % (a,b,a*a+b*b,c))
def f5_m(r):
    a,b,c = _tri(r,True); u = r.choice(["a","b"]); known = b if u == "a" else a; miss = a if u == "a" else b
    return (fig(FG.fig_tri(a,b,c,u), "مثلث قائم الزاوية وتره %d وأحد ضلعيه القائمين مجهول" % c, "ما طول الضلع القائم المجهول في المثلث الظاهر في الشكل (الأطوال بالسنتيمتر)؟"), str(miss), [str(c-known), str(c+known), str(c*c-known*known)], "ضلع² = %d² − %d² = %d ومنه الضلع = %d." % (c,known,miss*miss,miss))
def f5_m2(r):
    k = R(r,2,9); show = r.choice(["r","d"]); rr = k
    return (fig(FG.fig_circle(rr,show), "دائرة %s" % ("نصف قطرها %d" % rr if show == "r" else "قطرها %d" % (2*rr)), "ما مساحة الدائرة الظاهرة في الشكل؟ (بدلالة π)"), "%dπ" % (rr*rr), ["%dπ" % (2*rr), "%dπ" % rr, "%dπ" % (rr*rr*2 if show == "r" else 4*rr*rr)], "نصف القطر %d فالمساحة πr² = %dπ." % (rr,rr*rr))
def f5_m3(r):
    k,h = R(r,2,6),R(r,3,12)
    return (fig(FG.fig_cyl(k,h), "أسطوانة نصف قطر قاعدتها %d وارتفاعها %d" % (k,h), "ما حجم الأسطوانة الظاهرة في الشكل؟ (بدلالة π)"), "%dπ" % (k*k*h), ["%dπ" % (2*k*h), "%dπ" % (k*h), "%dπ" % (k*k*h*2)], "V = πr²h = π × %d² × %d = %dπ." % (k,h,k*k*h))
def f5_h(r):
    a,b,c = r.choice([(5,12,13),(6,8,10),(9,12,15),(8,15,17),(12,16,20)])
    return (fig(FG.fig_ladder(a,b,c), "سلم طوله %d يستند إلى حائط وقدمه تبعد %d عن الحائط" % (c,a), "يوضح الشكل سلّمًا يستند إلى حائط رأسي. ما ارتفاع النقطة التي يلامس بها السلّم الحائط؟"), str(b), [str(c-a), str(c+a), str(c*c-a*a)], "الارتفاع² = %d² − %d² = %d فالارتفاع %d." % (c,a,b*b,b))
def f5_h2(r):
    a,h,c = r.choice([(3,4,5),(5,12,13),(6,8,10),(12,16,20),(9,12,15)])
    return (fig(FG.fig_iso(a,h,c), "مثلث متطابق الضلعين طول ضلعه %d وقاعدته %d" % (c,2*a), "ما ارتفاع المثلث المتطابق الضلعين الظاهر في الشكل؟"), str(h), [str(c-a), str(c+a), str(c*c-a*a)], "الارتفاع ينصّف القاعدة: h² = %d² − %d² = %d فـ h = %d." % (c,a,h*h,h))
def f5_h3(r):
    w,l = 2*R(r,2,5),R(r,4,9); s = Fraction(w*w,8)
    return (fig(FG.fig_composite(w,l), "مستطيل عرضه %d وطوله %d يعلوه نصف دائرة" % (w,l), "ما مساحة الشكل المركّب الظاهر (مستطيل ونصف دائرة قطرها العرض)؟"), "%d + %sπ" % (w*l,num(s)), ["%d + %sπ" % (w*l,num(Fraction(w*w,4))), "%d + %sπ" % (w*l,num(Fraction(w*w,2))), "%d + %dπ" % (w*l,w)], "نصف الدائرة: ½ × π × %d² = %sπ، والمستطيل %d." % (w//2,num(s),w*l))
def f6_e(r):
    v = r.sample(range(2,26),4)
    return (fig(FG.fig_bar(v), "مخطط أعمدة بأربعة أعمدة بقيم %s" % _ar(v), "ما قيمة أطول عمود في المخطط الظاهر في الشكل؟"), str(max(v)), [str(min(v)), str(sum(v)), str(max(v)+1)], "أطول عمود ارتفاعه %d." % max(v))
def f6_m(r):
    v = r.sample(range(2,26),4)
    return (fig(FG.fig_bar(v), "مخطط أعمدة بأربعة أعمدة بقيم %s" % _ar(v), "ما مدى القيم الممثلة في المخطط الظاهر في الشكل؟"), str(max(v)-min(v)), [str(max(v)), str(sum(v)), str(max(v)+min(v))], "المدى = %d − %d = %d." % (max(v),min(v),max(v)-min(v)))
def f6_m2(r):
    t = r.choice([20,40,60]); a = r.sample([x for x in range(2,t,2)],2)
    rest = t-sum(a)
    if rest < 2: raise ValueError
    v = a+[rest]; k = R(r,0,2); ang = Fraction(360*v[k],t)
    return (fig(FG.fig_pie(v), "دائرة نسبية بثلاثة قطاعات A و B و C بقيم %s" % _ar(v), "في الدائرة النسبية الظاهرة، ما قياس زاوية القطاع %s بالدرجات؟" % "ABC"[k]), num(ang), [num(Fraction(360,3)), num(ang/2), num(Fraction(v[k]*100,t))], "الزاوية = (%d ÷ %d) × 360° = %s°." % (v[k],t,num(ang)))
def f6_h(r):
    v = r.sample(range(2,26),4); mu = Fraction(sum(v),4)
    return (fig(FG.fig_bar(v), "مخطط أعمدة بأربعة أعمدة بقيم %s" % _ar(v), "ما الوسط الحسابي لقيم الأعمدة في المخطط الظاهر في الشكل؟"), num(mu), [str(sum(v)), num(Fraction(sum(v),3)), str(max(v)-min(v))], "الوسط = %d ÷ 4 = %s." % (sum(v),num(mu)))
def f6_h2(r):
    t = r.choice([20,40,50,100]); a = r.sample(range(2,t//2,2),2); v = a+[t-sum(a)]
    if v[2] < 2: raise ValueError
    k = R(r,0,2); pc = Fraction(100*v[k],t)
    return (fig(FG.fig_pie(v), "دائرة نسبية بثلاثة قطاعات A و B و C بقيم %s" % _ar(v), "ما النسبة المئوية للقطاع %s من المجموع في الدائرة النسبية الظاهرة؟" % "ABC"[k]), num(pc)+"%", [num(Fraction(v[k],1))+"%", num(100-pc)+"%", num(pc/2)+"%"], "النسبة = (%d ÷ %d) × 100 = %s%%." % (v[k],t,num(pc)))
def f6_h3(r):
    v = [R(r,8,15) for _ in range(6)]; m = r.choice(v)
    v += [m,m]; r.shuffle(v)
    return (fig(FG.fig_dots(v), "مخطط نقاط للبيانات %s" % _ar(v), "ما منوال البيانات الممثلة بمخطط النقاط في الشكل؟"), str(max(set(v),key=v.count)), [str(min(v)), str(max(v)), str(sorted(v)[len(v)//2]+0 if sorted(v)[len(v)//2] != max(set(v),key=v.count) else min(v)+1)], "المنوال هو القيمة الأكثر نقاطًا فوقها.")
G1["E"].append(f1_e); G1["M"].append(f1_m)
G2["E"].append(f2_e); G2["M"].append(f2_m); G2["M"].append(f2_e)
G3["E"].append(f3_e); G3["M"].append(f3_m); G3["H"].append(f3_h)
G4["E"] += [f4_e]; G4["M"] += [f4_m]; G4["H"] += [f4_h, f4_h2]
G5["E"] += [f5_e]; G5["M"] += [f5_m, f5_m2, f5_m3]; G5["H"] += [f5_h, f5_h2, f5_h3]
G6["E"] += [f6_e]; G6["M"] += [f6_m, f6_m2]; G6["H"] += [f6_h, f6_h2, f6_h3]

BANKS = {"om-m9-01":G1, "om-m9-02":G2, "om-m9-03":G3, "om-m9-04":G4, "om-m9-05":G5, "om-m9-06":G6}
