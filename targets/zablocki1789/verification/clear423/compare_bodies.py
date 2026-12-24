"""compare_bodies.py (run in targets/zablocki1789): first and last scan of each Warsaw clear copy in ZbPop 423 against our sixteen published
decryptions. Figure: share of the letters of the page that stand in common runs of 6 letters or more with the S/P values of the despatch of the same number, then the
best share with any of the fifteen others. One AI copyist per page, who did not see the decryptions."""
import re,difflib,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae')); return re.sub('[^a-z]','',''.join(c for c in s if unicodedata.category(c)!='Mn'))
U={48:(246,247),50:(255,256),51:(268,271),52:(272,275),53:(276,278),54:(282,285),55:(288,290),56:(291,295),57:(297,301),58:(306,307),59:(308,310),60:(315,318),61:(321,322),62:(323,325),63:(326,329),64:(339,340)}
T={}
for f in('E1','E2'):
    for l in open(f'verification/clear423/ERRATUM_{f}.txt',encoding='utf-8'):
        m=re.match(r'z423_s(\d+)[LR]\d+ (.*)',l)
        if m: T.setdefault(int(m[1]),[]).append(m[2])
D={}
for n in U:
    f='decryptions/'+('lot2/' if n not in(58,60,62,64) else '')+f'DECODE_No{"50x" if n==48 else n}.txt'
    t=''.join(' '.join(l.split()[1:]) for l in open(f,encoding='utf-8') if l[0]!='#'); t=re.sub(r'\[[^\]]*\]|\{[^}]*\}|\([^)]*\)','#',t); D[n]=''.join('#' if p=='#' else norm(p) for p in re.split('(#)',t))
def cov(c,d): return sum(b.size for b in difflib.SequenceMatcher(None,c,d,autojunk=False).get_matching_blocks() if b.size>=6)/len(c)
print('no page letters own best_other(other)')
for n,(a,b) in U.items():
    for v in(a,b):
        c=norm(' '.join(T.get(v,[])))
        if len(c)<60: print(n,v,'short',len(c)); continue
        s={k:cov(c,D[k]) for k in D}; o=max((x for x in s if x!=n),key=s.get); print(n,v,len(c),round(s[n],3),round(s[o],3),f'(No {o})')
