"""Count of the three telegrams in words: key alone, and key or clear copy of the time (rule in RULE.txt).
Run from anywhere: python count.py  (writes words.tsv beside it). It reads ../../transcription_t*.txt, ../../key.tsv,
../../../trevino1879/key_11665.tsv and ../../../pacheco1879/key.tsv. The division into words (S) was made by hand with the
clear copies open; the script checks that it uses every number once."""
import re,random,collections,pathlib
D=pathlib.Path(__file__).resolve().parent
R=str(D.parent.parent); G=str(D.parent.parent.parent)
# n numbers + word by the numbers / word of the clear copy (same if one form); '=' = nothing at that place
S={1:"""4 luis;5 ortiz;5+ jimenez;8 nombrado;7 supremo;8 gobierno;6 reciba;5 mando;3 del;5 vapor;8 libertad;12 antecedentes;8+ siguientes;7 primero;6 intimo;3+ amigo;2 de;4 juan;1 e;6 foster;4 este;2 lo;5 trajo;8 vinieron;3 los;7 vapores;9 obedecera;3 sus;5+ ordenes;10 ciegamente;7 segundo;4 como;6 marino;2 ni;2 es;6 piloto;3 por;2 lo;4 sido;3 tan;3 mal;8 recibido;12 nombramiento;3 por;9 oficiales;1 y;11 tripulacion;7 vapores;3 que;5 tengo;2 la;9 conciencia;4 este;5 señor;3 llega;1 a;6 ocupar;6 puesto;4 para;8 nombrado;2 el;8 gobierno;2 el;5 vapor;8 libertad;7 tercero;2 si;2 se;6 quiere;7 persona/personas;6 segura/seguras;1 y;2 de;9 confianza;3 los;7 vapores;4+ consultese;2 al;2 sr;4 gral;4 peza;5 quien/que;8 informes;7 exactos;9 veridicos;5 sobre;2 el;10 particular;4 este;5 señor;2 no;4 debe;10 encargarse;2 de;7 ninguna;6 manera;3 del;5 vapor;8 libertad""",
2:"""9 relativas/relativos;1 a;14 conspiraciones;2 en;7 durango;9 caballeria;3 mas;3 que;5 linea/=;5 bravo/=;2 en/=;3 tan/=;3 mal/=;6 estado;6 contar;3 con;3 ella;5 todos;3 los;4 dias;3 hay;13 sublevaciones;3 por;5 falta;2 de;8 recursos;3 doy;2 ya;5 parte;3 debe;5 saber;2 el;8 gobierno;2 que;3 las;6 tropas;8 pintando;2 la;9 situacion;4 caso;2 de;2 un;9 trastorno;9 responder;2 de;4 nada;6 estado;2 en/=;3 que;2 me;4 hallo;4 para;7 reponer;3 sin;6 dinero;4 bravo;2 ya;2 de;3 los;7 pueblos;3 que;2 se;7 vienen;2 si;2 el;8 gobierno;2 no""",
3:"""4 nada;2 se;2 le;2 ha;10 encontrado;1 a;4 tello;7 detengo;1 o;5 puede"""}
def key(f):
    K={}
    for l in open(f,encoding='utf-8'):
        x=l.rstrip('\n').split('\t')
        if re.fullmatch(r'\d+',x[0]): K[x[0]]=(x[1],x[2:] )
    return K
KEY={1:key(R+'/key.tsv'),2:key(G+'/trevino1879/key_11665.tsv'),3:key(G+'/pacheco1879/key.tsv')}
CLR={'jimenez':'ji{me}nez','siguientes':'{si}guientes','amigo':'a{mi}go','ordenes':'or{de}nes','consultese':'{consul}tese'}
def letters(w):
    s=CLR.get(w,w); s=re.sub(r'\{.*?\}','',s)
    return re.findall('ll|.',s)
rows=[]
for t in (1,2,3):
    toks=[]
    for i,l in enumerate(open(f'{R}/transcription_t{t}.txt',encoding='utf-8')):
        if i==0: continue
        for w in l.split():
            if re.fullmatch(r'\d+\??',w): toks.append((i,w))
            elif w=='[..]' and toks: toks[-1]=(toks[-1][0],toks[-1][1]+'[..]')
    p=0
    for e in S[t].split(';'):
        n,w=e.split(' ',1); n=int(n.rstrip('+')); a,_,c=w.partition('/'); c=c or a
        g=toks[p:p+n]; p+=n
        rows.append(dict(t=t,line=g[0][0],g=[x[1] for x in g],word=a,clear='' if c=='=' else c,raw=c))
    assert p==len(toks),(t,p,len(toks))
