"""Word ledger and counts of one dispatch.
usage: python3 build_ledger.py name words.txt cipher.txt clear.txt same_words.tsv key.tsv [ledger_out.tsv] [--loose]
words.txt divides the cipher into words by hand; the program checks that its groups are exactly those of the copy, then judges each word:
 key    everything is given by the key, nothing corrected: letters of numbers exactly (u v w together, i j y together, umlaut = vowel + e); a code
        word gives the stem (first four letters) if the word is one code; a word made of several parts must come out exactly. With --loose a code
        inside such a word may also count without its ending;
        a group without a value makes a hole, except the null classes ba. bb. ca. ql. rs.
 clear  place and letters: a run of holes lies between two words that the clear of the time also has, with exactly as many clear words between them as in the run, the
        same words in the same order (endings may differ), and the letters that the numbers give all stand in the word, in that order.
 place  the same, but the letters that the key gives do not all stand in the word (a mute group with a letter in the key, or a slip).
 wide   the clear has the word there, but the number of words or a neighbour differs. Apart, never in a strict count.
 hole   the rest.
same_words.tsv: kind, a, b, reason. kind clear: a in the clear is rewritten b (abbreviations); word: a in our reading stands for b in the clear;
 wide: a = word, b = what the clear has; every wide word is given by hand with its reason."""
import re,sys,unicodedata,difflib
def norm(s,col=False):
    s=unicodedata.normalize('NFD',s.lower().replace('ß','ss')); s=re.sub('([mn])\u0304',r'\1\1',s); s=re.sub('([aou])\u0308',r'\1e',s)
    s=''.join(c for c in s if c.isascii() and c.isalpha()).translate(str.maketrans('vwyj','uuii'))
    return re.sub(r'(.)\1+',r'\1',s) if col else s
LOOSE='--loose' in sys.argv
ENDS=('en','em','er','es','e','n','s')
def cut(x):
    for e in ENDS:
        if x.endswith(e) and len(x)-len(e)>=3: return x[:-len(e)]
    return x
def stem(w):
    x=norm(w,1)
    for _ in range(2): x=cut(x)
    return x
def sub(a,b):
    i=iter(b); return all(c in i for c in a)
TOK=r"[^\W\d_](?:[^\W\d_]|[\u0304\u0308']|(?<=\w)\u2019)*"
def judge(W,g,key,NULL):
    """(read by the key, what the key shows, groups without value, letters of the numbers)"""
    bad=[x for x in g if x not in key and not (len(x)==3 and x[:2] in NULL)]
    parts=[(x.isdigit(),norm(key[x])) for x in g if key.get(x)]
    show=''.join(p for _,p in parts); lets=''.join(p for n,p in parts if n); w=norm(W)
    if bad or not show: return False,show,bad,lets
    if len(parts)==1 and not parts[0][0]:
        k=min(len(show),4 if w[:3]!='sei' else 3); return w[:k]==show[:k],show,bad,lets
    if show==w: return True,show,bad,lets
    if not LOOSE or all(n for n,_ in parts): return False,show,bad,lets
    col=lambda s:re.sub(r'(.)\1+',r'\1',s)
    alts=['']
    for n,p in parts:
        alts=[a+b for a in alts for b in ([p] if n else {p,cut(p)})]
    return any(a==w or col(a)==col(w) for a in alts),show,bad,lets
def cleartoks(path,rules,vocab):
    s='\n'.join(l for l in open(path,encoding='utf8').read().split('\n') if l[:1]!='#')
    s=re.sub(r'\[[^\]]*\]','',s); s=re.sub(r'~~.*?~~','',s,flags=re.S); s=s.replace('^','').replace('(?)','')
    def j(m):
        a,b=m[1],m[3]
        if m[2]!=',' : return a+b
        return a+b if stem(a+b) in vocab and b[0].islower() else a+', '+b
    s=re.sub(r"([^\W\d_]+)(,,|[,=-])[ ]*\n[ ]*[,=]*([^\W\d_]+)",j,s)
    s=re.sub(r'\s+',' ',s)
    for a,b in rules: s=s.replace(a,b)
    return re.findall(TOK,s)
