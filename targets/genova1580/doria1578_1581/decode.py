"""Two letters in the Genoa table of 1577 (Cp.30): applies the repository's keys to transcription_238.txt and transcription_77.txt and counts words.
Usage: python decode.py [--check]   writes words_238.tsv, words_77.tsv, decryption_238.txt, decryption_77.txt and COUNT.txt (--check: compares only). A hole is a word marked [..] in reading_N.md."""
import difflib,io,re,sys,unicodedata
from pathlib import Path
HERE=Path(__file__).resolve().parent;G=HERE.parent
rd=lambda p:io.open(p,encoding='utf8').read().splitlines()
V={};B={};W={};S={}
for l in rd(G/'idiaquez1577/doria1577/key.tsv')[1:]:
    k,s,v=l.split('\t')[:3]
    {'vowel':V,'base':B,'word':W}.get(k,{})[s]=v
for f in ['mendoza1581/key.tsv','mendoza1581/key-additions.tsv','mendoza1582/key-additions.tsv']:
    for l in rd(G/f):
        p=l.split('\t')
        if l.startswith('#') or len(p)<3: continue
        if p[0]=='base' and p[1] not in B and p[1] not in V: B[p[1]]=p[2]
        if p[0]=='code': S.setdefault(p[1].replace('{','').replace('}','').replace('*','x'),[]).append(p[2])
ADD=dict(l.split('\t')[:2] for l in rd(HERE/'key_additions.tsv')[1:])
mk={'+':'a','.':'e','i':'i','o':'o','u':'u'}
ab={'^':'n','_':'s','v':'r',"'":'l','`':'m','v_':'rs'}
B.update({'u':'u','x':'x','S':'s'});V.pop('u',None)
def dec(g):
    g=g.rstrip('?')
    if g in ADD: return ADD[g]
    if g[:-1] in ADD and g[-1]=='_': return ADD[g[:-1]]+'s'
    if any(c in g for c in '²³⁴'):return ''
    if g.endswith('~'):return g[:-1]
    for k in (() if g in('ni','mi','mo','do','di','mu','lo','po','no') else (g,g[:1].lower()+g[1:])):
        if k in W: return W[k]
        if k in S: return S[k][0]
    if g.endswith('_') and g[:-1].lower() in W: return W[g[:-1].lower()]+'s'
    m=re.fullmatch(r"(\.?\d+|[A-Za-z])(:?)([+.iou]?)(=?)(v_|[\^_v'`]?)([+.iou]?)",g)
    if not m:return '<'+g+'>'
    b,d,ma,lo,sup,m2=m.groups()
    if b in V and not (ma or m2): return V[b]+ab.get(sup,'')
    if b=='e' or b not in B: return V[b]+ab.get(sup,'') if b in V else '<'+g+'>'
    c=B[b]
    if lo:c=c.replace('r','l')
    if d:c='ñ' if c=='n' else c[0]+c
    ma=ma or m2
    return c+mk.get(ma,'')+ab.get(sup,'')
def words(path):
    out=[];op=False
    for l in io.open(path,encoding='utf8').read().splitlines():
        if not l or l[0]=='#':continue
        n,t=l.split(' ',1);t=re.sub(r'\{[^}]*\}',' ',t)
        for w in t.split():
            if w=='/':continue
            gs=[g for g in w.split('·') if g]
            s=''.join(dec(g) for g in gs)
            if not s:continue
            if op:out[-1][1]+=s;out[-1][2]+=w
            else:out.append([n,s,w])
            op=w.endswith('·')
    return out

def norm(t):
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('ñ','\x01')) if unicodedata.category(c)!='Mn')
    return re.sub('[^a-z0-9\x01]','',t.replace('j','i').replace('y','i').replace('v','u'))
def read(n):
    """words of reading_n.md: [text as the key gives it, hole?]"""
    t='\n'.join(l.split(' ',1)[1].rstrip() for l in rd(HERE/f'reading_{n}.md') if re.match(r'\d\.\d\d ',l))
    t=re.sub(r'\{[^}]*\}|\([^)]*\)|/',' ',t.replace('V.Magestad','V_Md'),flags=re.S)
    if n=='238': t=re.sub(r'para que(?= sean castigados| se haga)','para_que',t)
    t=re.sub(r'(\w)- *\n(?:\s*\n)*',r'\1',t)
    return [(a or b,bool(a)) for a,b in re.findall(r'\[(\w+)[^\]]*\]|(\w+)',t)]
def compare(n):
    a=words(HERE/f'transcription_{n}.txt');b=read(n);o=[];i=0
    for t,h in b:
        m=norm(t);k=i;s=''
        while k<len(a) and len(s)<len(m): s+=norm(a[k][1]);k+=1
        o.append((a[i][0],t,' '.join(x[2] for x in a[i:max(k,i+1)]),'hole' if h else 'sure' if s==m else 'DIFFERS: '+s));i=k
    return o
def plain(n):
    """the key over the signs, line by line, nothing corrected"""
    o=[f'# Output of the key over transcription_{n}.txt, nothing corrected. {{..}} = in clear; (-) = a sign that gives no letter; <..> = no value.']
    for l in rd(HERE/f'transcription_{n}.txt'):
        if l and l[0]!='#':
            a,t=l.split(' ',1)
            o.append(a+'\t'+' '.join(w if w[0]=='{' or w=='/' else (''.join(dec(g) for g in w.split('·') if g) or '(-)')+('-' if w.endswith('·') else '') for w in re.findall(r'\{[^}]*\}|\S+',t)))
    return '\n'.join(o)+'\n'
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf8');out=[];same=True
    def put(f,t):
        global same
        p=HERE/f
        if '--check' in sys.argv: same&=p.read_text(encoding='utf8')==t
        else: p.write_text(t,encoding='utf8',newline='\n')
    for n in ('238','77'):
        r=compare(n);h=sum(x[3]!='sure' for x in r);out.append(f'{n}: {len(r)-h} of {len(r)} cipher words ({(len(r)-h)/len(r):.1%}); holes: '+', '.join(x[1] for x in r if x[3]!='sure'))
        put(f'words_{n}.tsv','line\tword\tsigns\tclass\n'+''.join('\t'.join(x)+'\n' for x in r))
        put(f'decryption_{n}.txt',plain(n))
        for x in r:
            if x[3].startswith('D'):print(x)
    put('COUNT.txt','\n'.join(out)+'\n');print('\n'.join(out))
    if '--check' in sys.argv: print('same' if same else 'FILES DIFFER');sys.exit(not same)
