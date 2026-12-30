import json,sys
L=["ساختار و عملکرد لوله‌ی گوارش", "جذب مواد و تنظیم فعالیت دستگاه گوارش", "تنوع گوارش در جانداران"]
d=json.load(open('index.json',encoding='utf-8'))
g=next((g for g in d['grades'] if g.get('country')=='IR' and g['grade']==10 and g['subject']=='Biology'),None)
if g is None: sys.exit('ERROR: chapter 1 is not in this repo yet')
if not any(c['id']=='ir10b-ch2' for c in g['chapters']):
    g['chapters'].append({'id':'ir10b-ch2','title':'گوارش و جذب مواد','lessons':[{'id':'ir10b-ch2-l%d'%(i+1),'title':t} for i,t in enumerate(L)]})
    json.dump(d,open('index.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    v=json.load(open('version.json'));v['version']+=1
    json.dump(v,open('version.json','w'),indent=2)
print('OK')
