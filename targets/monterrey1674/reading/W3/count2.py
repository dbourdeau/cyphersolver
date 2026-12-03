import sys,re
# W2 format: word[...] (attached bracket, not [?) = departure; word[?: ...] attached = word counted as unread-attached; free [?: ...] = unread; «word»[..] = departure
def bal(s,i,o,c):
    d=0
    for j in range(i,len(s)):
        if s[j]==o: d+=1
        elif s[j]==c:
            d-=1
            if d==0: return j
    return len(s)-1
def proc(t):
    strict=dep=unr=att=0; words=[]
    i=0; cur=''
    toks=[]  # (word, kind)
    while i<len(t):
        ch=t[i]
        if ch=='{': j=bal(t,i,'{','}'); i=j+1; toks.append(('',None)); continue
        if ch=='«':
            j=t.index('»',i); cur=t[i+1:j]; i=j+1
            toks.append((cur,'dep')); 
            while i<len(t) and t[i]=='[': i=bal(t,i,'[',']')+1
            continue
        if ch=='[':
            j=bal(t,i,'[',']'); br=t[i:j+1]; i=j+1
            if toks and toks[-1][1]=='open':
                w=toks[-1][0]
                if br.startswith('[?'): toks[-1]=(w,'att_unr')
                else: toks[-1]=(w,'dep')
                while i<len(t) and t[i]=='[':
                    j=bal(t,i,'[',']'); i=j+1
            else:
                toks.append(('?','unr') if br.startswith('[?') else ('',None))
            continue
        if re.match(r'[\w\.]',ch):
            m=re.match(r"[\w\.']+",t[i:]); w=m.group(0); i+=len(w)
            if toks and toks[-1][1]=='open': toks[-1]=(toks[-1][0],'plain')
            toks.append((w,'open')); continue
        if toks and toks[-1][1]=='open': toks[-1]=(toks[-1][0],'plain')
        i+=1
    if toks and toks[-1][1]=='open': toks[-1]=(toks[-1][0],'plain')
    return toks
S=D=U=A=0
for line in open(sys.argv[1]):
    if not line.startswith('reading:'): continue
    for w,k in proc(line[8:].strip()):
        if k=='plain' and re.search(r'[A-Za-z]',w): S+=1
        elif k=='dep': D+=1
        elif k=='unr': U+=1
        elif k=='att_unr': A+=1
print('strict',S,'dep',D,'unread',U,'word+attached-unread',A)
