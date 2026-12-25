import sys;exec(open('outils/mesure.py').read())
C=m.rd('../lecteurs/r4/C/final.tsv')
def R(f):
    d=m.rd(f); s=' '.join(d[k] for k in sorted(d) if k[0]=='C')
    s=re.sub(r'(?i)\bueln?\W*(groot|gro|gr)\W*achtb',' ',s); s=re.sub(r'\buw (groot|gro) achtb',' ',s); return norm(s)
a_,b_=R('clair_C_principal.tsv'),R('../lecteurs/n1/interligne_n1.tsv')
print('accord des deux copies du clair',round(accord(a_,b_),4))
d,a,mx,mo=mesure(C,a_,200)
print('C accord',round(a,4),'meilleur temoin (200)',round(mx,4),'moyen',round(mo,4),'long',len(d),len(a_),'contre copie n1',round(accord(d,b_),4))
