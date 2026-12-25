"""Draw for lot 5, by number only. Whole despatches of ZbPop 13 never copied before, away (one scan of margin) from every scan tried or noted by our earlier session and from lots 3 and 4."""
import random,datetime
A={'34':'345-346','40':'356-357','41':'358-359','42':'360-361'}   # key v8: every despatch of Nos 33-47 that is wholly outside the excluded scans; no draw, all four taken
S={'B1':['60-62','71-72'],'B2':['92-94'],
   'B3':['119-120','121-122','123-124','125-128','129-130','135-136','137-138','139-140','141-142','143-144','145-146'],
   'B4':['152-153','154-155','156-157','158-159','163-164']}       # key B v4: 1787 / Jan.-Apr. 1788 / May-July 1788 / Aug.-Oct. 1788
r=random.Random(20261226); print('# drawn',datetime.datetime.now().astimezone().isoformat(timespec='seconds'),'seed 20261226'); print('A (all):',A)
for k,v in S.items(): r.shuffle(v); print(k,'taken',v[0],'| order',*v)
