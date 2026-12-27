"""Torun, St James, portal archivolt: could a reordered Latin (or German) text, or Latin initials, give this letter count?
usage: torun.py <vulgate> <german>. Letter ORDER is ignored throughout, so disordered bricks do not matter."""
import sys,random,collections
from swords import nrm
V={'Untermann':'GPZGZFMPDVZGOGBVHONLLFGPNGHGHPQNLFNDNG',
   # upper bound for vowels: every doubtful letter of Schmidt 1935 taken in favour of vowels (first L = U, one more O for M)
   'most vowels':'GPZGZFOPDVZGOGBVHONULFGPNGHGHPQNLFNDNG'}
random.seed(5)
la=nrm(open(sys.argv[1],encoding='utf8',errors='replace').read(),1); de=nrm(open(sys.argv[2],encoding='utf8',errors='replace').read(6000000),1)
src={'Latin text':la.replace(' ',''),'Latin initials':''.join(w[0] for w in la.split()),'German text':de.replace(' ',''),'German initials':''.join(w[0] for w in de.split())}
for n,s in V.items():
    q=nrm(s); L=len(q); vow=sum(c in 'aeiou' for c in q); aei=sum(c in 'aei' for c in q); g=q.count('g'); ic=sum(v*(v-1) for v in collections.Counter(q).values())/L/(L-1)
    print(n,L,'letters; vowels',vow,'of which a,e,i',aei,'; G',g,'; IC %.3f'%ic,collections.Counter(q).most_common())
    for k,t in src.items():
        N=20000; a=b=c=0; m=[]
        for _ in range(N):
            i=random.randrange(len(t)-L); x=t[i:i+L]; vv=sum(y in 'aeiou' for y in x); a+=vv<=vow; b+=x.count('g')>=g; c+=not any(y in 'aei' for y in x); m.append(vv)
        print('   %-16s windows with as few vowels: %d of %d; with as many of G: %d; with no a, e, i: %d; mean vowels %.1f, least %d'%(k,a,N,b,c,sum(m)/N,min(m)))
