"""allkeys.py FILE|-t TEXT : apply every Mexican key held (targets/ and the keys recovered in lanes mexico..cehm5) to a transcription.
Number groups separated by blanks/dots/hyphens, or letter groups. Prints the best keys by mean four-letter log score (Spanish), with coverage.
Real Spanish scores about -2.2 a letter, a wrong key about -4 or below. quad.npy (four-letter table) is looked for in the working folder."""
import re,sys,json,glob,os,numpy as np
sys.stdout.reconfigure(encoding='utf-8')
Q=np.load('quad.npy');A='abcdefghijklmnñopqrstuvwxyz';IX={c:i for i,c in enumerate(A)};AZ='abcdefghijklmnopqrstuvwxyz'
T='C:/Users/dbour/cypher-hunt500b/targets/'
N={};L={}   # number keys, letter keys
def num(name,s,cp=False):
    d={}
    for p in s.split():
        a,b=p.split('=')
        for x in (a.split(',') if cp else b.split(',')): d[str(int(x))]=b if cp else a
    N[name]=d
def let(name,s): L[name]=dict(p.split('=') for p in s.lower().split())
def rec(name,s):
    d={}
    for p in s.split(): a,b=p.split('-'); d[a]=b; d[b]=a
    L[name]=d
def disk(name,heads):
    d={}
    for r,h in enumerate(heads):
        if h is None: continue
        lo=r*26+1
        for k in range(26):
            v=(h-lo+k)%26+lo
            if v<=104: d[str(v%100)]=AZ[k]
    N['disk '+name]=d
num('3rd Division 1868','11=a 12=z 14=j 18=b 21=t 24=i 28=e 35=f 39=l 44=c 45=n 46=ñ 48=x 52=o 57=u 62=y 66=g 71=h 75=v 77=q 83=d 87=m 88=r 94=p 98=s',1)
num('Cabañas 1869','21=i 24=h 27=g 30=f 33=e 36=d 39=c 42=b 45=a 48=l 51=m 54=n 57=ñ 60=o 63=p 66=q 69=r 72=s 75=t 78=u 81=v 86=y 89=z',1)
num('Zenea 1871','54=o 25=f 12=i 56=c 37=a 22=l 11=e 33=s 7=u 69=p 44=r 40=n 70=d 99=g 42=b 39=m 9=t 17=h 2=z 55=q 0=j',1)
num('Palacios 1879','7=a 9=a 3=a 11=b 4=c 8=d 10=d 1=e 5=e 6=f 16=g 20=i 12=j 22=j 17=m 29=m 21=n 42=ñ 23=o 27=r 28=s 30=u 31=z',1)
num('Ceballos Feb 1876','51=r 53=a 54=e 4=s 65=i 89=p 81=d 73=n 67=m 60=c 102=de',1)
num('Ceballos Apr 1876','a=8 c=6 d=3 e=15 i=10 l=20 m=13 o=19 p=17 r=21 s=24 t=23 u=25')
num('Hernández 1910','a=99,39,69 c=28,65,95,35 d=33,63,93 e=31,61,91 f=98 g=34 i=62,32,92 l=59 m=55,85,25 n=23,53,83 o=58,88 p=54,84 r=22,52,82 s=50,80,20 t=19,79,49 u=15,45,75')
num('Navarro 1910','a=29,30,31 b=5,6 c=14,15 ch=24 d=27 e=1,2,3 g=10 h=32 i=21,22,23 l=8,9 m=25 n=16 ñ=35 o=37,38,39 p=33 r=40 rr=17 s=42 t=41 u=11,12,13 v=43 x=44 z=18')
num('V. Carranza - J. Carranza, March 1913','o=27 p=26 e=19 r=35 a=15,95 c=13 i=10 n=29 s=33,73,99 u=31 v=39 l=23 t=32,72 m=21 ll=22 b=14 rr=34 y=36 g=17')
num('P. González 1913','a=19,29,36,76 b=31,55,71 c=32,72 d=38,78 e=16,26,33,39,73,79 f=74 g=21,30,70 h=75 i=06,37,49,56,77 j=11 l=18,28 ll=23 m=14,24,25 n=10,20 o=09,17,27,59 p=01,51 r=08,58 s=03,53 t=04,54 u=00,50,66,69,96,99 x=81 z=88')
let('Hernández 1871','d=u g=s f=t 1=d 3=l k=o h=r 6=m 7=j q=i z=a y=c l=n b=v 2=h')
let('Revueltas 1876','a=n b=h d=ñ e=c f=q g=r h=s i=u l=i m=m n=y o=z p=p r=a s=o t=t u=g v=e x=b y=d z=f')
let('Fuero 1876','h=a e=e o=o r=n z=s t=r l=d ñ=i a=t j=c x=p q=l b=u')
let('Cueto 1876','c=a x=e v=o p=r f=i z=l d=s')
let('Martínez 1876 a','a=c b=u c=a d=d f=i g=n h=h i=t j=s n=g p=r r=p t=l u=o ñ=m v=o x=e y=t z=l q=q ó=v')
let('Martínez 1876 b','2=d 3=e 5=c 8=a c=b d=t g=i h=s i=t j=p n=l o=n p=l s=q t=r u=u v=m y=m z=p')
let('Gamboa 1913','a=o b=x c=h d=t e=u f=l g=p i=e j=c l=b m=j n=z o=i p=d q=f r=g s=m t=n u=a v=q x=s')
let('Gámez','e=a d=b y=c c=d p=e m=f z=g l=h k=i q=j x=k u=l s=m j=n v=o h=p g=q f=r w=s t=t o=u b=v a=w n=x r=z i=y')
for n,s in {'viernes 1916':'a-b c-r d-s e-q f-h g-k i-j l-z m-o n-w p-t u-x v-y','Soriano Bravo 1916':'a-t b-r c-q d-p e-w f-o g-m h-k i-j l-z n-x s-v u-y',
 'Beltrán Mar 1915':'a-w b-r c-q d-v e-z f-p h-n i-m j-l o-u s-y t-x','Beltrán 19 Apr 1915':'a-s b-r c-u d-q e-y f-p g-n h-n i-v j-l m-z o-t','Garduño Aug 1915':'a-y c-p d-w e-n f-m g-z h-l i-k j-j o-s r-x u-v',
 'jueves 1915':'a-f c-e d-t h-i l-u m-n o-r s-v','lunes':'a-n b-x c-d e-q f-z g-k h-p i-t j-o l-r m-w s-u v-y','miércoles':'a-g b-y c-w d-z e-p f-i h-m j-r k-l n-u o-q s-t v-x','hernandez1911':'n-e r-i'}.items(): rec(n,s)
