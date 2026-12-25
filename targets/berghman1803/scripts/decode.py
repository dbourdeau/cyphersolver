"""decode.py TRANSFILE... : apply the frozen BEST system (frozen/SYSTEM.md) to transcriptions; prints each cipher word with its decode.
Runs: consecutive {..} words separated only by whitespace . : , ; or line ends form one run (key runs on); anything else restarts at B.
Lines beginning ^ (interlinear clear words) and # are ignored; text after # is a comment."""
import re,sys
A='abcdefghiklmnopqrstuvwxyz'; K=(2,5,18,19)
def norm(w): return w.lower().replace('ÿ','y').replace('ij','y').replace('j','i')
def runs(text):
    body='\n'.join(l.split('#')[0] for l in text.split('\n') if not l.lstrip().startswith(('^','#')))
    out=[];cur=[];pos=0
    for m in re.finditer(r'\{([^}]*)\}',body):
        gap=body[pos:m.start()]
        if cur and re.search(r'[^\s.:,;]',gap): out.append(cur);cur=[]
        cur.append(m.group(1).strip()); pos=m.end()
    if cur: out.append(cur)
    return out
def dec_run(ws,start=0):
    k=start;res=[]
    for w in ws:
        o=''
        for c in norm(w):
            if c in A: o+=A[(A.index(c)-K[k%4])%25]; k+=1
            elif c=='?': o+='?'; k+=1
            else: o+=c
        res.append(o)
    return res
if __name__=='__main__':
    for f in sys.argv[1:]:
        print('==',f)
        for r in runs(open(f).read()):
            print(' | '.join(f'{w}={d}' for w,d in zip(r,dec_run(r))))
