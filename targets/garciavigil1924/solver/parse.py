import re,sys
def parse(path, pages=None, pick=0):
    """returns list of (page, items) where items are ('n',str) or ('w',str); {a/b} -> choice pick (0 = first)"""
    out=[]; page=None
    for line in open(path):
        line=line.rstrip('\n')
        if line.startswith('# p'): page=line[2:].strip(); continue
        if line.startswith('#') or not line.strip(): continue
        if pages and page not in pages: continue
        s=re.sub(r'~[^~]*~','',line)
        for tok in re.findall(r'\[[^\]]*\]|\{[^}]*\}|\d\d',s):
            if tok.startswith('['): out.append((page,'w',tok[1:-1]))
            elif tok.startswith('{'):
                opts=tok[1:-1].split('/')
                out.append((page,'n',opts[0] if opts[0]!='??' else '??','doubt'))
            else: out.append((page,'n',tok))
    return out
def runs(items):
    """split into cipher runs between clear words"""
    rs=[];cur=[];ctx=[]
    for it in items:
        if it[1]=='n': cur.append(it[2])
        else:
            if cur: rs.append(cur); cur=[]
    if cur: rs.append(cur)
    return rs
