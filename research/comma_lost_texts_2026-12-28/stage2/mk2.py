from pick import *
import json
want='''Ms 224|Latin 15700|CP 344|Latin 13575|Latin 11341|Latin 12593|Auxerre. BM, Ms. 123|Latin 8566A|Latin 15157|NAL 757|Latin 3126|Latin 15255|Latin 14532|Latin 10016|Latin 8654A|Ms. 769|Valenciennes. BM, Ms. 792|Latin 8410|Latin 8376|Latin 8383|Latin 8385|Latin 8387|Latin 8387A|Latin 8388|Latin 8407|Latin 8391|Latin 8375|Latin 8315|Latin 8342|Latin 16519|Latin 6191|NAL 134|NAL 315|Latin 916|Latin 5375|Latin 4946|Latin 4914|Latin 5912|Latin 13062|Latin 11867|Latin 6041D|NAL 1151|NAL 1754|Latin 18532|Latin 1616|Latin 8756|Latin 5621|Latin 14276|Latin 1463|Latin 8163|Latin 4991A|Latin 17487|Latin 3362|Latin 10880|Latin 14766|Latin 11758|Latin 7881|Latin 14746|Latin 4931|Latin 10358|Latin 14758|Latin 15350|Latin 14863'''.split('|')
wi=[17549,15233,15971,10848,19404,18995]
out=[]
for i,v in G.items():
    s=v[0]['ms']; t=re.sub(r'^.*?(Latin|NAL) ',r'\1 ',s) if re.search(r'(Latin|NAL) \S+$',s) else s
    if i in wi or t in want or any(w in ('Ms 224','CP 344','Auxerre. BM, Ms. 123','Valenciennes. BM, Ms. 792','Ms. 769') and s.endswith(w) and (w!='Ms. 769' or 'Valenc' in s) for w in want) or any(k in s for k in('Troyes','Saint-Omer')) and s.rsplit(' ',1)[-1] in('247','194','197','203'):
        out.append(dict(i=i,ms='manuscrits, '+t if t!=s else s,iiif=v[0]['man'] or '',nb=v[0]['nb'],runs=[[x['start'],x['len'],x['of']] for x in v]))
json.dump(out,open('cat2/list.json','w',encoding='utf8'),ensure_ascii=False)
print(len(out),[w for w in want if w.startswith(('Latin','NAL')) and not any(o['ms'].endswith(' '+w) for o in out)])
