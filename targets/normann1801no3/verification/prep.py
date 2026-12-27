"""Mechanical: drop the remarks column, y with diaeresis -> y, keep comment lines, split pieces by view; strip editorial [..] in clears."""
import re,glob,os
W=os.path.dirname(os.path.abspath(__file__))
P={'v002':'v002','v005':'no2','v006':'no2','v007':'no2','v009':'no3','v010':'no3','v022':'no5','v023':'no5','v027':'no6','v028':'no6','v029':'no6','v030':'no6','v047':'v047','v081':'v081','v095':'v095','v096':'v095','v104':'v104',**{f'v{i}':'v106' for i in range(106,112)},**{f'v{i}':'no25' for i in range(121,128)},**{f'v{i}':'no26' for i in range(133,136)},'v216':'v216','v217':'v216',**{f'v{i}':'v262' for i in range(262,266)}}
os.makedirs(W+'/prepared',exist_ok=True)
for c in 'AB':
    o={}
    for n in range(1,7):
        for l in open(f'{W}/copies/{c}{n}.tsv',encoding='utf8').read().splitlines():
            if not l.strip() or l[0]=='#': continue
            f=l.split('\t'); t=f[1] if len(f)>1 else ''
            t=re.sub(r'\S*\{[^}]*\}|\S+',lambda m:m[0] if '{' in m[0] else m[0].replace('ÿ','y').lower(),t)
            o.setdefault(P[f[0][:4]],[]).append(f[0]+'\t'+t)
    for p,L in o.items(): open(f'{W}/prepared/{p}_{c}.tsv','w',encoding='utf8').write('\n'.join(L)+'\n')
for f in glob.glob(W+'/clears/*.tsv'):
    L=[]
    for l in open(f,encoding='utf8').read().splitlines():
        if not l.strip() or l[0]=='#': continue
        g=l.split('\t'); t=g[1] if len(g)>1 else ''
        t=re.sub(r'\[gestr[^\]]*\]','',t); t=re.sub(r'\[über der Zeile:([^\]]*)\]',r'\1',t); t=t.replace('[?]','').replace('[...]','')
        L.append(g[0]+'\t'+t)
    open(W+'/prepared/'+os.path.basename(f),'w',encoding='utf8').write('\n'.join(L)+'\n')
