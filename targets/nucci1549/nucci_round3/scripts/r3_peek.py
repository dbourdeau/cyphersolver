"""Identification peek (round 3): decode chosen lines of a round-3 settled page with the ROUND-2 frozen table. Claude Opus 5.5, 28 Nov 2026.
Lines decoded here are excluded from any round-3 held-out test."""
import sys,os,json,re
R3=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T=json.load(open(os.path.join(R3,'..','nucci','table_frozen.json')))['table']
EXP={'CHE':'[che]','PER':'[per]','VS':'[VS]','SEX':'[SEx]'}
def toks(s):
    s=re.sub(r'\{[^}]*\}','',s); s=re.sub(r'\[([0-9?])/[^\]]*\]',r'\1',s); s=re.sub(r'\[corr:[^>]*>([^\]]*)\]',r'\1',s)
    s=re.sub(r'\[del:[^\]]*\]','',s); s=re.sub(r'\[\?(\d+)\]',lambda m:'?'*int(m.group(1)),s); s=re.sub('[^0-9?^]','',s)
    return [m.group(0).replace('^','')+('^' if '^' in m.group(0) else '') for m in re.finditer(r'[138]\^?[0-9?]\^?|[0-9?]\^?',s)]
page=sys.argv[1]; want=set(sys.argv[2].split(','))
for l in open(os.path.join(R3,'transcripts','S_'+page+'.txt')):
    m=re.match(r'^(L\d+):(.*)',l)
    if m and m.group(1) in want:
        print(m.group(1),''.join(EXP.get(T.get(t,'?'),T.get(t,'?')) for t in toks(m.group(2))))
