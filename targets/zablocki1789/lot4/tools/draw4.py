"""Draw for lot 4, by number only, before any key work and before this session opened any scan between 59 and 188 other than 108-109 (lot 3)."""
import random,datetime
TRIED=[101]; SEEN=[65,66,74,*range(78,83),87,88,115,150]   # earlier session: key applied / words noted (scans 59-188)
LOT3=[57,58,108,109,189,190]
bad={v+d for v in TRIED+SEEN+LOT3 for d in(-1,0,1)}
# scan 58 is headed 30 June 1787 and scan 189 30 December 1788: everything between belongs to 1787-1788
STRATA={'T1':(59,91),'T2':(92,123),'T3':(124,155),'T4':(156,188)}
rng=random.Random(20261225)
print('# drawn',datetime.datetime.now().astimezone().isoformat(timespec='seconds'),'seed 20261225; excluded with margin:',sorted(v for v in bad if 58<v<189))
for s,(a,b) in STRATA.items():
    w=[v for v in range(a,b) if v not in bad and v+1 not in bad]; rng.shuffle(w); print(s,'range',(a,b),'order of first scans:',*w)
# 1789 despatches: cipher scans in ZbPop 13 = clear scans in ZbPop 423
PAIRS=['198-200=1,3,4','209=8','210-212=9,10,11','213-214=15,16','217-218=17,18','219-220=21,22','221-222=25,26','223-224=27,28','225-226=31,32','227-228=33,34','229-230=36,37,38','304-305=126,127','306-307=129,130','326-327=160,161,162','336-337=175,176','338-339=177,178,179']
rng.shuffle(PAIRS); print('T5 (control with a clear copy), first of:',*PAIRS)
