import re,sys
key=dict(l.rstrip('\n').split('\t')[:2] for l in open('key.tsv') if l[0]!='#')
if len(sys.argv)>1: key.update({a:'<'+b+'>' for a,b in (l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[1]) if l[0]!='#')})
for l in open('cipher.txt'):
    if l[0]=='#': continue
    r,_,b=l.strip().partition(' ')
    if b[0]=='{': print(r,b); continue
    print(r,' '.join(key.get(re.sub('[_?]','',g),'['+g+']') if g[0]!='{' else g for g in re.sub(r'\{[^}]*\}','',b).split()))
