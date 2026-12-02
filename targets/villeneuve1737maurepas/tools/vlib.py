"""Villeneuve 1737 tooling: parsing transcriptions, building passages. No key inside."""
import re,json,unicodedata,difflib
import os
# Paths are relative to the target folder (the parent of tools/): transcription files in blind/ and key_source/,
# frozen key K2 = key.tsv (columns code, value_K2, status), sign check in sign_check/.
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def F(name):
    for sub in ('blind','key_source'):
        p=os.path.join(ROOT,sub,name)
        if os.path.exists(p): return p
    raise FileNotFoundError(name)
def load_k2():
    """K2 as frozen (prereg/SHA256SUMS: KEY-K2-frozen.tsv = key.tsv without its value_K1 column)."""
    K={};ST={}
    rows_=open(os.path.join(ROOT,'key.tsv'),encoding='utf-8').read().split('\n')
    h=rows_[0].split('\t'); ic,iv,ist=h.index('code'),h.index('value_K2'),h.index('status')
    for l in rows_[1:]:
        if not l: continue
        a=l.split('\t'); K[a[ic]]='' if a[iv]=='-' else a[iv]; ST[a[ic]]=a[ist]
    return K,ST
def load_merged(sign_check=False):
    """blind/merged_cipher.json (frozen 20 Nov, sha256 9f9ff8ee...). With sign_check=True, the nine target groups
    confirmed by the blind sign check of 23 Nov 2026 (sign_check/sheet-V-results.tsv) get their settled code and
    the status 'planche-sure', as the integration clause of sign_check/sheet-V-rule.md says."""
    M=json.load(open(F('merged_cipher.json')))
    if sign_check:
        for ln in open(os.path.join(ROOT,'sign_check','sheet-V-results.tsv'),encoding='utf-8').read().split('\n')[1:]:
            a=ln.split('\t')
            if len(a)<7 or not a[1].startswith('target') or a[6]!='confirmed': continue
            code=a[2].split()[0]; pg,lp=a[3].split(); l,i=lp[1:].split('/'); l,i=int(l),int(i)
            g=[x for x in M[pg] if x[0]==l][i-1]; g[1]=code; g[2]='planche-sure'
    return M
def parse(path):
    pages={};cur=None
    for ln in open(path,encoding='utf-8'):
        ln=ln.rstrip('\n')
        m=re.match(r'#\s*(\d{4}[LRS])\s*$',ln)
        if m: cur=m.group(1); pages[cur]=[]; continue
        if cur is None or ln.startswith('#') or not ln.strip(): continue
        m=re.match(r'L(\d+)(?:-L\d+)?\s+([CGTN]):\s?(.*)$',ln)
        if not m: continue
        no,k,p=int(m.group(1)),m.group(2),m.group(3)
        if k=='C': pages[cur].append((no,'C',re.findall(r'«[^»]*»|\[G\]|\S+',p)))
        else: pages[cur].append((no,k,p))
    return pages
def nz(s):
    s=re.sub(r'‹…›','#',s); s=s.replace('‹','').replace('›','')
    s=re.sub(r'\[\?\]','',s); s=re.sub(r'~[^~]*~','',s)
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.lower().replace('j','i').replace('v','u')
    return re.sub(r'[^a-z#]','',s)
def cc(t):
    t=t.split('|')[0]; d=re.sub(r'[^0-9]','',t.split('^')[0])
    return d if d else '?'
def rows(pages_list, gloss_file=None):
    """per cipher line: codes (merged), gutter flag, gloss (careful)"""
    if gloss_file is None: gloss_file=F("gloss_careful.txt")
    M=load_merged()
    A=parse(F("passA_witness.txt")); A.update(parse(F("passA_targets.txt")))
    G=parse(gloss_file) if gloss_file else {}
    out=[]
    for pg in pages_list:
        gl={no:p for no,k,p in G.get(pg,[]) if k=='G'}
        for no,k,p in A[pg]:
            if k!='C': continue
            codes=[t for (l,t,s) in M[pg] if l==no]
            out.append(dict(pg=pg,no=no,codes=codes,gutter=('[G]' in p),
                            clear=[x for x in p if x.startswith('«')],raw=p,gloss=gl.get(no,'')))
    return out
def passages(rs):
    """page-level concatenation: codes stream with GAP at gutter losses; gloss stream (# = lacuna)"""
    P={}
    for r in rs:
        p=P.setdefault(r['pg'],{'codes':[],'g':''})
        p['g']+=nz(r['gloss'])
        p['codes']+=[cc(t) for t in r['codes']]+(['GAP'] if r['gutter'] else [])
    return P

def chunks(rs, nlines=3):
    """non-overlapping chunks of consecutive cipher lines of a page (a line without gloss is kept
    with the following line); returns list of {'codes','g'}"""
    out=[]; cur=None; cnt=0; pg=None
    for r in rs:
        if cur is None or r['pg']!=pg or (cnt>=nlines and prev_has_gloss):
            if cur and cur['codes']: out.append(cur)
            cur={'codes':[],'g':'','pg':r['pg']}; cnt=0; pg=r['pg']
        cur['g']+=nz(r['gloss'])
        cur['codes']+=[cc(t) for t in r['codes']]+(['GAP'] if r['gutter'] else [])
        cnt+=1; prev_has_gloss=bool(r['gloss'].strip())
    if cur and cur['codes']: out.append(cur)
    return out
