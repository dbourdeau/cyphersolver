# Contrôle A POSTERIORI (décalage trouvé avec la clé étendue) : 288 droite, k=16, contre le clair écrit sur la feuille
import random,re
rd=lambda f:{int(l.split('\t')[0]):l.rstrip('\n').split('\t')[1] for l in open(f) if l[0].isdigit()}
B=rd('cle-base.tsv');E=dict(B);E.update({97:'be',35:'ü',53:'m',54:'lich',10:'auf',18:'zu',60:'ig',52:'mit',81:'eh',90:'die',28:'ver',30:'unter',69:'für'})
att='d r ei s ig t au s end m an ein ge sch i f t o s t s e e ver m u th lich k ein e be s et z ung von b a d en a l i an z unter h an d l ung i t a l i en g r un d l a ge r au m ung r o m'.split()
r=[l for l in open('chiffres.txt') if l.startswith('[288D]')][0].split(']')[1];r=re.sub(r'\D','',r);m=[int(r[i:i+2]) for i in range(0,len(r),2)]
t=[(y-10+16)%90+10 for y in m];assert len(t)==len(att),(len(t),len(att))
def f(K):return sum(K[a]==b for a,b in zip(t,att) if a in K),sum(a in K for a in t)
print('groupes',len(t),'| clé gelée (accords, couverts)',f(B),'| clé étendue',f(E),'| autres',[(a,E.get(a),b) for a,b in zip(t,att) if E.get(a)!=b])
g=random.Random(16);ks=sorted(B);w=[]
for _ in range(2000):
    v=[B[k] for k in ks];g.shuffle(v);w.append(max(f(dict(zip(ks,v)))[0] for _ in (0,)))
print('clé gelée permutée, 2000, même décalage : max',max(w),'moy',sum(w)/2000)