for n,h in {'Caballero Oct 1914':(11,29,72,88),'Murguía Jan 1917':(7,48,65,81),'Murguía Dec 1916':(14,27,53,92),'Obregón Apr 1916':(26,28,78,95),'Treviño 1916':(23,None,None,None),
 'F. González-Treviño':(25,39,69,85),'F. González-Caballero':(11,33,None,None),'Aguilar 1915':(10,28,65,96),'Caracas 1915':(15,45,58,None),'Caballero Nov 1914':(2,34,73,95)}.items(): disk(n,h)
# recovered in lane mexico4 (texts and pages in items.py)
rec('Aguirre 1876','a-s b-w c-m d-p e-u f-z g-r h-v i-q k-o l-t n-y')
for n_,h_ in [('Barragan 1918',[22,34,58,96]),('m4 5-45-66-84',[5,45,66,84]),('Ortiz 1917',[5,36,63,None]),('Gonzalez 9 Jan 1915',[1,27,71,79]),('Ricaut Apr 1918',[7,37,67,87]),('Dieguez Apr 1918',[16,34,62,94]),('Millan Feb 1917',[23,42,63,90]),('Millan Jul 1916 a',[1,28,70,91]),('Millan Jul 1916 b',[15,45,74,None])]: disk(n_,h_)
num('Clave 15 Maass 1914','r=33,72 e=67,57,47 f=48 u=14,24 z=32 o=99,89 l=75,49 a=53,63,43 i=93,83 h=45 y=39 s=35 d=44 p=77 t=37 g=42,23 q=71 ll=78 j=74')
num('Urdiales 1917','s=52 a=13,34 l=24 i=21 d=16 o=48 p=49 r=51 t=27 e=17 f=18 u=28 z=12 g=19 n=26,47 c=15')
num('Garcia Martinez 1911','c=43,33,48,51 a=31,41,81,53 s=71,61,94,67 e=46,36,86 n=95,39,55 d=45,35,49 o=97,57,37 r=50,90 l=20,92,27 i=30,40,80 u=63,73 t=62,72,82 p=74 m=54,75')
num('Escudero 1911','71=a 40=v 12=e 17=r 15=m 76=n 11=c 77=p 79=u 41=b 75=l 16=o 73=q 74=i 78=s 48=t 42=d 49=v 10=j 43=g',1)
num('Ramirez Tula 1876','a=96 e=83 i=38 o=81 u=1 n=17 l=4 s=13 r=12 p=22 d=72 c=9 t=14 g=61 q=15 m=10 f=94 z=2,31 b=5 v=44 h=49 y=18 x=27')
num('Valle Olvera 1876','28=a 26=e 13=i 10=o 6=u 14=n 16=m 22=g 9=r 8=s 7=t 5=v 23=c 18=l 27=b 24=d 12=p 2=y 3=x 11=q 19=j',1)
def heads4(w):  # four-row table: letters standing at 01, 27, 53, 79
    return [(1+(0-AZ.index(c))%26)+26*r for r,c in enumerate(w.lower())]
