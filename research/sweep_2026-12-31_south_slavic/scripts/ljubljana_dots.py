# Ljubljana, Lyceum 8 (NUK), f. 267v: dotted numeral hypothesis; every reading of the dots tried
V={c:v for c,v in zip("авгдеѕзиѳ",range(1,10))}
V.update(dict(zip("ікл мнѯопч".replace(" ",""),range(10,100,10)))); V.update(dict(zip("рстуфхѱѡц",range(100,1000,100))))
I={v:k for k,v in V.items()}
import itertools
# token: letter, dots above, right-hand dot
L=["р г з г ѳ' а д' і м н2 ѳ' а в1","з2 д1 п а1 а м ѳ а б ѯ ѳ' ћ а м і","ѡ2 р л ѳ' ѯ н2 к з2' б м ѳ' ь","о и1 ѳ' р ч і - р о л д1 ч ѳ а а1 ѯ1 ѯ і","м1 з2 ь - ѕ з2' ч і п и2 м і з1 м ѳ' ь","л і2 ѯ ѳ' м з а ф р"]
def dec(t,sgn,rsgn,xi):
    c=t[0]
    if c not in V: return c
    n=sum(int(x) for x in t[1:] if x.isdigit()); 
    if c=='ѯ' and xi: n=0
    r=t.count("'")
    v=V[c]; u=10**(len(str(v))-1); w=v+sgn*n*u+rsgn*r*u
    # digits past nine units carry
    return I.get(w,'?')
G=lambda c: I.get({1:10,2:100,3:1000}[len(str(V[c]))]-V[c],c) if c in V else c
for sgn in(1,-1):
  for r in(1,-1,0):
    for xi in(0,1):
      for g in(0,1):
        print(sgn,r,xi,'greek' if g else '', ' / '.join(''.join((G(dec(t,sgn,r,xi)) if g else dec(t,sgn,r,xi)) for t in l.split()) for l in L))
