import re,sys
def key(line):
    k={}
    for x in line.split()[1:]:
        a,b=x.split('=');
        if a[0]=='s': a={'10':'4-','13':'5-'}.get(a[1:],a[1:])
        k[a]=b
    return k
def toks(l):
    o=[]
    for w in re.findall(r'\{[^}]*\}|\S+',l):
        g=re.search(r'\^(\S+)',w); w=re.sub(r'\^\S+|\?','',w)
        if w[0]=='{' : o.append((w,'C'))
        elif w in '|.':
            if w=='|': o.append((w,'S'))
        elif w[-1]=='z': continue
        elif w[0] in '23': continue
        elif w[0]=='[':
            if w[1] in '23': continue
            o.append((w,'B'))
        elif w=='#': o.append((w,'B'))
        else: o.append((w,'D'))
    return o
def run(pg,k,f='transcription_X.txt'):
    lines=[(l.split(' ',1)[0],toks(l.split(' ',1)[1])) for l in open(f) if l.startswith(pg)]
    fl=[(n,w,t) for n,L in lines for w,t in L]
    out=[];i=0;cur=None
    while i<len(fl):
        n,w,t=fl[i]
        if n!=cur: out.append('\n'+n); cur=n
        if t!='D': out.append(w if t!='B' else '#'); i+=1; continue
        j=i+1
        while j<len(fl) and fl[j][2]=='S': j+=1
        if len(w)==1 and j<len(fl) and fl[j][2]=='D' and len(fl[j][1])==1 and w+fl[j][1] in k:
            out.append(k[w+fl[j][1]]+':'+w+fl[j][1]); i=j+1
        else: out.append(k.get(w,'?')+':'+w); i+=1
    return ' '.join(out)
if __name__=='__main__':
    kl=[l for l in open(sys.argv[1]) if l.startswith('KEY')][0]
    print(run('03r',key(kl)))
