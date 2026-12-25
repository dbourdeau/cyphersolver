import re,sys
R=[r for r in (l.rstrip('\n').split('\t') for l in open('../key.tsv')) if r[0]!='code' and not r[3].startswith('1602')]  # code, value, n_learning, status, note
key={r[0]:r[1] for r in R if not r[3].startswith('proposed')}
if '--proposed' in sys.argv: key.update({r[0]:'<'+r[1]+'>' for r in R if r[3].startswith('proposed')})
for l in open('cipher.txt'):
    if l[0]=='#': continue
    r,_,b=l.strip().partition(' ')
    if b[0]=='{': print(r,b); continue
    print(r,' '.join(key.get(re.sub('[_?]','',g),'['+g+']') if g[0]!='{' else g for g in re.sub(r'\{[^}]*\}','',b).split()))
