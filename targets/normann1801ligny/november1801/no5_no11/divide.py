"""Divides a cipher among the words of a reading.
usage: python3 divide.py cipher.txt stretches.txt key.tsv words_out.txt [group,group,...]
stretches: one line per run of ciphered groups between two passages in clear, "number words". The words are the reader's; the program only
finds which groups go with which word (least cost of letters and code words against the word) and shows every word that does not fit the key.
<x> = the code x left unread. word|3 = this word has exactly 3 groups. =1796 = a group that is not cipher. The last argument lists codes without value that are taken into the word before them."""
import sys,re
from groups import groups
from decode import load,NULL
from build_ledger import norm
def main():
    key=load(sys.argv[3]); loose=set(sys.argv[5].split(',')) if len(sys.argv)>5 else set()
    W={int(l.split()[0]):l.split()[1:] for l in open(sys.argv[2],encoding='utf8') if l.strip()}
    runs=[];seq=[]
    for p,g,k,d in groups(sys.argv[1]):
        if k=='c': seq.append(g)
        else:
            if not seq or not isinstance(seq[-1],list): seq.append([])
            seq[-1].append(g)
    def val(g):
        if g in key: return norm(key[g])
        if g in loose or (len(g)==3 and g[:2] in NULL): return ''
        return None
    def cost(w,gs):
        if '|' in w:
            w,k=w.split('|')
            if len(gs)!=int(k): return 99
        if w[0]=='=': return 0 if gs==[w[1:]] else 99
        if w[0]=='<':
            return 0.05*len(gs) if gs and gs[0]==w[1:-1] and all(val(g) is not None and (g.isdigit() or val(g)=='') for g in gs[1:]) else 99
        t=norm(w); v=[val(g) for g in gs]
        if all(x=='' for x in v): return 50
        D=[0 if i==0 else i for i in range(len(t)+1)]
        for g,x in zip(gs,v):
            if x is None:
                E=[min([D[i]+1.5]+[D[j]+0.7 for j in range(i)]) for i in range(len(t)+1)]; D=E
            elif g.isdigit():
                for c in x: D=(lambda D:(lambda E:[E.append(min((E[i-1] if i else 99)+1,D[i]+1,(D[i-1]+(t[i-1]!=c)) if i else 99)) or E[i] for i in range(len(t)+1)])([]))(D)
            elif x:
                E=[]
                for i in range(len(t)+1):
                    b=D[i]+4
                    for j in range(i):
                        s=t[j:i]; n=0
                        while n<min(len(s),len(x)) and s[n]==x[n]: n+=1
                        b=min(b,D[j]+(0 if s==x else 0.3+0.2*(max(len(s),len(x))-n) if n>=min(3,len(x)) else 2.5))
                    E.append(b)
                D=E
        lead=0
        for x in v:
            if x=='': lead+=0.1
            else: break
        return D[-1]+lead
    out=[];n=0
    for s in seq:
        if isinstance(s,str): out.append(s); continue
        n+=1; w=W[n]; M=len(s); INF=1e9
        if not w: assert all(val(g)=='' for g in s),(n,s); out[-1]+=' {'+' '.join(s)+'}'; continue
        B=[[INF]*(M+1) for _ in range(len(w)+1)]; P={}; B[0][0]=0
        for i in range(1,len(w)+1):
            for b in range(1,M+1):
                for a in range(max(0,b-45),b):
                    if B[i-1][a]<INF:
                        c=B[i-1][a]+cost(w[i-1],s[a:b])
                        if c<B[i][b]: B[i][b]=c;P[i,b]=a
        cut=[M];b=M
        for i in range(len(w),0,-1): b=P[i,b];cut.append(b)
        cut=cut[::-1]; r=[]
        for i,x in enumerate(w):
            gs=s[cut[i]:cut[i+1]]; c=cost(x,gs); r.append(x.split('|')[0]+'{'+' '.join(gs)+'}')
            if c>=0.8: print(n,round(c,1),x,'{'+' '.join(gs)+'}',''.join('_' if val(g)=='' else f'[{val(g) or "?"}]' if not g.isdigit() or val(g) is None else val(g) for g in gs))
        out.append(' '.join(r))
    assert n==len(W),(n,len(W))
    open(sys.argv[4],'w',encoding='utf8').write('# word{groups} = ciphered word, spelled as the cipher has it, or, where the key gives no word, as in the clear of the time; <x> = no word known; A_B = one code for several words; =x = not cipher. Without braces: in clear on the sheet.\n'+re.sub(r'(?<=\w)[=-]\s*\n[=-]?(?=\w)','','\n'.join(out))+'\n')
main()
