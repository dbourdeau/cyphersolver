#!/usr/bin/env python3
"""Applies KEY.tsv to ct_ours.txt; round trip, hold-out and shuffled-key controls. Standard library only."""
import os,random,collections
H=os.path.dirname(os.path.abspath(__file__));R=lambda f:open(os.path.join(H,f),encoding='utf8').read().split('\n')
key={};kind={};grade={}
for l in R('KEY.tsv')[1:]:
    f=l.split('\t')
    if len(f)>3: key[f[0]],kind[f[0]],grade[f[0]]=f[1:4]
rows=[(l.split()[0],l.split()[1:]) for l in R('ct_ours.txt') if l and l[0]=='L']
val=lambda t: '[..]' if t=='[]' else '?' if t=='?' else '' if t=='#' else key[t.rstrip('?') if t[0]!='?' else t]
for n,r in rows: print(n,' '.join(r));print('   ',' '.join(val(t) for t in r));print()
sg=[t.rstrip('?') if t[0]!='?' else t for _,r in rows for t in r if t not in('[]','?')]
c=collections.Counter(sg);k=collections.Counter()
for t in sg:k[kind[t]+(' '+grade[t] if kind[t]=='group' else '')]+=1
print(len(sg),'signs',len(c),'different;',sum(v==1 for v in c.values()),'occur once;',dict(k))
lt=[t for t in sg if kind[t]=='letter'];ltt=set(lt);print('letters',len(lt),'signs,',len(ltt),'shapes,',sum(c[t]==1 for t in ltt),'shapes once,',len({key[t] for t in ltt}),'values')
inv=collections.defaultdict(set)
for a,b in key.items(): inv[b].add(a)
print('round trip: signs found among the homophones of their value',sum(t in inv[key[t]] for t in sg),'/',len(sg),'(true by construction; the real tests are below)')
# hold-out: values known from lines 6-10 only, applied to lines 1-5
known={t.rstrip('?') for n,r in rows if int(n[1:])>5 for t in r}
print('\nHold-out: lines 1-5 with only the signs already valued in lines 6-10 (. = letter sign not seen there)')
a=b=0
for n,r in rows[:5]:
    o=[]
    for t in r:
        u=t.rstrip('?') if t[0]!='?' else t
        if t in('[]','?'):o.append(' _ ');continue
        if kind[u]=='group':o.append(' %s '%key[u] if u in known else ' * ');continue
        b+=1;a+=u in known;o.append(key[u] if u in known else '.')
    print(n,''.join(o))
print('letter signs of lines 1-5 covered',a,'/',b)
# shuffled values: how many of these words appear when the same values are dealt at random over the letter shapes
W=['santo','padre','dicha','paz','yglesia','cuidado','cargo','viendo','saluo','lorenco','suare','don','iuanmanu','racional','clauer','uengan','tened','cuydado','daqui','adelante','propias','gelo','nuestro','muy']
seq=[t for _,r in rows for t in [x.rstrip('?') if x[0]!='?' else x for x in r] if t not in('#',)]
def words(m): s=''.join(m.get(t,' ') if kind.get(t)=='letter' else ' ' for t in seq);return sum(w in s for w in W)
true={t:key[t] for t in ltt};print('\nwords found with the key:',words(true),'/',len(W))
rnd=random.Random(1);S=sorted(ltt);best=[]
for _ in range(5000):
    v=[true[t] for t in S];rnd.shuffle(v);best.append(words(dict(zip(S,v))))
print('with values shuffled over shapes, 5000 times: mean %.2f, best %d'%(sum(best)/5000,max(best)))
