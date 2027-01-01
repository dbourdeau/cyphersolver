"""Merge the evidence files (one object per culture, each claim with the repo file it rests on) into docs/secret-world/cultures.js."""
import json,glob,os,re,subprocess
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'..','..')
ALL=[c for f in sorted(glob.glob(H+'/evidence/*.json')) for c in json.load(open(f,encoding='utf8'))]
files=set(subprocess.run(['git','ls-tree','-r','--name-only','origin/main','docs/'],cwd=R,capture_output=True,text=True,encoding='utf8').stdout.split('\n'))
REG=json.load(open(H+'/regions.json',encoding='utf8'))   # {region: [[id, short name or null], ...]} in the order shown
by={c['id']:c for c in ALL};assert len(by)==len(ALL),'double id'
named=[i for v in REG.values() for i,_ in v];print('not in regions.json',set(by)-set(named),'| unknown',set(named)-set(by))
# the evidence files say "the repo"; a visitor knows only this project
FIX=[(r'\bThe repo\b','This project'),(r'\bthe repo\b','this project'),(r'\brepo\b','project'),(r"\bin this project’s search\b",'in our search')]
NOIMG={'alfonso1576_lead.jpg'}   # the Estense platform's terms
def t(s):
    for a,b in FIX: s=re.sub(a,b,s or '')
    return s.strip()
out=[];bad=[]
for reg,ids in REG.items():
    for i,short in ids:
        if i not in by: continue
        c=by[i];ex=[]
        for e in sorted(c['examples'],key=lambda e:e['year']):
            im=e.get('image');im=im and im.removeprefix('docs/')
            if im in NOIMG: im=None
            if im and 'docs/'+im not in files: bad.append((i,im));im=None
            p=e.get('page')
            if p and 'docs/'+p not in files: bad.append((i,p));p=None
            cid=e.get('catalogue_id')
            if not p and cid and f'docs/solve/{cid}.html' in files: p=f'solve/{cid}.html'
            ex.append({'title':t(e['title']),'year':e['year'],'date':t(str(e['date'])),'place':t(e.get('place')),'state':e['state'],'page':p,'image':im and '../'+im,'credit':t(e.get('credit')) or None,'what':t(e['what'])})
        sp=sorted(c['spans'],key=lambda s:s['from'])
        for a,b in zip(sp,sp[1:]):
            if b['from']<=a['to'] and not(b['from']==a['to']): bad.append((i,'overlap',a['from'],a['to'],b['from']))
        out.append({'id':i,'name':c['name'],'short':short,'region':reg,'lat':c['lat'],'lon':c['lon'],'radius_km':max(110,c['radius_km']),'spans':[{'from':max(-2000,s['from']),'to':min(1950,s['to']),'status':s['status'],'note':t(s['note'])} for s in sp if s['to']>=-2000],'examples':ex,'searched':{'what':t(c['searched']['what']),'level':c['searched']['level']},'blocked':t(c['blocked']) or None})
js='// Built by research/secret_world_visual/cultures.py from the evidence files there. Do not edit by hand.\nwindow.CULTURES='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n'
open(R+'/docs/secret-world/cultures.js','w',encoding='utf8',newline='\n').write(js)
print(len(out),'cultures',sum(len(c['examples']) for c in out),'examples',sum(1 for c in out for e in c['examples'] if e['image']),'pictures; problems:',bad)
for c in out:
    for x in [s['note'] for s in c['spans']]+[e['what'] for e in c['examples']]+[c['searched']['what'],c['blocked'] or '']:
        if re.search(r'repo|sweep README|Claude|\bhere\b.*\bhere\b|catalogue id|NOTES',x): print('  wording?',c['id'],x[:160])
