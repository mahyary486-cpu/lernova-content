# One formula card or diagram per Iran lesson that has none; linked to the lesson and its questions.
import json, os, re, html
D = """9m1.1 A ⊆ B;تعداد زیرمجموعه‌ها: 2ⁿ
9m1.2 A = B ⇔ A ⊆ B , B ⊆ A
9m1.3 A ∪ B;A ∩ B;n(A∪B) = n(A) + n(B) − n(A∩B)
9m1.4 A′ = U − A;A ∪ A′ = U;A ∩ A′ = ∅
9m1.5 ℕ = {1, 2, 3, …};{1, 2, 3}
9m2.1 a / b , b ≠ 0
9m2.2 √2 , π ∉ ℚ;ℝ = ℚ ∪ ℚ′
9m2.3 |a| = a (a ≥ 0);|a| = −a (a < 0);√(a²) = |a|
9m2.4 √(ab) = √a × √b;√(a/b) = √a / √b
9m2.5 √2 ≈ 1.41;π ≈ 3.14
9m3.1 >فرض;استدلال;نتیجه
9m3.2 >فرض;دلیل‌ها;حکم
9m3.3 ض ض ض;ض ز ض;ز ض ز;وتر و یک ضلع
9m3.4 زاویه‌های متبادل برابرند;زاویه‌های متناظر برابرند;زاویه‌های هم‌طرف: 180°
9m4.1 aᵐ × aⁿ = aᵐ⁺ⁿ;a⁻ⁿ = 1 / aⁿ;a⁰ = 1
9m4.2 a × 10ⁿ , 1 ≤ a < 10
9m4.3 x² = a ⇒ x = ±√a
9m4.4 ∛8 = 2;(ⁿ√a)ⁿ = a
9m5.1 3x² + 2x − 5
9m5.2 (a+b)² = a² + 2ab + b²;(a−b)² = a² − 2ab + b²;(a+b)(a−b) = a² − b²
9m5.3 ab + ac = a(b + c);x² + (a+b)x + ab = (x+a)(x+b)
9m5.4 P = Q × D + R
9m6.1 A(x , y);M = ((x₁+x₂)/2 , (y₁+y₂)/2)
9m6.2 y = ax + b;a = (y₂−y₁)/(x₂−x₁)
9m6.3 ax + by = c;dx + ey = f
9m6.4 >مسئله;تعریف مجهول;معادله;حل;بررسی
9m7.1 (x² − 1)/(x − 1) = x + 1 , x ≠ 1
9m7.2 a/b + c/d = (ad + bc)/bd;a/b ÷ c/d = ad/bc
9m7.3 a/b = c/d ⇒ ad = bc
9m8.1 کره: 4πr²;استوانه: 2πrh + 2πr²
9m8.2 کره: 4πr³/3;استوانه: πr²h;مخروط: πr²h/3
9m8.3 برش کره: دایره;برش موازی قاعده‌ی استوانه: دایره
9m8.4 مستطیل ← استوانه;مثلث قائم‌الزاویه ← مخروط;نیم‌دایره ← کره
10m1.1 ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ;[a , b] , (a , b)
10m1.2 n(A∪B) = n(A) + n(B) − n(A∩B)
10m1.3 a₁ , a₂ , a₃ , … , aₙ
10m1.4 aₙ = a₁ + (n−1)d
10m1.5 aₙ = a₁ × rⁿ⁻¹
10m2.1 sin θ = مقابل / وتر;cos θ = مجاور / وتر;tan θ = sin θ / cos θ
10m2.2 (cos θ , sin θ);−1 ≤ sin θ ≤ 1
10m2.3 sin²θ + cos²θ = 1;1 + tan²θ = 1/cos²θ
10m2.4 S = ½ ab sin C;m = tan θ
10m3.1 ⁿ√(aⁿ) = |a| (n زوج)
10m3.2 a^(m/n) = ⁿ√(aᵐ)
10m3.3 a³ − b³ = (a−b)(a² + ab + b²);a³ + b³ = (a+b)(a² − ab + b²)
10m3.4 a/b × c/d = ac/bd
10m4.1 ax² + bx + c = 0;(x − p)² = q
10m4.2 Δ = b² − 4ac;x = (−b ± √Δ) / 2a
10m4.3 >دامنه;حذف مخرج یا رادیکال;حل;بررسی جواب
10m4.4 |x| < a ⇔ −a < x < a;>ریشه‌ها;جدول علامت;مجموعه‌جواب
10m5.1 >x;f;y = f(x)
10m5.2 D = {x};R = {f(x)}
10m5.3 |x| = x (x ≥ 0);|x| = −x (x < 0)
10m6.1 اصل جمع: m + n;اصل ضرب: m × n
10m6.2 n! = n×(n−1)×…×1;P(n,r) = n!/(n−r)!
10m6.3 C(n,r) = n! / (r!(n−r)!)
10m7.1 A ⊆ S;P(A) = n(A)/n(S)
10m7.2 P(A′) = 1 − P(A);P(A∪B) = P(A) + P(B) − P(A∩B)
10m7.3 x̄ = Σx / n;σ² = Σ(x − x̄)² / n
10p1.1 >مشاهده;مدل‌سازی;پیش‌بینی;آزمایش
10p1.2 طول: m;جرم: kg;زمان: s
10p1.3 a × 10ⁿ , 1 ≤ a < 10
10p2.1 جامد;مایع;گاز;هم‌چسبی و دگرچسبی
10p2.2 P = F/A;P = P₀ + ρgh
10p2.3 Fb = ρ V g
10p3.1 W = F d cos θ;K = ½mv²;Wt = ΔK
10p3.2 U = mgh;E = K + U
10p3.3 P = W/t;بازده = (خروجی / ورودی) × 100
10p4.1 T(K) = θ(°C) + 273.15;F = 1.8θ + 32
10p4.2 Q = m c Δθ;Q = m L
10p4.3 رسانش;همرفت;تابش;ΔL = α L Δθ
10p5.1 ΔU = Q + W
10p5.2 η = |W| / Q(H);Q(H) = |W| + |Q(C)|
11m1.1 y = a(x−h)² + k;S(h , k)
11m1.2 x = −b / 2a
11m1.3 y = f(x−h) + k;y = −f(x)
11m2.1 Sₙ = n(a₁ + aₙ)/2;Sₙ = a₁(1−rⁿ)/(1−r)
11m2.2 Δ = b² − 4ac;x₁ + x₂ = −b/a;x₁x₂ = c/a
11m2.3 x = −b/2a;y = −Δ/4a
11m2.4 >ریشه‌ها;جدول علامت;مجموعه‌جواب
11m2.5 >دامنه;حذف مخرج یا رادیکال;حل;بررسی جواب
11m3.1 >x;f;y = f(x)
11m3.2 |x|;n ≤ x < n+1 ⇒ [x] = n
11m3.3 (f+g)(x) = f(x) + g(x);(f∘g)(x) = f(g(x))
11m3.4 f(a) = f(b) ⇒ a = b;f⁻¹(f(x)) = x
11m3.5 f(x−h) + k;a f(x);f(bx)
11m4.1 π rad = 180°;l = rθ
11m4.2 sin²x + cos²x = 1;sin(π−x) = sin x;cos(π−x) = −cos x
11m4.3 −1 ≤ sin x ≤ 1;T = 2π
11m4.4 sin(a±b) = sin a cos b ± cos a sin b;cos(a±b) = cos a cos b ∓ sin a sin b;sin 2a = 2 sin a cos a
11m4.5 sin x = sin a ⇒ x = 2kπ+a , 2kπ+π−a;cos x = cos a ⇒ x = 2kπ ± a
11m5.1 a^(m/n) = ⁿ√(aᵐ)
11m5.2 y = aˣ , a > 0 , a ≠ 1
11m5.3 log(ab) = log a + log b;log(a/b) = log a − log b;log aⁿ = n log a
11m5.4 y = logₐx , x > 0
11m5.5 aˣ = b ⇔ x = logₐb
11m6.1 lim f(x) (x→a⁻);lim f(x) (x→a⁺)
11m6.2 lim (f±g) = lim f ± lim g;0/0 ← تجزیه یا گویا کردن
11m6.3 lim 1/x = 0 (x→∞);lim 1/x = +∞ (x→0⁺)
11m6.4 x = a : قائم;y = L : افقی
11m6.5 lim f(x) = f(a)
11m7.1 Δy/Δx = (f(b) − f(a))/(b − a)
11m7.2 f′(a) = lim (f(a+h) − f(a))/h;y − f(a) = f′(a)(x − a)
11m7.3 (xⁿ)′ = n xⁿ⁻¹
11m7.4 (fg)′ = f′g + fg′;(f/g)′ = (f′g − fg′)/g²;(f(g))′ = f′(g) g′
11m7.5 f′ > 0 : صعودی;f′ < 0 : نزولی;f′ = 0 : نقطه‌ی بحرانی
11m8.1 زاویه‌ی مرکزی = کمان;زاویه‌ی محاطی = نصف کمان
11m8.2 مماس بر شعاع عمود است;زاویه‌ی ظلی = نصف کمان
11m8.3 دو وتر: نصف مجموع دو کمان;دو قاطع: نصف تفاضل دو کمان
11m8.4 PA × PB = PC × PD;PT² = PA × PB
11m8.5 l = rθ;S = ½r²θ
11m9.1 بازتاب: حفظ طول;انتقال: حفظ طول و جهت
11m9.2 مرکز دوران;زاویه‌ی دوران;حفظ طول و زاویه
11m9.3 دو بازتاب موازی = انتقال;دو بازتاب متقاطع = دوران
11m9.4 OA′ = k × OA;S′ = k² S
11m9.5 a/a′ = b/b′ = k;S/S′ = k²
11m10.1 a/sin A = b/sin B = c/sin C = 2R
11m10.2 a² = b² + c² − 2bc cos A
11m10.3 S = ½ bc sin A;S = √(p(p−a)(p−b)(p−c))
11m10.4 mₐ² = (2b² + 2c² − a²)/4;BD/DC = AB/AC
11m10.5 >داده‌ها;قانون سینوس یا کسینوس;مجهول
11m11.1 P(A) = n(A)/n(S);P(A∪B) = P(A) + P(B) − P(A∩B)
11m11.2 با جایگذاری: nʳ;بدون جایگذاری: n!/(n−r)!
11m11.3 P(A|B) = P(A∩B)/P(B)
11m11.4 P(A∩B) = P(A) P(B)
11m11.5 P(B) = Σ P(Aᵢ) P(B|Aᵢ);P(Aᵢ|B) = P(Aᵢ)P(B|Aᵢ)/P(B)
11m12.1 کیفی: اسمی و ترتیبی;کمی: گسسته و پیوسته;f / n
11m12.2 میانگین: Σx/n;میانه;مد
11m12.3 R = max − min;σ² = Σ(x − x̄)²/n;σ = √σ²
11m12.4 IQR = Q₃ − Q₁;Q₁ − 1.5 IQR , Q₃ + 1.5 IQR
11m12.5 z = (x − x̄)/σ;CV = σ / x̄
11m13.1 تصادفی ساده;طبقه‌ای;خوشه‌ای;سامانمند
11m13.2 x̄ = Σx/n;SE = σ/√n
11m13.3 μ ± σ : 68%;μ ± 2σ : 95%;μ ± 3σ : 99.7%
11m13.4 x̄ ± z σ/√n
11m13.5 E = z σ/√n;n = (zσ/E)²
11p1.1 F = k |q₁q₂| / r²
11p1.2 E = F/q;E = k|q|/r²
11p1.3 ΔV = ΔU/q
11p2.1 I = q/t;V = IR;R = ρL/A
11p2.2 متوالی: R = R₁ + R₂;موازی: 1/R = 1/R₁ + 1/R₂
11p2.3 P = VI = RI²;V = ε − Ir
11p3.1 آهنربا;سیم حامل جریان;سیملوله: B = μ₀nI
11p3.2 F = |q|vB sin θ;F = BIL sin θ
11p3.3 پارامغناطیس;دیامغناطیس;فرومغناطیس
11p4.1 Φ = BA cos θ;ε = −N ΔΦ/Δt
11p4.2 جریان القایی با تغییر شار مخالفت می‌کند;ε = BLv
11p4.3 I = Iₘ sin(2πt/T);V₂/V₁ = N₂/N₁
11c3.3 >پلیمر;محصول;جمع‌آوری;بازیافت
12m1.1 lim f(x) = L (x→a)
12m1.2 f′(a) = lim (f(a+h) − f(a))/h
12m1.3 (xⁿ)′ = n xⁿ⁻¹;(fg)′ = f′g + fg′
12p1.1 Δx = x₂ − x₁;v = Δx/Δt
12p1.2 v = at + v₀;x = ½at² + v₀t + x₀;v² − v₀² = 2aΔx
12p1.3 v = gt;h = ½gt²
12c3.1 کووالانسی: الماس، گرافیت، سیلیس;مولکولی: یخ، ید
12c3.3 دریای الکترونی;رسانایی و چکش‌خواری;رنگ ترکیب‌های فلزهای واسطه
9s3.1 >کربن دی‌اکسید هوا;گیاه;جانور;تجزیه‌کننده;کربن دی‌اکسید هوا
9s3.5 >نفت;پلیمر;پلاستیک;مصرف;بازیافت
9s5.1 متوازن: برآیند صفر;نامتوازن: تغییر حرکت
9s5.2 برآیند صفر ← بدون تغییر سرعت;F = ma
9s5.3 کنش;واکنش: برابر و در خلاف جهت
9s5.4 وزن: W = mg;عمودی سطح;اصطکاک;کشش نخ
9s6.1 >پانگه‌آ;جدا شدن قاره‌ها;جای امروزی
9s6.2 >پشته‌ی میان‌اقیانوسی;خروج مواد مذاب;بستر تازه;دور شدن
9s6.3 دورشونده;نزدیک‌شونده و فرورانش;لغزنده
9s6.4 >فشار بر سنگ;گسل;زمین‌لرزه;سونامی
9s7.1 >مرگ جاندار;دفن در رسوب;سنگ شدن;سنگواره
9s7.2 بدن کامل;قالب;بقایای سخت;رد پا
9s7.3 سن لایه‌ها;محیط گذشته;منابع انرژی
9s8.1 P = F/A
9s8.2 سطح کمتر: فشار بیشتر;P = F/A
9s8.3 P = ρgh;اصل پاسکال: F₁/A₁ = F₂/A₂
9s8.4 فشار هوا;فشارسنج;با ارتفاع کم می‌شود
9s9.1 F₁ × d₁ = F₂ × d₂;اهرم نوع اول، دوم و سوم
9s9.2 قرقره‌ی ثابت: تغییر جهت;قرقره‌ی متحرک: نصف نیرو;سطح شیبدار: طول / ارتفاع
9s9.3 چرخ‌دنده: تغییر سرعت و جهت;چرخ و محور
9s9.4 W = F d;τ = F × d
9s9.5 مزیت مکانیکی = مقاوم / محرک;بازده = خروجی / ورودی × 100
9s10.1 چشم غیرمسلح;تلسکوپ;رصدخانه
9s10.2 >سیاره;منظومه‌ی شمسی;کهکشان راه شیری;عالم
9s10.3 دب اکبر;دب اصغر;ستاره‌ی قطبی: شمال
9s10.4 >خورشید;تیر;ناهید;زمین;مریخ;مشتری;زحل;اورانوس;نپتون
9s10.5 قمر;سیارک;دنباله‌دار;فضاپیما
9s11.1 >فرمانرو;شاخه;رده;راسته;خانواده;سرده;گونه
9s11.2 مهره‌داران;بی‌مهرگان
9s11.3 سازگاری ساختاری;سازگاری رفتاری;استتار
9s12.1 خزه‌ها;سرخس‌ها;بازدانگان;نهان‌دانگان
9s12.2 ریشه: جذب آب;ساقه: انتقال;برگ: غذاسازی
9s12.3 >گل;گرده‌افشانی;لقاح;دانه و میوه
9s12.4 جنسی: دانه;غیرجنسی: قلمه و پیاز;هاگ
9s13.1 اسفنج: بدن سوراخ‌دار;کیسه‌تنان: بازوهای گزنده
9s13.2 پهن;لوله‌ای;حلقوی
9s13.3 شکم‌پایان;دوکفه‌ای‌ها;سرپایان
9s13.4 حشرات;عنکبوتیان;سخت‌پوستان;هزارپایان
9s13.5 ستاره‌ی دریایی;توتیا;خیار دریایی
9s14.1 آبشش;باله;غضروفی و استخوانی
9s14.2 >تخم;نوزاد آبشش‌دار;دگردیسی;بالغ
9s14.3 پوست پولک‌دار;تنفس با شش;تخم پوسته‌دار
9s14.4 پر;کیسه‌ی هوادار;منقار
9s14.5 مو;غده‌ی شیری;شش
9s15.1 >گیاه;گیاه‌خوار;گوشت‌خوار;تجزیه‌کننده
9s15.2 شکار و شکارچی;رقابت;انگلی;همیاری
9s15.3 آلودگی;جنگل‌زدایی;تغییر اقلیم
9s15.4 کاهش مصرف;استفاده‌ی دوباره;بازیافت;مناطق حفاظت‌شده"""

