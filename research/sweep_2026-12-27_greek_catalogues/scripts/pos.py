import sys,re,unicodedata
sys.stdout.reconfigure(encoding='utf8')
t=open(sys.argv[1],encoding='utf8',errors='replace').read()
def st(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('ς','σ')
u=st(t) 
# map by lines to stay aligned
L=t.split('\n'); 
for i,l in enumerate(L):
    s=st(l)
    for q in sys.argv[2:]:
        if re.search(q,s):
            # nearest preceding codex heading and page header
            c=[x for x in L[max(0,i-400):i] if re.match(r'^\s*\d{4}\. +\d+\.',x)]
            h=[x.strip() for x in L[max(0,i-250):i+250] if re.search(r'ΚΩΔΙΚΕΣ|ΒΙΒΛΙΟΘΗΚ|ΠΙΝΑΞ',x)]
            print(i,q,'|',l.strip()[:120],'| cod',c[-1].strip() if c else None,'|',h[:4])
