import json
N={"1": ["تنظیم عصبی", ["یاخته‌های بافت عصبی", "ساختار دستگاه عصبی"]], "2": ["حواس", ["گیرنده‌های حسی", "حواس ویژه", "گیرنده‌های حسی جانوران"]], "3": ["دستگاه حرکتی", ["استخوان‌ها و اسکلت", "ماهیچه و حرکت"]]}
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
