# Draws one diagram per biology lesson (Iran, grades 10 and 11) and links it to the lesson and its questions.
import json, os, re, html
# kind: F = steps in order, T = one idea with its parts
D = """10-1-1 F زیست‌شناسی امروز;کل‌نگری;نگرش بین‌رشته‌ای;فناوری‌های نوین;اخلاق زیستی
10-1-2 F سطوح سازمان‌یابی حیات;یاخته;بافت;اندام;دستگاه;جاندار;جمعیت;اجتماع;بوم‌سازگان;زیست‌بوم;زیست‌کره
10-1-3 T مولکول‌های زیستی;کربوهیدرات;لیپید;پروتئین;نوکلئیک اسید
10-2-1 F مسیر غذا;دهان;حلق;مری;معده;روده‌ی باریک;روده‌ی بزرگ;راست‌روده
10-2-2 T مسیر جذب مواد;قند و آمینواسید ← خون;چربی ← لنف;آب و یون ← روده‌ی بزرگ
10-2-3 T گوارش در جانداران;پارامسی: کریچه;هیدر: حفره‌ی گوارشی;ملخ و پرنده: لوله‌ی گوارش;گاو: معده‌ی چهاربخشی
10-3-1 F مسیر هوا;بینی;حلق;حنجره;نای;نایژه;نایژک;حبابک
10-3-2 F دم;انقباض دیافراگم;افزایش حجم سینه;کاهش فشار شش;ورود هوا
10-3-3 T تنفس در جانوران;سطح بدن و پوست;نایدیس;آبشش;شش
10-4-1 F شبکه‌ی هادی قلب;گره سینوسی دهلیزی;گره دهلیزی بطنی;رشته‌های دیواره‌ی بطن;انقباض بطن‌ها
10-4-2 F گردش خون در رگ‌ها;قلب;سرخرگ;مویرگ;سیاهرگ;قلب
10-4-3 F انعقاد خون;آسیب رگ;تبدیل پروترومبین به ترومبین;تبدیل فیبرینوژن به فیبرین;لخته
10-4-4 T گردش مواد;حشرات: باز;کرم خاکی: بسته;ماهی: ساده;پستانداران: مضاعف
10-5-1 T بخش‌های کلیه;قشر;بخش مرکزی (هرم‌ها);لگنچه
10-5-2 F تشکیل و دفع ادرار;تراوش;بازجذب;ترشح;میزنای;مثانه;میزراه
10-5-3 T دفع در جانداران;پارامسی: کریچه‌ی انقباضی;کرم خاکی: متانفریدی;حشرات: لوله‌ی مالپیگی;مهره‌داران: کلیه
10-6-1 F دیواره از بیرون به درون;تیغه‌ی میانی;دیواره‌ی نخستین;دیواره‌ی پسین;غشای یاخته
10-6-2 T سامانه‌های بافتی;پوششی;زمینه‌ای;آوندی
10-6-3 T مریستم‌ها;نوک ساقه و ریشه: رشد طولی;کامبیوم آوندساز: رشد قطری;کامبیوم چوب‌پنبه‌ساز: پیراپوست
10-7-1 T آنچه گیاه می‌گیرد;کربن دی‌اکسید از هوا;آب از خاک;نیترات و آمونیوم;فسفات
10-7-2 T همیاران و شیوه‌ها;ریزوبیوم;قارچ‌ریشه‌ای;انگل: سس;حشره‌خوار: توبره‌واش
10-7-3 F مسیر آب;تار کشنده;پوست ریشه;درون‌پوست;آوند چوبی;برگ;تعرق
11-1-1 F پتانسیل عمل;آرامش: منفی ۷۰;ورود سدیم;قله: مثبت ۳۰;خروج پتاسیم;بازگشت به آرامش
11-1-2 F انعکاس;گیرنده;نورون حسی;نخاع;نورون حرکتی;ماهیچه
11-2-1 F احساس;محرک;گیرنده;پیام عصبی;مغز
11-2-2 F مسیر نور;قرنیه;زلالیه;مردمک;عدسی;زجاجیه;شبکیه
11-2-3 T حواس جانوران;ماهی: خط جانبی;مار: فروسرخ;زنبور: فرابنفش;جیرجیرک: صدا با پا
11-3-1 T اسکلت انسان;محوری;جانبی
11-3-2 F انقباض ماهیچه;پیام عصبی;آزاد شدن کلسیم;اتصال میوزین به اکتین;لغزیدن رشته‌ها;کوتاه شدن سارکومر
11-4-1 F ارتباط هورمونی;غده;هورمون;خون;یاخته‌ی هدف;پاسخ
11-4-2 F تنظیم قند خون;قند خون بالا;ترشح انسولین;ورود گلوکز به یاخته;کاهش قند خون
11-5-1 T خط اول دفاع;پوست;مخاط و مژک;اشک و بزاق;اسید معده
11-5-2 T خط دوم دفاع;بیگانه‌خواری;پروتئین‌های دفاعی;التهاب;تب
11-5-3 T دفاع اختصاصی;لنفوسیت B: پادتن;T کمک‌کننده;T کشنده;یاخته‌ی خاطره
11-6-1 F چرخه‌ی یاخته‌ای;G1;S;G2;تقسیم
11-6-2 F رشتمان;پیش‌چهر;پرومتافاز;پس‌چهر;پسین‌چهر;واپسین‌چهر
11-6-3 F کاستمان;یک یاخته‌ی دولاد;کاستمان ۱;دو یاخته;کاستمان ۲;چهار یاخته‌ی تک‌لاد
11-7-1 F مسیر اسپرم;لوله‌ی اسپرم‌ساز;اپیدیدیم;مجرای اسپرم‌بر;میزراه
11-7-2 F چرخه‌ی ماهانه;رشد انبانک;تخمک‌گذاری;جسم زرد;قاعدگی
11-7-3 F رشد آغازین;لقاح;تخم;تقسیم‌ها;بلاستوسیست;جایگزینی
11-7-4 T شیوه‌های تولیدمثل;لقاح بیرونی;لقاح درونی;بکرزایی;نرماده
11-8-1 T تکثیر رویشی;ساقه‌ی زیرزمینی و پیاز;قلمه;پیوند;کشت بافت
11-8-2 F لقاح دوتایی;گرده‌افشانی;رشد لوله‌ی گرده;دو زامه;تخم اصلی و تخم ضمیمه
11-8-3 F از گل تا گیاه;تخم;رویان;دانه;رویش;گیاه تازه
11-9-1 T هورمون‌های گیاهی;اکسین;جیبرلین;سیتوکینین;آبسیزیک اسید;اتیلن
11-9-2 T پاسخ گیاه;نور;گرانش;تماس;طول شب;دفاع"""
FORMULAS = {
    '10-3-2': [r'VC = TV + IRV + ERV'],
    '10-4-1': [r'CO = SV \times HR'],
    '10-5-2': [r'E = F - R + S'],
    '10-7-1': [r'6CO_2 + 6H_2O \rightarrow C_6H_{12}O_6 + 6O_2'],
    '11-1-1': [r'3Na^+_{out} \;/\; 2K^+_{in}'],
    '11-6-3': [r'2n \rightarrow n'],
    '11-8-2': [r'n + n = 2n \qquad n + 2n = 3n'],
}

