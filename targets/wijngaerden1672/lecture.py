from mesure import *
f=rule(A);d=ex=0;o=open('decryption.txt','x',encoding='utf-8');e=open('ecarts.tsv','x',encoding='utf-8')
e.write('vue\tnombres\tchiffre lu\tglose\n')
for v,n,x,g,fl,_ in R:
    if n=='-': o.write(f'{v}\t[{x}]\t{g}\n');continue
    s=''.join(f(int(n),int(t)) for t in x.split());o.write(f'{v}\t{s}\t{g or "(sans glose)"}\n')
    if fl=='':
        d+=1
        if s==norm(g):ex+=1
        else:e.write(f'{v}\t{x}\t{s}\t{g}\n')
print('mots identiques',ex,'/',d)
for n in range(1,25): print(n,' '.join(''.join(f(n,int(t)) for t in r[2].split()) for r in R if r[0]=='15g'))
with open('key.tsv','x',encoding='utf-8') as k:
    k.write('indicator\tnumbers\tletter\tsource\n')
    seen={(n,v) for n,x,g in W for v in x if f(n,v) in g}
    for n in (1,14,11):
        for b in range(24):
            t=[28+3*b+i for i in range(3)]; s=[str(v) for v in t if (n,v) in seen]
            k.write(f"{n}\t{t[0]}-{t[2]}\t{f(n,t[0])}\t{'rule only (unglossed)' if n==11 else 'glossed: '+','.join(s) if s else 'rule only'}\n")
    k.write('-\t138\tHaer Ho: Mo:\tgloss (4 times; one gloss corrected by the glossator)\n-\t182\tden Co: van Denemarcken\tgloss, scan 32 right\n')