for w in 'OBKX YUQW NNFJ VTBT'.split(): disk(w,heads4(w))
val=re.compile(r'[a-zñáéíóúü]{1,9}$')
def auto():
    here=os.path.dirname(os.path.abspath(__file__)); F=json.load(open(os.path.join(here,'mexican_targets.json')))
    for d in F:
        for f in glob.glob(T+d+'/key*.tsv')+glob.glob(T+d+'/keys/*'):
            K={}
            try: s=open(f,encoding='utf8',errors='replace').read()
            except OSError: continue
            if f.endswith('.json'):
                try: j=json.loads(s)
                except ValueError: continue
                for k in ('key','map','table'): j=j.get(k,j) if isinstance(j,dict) and isinstance(j.get(k),dict) else j
                if isinstance(j,dict): K={str(k):v for k,v in j.items() if isinstance(v,str)}
            else:
                for l in s.split('\n'):
                    p=[x.strip() for x in l.split('\t')]
                    if len(p)<2 or l.startswith('#') : continue
                    k=p[0] if len(p[0])!=3 or p[0].isdigit() or len(p)<3 else p[1]
                    vs=[x.lower() for x in p[1:4] if val.match(x.lower())]
                    if vs: K.setdefault(k,vs[0])
                    if 'ñ' in p[0]: pass
            G={}
            for k,v in K.items():
                m=re.fullmatch(r'(?:([A-Z]{3,4})/)?(.{1,3})',k)
                if m and val.match(v.lower()): G.setdefault(m[1] or '',{})[m[2].lower()]=v.lower()
            for g,D in G.items():
                n=f.replace('\\','/').replace(T,'')+(' '+g if g else '')
                nn={str(int(k)):v for k,v in D.items() if k.isdigit()}; ll={k:v for k,v in D.items() if len(k)==1 and not k.isdigit()}
                if len(nn)>=10: N[n]=nn
                if len(ll)>=10: L[n]=ll
let('Casasús 1905 (reciprocal, Carbajal, Campeche)','a=u u=a b=p p=b c=q q=c d=r r=d e=o o=e f=s s=f g=t t=g h=v v=h i=n n=i l=y y=l m=z z=m')
auto()
def score(s):
    s=re.sub('[^a-zñ]','',s.translate(str.maketrans('áéíóúü','aeiouu')))
    if len(s)<5: return -9.
    p=np.array([IX[c] for c in s]); return float(Q[p[:-3],p[1:-2],p[2:-1],p[3:]].mean())
def tryall(t,top=6):
    R=[]; g=re.findall(r'\d+',t)
    if len(g)>=5:
        for n,k in N.items():
            o=[k.get(str(int(x))) for x in g]; c=sum(x is not None for x in o)/len(g); s=''.join(x or '·' for x in o); R.append((score(s)-3*(1-c),round(c,2),n,s))
    w=re.sub(r'[^a-zñ0-9ó ]','',t.lower())
    if len(re.sub(r'[^a-zñ]','',w))>len(''.join(g)):
        for n,k in L.items():
            inv={v:q for q,v in k.items() if len(v)==1}
            for tag,q in (('',k),(' (inverse)',inv)):
                o=[q.get(x) if x!=' ' else ' ' for x in w]; m=[x for x in o if x!=' ']; c=sum(x is not None for x in m)/max(1,len(m)); s=''.join(x or '·' for x in o); R.append((score(s)-3*(1-c),round(c,2),n+tag,s))
        z=w.replace(' ','')
        for sh in range(1,26): s=''.join(AZ[(AZ.index(x)-sh)%26] if x in AZ else x for x in z); R.append((score(s),1.0,f'shift {sh}',s))
        R.append((score(z[::-1]),1.0,'reversed',z[::-1]))
    R.sort(key=lambda r:-r[0])
    for r in R[:top]: print('%.2f'%r[0],r[1],r[2],'|',r[3][:260])
if __name__=='__main__':
    if len(sys.argv)<2: print(len(N),'number keys',len(L),'letter keys'); print(sorted(N)); print(sorted(L))
    elif sys.argv[1]=='-t': tryall(' '.join(sys.argv[2:]))
    else:
        for b in re.split(r'\n(?=#)',open(sys.argv[1],encoding='utf8').read()):
            h,_,x=b.partition('\n') if b.startswith('#') else ('','',b)
            print('=====',h); tryall(x)
