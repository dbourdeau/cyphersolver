import random,os,collections as C
B=os.path.dirname(os.path.abspath(__file__))
rows=[l.rstrip('\n').split('\t') for l in open(B+'/transcription.tsv',encoding='utf8') if l[0]=='W']
n=lambda s:s.lower().replace('v','u').replace('y','i').replace('j','i')if s!='ij' else 'ij'
occ=[];codes=C.defaultdict(list)
for r in rows:
    g=[x.rstrip('?') for x in r[3].split(',')]
    if r[5]=='-': codes[int(g[0])].append(r[4]);continue
    a=r[5].split(); assert len(a)==len(g),r
    occ+=[(int(x),y,r[0],i+1) for i,(x,y) in enumerate(zip(g,a))]
def score(key,data):
    d=[(k,l) for k,l,*_ in data if k in key]; return sum(n(key[k])==n(l) for k,l in d),len(d)
def controls(key,data):
    rg=random.Random(1657);ks=sorted(key);out=[]
    for _ in range(200):
        v=[key[k] for k in ks];rg.shuffle(v);a,b=score(dict(zip(ks,v)),data);out.append(a/b)
    return max(out),sum(out)/200
def learn(data):
    c=C.defaultdict(C.Counter)
    for k,l,*_ in data:c[k][n(l)]+=1
    return {k:v.most_common(1)[0][0] for k,v in c.items()},c
idx=list(range(len(occ)));random.Random(1656).shuffle(idx);h=len(idx)//2
tr=[occ[i] for i in idx[:h]];te=[occ[i] for i in idx[h:]]
key,_=learn(tr);a,b=score(key,te);m=controls(key,te)
print('occurrences',len(occ),'types',len({o[0] for o in occ}),'unites lettres',sum(r[5]!='-' for r in rows),'codes',sum(map(len,codes.values())),'types codes',len(codes))
print(f'PRINCIPALE app {len(tr)} ({len(key)} nombres) test {len(te)} couverts {b} absents {len(te)-b} accord {a}/{b}={a/b:.3f} meilleur temoin {m[0]:.3f} moyen {m[1]:.3f} marge {a/b-m[0]:.3f}')
print(' ecarts',[o for o in te if o[0] in key and n(key[o[0]])!=n(o[1])],' absents',sorted(o[0] for o in te if o[0] not in key))
pub={int(l.split('\t')[0]):l.split('\t')[1] for l in open(B+'/lu-depot/beuningen1656_key.tsv',encoding='utf8') if l[0].isdigit()}
pl={k:v for k,v in pub.items() if k<99};a,b=score(pl,occ);m=controls(pl,occ)
print(f'SECONDAIRE table publiee {a}/{b}={a/b:.3f} absents {len(occ)-b} meilleur temoin {m[0]:.3f} moyen {m[1]:.3f} marge {a/b-m[0]:.3f}')
print(' ecarts',[o for o in occ if o[0] in pl and n(pl[o[0]])!=n(o[1])],' absents',[o for o in occ if o[0] not in pl])
full,cn=learn(occ)
print('homogeneite : nombres a gloses divergentes',{k:dict(v) for k,v in cn.items() if len(v)>1})
print('codes',{k:(v,pub.get(k,'ABSENT DE LA TABLE PUBLIEE')) for k,v in sorted(codes.items())})
print('nombres 4-65 non attestes ici',[k for k in pl if k not in full])
with open(B+'/key_1532.tsv','w',encoding='utf8') as f:
    f.write('cipher\tplain\toccurrences\tpublished_beuningen1656\tcompare\n')
    for k in sorted(full):f.write(f"{k}\t{full[k]}\t{sum(cn[k].values())}\t{pl.get(k,'')}\t{'same' if n(pl.get(k,''))==full[k] else 'DIFF'}\n")
    for k,v in sorted(codes.items()):f.write(f"{k}\t{' / '.join(dict.fromkeys(v))}\t{len(v)}\t{pub.get(k,'')}\t{'compare by eye' if k in pub else 'NEW'}\n")
