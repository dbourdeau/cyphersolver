import csv
K={}
for l in open('tmp/key.tsv'):
    if l[0]!='#':
        a=l.rstrip('\n').split('\t');K[a[0]]=a[1]
M={'X':'xb','Z':'zb','w':'om','q':'fem','6':'sig','L':'lam','P':'pi','D':'tri','e':'eps'}
assert K['lamS']==K['wed']==K['lam']=='s'
for l in open('my_copy.txt'):
    if l[0]=='#': continue
    t=l.split();o='';i=1
    while i<len(t):
        a=t[i];b=a.rstrip('?')
        if a=='.':o+='.'
        elif a=='/':o+=' '
        elif a=='~':o+=''
        elif a=='7' and t[i+1:i+2]==['7']:o+='w';i+=1
        else:
            v='s' if b=='n' else K[M.get(b,b)]
            o+=v if b==a else f'[{v}?]'
        i+=1
    print(t[0],o)