def svg(kind, title, items):
    def box(x, y, w, t, fill, size=14):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="8" fill="{fill}" stroke="#57606a"/>'
                f'<text x="{x + w / 2}" y="{y + 22}" font-size="{size}" fill="#1f2328" text-anchor="middle">{html.escape(t)}</text>')
    def arrow(y):
        return f'<path d="M180 {y} v10 m-5 -5 l5 5 l5 -5" fill="none" stroke="#0969da" stroke-width="2"/>'
    out = [box(30, 10, 300, title, '#ffd8d5', 15)]
    if kind == 'F':
        y = 44
        for t in items:
            out.append(arrow(y + 2)); y += 16
            out.append(box(70, y, 220, t, '#ddf4ff')); y += 34
    else:
        y = 56
        out.append(f'<path d="M345 27 H330 M345 27 V{y + 44 * (len(items) - 1) + 17}" fill="none" stroke="#0969da" stroke-width="2"/>')
        for t in items:
            out.append(f'<path d="M345 {y + 17} H320" stroke="#0969da" stroke-width="2"/>')
            out.append(box(30, y, 290, t, '#ddf4ff')); y += 44
    h = y + 12
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="360" height="{h}" viewBox="0 0 360 {h}">'
            f'<rect width="360" height="{h}" rx="10" fill="#ffffff"/>' + ''.join(out) + '</svg>')

def words(s):
    return {w[:5] for w in re.findall(r'[\u0600-\u06FF\u200c]{3,}', s)}

os.makedirs('figures', exist_ok=True)
changed = 0

def save(path, text):
    global changed
    old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != text:
        open(path, 'w', encoding='utf-8').write(text); changed += 1

chapters = {}
for line in D.split('\n'):
    key, kind, rest = line.split(' ', 2)
    g, c, l = key.split('-')
    title, *items = rest.split(';')
    detail = f'details/ir{g}b-ch{c}-l{l}.md'
    if not os.path.exists(detail):
        continue
    fid = f'ir-bio{g}-{c}-{l}'
    save(f'figures/{fid}.svg', svg(kind, title, items))
    text = open(detail, encoding='utf-8').read()
    keys = words(text + rest)
    if fid not in text:
        add = f'\n## نمودار\n[[fig:{fid}~{title}]]\n'
        if key in FORMULAS:
            add += '\n## فرمول\n' + ''.join(f'\\[ {f} \\]\n' for f in FORMULAS[key])
        save(detail, text.rstrip('\n') + '\n' + add)
    chapters.setdefault((g, c), []).append((fid, title, keys, words(rest)))

for (g, c), figs in chapters.items():
    path = f'banks/ir{g}b-ch{c}.txt'
    if not os.path.exists(path):
        continue
    rows = open(path, encoding='utf-8').read().rstrip('\n').split('\n')
    for i, row in enumerate(rows):
        if row.startswith('#') or '[[fig:' in row:
            continue
        q = words(row)
        fid, title = max(figs, key=lambda f: len(q & f[2]) + 3 * len(q & f[3]))[:2]
        rows[i] = f'{row} [[fig:{fid}~{title}]]'
    save(path, '\n'.join(rows) + '\n')

if changed:
    v = json.load(open('version.json'))
    v['version'] += 1
    json.dump(v, open('version.json', 'w'), indent=2)
print('OK', changed, 'files')