def main():
    sys.argv=[a for a in sys.argv if a!='--loose']
    from groups import groups
    from decode import load,NULL
    t,fw,fc,fk,fs,fkey=sys.argv[1:7]; key=load(fkey)
    R=[l.split('\t') for l in open(fs,encoding='utf8').read().splitlines()[1:]]; R=[r[1:] for r in R if r[0]==t]
    G=[g for p,g,k,d in groups(fc) if k!='c']; PL=[p for p,g,k,d in groups(fc) if k!='c']
    U=[];pos=0
    for l in open(fw,encoding='utf8'):
        if l[0]=='#': continue
        for m in re.finditer(r"(\S+?)?\{([^}]*)\}|("+TOK+")",l):
            if m[3]:
                if not re.fullmatch('[IVX]+',m[3]): U.append((m[3],None,''))
                continue
            g=m[2].split(); assert G[pos:pos+len(g)]==g,(m[0],G[pos:pos+len(g)]); p=PL[pos]; pos+=len(g)
            if not m[1]: assert all(not key.get(x) for x in g); continue
            if m[1][0]=='=': U.append((m[1][1:],None,'')); continue
            U.append((m[1],g,p))
    assert pos==len(G),(pos,len(G))
    word={r[1]:r[2] for r in R if r[0]=='word'}
    A=[];own=[]
    for i,(w,g,_) in enumerate(U):
        if w[0]=='<': A.append(w);own.append(i);continue
        for x in word.get(w,w).replace('_',' ').split(): A.append(stem(x));own.append(i)
    C=cleartoks(fk,[r[1:3] for r in R if r[0]=='clear'],{a for a in A})
    B=[stem(x) for x in C]; first={};last={}
    for q,i in enumerate(own): first.setdefault(i,q);last[i]=q
    m={}
    for a,b,n in difflib.SequenceMatcher(None,A,B,False).get_matching_blocks():
        for q in range(n): m[a+q]=b+q
    wide={(r[1],r[2]):r[3] for r in R if r[0]=='wide'}; used=set()
    J={i:judge(w,g,key,NULL) for i,(w,g,_) in enumerate(U) if g}
    J={i:(False,)+x[1:] if U[i][0][0]=='<' else x for i,x in J.items()}
    res={i:'key' if x[0] else 'hole' for i,x in J.items()}; i=0
    while i<len(U):
        if res.get(i)!='hole': i+=1; continue
        j=i
        while res.get(j)=='hole': j+=1
        l=m.get(last[i-1]) if i else -1; r=m.get(first[j]) if j<len(U) else len(B)
        n=(first[j] if j<len(U) else len(A))-first[i]
        if l is not None and r is not None and r-l-1==n and A[first[i]:first[i]+n]==B[l+1:r]:
            for q in range(i,j):
                cw=''.join(norm(x) for x in C[l+1+first[q]-first[i]:l+1+last[q]+1-first[i]])
                codes=[norm(key[x]) for x in U[q][1] if not x.isdigit() and key.get(x)]
                if (sub(J[q][3],cw) or sub(J[q][3],norm(U[q][0]))) and all(cut(norm(c,1))[:4] in norm(U[q][0],1) for c in codes): res[q]='clear+'
                else: res[q]='place'
        i=j
    out=[]
    for i,(w,g,p) in enumerate(U):
        if not g: continue
        s=res[i].strip('+'); c=' '.join(C[m[q]] for q in range(first[i],last[i]+1) if q in m); note=''
        for (a,b),why in wide.items():
            if a==w and s in('hole','place'): s='wide' if s=='hole' else s; note=why; c=c or b; used.add((a,b))
        out.append([t,p,w,' '.join(g),J[i][1],s,c,note,' '.join(J[i][2])])
    N=len(out); n={s:sum(x[5]==s for x in out) for s in ('key','clear','place','wide','hole')}; k=n['key'];c=k+n['clear'];e=c+n['place'];d=e+n['wide']
    print(f"{t}: ciphered words {N}; key alone {k} ({k/N:.1%}); with the clear, place and letters {c} ({c/N:.1%}); place alone {e} ({e/N:.1%}); wide {d} ({d/N:.1%}); holes left {n['hole']}")
    for x in out:
        if x[5] in('hole','wide','place'): print('  ',x[5],x[1],x[2],'{'+x[3]+'}','key: '+x[4] if x[4] else '','| '+x[7] if x[7] else '')
    if set(wide)-used: print('  not used:',set(wide)-used)
    if len(sys.argv)>7:
        with open(sys.argv[7],'w',encoding='utf8') as f:
            f.write('no\ttext\tplace\tword\tgroups\tletters_or_words_of_the_key\tread_by\tclear\tnote\tgroups_without_value\n')
            for q,x in enumerate(out,1): f.write(f'{q}\t'+'\t'.join(x)+'\n')
    if '-d' in sys.argv: # differences, for the reader
        for tag,a1,a2,b1,b2 in difflib.SequenceMatcher(None,A,B,False).get_opcodes():
            if tag!='equal': print('   D',' '.join(dict.fromkeys(U[own[q]][0] for q in range(a1,a2))),'||',' '.join(C[b1:b2]))
if __name__=='__main__': main()
