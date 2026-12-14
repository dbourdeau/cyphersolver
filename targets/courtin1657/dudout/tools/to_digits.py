import sys
# mode: bar->all digits ; trema/circ -> first digit (mode f) or last digit (mode l) or all (mode a)
src,mode=sys.argv[1],sys.argv[2]
for l in open(src):
    k,b=l.rstrip('\n').split(': ',1); out=[]
    for t in b.split():
        if t=='|': out.append(t); continue
        m=t[-1] if t[-1] in '-:^' else ''; d=t.rstrip('-:^')
        for j,ch in enumerate(d):
            if m=='-': out.append(ch+'-')
            elif m in ':^':
                hit = (mode=='a') or (mode=='f' and j==0) or (mode=='l' and j==len(d)-1)
                out.append(ch+(m if hit else ''))
            else: out.append(ch)
    print(k+': '+' '.join(out))
