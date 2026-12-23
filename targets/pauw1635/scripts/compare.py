"""Frozen decode against the clear copy of 3907 (reader C), letter alignment, then clear words fully covered."""
import sys,os,re,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from key import *; from decode import words,D
from heldout import norm
def clear():
    t=''
    for l in open(os.path.join(D,'clear_3907_reader_C.txt')):
        if l[0]=='#' or l.startswith('361M'): continue
        s=re.sub(r'\[one word.*?\]','',l.rstrip('\n').split(' ',1)[1]).replace('(?)','')
        s=re.sub(r'-$','',s.strip()); t+=s+' '
    return t.split()
C=clear(); i0=2                                    # cipher begins at "fera"; "Le Roy" is the opening sign
C=C[i0:]
def run(key):
    s=''
    for w in words(): s+=''.join(key.get(int(g),'?') if g.isdigit() and len(g)==2 else '#' for g in w)
    s=s.replace('v','u').replace('j','i')
    c='';span=[]
    for w in C:
        n=norm(w); span.append((len(c),len(c)+len(n),w)); c+=n
    ok=[0]*len(c)
    for b in difflib.SequenceMatcher(None,c,s,autojunk=False).get_matching_blocks():
        for k in range(b.size): ok[b.a+k]=1
    ex=sum(1 for a,b,w in span if b>a and all(ok[a:b])); tot=sum(1 for a,b,w in span if b>a)
    return sum(ok)/len(c),ex,tot,[(w) for a,b,w in span if b>a and not all(ok[a:b])]
if __name__=='__main__':
    l,ex,tot,bad=run(rule()); print('letters of the clear found in order %.4f ; clear words exact %d / %d = %.4f'%(l,ex,tot,ex/tot)); print(' '.join(bad))
    c=[run(shuffled(i))[:2] for i in range(200)]; print('200 controls: best letters %.4f, best words %d'%(max(x[0] for x in c),max(x[1] for x in c)))
