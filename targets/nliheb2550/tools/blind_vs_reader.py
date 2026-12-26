"""Reader's letters (signs column) against the frozen key applied to the blind shape transcription, line by line."""
import re,sys,os,difflib,csv
KEY=dict(l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[1],encoding='utf8') if not l.startswith('#') and '\t' in l)
B=sys.argv[2]; O=sys.argv[3]; V='-v' in sys.argv
def fold(s): return re.sub('[^a-z]','',s.lower()).replace('ch','C').replace('x','C').replace('v','u').replace('w','u').replace('th','h').replace('j','i').replace('C','c')
T=[0,0,0.0,0]
for p in ('134R','151L','153L','158R'):
    if not os.path.exists(f'{O}/{p}.tsv'): continue
    dec={}
    for l in open(f'{B}/{p}.txt',encoding='utf8'):
        m=re.match(r'\s*(\d+):\s*(.*)',l)
        if m: dec[int(m[1])]=[fold(''.join(KEY.get(x,'?') for x in w.split())) for w in m[2].split('|') if w.split() and w.split()!=['.']]
    rd={}
    for l in open(f'{O}/{p}.tsv',encoding='utf8').read().split('\n')[1:]:
        c=l.split('\t')
        if len(c)>3 and c[0].isdigit(): rd[int(c[0])]=[fold(w) for w in c[2].split() if fold(w)]
    n=ex=0; chars=0; tot=0
    for k in sorted(set(dec)&set(rd)):
        a=''.join(rd[k]); b=''.join(dec[k]); s=difflib.SequenceMatcher(None,a,b,autojunk=False)
        chars+=sum(x.size for x in s.get_matching_blocks()); tot+=max(len(a),len(b))
        n+=len(rd[k]); ex+=sum(w in dec[k] for w in rd[k])
        if V: print(p,k,' '.join(rd[k]),'||',' '.join(dec[k]))
    T[0]+=n;T[1]+=ex;T[2]+=chars;T[3]+=tot
    print(p,'lines',len(set(dec)&set(rd)),'words',n,'identical',ex,f'{ex/n:.3f}','letters agree',f'{chars/tot:.3f}', 'lines only in one:',sorted(set(dec)^set(rd)))
print('all: words',T[0],'identical',T[1],round(T[1]/T[0],3),'letters',round(T[2]/T[3],3))