def svg(title, items, flow):
    def box(x, y, w, t, fill):
        size = 14 if len(t) <= 34 else max(9, int(14 * 34 / len(t)))
        return (f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="8" fill="{fill}" stroke="#57606a"/>'
                f'<text x="180" y="{y + 22}" font-size="{size}" fill="#1f2328" text-anchor="middle">{html.escape(t)}</text>')
    out = [box(20, 10, 320, title, '#ffd8d5')]
    y = 46
    for t in items:
        if flow:
            out.append(f'<path d="M180 {y} v11 m-5 -5 l5 5 l5 -5" fill="none" stroke="#0969da" stroke-width="2"/>')
            y += 14
        else:
            y += 8
        out.append(box(30, y, 300, t, '#ddf4ff')); y += 36
    h = y + 10
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="{h}" viewBox="0 0 360 {h}">'
            f'<rect width="360" height="{h}" rx="10" fill="#ffffff"/>' + ''.join(out) + '</svg>')

def words(s):
    return {w[:5] for w in re.findall(r'[\u0600-\u06FF\u200c]{3,}', s)}

index = json.load(open('index.json', encoding='utf-8'))
titles = {l['id']: l['title'] for g in index['grades'] for c in g['chapters'] for l in c['lessons']}
os.makedirs('figures', exist_ok=True)
changed, skipped, chapters = 0, [], {}

