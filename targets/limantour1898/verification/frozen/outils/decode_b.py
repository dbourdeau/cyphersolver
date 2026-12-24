import sys,re
K={}
for f in sys.argv[2:]:
    for l in open(f).read().split('\n')[1:]:
        if l.strip(): a,b=l.split('\t')[:2]; K[a]=re.sub(r'\(.*\)','',b)
for l in open(sys.argv[1]):
    if l[0] in '#[': print(l.strip()); continue
    out=[]
    for t in re.findall(r'"[^"]*"|\S+',l):
        if t[0]=='"': out.append(t.strip('"').upper())
        else: 
            g=t.replace('[','').replace(']',''); out.append(K.get(g,'<'+g+'>'))
    print(' '.join(out))
