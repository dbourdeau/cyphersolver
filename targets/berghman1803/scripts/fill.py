"""fill.py ID : print the letter's lines with each cipher word replaced by its reading in CAPITALS (tier mark if not R/B)."""
import sys,re,os
sys.path.insert(0,'code'); from tiers import prep
id=sys.argv[1]; src=f'settled/M_{id}.txt' if os.path.exists(f'settled/M_{id}.txt') else f'settled/S_{id}.txt'
rows=[l.rstrip('\n').split('\t') for l in open(f'reading/R_{id}.tsv')][1:]; it=iter(rows)
for l in prep(open(src).read()).split('\n'):
    if l.lstrip().startswith(('^','#')) or not l.strip(): continue
    b=l.split('#')[0]
    def rep(m):
        r=next(it); t=r[3]; rd=r[4].split('|')[0]
        return rd.upper() if t in 'RB' else f'<{rd}?{t}>'
    print(re.sub(r'\{[^}]*\}',rep,b))
