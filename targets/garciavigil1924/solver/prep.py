import sys, random, re, unicodedata
sys.path.insert(0,'.')
from parse import parse, runs
def realruns(pages, path='../transcription_blind.txt'):
    rs=runs(parse(path,pages))
    return [[x for x in r if x!='??'] for r in rs]
def write(rs, out):
    vals=sorted(set(x for r in rs for x in r)); idx={v:i for i,v in enumerate(vals)}
    with open(out,'w') as f:
        f.write(f"{len(vals)}\n")
        for r in rs: f.write(' '.join(str(idx[x]) for x in r)+'\n')
    return vals
def spanish_text(n, seed):
    t=open('es_clean.txt').read()
    random.seed(seed); s=random.randrange(len(t)//4, len(t)-n-10); return t[s:s+n]
def plant(rs, seed, nvals=69):
    L=[len(r) for r in rs]; txt=spanish_text(sum(L), seed)
    from collections import Counter
    c=Counter(txt); random.seed(seed+1)
    vals=[f"{v:02d}" for v in random.sample(range(1,100), nvals)]
    # homophones proportional to frequency, at least 1 per occurring letter
    letters=sorted(c, key=lambda k:-c[k]); alloc={l:1 for l in letters}
    rest=nvals-len(letters)
    for _ in range(rest):
        l=max(letters,key=lambda k:c[k]/alloc[k]); alloc[l]+=1
    table={}; i=0
    for l in letters:
        table[l]=vals[i:i+alloc[l]]; i+=alloc[l]
    ct=[random.choice(table[ch]) for ch in txt]
    out=[];p=0
    for n in L: out.append(ct[p:p+n]); p+=n
    return out, txt
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='real':
        rs=realruns(sys.argv[2].split(',')); vals=write(rs, sys.argv[3]); print(' '.join(vals))
    elif mode=='plant':
        rs=realruns(sys.argv[2].split(',')); pr,txt=plant(rs,int(sys.argv[4])); write(pr,sys.argv[3]); print(txt)
    elif mode=='shuffle':
        rs=realruns(sys.argv[2].split(',')); flat=[x for r in rs for x in r]; random.seed(int(sys.argv[4])); random.shuffle(flat)
        out=[];p=0
        for r in rs: out.append(flat[p:p+len(r)]); p+=len(r)
        write(out,sys.argv[3])
