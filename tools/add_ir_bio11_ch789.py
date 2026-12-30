import json
N={"7": ["تولیدمثل", ["دستگاه تولیدمثل در مرد", "دستگاه تولیدمثل در زن", "رشد و نمو جنین", "تولیدمثل در جانوران"]], "8": ["تولیدمثل نهان‌دانگان", ["تولیدمثل غیرجنسی", "تولیدمثل جنسی", "از یاخته‌ی تخم تا گیاه"]], "9": ["پاسخ گیاهان به محرک‌ها", ["تنظیم‌کننده‌های رشد", "پاسخ به محیط"]]}
d=json.load(open('index.json',encoding='utf-8'))
g=next((g for g in d['grades'] if g.get('country')=='IR' and g['grade']==11 and g['subject']=='Biology'),None)
if g is None:
    g={'grade':11,'subject':'Biology','country':'IR','chapters':[]};d['grades'].append(g)
added=False
for n,(title,L) in N.items():
    cid='ir11b-ch'+n
    if not any(c['id']==cid for c in g['chapters']):
        g['chapters'].append({'id':cid,'title':title,'lessons':[{'id':cid+'-l'+str(i+1),'title':t} for i,t in enumerate(L)]});added=True
if added:
    json.dump(d,open('index.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    v=json.load(open('version.json'));v['version']+=1
    json.dump(v,open('version.json','w'),indent=2)
print('OK')
