"""Align the second gloss copy with the reading, letter by letter; class of each cipher word given by the key alone.
python align2.py words.tsv gloss_second_copy.txt"""
import sys,re,csv,difflib
rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
g=''
for l in open(sys.argv[2],encoding='utf-8'):
    l=re.sub(r'^\d\d ','',l.rstrip('\n'))
    l=re.sub(r'\{sign: (\w+)\}',r' \1 ',l); l=re.sub(r'\[[^\]]*\]','',l)
    l=l.replace('ā','a').replace('^','').lower()
    g+=re.sub('[^a-z]','',l)
clean=lambda w: re.sub('[^a-z]','',re.sub(r'<(\w)>',r'\1',w).lower())
W=[clean(r['reading']) for r in rows]; t=''.join(W)
m=[None]*(len(t)+1)
ops=difflib.SequenceMatcher(None,t,g,autojunk=False).get_opcodes()
def pos(i,end):
    for tag,a,b,c,d in ops:
        if a<=i<b or (end and a<i<=b): 
            return c+min(i-a,d-c) if not(end and i==b) else d
    return len(g)
norm=lambda w: re.sub(r'(.)\1+',r'\1',w)
def same(a,b):
    a,b=norm(a),norm(b)
    if a==b: return True
    return len(a)==len(b)>2 and a[:-1]==b[:-1] and {a[-1],b[-1]} in ({'i','e'},{'o','u'})
i=0; n={'same':0,'differs':0,'absent':0}
for r,w in zip(rows,W):
    s=g[pos(i,False):pos(i+len(w),True)]; i+=len(w)
    hole=r['gloss against signs']=='hole'
    c='same' if same(w,s) else ('absent' if not s else 'differs')
    if not hole: n[c]+=1
    if hole or c!='same': print(r['n'],r['reading'],s or '-','HOLE' if hole else c,sep='\t')
print(n,sum(n.values()))
