exec(open('align2.py').read())
import json
S=json.load(open('valeurs_sures.json'));P=json.load(open('valeurs_probables.json'));S2=json.load(open('valeurs_sures_e2.json'));P2=json.load(open('valeurs_probables_e2.json'))
PR={}
for l in open('../key_item34313_stpetersburg.tsv'):
    f=l.rstrip('\n').split('\t')
    if len(f)>3 and f[3].startswith('PROP'):
        c=f[1]; PR[c[:-1] if c.endswith('-') else c]=f[2]
print('contradictions etape1/etape2',[(c,S[c][0],S2[c][0]) for c in S if c in S2 and not eq(S[c][0],S2[c][0])],'perdues',[c for c in S if c not in S2])
cible=[t for l in open('../ciphertext.txt') if not l.startswith('#') for t in l.split()]
can=lambda g:(lambda b:b[:-1]+'=' if b.endswith('-') else b)(g.rstrip('_'))
n=a=b=0
for i,x in enumerate(cible[1:68],2):
    c=can(x)
    if c in KEY: t='CLE '+KEY[c];a+=1
    elif c in S: t='SUR '+str(S[c]);b+=1
    elif c in S2: t='SUR-e2 '+str(S2[c])
    elif c in P or c in P2: t='prob '+str(P.get(c) or P2.get(c))
    else: t='...'
    if c in PR: t+='   [propose depot: '+PR[c]+']'
    oc=[]
    for p in ['n21','n27','n35','avr04','sep04','n39']:
        g,s,e=body(p); oc+=[f'{p}@{s+k+1}'+('' if o else '?') for k,(d,o) in enumerate(g) if base(d)==c]
    print(i,c,t,'' if c in KEY else oc)
print(a,'+',b,'sur 67')
