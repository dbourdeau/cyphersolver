import re
HEADS={143,144,153,158}  # premiers éléments de triplets (pages > 100), pas des lettres
def units(path):
    """Liste de (ligne, unité) ; unité = liste d'entiers d'un bloc entre points (009 : un groupe par point)."""
    txt=[]
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or ':' not in l: continue
        lid,s=l.split(':',1); s=re.sub(r'~~\d+~~\.?','',s).replace('?','')
        txt.append((lid.strip(),s))
    out=[]; cur=[]; curlid=None
    for lid,s in txt:
        for m in re.finditer(r'(\d+)\s*([.]?)',s):
            cur.append(int(m.group(1))); curlid=curlid or lid
            if m.group(2)=='.': out.append((curlid,cur)); cur=[]; curlid=None
    if cur: out.append((curlid,cur))
    return out
def classify(u):
    """Découpe une unité en segments : ('L',[codes]) lettres ou ('W',[nombres]) renvoi-mot."""
    segs=[]; i=0
    while i<len(u):
        n=u[i]
        if n<100 or n in HEADS:
            j=i
            while j<len(u) and (u[j]<100 or (j==i and u[j] in HEADS)): j+=1
            segs.append(('W',u[i:j])); i=j
        else:
            j=i
            while j<len(u) and u[j]>=100 and u[j] not in HEADS: j+=1
            segs.append(('L',u[i:j])); i=j
    return segs
def words(path):
    out=[]
    for lid,u in units(path):
        if lid.startswith('009'):
            out.append((lid,'L',u)); continue   # 009 : pas de coupures connues
        for k,seg in classify(u): out.append((lid,k,seg))
    return out
