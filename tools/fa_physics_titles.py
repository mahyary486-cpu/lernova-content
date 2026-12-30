# Persian titles for the Iran grade 11 physics lessons of chapters 2 to 4.
import glob, html, json
T = {
    "Current, resistance and Ohm's law": 'جریان، مقاومت و قانون اهم',
    'Series and parallel circuits': 'مدارهای متوالی و موازی',
    'Electric power, EMF and internal resistance': 'توان الکتریکی و نیروی محرکه',
    'Magnetic field and its sources': 'میدان مغناطیسی و منبع‌های آن',
    'Force on a moving charge and on a current-carrying wire': 'نیروی مغناطیسی بر بار متحرک و سیم حامل جریان',
    'Magnetic materials': 'مواد مغناطیسی',
    "Magnetic flux and Faraday's law": 'شار مغناطیسی و قانون فاراده',
    "Lenz's law and motional emf": 'قانون لنز و نیروی محرکه‌ی حرکتی',
    'Alternating current and transformers': 'جریان متناوب و ترانسفورماتور',
}
changed = 0

def rewrite(path, pairs):
    global changed
    old = open(path, encoding='utf-8').read()
    new = old
    for a, b in pairs:
        new = new.replace(a, b)
    if new != old:
        open(path, 'w', encoding='utf-8').write(new); changed += 1

index = json.load(open('index.json', encoding='utf-8'))
n = 0
for g in index['grades']:
    if g.get('country') == 'IR' and g['grade'] == 11 and g['subject'] == 'Physics':
        for c in g['chapters']:
            for l in c['lessons']:
                if l['title'] in T:
                    l['title'] = T[l['title']]; n += 1
if n:
    json.dump(index, open('index.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    changed += 1

for ch in (2, 3, 4):
    path = f'summaries/ir11p-ch{ch}.json'
    s = json.load(open(path, encoding='utf-8'))
    if any(k in T for k in s):
        json.dump({T.get(k, k): v for k, v in s.items()}, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        changed += 1
    for p in glob.glob(f'details/ir11p-ch{ch}-l*.md') + [f'banks/ir11p-ch{ch}.txt']:
        rewrite(p, [('~' + a + ']]', '~' + b + ']]') for a, b in T.items()])
    for p in glob.glob(f'figures/ir-card-11p-{ch}-*.svg'):
        rewrite(p, [('>' + html.escape(a) + '<', '>' + b + '<') for a, b in T.items()])

if changed:
    v = json.load(open('version.json'))
    v['version'] += 1
    json.dump(v, open('version.json', 'w'), indent=2)
print('OK', changed)
