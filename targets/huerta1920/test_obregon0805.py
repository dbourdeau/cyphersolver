runs=[("sesirvaautorizarme","26 51 26 29 76 03 08 47 41 78 94 25 29 58 80 25 33 63"),
("ascender","08 39 61 84 21 50 63 97"),
("algunosjefes","08 32 65 02 34 73 98 17 51 64 84 26"),
("ejercitonacional","12 30 51 97 10 29 78 22 21 47 61 88 22 34 59 19"),
("contoda","10 35 72 01 35 62 80"),
("nosHanayudado".lower(),"21 35 77 15 47 72 08 45 53 11 59 50 22"),
("nuestracausa","21 41 63 26 01 38 80 49 47 02 26 08")]
runs=[(p,[int(x) for x in s.split()]) for p,s in runs]
print([ (len(p),len(s)) for p,s in runs])
def dec(st,s): return chr(97+(st[(s-1)//26]+(s-1)%26)%26)
def score(st): return sum(dec(st,s)==p[i] for p,sg in runs for i,s in enumerate(sg))
n=sum(len(s) for _,s in runs)
print('signes',n,'TGUZ',score([19,6,20,25]))
# départ de chaque rangée libre (indépendantes)
best=[]
for r in range(4):
    c=[0]*26
    for p,sg in runs:
        for i,s in enumerate(sg):
            if (s-1)//26==r:
                k=(ord(p[i])-97-(s-1)%26)%26; c[k]+=1
    m=max(c);best.append((chr(97+c.index(m)).upper(),m,sum(c),sorted(c)[-2]))
print('rangée: meilleur départ, accords, signes, 2e',best)
