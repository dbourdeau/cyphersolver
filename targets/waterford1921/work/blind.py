import random,subprocess
r=random.Random(20261222);AL='ABCDEFGHIKLMNOPQRSTUVWXYZ';M=dict(l.split() for l in open('w/msgs.txt'))
out=[];key=[]
for m,s in(('A','S'),('L','P')):
    it=[]
    for t in range(5):
        c=M[m]
        if t:
            p=list(AL);r.shuffle(p);d=dict(zip(AL,p));c=''.join(d.get(x,x) for x in c)
        o=subprocess.run(['w/s',s,c,'0','1'],capture_output=True,text=True).stdout.splitlines()[0].split()
        it.append((o[4],t==0,o[:2]))
    r.shuffle(it)
    for i,x in enumerate(it):out.append(f'{m}{i+1} {x[0]}');key.append((f'{m}{i+1}',x[1:]))
print('\n'.join(out));open('w/blind_key.txt','w').write('\n'.join(map(str,key)))
