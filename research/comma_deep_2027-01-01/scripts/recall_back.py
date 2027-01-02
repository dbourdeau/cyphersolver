"""What backscan.py catches: backwards passages planted in real pages (machine text), with letters misread. usage: recall_back.py data_file vocab_dir model.npy
Two ways: words (each word turned, order kept) and lines (the whole line turned). Prints the share found at several scores, and 'read' = the share that the reading rule of rank_back.py lets through
(strength 30 or more, or 26 or more with at least 45% of the longer words turned)."""
import sys,gzip,json,re,random,numpy as np
import core,backscan as B
f,v,m=sys.argv[1:4];z=np.load(m);df=np.load(v+'/df.npy',mmap_mode='r');g=random.Random(7);PG=[];out=np.zeros((4000,4),np.int64);TH=(10,14,18,22,26,30)
for n,s in enumerate(gzip.open(f,'rt',encoding='utf8')):
    if n%3:continue
    if len(PG)>=300:break
    P=[[l[6] for l in p['l']] for p in json.loads(s)['pages'] if sum(len(l[6])>25 for l in p['l'])>=12]
    PG+=g.sample(P,min(4,len(P)))
def mis(t,e):return ''.join(('' if (q:=g.random())<.2 else g.choice('aeiounmrtscl ')) if g.random()<e else c for c in t)
def turn(t,way):return t[::-1] if way=='lines' else ' '.join(w[::-1] for w in t.split())
print(len(PG),'pages')
print('way\tsize\tmisread\t'+'\t'.join(f'>={t}' for t in TH)+'\tread')
for vow in(0,1):
  for way in('words','lines'):
    for size in('2 words','4 words','1 line','3 lines'):
        for e in(0,.1,.2,.3):
            S=[];RD=0
            for P in PG:
                P=P[:];c=[i for i in range(2,len(P)-4) if min(len(q) for q in P[i:i+3])>20]
                if not c:continue
                i=g.choice(c)
                if 'line' in size:
                    k=int(size[0]);Q=[mis(turn(t,way),e) for t in P[i:i+k]];pre=''
                else:
                    k=1;w=P[i].split();h=int(size[0]);a=g.randrange(max(1,len(w)-h+1));pre=' '.join(w[:a])+' ';Q=[pre+mis(turn(' '.join(w[a:a+h]),way),e)+' '+' '.join(w[a+h:])]
                if vow:Q=[pre+''.join(dict(zip('aeiouv','bfkpxx')).get(ch,ch) for ch in Q[0][len(pre):len(Q[0])] )]+[''.join(dict(zip('aeiouv','bfkpxx')).get(ch,ch) for ch in q) for q in Q[1:]] if 'line' in size else Q
                if vow and 'line' not in size:continue
                P[i:i+k]=Q;x=core.enc('\n'.join(P));y,pos=B.squeeze(x);s0=len('\n'.join(P[:i]))+1;s1=s0+len('\n'.join(Q));best=0;rd=0
                for kk,a,b,sc in out[:B.scan(y,B.DEC,z[0],z[1],8.,out)]:
                    if kk==vow and min(pos[b-1],s1)-max(pos[a],s0)>.5*(pos[b-1]-pos[a]):
                        best=max(best,sc/10);q=B.DEC[kk][y[a:b]];_,kb,w=B.known(q,df);kf,_,_=B.known(y[a:b],df);n=kb-kf;st=sc/10+4*n;rd|=n>=2 and(st>=30 or(st>=26 and n>=.45*w))
                S.append(best);RD+=rd
            if S:S=np.array(S);print(('v ' if vow else '')+way,size,f'{e:.0%}',*(f'{np.mean(S>=t):.0%}' for t in TH),f'{RD/len(S):.0%}',sep='\t')
