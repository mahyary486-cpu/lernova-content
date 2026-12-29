import json
L=["زیست‌شناسی چیست؟", "گستره‌ی حیات", "یاخته و بافت در بدن انسان"]
d=json.load(open('index.json',encoding='utf-8'))
if not any(c['id']=='ir10b-ch1' for g in d['grades'] for c in g['chapters']):
    d['grades'].append({'grade':10,'subject':'Biology','country':'IR','chapters':[{'id':'ir10b-ch1','title':'دنیای زنده','lessons':[{'id':'ir10b-ch1-l%d'%(i+1),'title':t} for i,t in enumerate(L)]}]})
    json.dump(d,open('index.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    v=json.load(open('version.json'));v['version']+=1
    json.dump(v,open('version.json','w'),indent=2)
print('OK')
