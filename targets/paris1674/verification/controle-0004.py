import importlib.util,sys,io,contextlib
src=open('mesure.py').read().split("key={}")[0]; exec(src)
clair=norm("je travaille incessamment aux")+"|"+norm("j'espere d'y reussir, si on veut, j'iray de province en province pour en savoir le fond")
c1=norm("je travaille incessamment aux"); c2=norm("d'y reussir, si on veut, j'iray de province en province pour en savoir le fond")
import re
A1="153.106.187.178.126.125.102.115.157.156.140.152.166.132.140.182.183.126.161.140.187.126.191.197"
A2="136.196.179.140.124.1.185.114.129.152.115.120.165.190.140.190.186.152.111.175.103.112.197.140.174.179.117.191.115.165.132.140.140.165.174.179.116.190.112.167.13.106.173.116.121.178.140.165.182.126.191.116.115.179.156.140.142.117.166.136"
B2="136.196.179.140.124.183.185.114.179.182.115.120.165.190.140.190.186.152.111.178.103.112.197.140.174.179.117.191.115.165.132.140.140.165.174.179.116.190.112.167.138.106.173.116.121.178.140.165.182.126.191.116.115.179.156.140.142.117.166.136"
def load(*fs):
    K={}
    for f in fs:
        for l in open(f):
            if l[0]!='#': a=l.rstrip('\n').split('\t'); K[a[0]]=a[1].lower()
    return K
g={a.split('\t')[0]:a.split('\t')[1] for a in open('cle-gelee-0006.tsv') if a[0]!='#' and a.split('\t')[2]=='1'}
for nom,K in (('table gelee 0006',g),('table etendue 1 (gelee avant)',load('cle-etendue-1.tsv')),('etendue 1 + contexte 2',load('cle-etendue-1.tsv','cle-contexte-2.tsv'))):
    for cn,p2 in (('copie A',A2),('copie B',B2)):
        s=c=n=0
        for t,cl in ((A1,c1),(p2,c2)):
            x=t.split('.'); d=[K.get(y,'?') for y in x]; s+=ident(d,cl); c+=sum(y in K for y in x); n+=len(x)
        print(nom,cn,'identiques',s,'couverts',c,'groupes',n,'%.1f%%'%(100*s/c));
print(''.join(d))