def save(path, text):
    global changed
    old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != text:
        open(path, 'w', encoding='utf-8').write(text); changed += 1

for line in D.split('\n'):
    key, rest = line.split(' ', 1)
    g, s, c, l = re.match(r'(\d+)([mpcs])(\d+)\.(\d+)', key).groups()
    lid = f'ir{g}{s}-ch{c}-l{l}'
    detail = f'details/{lid}.md'
    if lid not in titles or not os.path.exists(detail):
        skipped.append(lid); continue
    flow = rest.startswith('>')
    items = [x.lstrip('>') for x in rest.split(';')]
    title, fid = titles[lid], f'ir-card-{g}{s}-{c}-{l}'
    text = open(detail, encoding='utf-8').read()
    if fid not in text and any(m in text for m in ('[[fig:', '\\[', '\\(')):
        continue
    save(f'figures/{fid}.svg', svg(title, items, flow))
    if fid not in text:
        save(detail, text.rstrip('\n') + f'\n\n## نمودار و فرمول\n[[fig:{fid}~{title}]]\n')
    chapters.setdefault(f'ir{g}{s}-ch{c}', []).append((fid, title, words(text + rest), words(title + rest)))

for cid, figs in chapters.items():
    path = f'banks/{cid}.txt'
    if not os.path.exists(path):
        continue
    rows = open(path, encoding='utf-8').read().rstrip('\n').split('\n')
    for i, row in enumerate(rows):
        if row.startswith('#') or '[[fig:' in row or row.count('|') != 6:
            continue
        q = words(row)
        fid, title = max(figs, key=lambda f: len(q & f[2]) + 3 * len(q & f[3]))[:2]
        rows[i] = f'{row} [[fig:{fid}~{title.replace("]", " ")}]]'
    save(path, '\n'.join(rows) + '\n')

if changed:
    v = json.load(open('version.json'))
    v['version'] += 1
    json.dump(v, open('version.json', 'w'), indent=2)
print('OK', changed, 'files; skipped', len(skipped), skipped[:5])
