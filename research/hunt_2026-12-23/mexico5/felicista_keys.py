"""felicista_keys.py FILE... : number runs in transcriptions/OCR of Felix Diaz (DCXXI) letters against every held key:
all rising alphabets (22 to 29 letters, any starting number, wrapping at any end up to 40), the key tables of the
Felicista targets, and the number keys of mexico4/allkeys.py. Needs quad.npy in the working folder."""
import re,sys,os,itertools,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','mexico4'))
import allkeys as K
sys.stdout.reconfigure(encoding='utf-8')
F='abcdefghijklmnñopqrstuvwxyz'
AL={'27':F,'26':F.replace('ñ',''),'25-kw':F.replace('k','').replace('w',''),'24-kwñ':F.replace('k','').replace('w','').replace('ñ',''),'26-w':F.replace('w',''),'26-k':F.replace('k',''),'25-wñ':F.replace('w','').replace('ñ',''),'25-kñ':F.replace('k','').replace('ñ','')}
KEYS={}
for n,a in AL.items():
    a=[c for c in a]
    for st in range(1,100):
        if st+len(a)-1<=99: KEYS[f'{n} A={st}']={str(st+i):c for i,c in enumerate(a)}
        for top in range(len(a),41):      # numbers 1..top (or 0..top-1), wrapping
            if st<=top and st+len(a)-1>top: KEYS[f'{n} A={st} wrap{top}']={str((st+i-1)%top+1):c for i,c in enumerate(a)}
B='C:/Users/dbour/cypher-hunt500b/targets/'
for t,ci,vi in (('servin1923',1,2),('mina1922',0,1),('felicista1922',0,1),('argumedo1921',0,1)):
    d={}
    p=B+t+'/key.tsv'
    if not os.path.exists(p): print('missing',t); continue
    for l in open(p,encoding='utf8'):
        q=l.rstrip('\n').split('\t')
        if l.startswith('#') or len(q)<=vi or not re.fullmatch('[0-9]{1,2}|[A-Z]',q[ci]): continue
        d[str(int(q[ci])) if q[ci].isdigit() else q[ci]]=q[vi].lower().split('/')[0]
    KEYS[t]=d
KEYS.update({k:v for k,v in K.N.items() if 'ornelas' not in k and 'rubio' not in k})
def q(name,t):
    KEYS[name]={(k if not k.isdigit() else str(int(k))):v for v,k in (x.split('=') for x in t.split())}
# key of Berber, Torres, "Charles" and others, September 1921 - January 1922: from DCXXI.3.305.1, 3.237.2 and 3.292.2 with their slips
q('Berber 1921','a=18 b=88 c=13 d=28 e=27 f=57 g=22 i=47 j=23 l=43 m=48 n=19 o=89 p=32 r=38 s=37 t=53 u=17 v=12 y=59 h=82 z=49 rr=33 q=42 ll=87 ch=29')
# M. Escudero, 1921: DCXXI.2.201.2, 2.203.1 (letters written over the numbers), 2.212.2
q('Escudero 1921','a=14 b=15 c=16 d=17 e=18 f=19 g=20 h=21 i=22 j=23 k=24 l=25 m=26 n=27 ñ=28 o=29 p=30 q=31 r=32 s=33 t=34 u=35 v=36 w=37 x=1 y=2 z=3')
# Luis Corona, January 1922: DCXXI.4.345.2 (names in the margin)
q('Corona 1922','a=6 b=5 c=4 d=3 e=2 f=1 g=0 g=10 h=11 i=12 j=13 l=15 m=16 n=17 ñ=18 o=19 p=20 q=21 r=22 s=23 t=24 u=25 v=26 y=28 z=29')
# A. A. Amaya (Havana) and Lozano (Mexico), September 1921 - July 1922: DCXXI.5.474.2, 3.286.1 and 6.532.1 (names in the margin);
# $ is a tenth row beside 1-9; words 20 = v, 57 se, 58 con, 91 es, 32 la, 04 A. O. (Obregon), 09 G. A. (Garza Aldape)
q('Amaya-Lozano 1921','a=42 a=52 a=34 a=$4 b=62 b=72 c=86 c=96 c=51 d=18 d=28 e=31 e=41 e=$1 f=11 f=21 g=13 g=23 h=77 h=67 i=40 i=50 l=80 l=90 ll=19 ll=29 m=39 m=49 m=$9 n=30 n=$0 ñ=37 o=35 o=45 o=43 o=$5 p=33 p=$3 r=15 r=25 rr=17 rr=27 s=87 s=97 t=89 t=99 u=69 u=79 v=10 v=20 x=73 z=83 z=93 y=61 x=63 de=53 se=57 con=58 es=91 es=81 la=32')
# Pablo Garcia, Laredo, 19 May 1922: DCXXI.5.485.1, alphabet from a 19, wrapping after 37
q('Pablo Garcia 1922',' '.join(f'{c}={(i+18)%37+1}' for i,c in enumerate('abcdefghijklmnñopqrstuvwxyz')))
# J. Espinosa, May - September 1923: DCXXI.9.848.1 and 9.920.1 (margins)
q('Espinosa 1923','a=E a=33 b=D c=C c=35 d=B e=A e=37 f=9 g=8 h=7 i=6 j=5 l=3 m=2 n=1 o=11 p=12 r=W r=14 s=15 t=16 u=17 v=18 y=21 z=22')
# M. Escudero, letters for names, November 1921 - August 1922: the alphabet turned round (a W, b V ... v B, x A), y 8, z 7
ESC=dict(zip('WVUTSRQPONMLKJIHGFEDCBA87','abcdefghijlmnñopqrstuvxyz'))
def esc(t): return ''.join(ESC.get(c,c) for c in t)
def grid(name,blocks):
    KEYS[name]={t+u:c for tens,units,letters in blocks for u,c in zip(units,letters) for t in tens}
