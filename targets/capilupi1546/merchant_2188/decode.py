import sys,json,re
key=json.load(open("../capilupi1546/dudout/KEY-1555.json")); key.pop('_parse',None)
codes={k:v for k,v in key.items() if not k.startswith('_')}
L=max(len(k) for k in codes)
def split(seg):
    out=[];i=0
    while i<len(seg):
        for n in range(min(L,len(seg)-i),0,-1):
            if seg[i:i+n] in codes: out.append(seg[i:i+n]); i+=n; break
        else: out.append(seg[i]); i+=1
    return out
def dec(seg):
    return ''.join(codes.get(u,'#') if not codes.get(u,'').startswith('[') else '' for u in split(seg))
def gemini_runs(path, bar_breaks=False):
    """Return list of (folio, label, digits). Runs break at clear text; continue across lines."""
    runs=[];cur='';curlab=None;folio=None
    for l in open(path):
        l=l.rstrip('\n')
        if not re.match(r'^\d\d[rv]_\d\d ',l): continue
        lab,body=l.split(' ',1); f=lab[:3]
        if f!=folio:
            if cur: runs.append((curlab,cur)); cur=''
            folio=f
        body=re.sub(r'\(struck\)\^(\d+)',r'\1',body)   # interlinear correction replaces struck
        body=re.sub(r'\(struck\)|\(blot\)','',body)
        for tok in re.split(r'(\[[^\]]*\])',body):
            if tok.startswith('['):
                if cur: runs.append((curlab,cur)); cur=''
                continue
            for ch in tok:
                if ch.isdigit():
                    if not cur: curlab=lab
                    cur+=ch
                elif ch=='|' and bar_breaks and cur:
                    runs.append((curlab,cur)); cur=''
    if cur: runs.append((curlab,cur))
    return runs
if __name__=='__main__':
    for lab,d in gemini_runs(sys.argv[2], bar_breaks=len(sys.argv)>3):
        print(lab,len(d)); print('  ',dec(d))
