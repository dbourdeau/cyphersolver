import re,sys
AL="abcdefghiklmnopqrstuwxyz"
def toks(p):
    o=[]
    for l in open(p):
        if l[0]=='#':continue
        l=re.sub(r'~~.*?~~','',l)
        o+=re.findall(r'\{[^}]*\}|\d+|[a-z]\b|[,:/]',l)
    return o
def decode(ts,perm=AL):
    out=[];w='';ind=None
    for t in ts:
        if t.isdigit() and 26<=int(t)<=97 and ind is not None:
            w+=perm[(AL.index(ind)+1+int(t)-26)%24];continue
        if len(t)==1 and t.isalpha(): ind='u' if t=='v' else t; continue
        if w: out.append(w);w=''
        if t in ',:/':continue
        out.append(t)
    if w: out.append(w)
    return out
if __name__=='__main__': print(' '.join(decode(toks(sys.argv[1]))))
