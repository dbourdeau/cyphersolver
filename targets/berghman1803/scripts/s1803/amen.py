A='abcdefghiklmnopqrstuvwxyz'
KEY=[1,12,5,13]
def dec(w,ph):
    out=[]
    for i,c in enumerate(w.lower()):
        if c=='j': c='i'
        if c not in A: out.append(c); continue
        out.append(A[(A.index(c)-KEY[(ph+i)%4])%25])
    return ''.join(out)
def enc(w,ph):
    out=[]
    for i,c in enumerate(w.lower()):
        if c=='j': c='i'
        out.append(A[(A.index(c)+KEY[(ph+i)%4])%25])
    return ''.join(out)
