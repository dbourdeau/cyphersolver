"""Decode a Nucci page with the frozen table, line by line ('?' = symbol not in the table). Claude Opus 5.5, 28 Nov 2026."""
import sys,os,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import nucci_lib as N
EXP={'CHE':'[che]','PER':'[per]','VS':'[VS]','SEX':'[SEx]'}
table=json.load(open(os.path.join(N.ROOT,'table_frozen.json')))['table']
page=sys.argv[1]; path=os.path.join(N.ROOT,'transcripts',page+'.txt')
n=0
for l in open(path):
    if not re.match(r'^L\d+:',l): continue
    import tempfile
    toks=[]
    s=l.split(':',1)[1]
    s=re.sub(r'\{[^}]*\}','',s); s=re.sub(r'\[([0-9?])/[^\]]*\]',r'\1',s); s=re.sub(r'\[corr:[^>]*>([^\]]*)\]',r'\1',s)
    s=re.sub(r'\[del:[^\]]*\]','',s); s=re.sub(r'\[\?(\d+)\]',lambda m:'?'*int(m.group(1)),s); s=re.sub('[^0-9?^]','',s)
    for m in re.finditer(r'[138]\^?[0-9?]\^?|[0-9?]\^?',s):
        t=m.group(0); toks.append(t.replace('^','')+('^' if '^' in t else ''))
    n+=1
    print(f'L{n:02d}',''.join(EXP.get(table.get(t,'?'),table.get(t,'?')) for t in toks))
    if len(sys.argv)>2: print('    ',' '.join(f'{t}={table.get(t,"?")}' for t in toks))
