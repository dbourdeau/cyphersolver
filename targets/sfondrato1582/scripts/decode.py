"""Mechanical decoding, line by line. python3 -I -B decode.py dev/quijote.txt"""
import sys
D0=__file__.rsplit('/',1)[0]
exec(open(D0+'/core.py').read())
(H/'suite/decoded').mkdir(exist_ok=True)
for f in sorted((H/'suite/copies').glob('*.txt')):
    o=[]
    for l in open(f,encoding='utf-8'):
        a,b=l.rstrip('\n').split('\t',1); r=[]
        for part in re.split(r'(<[^>]*>)',b):
            if part.startswith('<'): r.append(part); continue
            ts=[x.replace('?','') for x in part.split() if x!='?']
            if f.name[:3] in('220','221'): ts=norm220(ts); g,K=dC,KC
            else: g,K=dG,KG
            r+=[(g(t,K) or f'[{t}]') if t!='/' else '/' for t in ts]
        o.append(a+'\t'+' '.join(r))
    (H/'suite/decoded'/f.name).write_text('\n'.join(o)+'\n')