blind_ok={('28',11),('17',19)}  # doubtful in the first copy, same figures without doubt in the blind copy
idx={}
for i,r in enumerate(rows): r['i']=i
def num(x): return re.match(r'\d+',x)[0]
def doubt(r,x): return '?' in x and not(r['t']==1 and (num(x),r['line']) in blind_ok)
# votes: (telegram, number) -> list of (word index, letter), words whose numbers match the letters one to one
votes=collections.defaultdict(list)
for r in rows:
    L=letters(r['word'])
    if len(L)==len(r['g']) and not any('[' in x for x in r['g']):
        for x,a in zip(r['g'],L):
            if not doubt(r,x): votes[r['t'],num(x)].append((r['i'],a))
def key_alone(r):
    K=KEY[r['t']]; L=letters(r['word']); why=[]
    if any('[' in x for x in r['g']): why.append('number lost at the edge')
    for x in r['g']:
        if doubt(r,x): why.append(f'{num(x)} doubtful')
    if len(L)!=len(r['g']) and not why: why.append('numbers and letters differ in count: '+''.join(K.get(num(x),('?',))[0] for x in r['g']))
    if len(L)==len(r['g']):
        for x,a in zip(r['g'],L):
            n=num(x)
            if '?' in x and doubt(r,x): continue
            v=K.get(n)
            if v is None: why.append(f'{n} has no value (needs {a})'); continue
            if r['t']==1:
                c=collections.Counter(b for i,b in votes[1,n] if i!=r['i']).most_common(2)
                if not c: why.append(f'{n} = {a} only in this word'); continue
                if c[0][0]!=a: why.append(f'{n} is {c[0][0]}, not {a}'); continue
                if len(c)>1 and c[1][1]==c[0][1]: why.append(f'{n} undecided')
            else:
                if v[0]!=a: why.append(f'{n} is {v[0]}, not {a}'); continue
                att='from the table' not in ' '.join(v[1])
                if not att and not any(b==a for i,b in votes[r['t'],n] if i!=r['i']): why.append(f'{n} = {a} from the table only')
    return why
for r in rows: r['why']=key_alone(r)
OPEN={}   # holes left open by hand under count 2, with the reason
def setopen(t,line,word,why):
    m=[r for r in rows if r['t']==t and r['line']==line and r['word']==word and r['why']]; assert len(m)==1,(t,line,word,len(m)); OPEN[m[0]['i']]=why
setopen(1,31,'quien','clear copy has another word (que)')
setopen(2,25,'que','the cipher word before it (en) is not in the clear copy')
setopen(2,29,'vienen','two numbers against the clear word (92 extra, 13 is c)')
setopen(2,29,'se','34 is j; the next word stays open')
tot={}
out=['telegram\tplace\tnumbers\tby the numbers\tword\tkey alone\tclear copy\tcount with the clear\treason']
for r in rows:
    K=KEY[r['t']]
    raw=''.join(('?' if doubt(r,x) else K.get(num(x),('?',))[0])+('…' if '[' in x else '') for x in r['g'])
    k='read' if not r['why'] else 'hole'
    c='read' if k=='read' or r['i'] not in OPEN else 'hole'
    r['k'],r['c'],r['rawd']=k,c,raw
    reason='; '.join(r['why'])
    if r['i'] in OPEN: reason+='; open: '+OPEN[r['i']]
    elif k=='hole': reason+='; from the clear copy'
    elif r['clear']=='' : reason='not in the clear copy'
    elif r['clear']!=r['word']: reason='clear copy differs; the word of the numbers is kept'
    out.append('\t'.join([f"T{r['t']}",f"line {r['line']}",' '.join(r['g']),raw,r['word'],k,r['clear'] or '-',c,reason]))
if __name__=='__main__':
    (D/'words.tsv').write_text('\n'.join(out)+'\n',encoding='utf-8')
    for t in (1,2,3):
        R_=[r for r in rows if r['t']==t]; n=len(R_)
        a=sum(r['k']=='read' for r in R_); b=sum(r['c']=='read' for r in R_)
        print(f'T{t}: cipher words {n}; key alone {a} ({a/n:.3f}); key or clear copy {b} ({b/n:.3f}); bar 95%: at least {-(-95*n//100)}')
    print('\n'.join(l for l in out if '\thole\t' in l or 'differs' in l or 'not in the clear' in l))
    pool=[r for r in rows if r['k']=='read']; s=random.Random(3012).sample(pool,20)
    print('CONTROL pool',len(pool))
    for r in s: print(f"T{r['t']} line {r['line']}",r['word'],'|',r['clear'] or '-', 'same' if r['clear']==r['word'] else 'not the same')
    print('all words read by the key: same',sum(r['clear']==r['word'] for r in pool),'; other form',sum(r['clear'] not in('',r['word']) for r in pool),'; not in the copy',sum(r['clear']=='' for r in pool))
