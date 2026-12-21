# 1904 telegram b (19 Oct 1904): alignment of four-figure groups with the contemporary French decipherment,
# and test of the "line+page, pages in alphabetical order" model.
import random, unicodedata, itertools
b='75274 22090 96016 39296 48066 91446 09380 31537 47299 75834 04544 93944 47216 46176 36837 36428 11126 74494 57752 24806 42820 68384 96346 18071 46098 22879 81996 18069 14168 60184 96906 86295 32738 50369 96254 08369 49292 41646 34349 64085 34042 46960 2?340 49965 54398 07154 49550 90498 67447 28053 73088 74035 66071 38027 73568 48469'
# NB: 90498 is the site's alternative reading of 90493 ("last figure can also be read as 8"); it gives 0498 (page 98, dé-) instead of 0493.
d=b.replace(' ','')
G=[d[i:i+4] for i in range(0,len(d),4)]
# (reading, confidence, sortkey or None)  confidence: A = fixed by repeats/position and alphabetical fit, B = position fit only / minor doubt, C = conjecture, ? = unknown
A=[
('la [L\']','B','la'),('inauguration','A','inauguration'),('de la','A','de la'),('statue','A','statue'),("de l'",'A',"de l"),
('Empereur','A','empereur'),('Frédéric','B','frederic'),('et','A','et'),('du','A','du'),
('? (page 37: n/o word; not in decipherment)','?',None),('m / mu  [Mu-]','C','m'),('s / sé  [-sé-]','C','se'),('e  [-e]','A','e'),
('qui','A','qui'),('porte','A','porte'),('? (page 21)','?',None),('son','A','son'),('nom','A','nom'),
('a','A','a'),('lieu','B','lieu'),('eu ? (page 12; "hier" has no group of its own)','C','eu'),('pour/par ["par"]','B','pour'),
('Sa Majesté','B','sa majeste'),("? (page 22) [l']",'?',None),('Empereur','A','empereur'),('avec','A','avec'),('beaucoup','A','beaucoup'),
('de','A','de'),('solennité','A','solennite'),(', (punctuation)','B',None),('et','A','et'),('le','B','le'),
('? (page 81, a-word) ["même"]','?',None),('soir','A','soir'),('un','A','un'),('grand','A','grand'),('dîner','A','diner'),('de','A','de'),
('300 [trois cents]','B','trois cents'),('couverts','A','couverts'),('a été','B','a ete'),('donné','A','donne'),('dans ["au"]','B','dans'),
('Palais','A','palais'),('. (punctuation)','B',None),('ma  [Ma-]','B','ma'),('h  [-h-]','B','h'),('mou  [-mou-]','B','mou'),('d  [-d]','A','d'),
('c / ch  [Ch-]','A','c'),('e  [-e-]','A','e'),('v  [-v-]','A','v'),('k  [-k-]','A','k'),('e  [-e-]','A','e'),('t  [-t]','A','t'),
('pacha','A','pacha'),(', (punctuation)','B',None),('qui','A','qui'),('était','A','etait'),('délégué','A','delegue'),('pour','A','pour'),
('assister','A','assister'),('à la','A','a la'),('cérémonie','A','ceremonie'),("ne … pas / n'est pas",'A','ne'),('encore','A','encore'),
('arrivé','A','arrive'),('à','A','a'),('Berlin','A','berlin'),('. (final stop)','B',None)]
assert len(A)==len(G)==70
def rank(page,start=73): return (page-start)%100
if __name__=='__main__':
    print('idx group line page  conf reading')
    for i,(g,(r,c,k)) in enumerate(zip(G,A)): print('%2d  %s  %s   %s   %s   %s'%(i,g,g[:2],g[2:],c,r))
    # monotonicity test on distinct (key,page) with conf A or B
    items={}
    for g,(r,c,k) in zip(G,A):
        if k and c in 'AB' and '?' not in g: items[k]=int(g[2:])
    ks=sorted(items)                      # alphabetical order of plaintext keys
    pages=[items[k] for k in ks]
    import numpy as np
    def inversions(seq):
        a=np.array(seq); return int(np.triu(a[:,None]>a[None,:],1).sum())
    best=min((inversions([rank(p,s) for p in pages]),s) for s in range(100))
    print('\n%d distinct words (A/B); alphabetical order vs page order: fewest inversions %d at alphabet start page %d (of %d pairs)'%(len(ks),best[0],best[1],len(ks)*(len(ks)-1)//2))
    random.seed(0); n=0;N=2000; mn=10**9
    for _ in range(N):
        pp=pages[:]; random.shuffle(pp)
        v=min(inversions([rank(p,s) for p in pp]) for s in range(0,100))
        mn=min(mn,v); n+=(v<=best[0])
    print('control: pages shuffled among the same words, best cyclic start each time: %d/%d shuffles reach <= %d inversions (minimum seen %d)'%(n,N,best[0],mn))
    # same test with first two figures as "page"
    pages2=[int([g for g,(r,c,k) in zip(G,A) if k==kk][0][:2]) for kk in ks]
    best2=min((inversions([rank(p,s) for p in pages2]),s) for s in range(100))
    print('same statistic taking the FIRST two figures as page: fewest inversions %d (start %d)'%best2)
    for k in ks: print('   %-14s page %02d'%(k,items[k]))
