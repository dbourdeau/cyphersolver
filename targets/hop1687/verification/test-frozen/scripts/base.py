import sys,re
def load(p):
    out=[]
    for l in open(p):
        if l.startswith('#'): continue
        for t in l.split():
            if t!='/': out.append(int(t))
            elif out: pass
    return out
def segs(n):
    s=[];k=None;c=[]
    for x in n:
        if x<25:
            if k is not None: s.append((k,c))
            k=x;c=[]
        else: c.append(x)
    s.append((k,c)); return s
if __name__=='__main__':
    import difflib
    a=load(sys.argv[1]);b=load(sys.argv[2]); print(len(a),len(b))
    for o in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if o[0]!='equal': print(o,a[o[1]:o[2]],b[o[3]:o[4]])
    for k,c in segs(b): print(k,len(c),c)
