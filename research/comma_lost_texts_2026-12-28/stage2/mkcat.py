import json,re
L=json.load(open('cat/list.json',encoding='utf8'));O=json.load(open('cat/got.json',encoding='utf8'));R=json.load(open('cat/rec.json',encoding='utf8'))
D='C:/Users/dbour/cypher-wt-losttexts/research/comma_lost_texts_2026-12-28/'
o={};src={}
for s in L:
    k=str(s['i']);t='';m=O.get(k,{}).get('man')
    if k in R:
        r=R[k];q=s['ms'].split('manuscrits, ')[-1].strip();j=r.find('Cote : '+q);a=re.sub(r'Réserver|Ancienne cote : (?:\S+ ){1,6}?(?=[A-Z\[\d«"])','',r[j+7+len(q):j+900]) if j>=0 else ''
        p=r.find(q+' • ');h=r[p+len(q)+3:p+360] if p>=0 else '';t=(h or a).split(' Index index')[0].split(' Rechercher dans')[0][:300];src[k]='BnF catalogue'
    if not t and m:
        meta={str(x['label'] if isinstance(x['label'],str) else x['label'][0]['@value']):x['value'] for x in m['meta'] or [] if x.get('label')};d=m['desc'];d=d[0]['@value'] if isinstance(d,list) and d else d
        t=str(meta.get('Auteur, titre, oeuvre') or (str(m['label'])+' '+str(d or '')))[:300];src[k]='image record'
    o[k]=t.strip()
none=[s['ms'] for s in L if not o[str(s['i'])]];print('described',len(L)-len(none),'missing',none)
json.dump([dict(ms=s['ms'],title=o[str(s['i'])],source=src.get(str(s['i'])),iiif=s['iiif'],runs=s['runs']) for s in L],open(D+'stage2/catalogue_titles.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
B={s['ms']:o[str(s['i'])] for s in L}
f=D+'unmatched_before_1200.md';x=open(f,encoding='utf8').read().split('\n');y=[];cur=None
for l in x:
    if l.startswith('## '):cur=re.sub(r'^## \d+\. ','',l).replace(' BnF',' Bibliothèque nationale de France, Département des manuscrits,')
    y.append(l)
    if l.startswith('Earliest date') and cur in B:y[-1]+='  ';y.append('Catalogue description of the manuscript: '+(B[cur] or 'not found')+('  ' if 0 else ''))
s='\n'.join(y).replace('Notes mark the few that were identified; no note means NOT CHECKED, not unknown.','The catalogue line describes the whole manuscript, not always this stretch. Bold notes mark stretches identified one by one.')
open(f,'w',encoding='utf8').write(s);print(s.count('Catalogue description'),s[600:1500])
