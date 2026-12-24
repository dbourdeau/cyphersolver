# S2-BC test 1: are hands B and C system A in another hand? Tokenise with the S2-02 structure rules (tok.py, unchanged copy) and decode with key v1.1 (v1.0 values + new_in_v1.1), unchanged.
# python3 -I test_keyA.py KEYv1.1 rawdir
import sys,json,re,glob,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tokA import tok
K=json.load(open(sys.argv[1],encoding='utf-8'))
key=dict(K['values']); key.update({k:v['value'] for k,v in K['new_in_v1.1'].items()})
def clean(f):
    out=[]
    for l in open(f,encoding='utf-8'):
        if l[0]=='[': continue
        l=re.sub(r'\{[^}]*\}','',l); l=re.sub(r"[' ]",'',l); out.append(l)
    return out
def units(f):
    o,odd=tok(clean(f)); toks=' '.join(o).split()
    return toks,odd
def decode(toks):
    words=[];w=[]
    i=0;n=k=0
    while i<len(toks):
        t=toks[i]
        if t in('/','|','.',':') or t.endswith('!'):
            if t=='/' or t in '.:' or t.endswith('!'):
                if w: words.append(w); w=[]
            i+=1; continue
        c=t.replace('?','')
        if len(c)==2 and c[0]=='9' and i+1<len(toks) and re.fullmatch(r'\d\d\??',toks[i+1]): c=c+toks[i+1].replace('?',''); i+=1
        n+=1; k+=c in key; w.append(key.get(c,'<'+c+'>')); i+=1
    if w: words.append(w)
    return words,n,k
if __name__=='__main__':
    for f in sorted(glob.glob(sys.argv[2]+'/R*.txt')):
        toks,odd=units(f); words,n,k=decode(toks)
        seps=toks.count('/')
        print(os.path.basename(f),'units=%d in_key=%d (%.1f%%) terminators=%d flagged_lone=%d mean_units_per_word=%.2f'%(n,k,100*k/n,seps,odd,n/max(1,len(words))))
        print('   ',' '.join(''.join(w) for w in words)[:700]); print()
