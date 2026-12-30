import json
N={"1": ["مولکول‌های اطلاعاتی", ["نوکلئیک اسیدها", "همانندسازی دنا", "پروتئین‌ها"]], "2": ["جریان اطلاعات در یاخته", ["رونویسی", "ترجمه و سرنوشت پروتئین", "تنظیم بیان ژن"]], "3": ["انتقال اطلاعات در نسل‌ها", ["مفاهیم پایه‌ی وراثت", "انواع صفات"]], "4": ["تغییر در اطلاعات وراثتی", ["جهش", "تغییر در جمعیت‌ها", "تغییر در گونه‌ها"]]}
d=json.load(open('index.json',encoding='utf-8'))
g=next((g for g in d['grades'] if g.get('country')=='IR' and g['grade']==12 and g['subject']=='Biology'),None)
if g is None:
    g={'grade':12,'subject':'Biology','country':'IR','chapters':[]};d['grades'].append(g)
added=False
for n,(title,L) in N.items():
    cid='ir12b-ch'+n
    if not any(c['id']==cid for c in g['chapters']):
        g['chapters'].append({'id':cid,'title':title,'lessons':[{'id':cid+'-l'+str(i+1),'title':t} for i,t in enumerate(L)]});added=True
if added:
    json.dump(d,open('index.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    v=json.load(open('version.json'));v['version']+=1
    json.dump(v,open('version.json','w'),indent=2)
print('OK')
