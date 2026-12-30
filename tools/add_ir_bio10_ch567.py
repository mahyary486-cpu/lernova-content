import json,sys
N={"5": ["تنظیم اسمزی و دفع مواد زائد", ["هم‌ایستایی و کلیه‌ها", "تشکیل ادرار و تخلیه‌ی آن", "تنوع دفع و تنظیم اسمزی در جانداران"]], "6": ["از یاخته تا گیاه", ["ویژگی‌های یاخته‌ی گیاهی", "سامانه‌ی بافتی", "ساختار گیاهان"]], "7": ["جذب و انتقال مواد در گیاهان", ["تغذیه‌ی گیاهی", "جانداران مؤثر در تغذیه‌ی گیاهی", "انتقال مواد در گیاهان"]]}
d=json.load(open('index.json',encoding='utf-8'))
g=next((g for g in d['grades'] if g.get('country')=='IR' and g['grade']==10 and g['subject']=='Biology'),None)
if g is None or not any(c['id']=='ir10b-ch4' for c in g['chapters']): sys.exit('ERROR: run chapter 4 first')
added=False
for n,(title,L) in N.items():
    cid='ir10b-ch'+n
    if not any(c['id']==cid for c in g['chapters']):
        g['chapters'].append({'id':cid,'title':title,'lessons':[{'id':cid+'-l'+str(i+1),'title':t} for i,t in enumerate(L)]});added=True
if added:
    json.dump(d,open('index.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    v=json.load(open('version.json'));v['version']+=1
    json.dump(v,open('version.json','w'),indent=2)
print('OK')
