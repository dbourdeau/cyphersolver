"""Draw of the held-out scans by scan number only (no image opened). Two-scan windows; one order per stratum."""
import random, datetime
TRIED=[4,14,38,52,101,343]                      # a key was applied in the feasibility trials (excluded)
SEEN=[*range(12,16),22,23,36,37,38,48,52,54,65,66,74,*range(78,83),87,88,115,150,264,265,292,316,320,333,334,348,367]  # clear words or groups noted
OTHER=[376,377]                                 # 376 = beginning of No 48, 377 = published lot
bad={v+d for v in TRIED+SEEN+OTHER for d in(-1,0,1)}
STRATA={'P1':(343,376,3),'P2a':(5,88,1),'P2b':(89,172,1),'P2c':(173,256,1),'P2d':(257,341,1)}
rng=random.Random(20261224)
print('# drawn',datetime.datetime.now().astimezone().isoformat(timespec='seconds'),'seed 20261224')
print('# excluded with a margin of one scan:',sorted(v for v in bad if 3<=v<=377))
for s,(a,b,n) in STRATA.items():
    w=[v for v in range(a,b) if v not in bad and v+1<=b and v+1 not in bad]
    rng.shuffle(w); print(s,'range',(a,b),'windows needed',n,'order of first scans:',*w)
