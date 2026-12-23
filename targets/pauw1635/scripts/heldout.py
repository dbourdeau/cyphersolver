import sys,os,difflib,unicodedata
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from key import *
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
def load(f): return [l.rstrip('\n').split('\t') for l in open(os.path.join(D,f)) if l.strip() and l[0]!='#']
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if c.isalpha() and c.isascii())
    return s.replace('ij','y').replace('v','u').replace('j','i')
def score(rows,key):
    m=n=0
    for g,t in rows:
        g=g.split('.')
        if len(g)<3: continue                       # letters only; one- and two-group words are not scored
        d=norm(dec(g,key)); t=norm(t)
        if t=='uoors': d=d[:5]                      # gloss abbreviated
        m+=sum(b.size for b in difflib.SequenceMatcher(None,d,t,autojunk=False).get_matching_blocks()); n+=max(len(d),len(t))
    return m/n,n
if __name__=='__main__':
    for f in ('gloss_train.tsv','gloss_heldout.tsv'):
        r=load(f); s,n=score(r,rule()); c=sorted(score(r,shuffled(i))[0] for i in range(200))
        print(f,'letters compared',n,'true key %.4f'%s,'controls: best %.4f mean %.4f'%(c[-1],sum(c)/200))
    if '-v' in sys.argv:
        for f in ('gloss_train.tsv','gloss_heldout.tsv'):
            for g,t in load(f):
                w=g.split('.'); print(f[6:9],g,dec(w,rule()) if len(w)>1 else WORDS.get(g,'[not in key]'),'|',t,sep='\t')
