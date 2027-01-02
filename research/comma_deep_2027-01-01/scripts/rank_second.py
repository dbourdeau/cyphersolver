"""Ranks words of the second reading. usage: rank_second.py read_dir img_dir vocab_dir [rows]
Two tests on words of 5+ letters that neither model reads as a word known from other books:
 key    a key turns either reading, with at most one letter changed (two from 9 letters up), into a word found in 100+ books; real keys against wrong keys of the same kind
 split  runs of 3+ such words in a row on which the two models disagree, with few vowels, or many b f k p x
Writes nothing; prints counts, then the best rows with the image name."""
import sys,json,glob,os,collections,math,re,unicodedata,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import core
rd,im,vd=sys.argv[1:4];N=int(sys.argv[4]) if len(sys.argv)>4 else 40;DF=np.load(vd+'/df.npy',mmap_mode='r');A=core.A;V='aeiou'
X={}
for f in glob.glob(im+'/index_*.json'):X.update(json.load(open(f,encoding='utf8')))
def df(w):
    x=core.enc(w);return int(core.wdf(x,0,len(x),DF)) if len(x)<=24 else 0
def nm(t):return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c)).replace('v','u').replace('j','i').replace('w','u').replace('ſ','s')
def toks(t):return [w for w in re.split(r'[^a-zꝑꝓꝗꝙꝰ⁊ꝯꝵł̾᷑]+',nm(t)) if w]
K={'vowel+1':dict(zip('bfkpx',V)),'vowel-1':dict(zip('zdhnt',V)),'back':None,'ctl cglqr':dict(zip('cglqr',V)),'ctl mszgl':dict(zip('mszgl',V)),'ctl rcsgm':dict(zip('rcsgm',V)),'ctl dhtqn':dict(zip('dhtqn',V))}
def near(w):
    yield w,0
    for i in range(len(w)):
        for c in A:
            if c!=w[i]:yield w[:i]+c+w[i+1:],1
        yield w[:i]+w[i+1:],1
def tryk(w):
    """best word for each key; a key for vowels needs a word with at most one vowel left as written"""
    o={}
    for k,m in K.items():
        if k!='back' and (sum(c in V for c in w)>(1 if len(w)>=7 else 0) or sum(c in m for c in w)<2):continue
        d=w[::-1] if k=='back' else ''.join(m.get(c,c) for c in w);b=(0,'')
        for z,e in near(d):
            if len(z)<5:continue
            q=df(z)
            if q>=(100 if not e else 1000):b=max(b,((len(z)-3)*math.log10(q)*(1 if not e else .45),z))
        if b[0]:o[k]=b
    return o
C=collections.Counter();R=collections.defaultdict(list);S=[];np_=nl=0
for f in glob.glob(rd+'/*.json'):
    n=os.path.basename(f)[:-5];j=json.load(open(f,encoding='utf8'));np_+=1;me=X.get(n,{})
    for l in j['lines']:
        nl+=1;a,b=toks(l[4]),toks(l[6]);UA=[w for w in a if len(w)>=4 and w.isascii() and df(w)<=2];UB=[w for w in b if len(w)>=4 and w.isascii() and df(w)<=2]
        for w in dict.fromkeys(w for w in UA+UB if len(w)>=5):
            for k,(s,z) in tryk(w).items():C[k]+=1;R[k].append((s,w,z,n,l))
        t=nm(l[4]+' '+l[6]);L=[c for c in t if c in core.IX]
        if len(L)>=16 and len(UA)>=2 and len(UB)>=2:
            v=sum(c in V for c in L)/len(L);q=sum(c in 'bfkpx' for c in L)/len(L);kinds=sum(t.count(c)>=2 for c in 'bfkpx');S.append(((q-.1)*40*(kinds>=3)+(.36-v)*25+len(set(UA)-set(b))*.5,round(v,2),round(q,2),n,l))
print(np_,'pages',nl,'lines; words a key makes:',dict(C))
for k in K:print('  ',k,{t:sum(r[0]>=t for r in R[k]) for t in(3,5,7,9,11)})
def sh(n,l):m=X.get(n,{});return f"{m.get('id','?')[-34:]} {m.get('d0')} {m.get('page')} [{n}] {m.get('kind')} | {l[4][:90]} || {l[6][:90]}"
for k in('vowel+1','vowel-1','back'):
    print('\n==',k)
    for s,w,z,n,l in sorted(R[k],key=lambda r:-r[0])[:N]:print(round(s,1),w,'>',z,sh(n,l))
print('\n== odd lines')
for s,v,q,n,l in sorted(S,key=lambda r:-r[0])[:N*2]:print(round(s,1),v,q,sh(n,l))
