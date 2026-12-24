#!/usr/bin/env python3
# usage: python3 -I -B align.py READINGDIR CLEARDIR   (rule: REGLE.md / RULE.md, sections 2-4)
# Splits reading and clear into words, aligns them, prints one line per item. No verdict here except EQUAL.
import sys,re,unicodedata,difflib
WIN={'43':("L'avant dernier","substitués."),'45':("L'Affaire du Chevalier","Majesté en a."),'65':("Le sieur de Berkenroode est","nouvelles Alliances.")}
ABB={'mrs':'messieurs','monsr':'monsieur','mr':'monsieur','messrs':'messieurs','sr':'sieur'}
# Moved by hand, against us (rule 5, doubt): « vertus de [...] » / « Vertus du Comte de Bentinck ». Group 97, unread, stands
# again under « au Comte de Bentinck »: it covers the title, so « de » faces « du », not the second « de ».
PIN={('65',143):('de','du')}
def norm(w):
    w=''.join(c for c in unicodedata.normalize('NFD',w.lower()) if not unicodedata.combining(c))
    w=re.sub('[^a-z]','',w); w=ABB.get(w,w)
    return w.replace('v','u').replace('j','i').replace('y','i')
def words(t):   # -> list of words of a plain string
    t=re.sub(r"[’']","' ",t); t=t.replace('-',' ')
    return [x for x in (re.sub(r"[^\w\[\]]",'',w) for w in t.split()) if x]
def clear(path,n):
    L=[l.rstrip('\n') for l in open(path,encoding='utf-8') if not l.startswith('#')]
    s='\n'.join(L); s=re.sub(r'(M|Mons|S)\.(rs|r|t)',r'\1\2',s)
    s=s.replace('main\ntenant','maintenant').replace('Par(tisans)','Partisans')
    s=re.sub(r'(?<=\w)[-=]\n','',s).replace('\n',' ')
    a,b=WIN[n]; i=s.index(a); j=s.index(b,i)+len(b); s=s[i:j]
    s=s.replace('aura-t-i[...]','aura il')
    for x,y in (('po[...]','pour'),('vend[...]','vend'),('aur[...]','aura'),('Cornab[...]','Cornabé'),('quelqu[...]','quelque'),('Gré[?]','Gré')): s=s.replace(x,y)
    assert '[' not in s,s
    return words(s)
def reading(path,n):
    s=open(path,encoding='utf-8').read().split('```')[1]
    L=[re.sub(r'^\d+\. ?','',l).strip() for l in s.strip().split('\n')]
    out=L[0]
    for l in L[1:]:
        if l.startswith('-') and not out.endswith('-'): l=l.split(' ',1)[1] if ' ' in l else ''   # repeated piece
        if out.endswith('-'): out=out[:-1]+(l[1:] if l.startswith('-') else l) if not out.endswith('t-') else out[:-1]+' '+l.lstrip('-')
        else: out+=' '+l
    out=out.replace('aura-t','aura').replace('aura t','aura')
    out=re.sub(r'(\w+)\[\.\.\.\]',r'[...]',out); out=re.sub(r'\[\.\.\.\](\w+)','[...]',out)
    it=[]
    for w in re.findall(r"\[\?[^\]]+\]|\[\.\.\.\]|[^\s\[\]]+",re.sub(r"[’']","' ",out)):
        if w=='[...]': it.append(('unread','[...]'))
        elif w.startswith('[?'): it.append(('probable',w[2:-1]))
        else:
            for x in words(w): it.append(('sure',x))
    return it
def sim(a,b): return 0.01+difflib.SequenceMatcher(None,a,b).ratio()
def align(R,C):
    I=[k for k,x in enumerate(R) if x[0]!='unread']; r=[norm(R[k][1]) for k in I]; c=[norm(w) for w in C]
    n,m=len(r),len(c); S=[[0]*(m+1) for _ in range(n+1)]
    f=lambda i,j: 100 if r[i]==c[j] else sim(r[i],c[j])
    for i in range(n-1,-1,-1):
        for j in range(m-1,-1,-1): S[i][j]=max(S[i+1][j],S[i][j+1],f(i,j)+S[i+1][j+1])
    M={};i=j=0
    while i<n and j<m:
        hole=I[i]>0 and R[I[i]-1][0]=='unread'      # equal cost: words go to the hole before the item
        if hole and abs(S[i][j]-S[i][j+1])<1e-9: j+=1
        elif abs(S[i][j]-(f(i,j)+S[i+1][j+1]))<1e-9: M[I[i]]=j;i+=1;j+=1
        elif abs(S[i][j]-S[i][j+1])<1e-9: j+=1
        else: i+=1
    return M
def rows(n,rd,cd):
    R=reading(f'{rd}/reading_n{n}.md',n); C=clear(f'{cd}/cleartext_n{n}.txt',n); M=align(R,C)
    for (p,k),(a,b) in PIN.items():
        if p==n: assert R[k-1][1]==a; M[k-1]=next(j for j in range(M[k-2]+1,len(C)) if C[j]==b)
    out=[]; j=0
    k=0
    while k<len(R)+1:
        # interval of consecutive unmatched/hole items, then the next matched item
        nxt=k
        while nxt<len(R) and nxt not in M: nxt+=1
        end=M[nxt] if nxt<len(R) else len(C)
        rest=[C[x] for x in range(j,end)]
        holes=[x for x in range(k,nxt) if R[x][0]=='unread']
        for x in range(k,nxt):
            if x in holes: out.append((x+1,'unread','[...]',' '.join(rest) if x==holes[0] else '^','HOLE'))
            else: out.append((x+1,R[x][0],R[x][1],'','ADDED'))
        if rest and not holes: out.append(('-','-','',' '.join(rest),'OMISSION'))
        if nxt<len(R):
            out.append((nxt+1,R[nxt][0],R[nxt][1],C[end],'EQUAL' if norm(R[nxt][1])==norm(C[end]) else '?')); j=end+1
        k=nxt+1
    return R,C,out
if __name__=='__main__':
    for n in ('43','45','65'):
        R,C,o=rows(n,sys.argv[1],sys.argv[2])
        g={x:sum(r[0]==x for r in R) for x in ('sure','probable','unread')}
        print(f'# n{n} items={len(R)} {g} clear words={len(C)}')
        for r in o: print('n'+n,*r,sep='\t')
