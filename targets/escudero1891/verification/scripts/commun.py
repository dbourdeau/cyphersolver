# Commun au protocole CLAIR-CONNU-1 : table, flux de 6043/6047, modèle de langue. Importé par couverture.py et mesure.py.
import hashlib,re,os,sys,array
B='/Users/bdudout/Documents/cypher/dechiffrements-europe/'
D=B+'reyes-diaz-1890/1460-libres/'
C=D+'escudero-clair-connu-1/'
SHA={'31.6043.1':'e70e5690d31178ee6ce21c56a533b86398660214ab258cfde6b7faa467813835',
     '31.6047.1':'40e9ab1289d8fc14aee98a5a83a3f406733790090e871cb88b5d640d2bc8a417'}
DOUBT={'31.6043.1':[(1,3),(4,1)],'31.6047.1':[(3,1),(3,4)]}

def table():
    """data/table.tsv : groupe<TAB>valeur ; valeur = lettres a-z (lettre, syllabe ou mot), '?' = ambigu/inconnu.
    Le SHA-256 de table.tsv doit figurer dans data/table.sha256 (gel)."""
    p=C+'data/table.tsv'; b=open(p,'rb').read()
    h=open(C+'data/table.sha256').read().split()[0]
    assert hashlib.sha256(b).hexdigest()==h,'table modifiée après gel'
    T={}
    for l in b.decode().splitlines():
        if not l.strip() or l.startswith('#'): continue
        g,v=l.split('\t')[:2]; v=v.strip()
        T[int(g)]=v if re.fullmatch('[a-z]+',v) else '?'
    return T

def flux(c):
    """Liste de jetons de la ligne réconciliée : ('g',groupe,douteux) ou ('c',mot_clair)."""
    b=open(D+'TRANSCRIPTION-DLI.'+c+'.md','rb').read()
    assert hashlib.sha256(b).hexdigest()==SHA[c],'transcription modifiée '+c
    line=b.decode().split('## Réconciliée',1)[1].split('\n',2)[1]
    toks=[]
    for li,seg in enumerate(line.split('|'),1):
        g=0
        for w in re.findall(r'\[\w+\]|\d+',seg):
            if w[0]=='[': toks.append(('c',w[1:-1]))
            else: g+=1; toks.append(('g',int(w),(li,g) in DOUBT[c]))
    return toks

def couvert(t,T):
    return t[0]=='g' and not t[2] and T.get(t[1],'?')!='?'

def suites(toks,T,minl=4):
    """Suites de lettres issues de groupes couverts consécutifs ; coupées par groupe non couvert, douteux ou mot clair.
    Seules les suites de >= minl lettres sont gardées."""
    out=[];cur=''
    for t in toks:
        if couvert(t,T): cur+=T[t[1]]
        else:
            if len(cur)>=minl: out.append(cur)
            cur=''
    if len(cur)>=minl: out.append(cur)
    return out

LMC='/private/tmp/claude-501/s/129075132856/scratchpad/escudero-lm4.bin'
def get_lm():  # même modèle que escudero-1-2/scripts/mesure.py (Witten-Bell 4-grammes, lm-es1900)
    if os.path.exists(LMC):
        a=array.array('d'); a.frombytes(open(LMC,'rb').read()); return a
    src=open(D+'escudero-1-2/scripts/mesure.py').read().split('L=get_lm()')[0]; ns={}; exec(src,ns); return ns['get_lm']()

def score(runs,L):
    n=s=0
    for r in runs:
        x=[ord(ch)-97 for ch in r]
        for j in range(3,len(x)): s+=L[((x[j-3]*26+x[j-2])*26+x[j-1])*26+x[j]]; n+=1
    return (s/n if n else float('nan')),n
