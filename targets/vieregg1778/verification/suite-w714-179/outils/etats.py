# etats.py CLE SORTIE : ajoute a la cle la colonne « epreuve ». eprouvee = valeur A ou B que le nombre avait deja avant un des deux tests reussis (suite-w714b, cle a 138 ; suite-w714c, cle a 200),
# jugee juste a toutes ses places dans ce test, jamais fausse dans l'autre, et inchangee depuis. Sinon : non eprouvee (A ou B) ; C reste C.
import sys,re,collections
def cle(f): return {r[0]:r for r in (l.rstrip('\n').split('\t') for l in open(f)) if len(r)>5 and r[1] in('A','B','C')}
K=cle(sys.argv[1]);ok=collections.Counter();ko=set()
for m,c in (('../suite-w714b/MESURE.txt','../suite-w714b/cle-138.tsv'),('../suite-w714c/MESURE.txt','../suite-w714c/cle-200.tsv')):
    C=cle(c)
    for l in open(m).read().split('VERDICT')[0].split('\n'):
        x=l.split('\t')
        if len(x)<4 or '?' in x[2]: continue
        for n,g,s in re.findall(r'(\w+)\[[^\]]*\|([ABC])\]([=/])',x[3]):
            if g=='C': continue
            if s=='=' and n in K and C[n][2]==K[n][2]: ok[n]+=1
            else: ko.add(n)
w=open(sys.argv[2],'x');z=collections.Counter()
w.write('number\tgrade\tvalue\tother_reading\tepreuve\n')
for n,r in K.items():
    e='C' if r[1]=='C' else 'eprouvee' if ok[n] and n not in ko else 'non eprouvee';z[e]+=1
    w.write('\t'.join([n,r[1],r[2],r[5],e])+'\n')
print('valeurs',len(K),dict(z))