# "Charles", 10 March 1922: DCXXI.4.402.2 (Pablo, movimiento, Berber, Fco. Lopez in the margin)
grid('Charles March 1922',[('359','719453682','abcdefghi'),('278','719453682','jklmnñopq'),('146','71945368','rstuvxyz')])
KEYS['Charles March 1922'].update({'$':'rr','£':'ch'})
grid('Ibarra Dec 1922',[('245','6839572','abcdefg'),('139','683952','jlmnñp'),('139','7','o'),('678','68397 5'.replace(' ',''),'rstuvz')])
TOK='(?:[$][0-9]|[0-9OIlZSé]{1,2}|[A-HKWXYZ](?![a-zñ]))'
RUN=re.compile(r'(?<![A-Za-z0-9])(?:'+TOK+r'\s?[-—–.,_=:;+*~/]{1,3}\s*){2,}(?:'+TOK+r'(?![a-z0-9]))?')
fix=str.maketrans('OIlSé','01156')
def runs(t):
    out=[]
    for m in RUN.finditer(t):
        g=[x if re.fullmatch('[A-HKWXYZ]|[$].',x) else x.translate(fix).replace('Z','2') for x in re.findall(TOK,m[0])]
        if sum(c.isdigit() for c in m[0])>=5: out.append(g)
    return out
def best(R,top=4):
    n=sum(map(len,R)); res=[]
    for name,k in KEYS.items():
        S=[[k.get(str(int(x)) if x.isdigit() else x) for x in g] for g in R]
        cov=sum(x is not None for s in S for x in s)/n
        if cov<.6: continue
        ws=[''.join(x or '·' for x in s) for s in S]
        tot=c=0
        for w in ws:
            for part in w.split('·'):
                v=''.join(ch for ch in K.re.sub('[^a-zñ]','',part))
                if len(v)>=4:
                    p=[K.IX[ch] for ch in v]
                    for i in range(len(p)-3): tot+=K.Q[p[i],p[i+1],p[i+2],p[i+3]]; c+=1
        if c<3: continue
        res.append((tot/c-3*(1-cov),round(cov,2),name,' '.join(ws)))
    res.sort(key=lambda r:-r[0]); return res[:top]
if __name__=='__main__':
    top=int(os.environ.get('TOP','2'))
    for f in sys.argv[1:]:
        R=runs(open(f,encoding='utf-8-sig').read())
        n=sum(map(len,R))
        if n<12: continue
        print('==',os.path.basename(f)[:-4],len(R),'runs',n,'groups',len({x for r in R for x in r}),'different')
        for s,c,name,t in best(R,top): print('  %.2f %s %s | %s'%(s,c,name,t[:330]))
