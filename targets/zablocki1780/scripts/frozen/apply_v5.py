# Applies the 3/5 tick re-read to NEW *_v5.txt copies; never edits the source files. Checks each old value before replacing.
import sys,os
T='transcription/'
files={'S219':('A_s219_v2.txt','A_s219_v5.txt','S219'),'Z377':('A_z13s377_heldout_v3.txt','A_z13s377_heldout_v5.txt','Z377'),
       'HA':('A_HA_z13s389_v4.txt','A_HA_z13s389_v5.txt','HA'),'HB':('A_HB_z13s401_v4.txt','A_HB_z13s401_v5.txt','HB')}
# (file, line, pos, old, new, conf, note)
C=[
('S219',1,5,'613','615','high','single-bowl body, detached dot-tick'),
('S219',1,7,'3063','3065','high','same form as the 55 beside it'),
('S219',1,10,'1383','1385?','medium','last digit single bowl with tick; same sequence 2008 1385 2734 in 13:377 H07'),
('S219',2,15,'1033','1053','medium','third digit single bowl with tick; fourth is the zigzag 3'),
('S219',3,6,'1273','1275','medium','last digit single bowl with dot-tick'),
('S219',4,12,'483','485?','low','last digit round with a dot at top right; could be a 3 with an ink dot'),
('S219',5,12,'1563a','1565a','medium','last digit single bowl with tick'),
('S219',6,3,'2843','2845','medium','last digit single bowl with tick'),
('S219',8,3,'3132','3152?','low','third digit looks like 5; last digit is blotted (2 or 8), left as 2'),
('S219',9,3,'387','587','medium','first digit single bowl with flag; 3380 beside it has zigzag 3s'),
('S219',9,15,'1337','1357?','medium','third digit single bowl with dot-tick'),
('S219',10,13,'833','853?','medium','middle digit has a flag to the right; same pair 242 853 in 13:389 H08'),
('S219',10,15,'384','584?','medium','first digit single bowl with flag; 321 beside it has a flat-topped 3'),
('S219',11,8,'2500','2300?','low','REVERSE case: second digit has the angular zigzag top of a 3'),
('Z377',1,11,'1233','1235','medium','last digit single bowl with flag'),
('Z377',3,3,'33','55?','medium','both digits single bowl with flag (compare 55 in 423:219 H01)'),
('Z377',3,10,'3137','3157','medium','third digit with flag'),
('Z377',3,14,'2333','2335c','high','last digit with flag; subscript c seen below (same group 2335c at H08 and 13:401 H03)'),
('Z377',4,6,'2473d','2475d','medium','last digit with flag'),
('Z377',4,9,'1613','1615','medium','last digit with flag'),
('Z377',4,12,'387','587','medium','first digit with flag'),
('Z377',6,3,'387','587','high','first digit with clear flag'),
('Z377',7,12,'1383','1385','medium','last digit with flag'),
('Z377',8,8,'1123b','1125b','medium','last digit with flag'),
('Z377',9,3,'1133','1135?','low','last digit with flag; second digit may also be 4 (1435), see OTHER_DOUBTS'),
('Z377',9,7,'30','50','medium','first digit single bowl with heavy flag'),
('Z377',9,9,'1331','1531?','low','second digit with flag'),
('Z377',9,10,'1033','1053','medium','third digit with flag'),
('Z377',9,12,'236','256?','low','middle digit has a flat bar joined to the 6'),
('Z377',9,13,'3133','3153?','low','third digit with flag'),
('Z377',10,13,'1033','1053','medium','third digit with flag'),
('Z377',11,3,'1033','1053?','low','third digit with flag, fainter'),
('Z377',11,5,'2230c','2250c','medium','third digit with dot-flag; same pair 2250c 3304 in 423:219 H03'),
('HA',1,1,'1737','1757?','low','third digit single bowl with flag'),
('HA',1,11,'1037','1057?','low','third digit with tick; the 1037 at H07 looks like a 3 and is left'),
('HA',1,13,'1233','1253?','low','third digit with flag'),
('HA',2,2,'33','53?','medium','first digit with flag, second a 3'),
('HA',2,6,'3043','3045','medium','last digit with flag'),
('HA',4,2,'341','541','medium','first digit single bowl with flag'),
('HA',5,7,'1433','1435?','low','last digit faint, flat flag'),
('HA',6,4,'3003','3005','medium','last digit with flag'),
('HA',6,8,'1337','1357?','low','third digit with dot-flag'),
('HA',7,8,'3033','3053?','medium','third digit with flag'),
('HA',8,1,'832','852?','medium','middle digit with flag'),
('HA',8,4,'833','853?','medium','middle digit with flag; same pair in 423:219 H10'),
('HA',9,2,'1351','1551?','low','second digit 3-body with small tick; third is the flat-bar 5'),
('HA',9,12,'3033','3053?','medium','third digit with flag'),
('HA',10,5,'1326','1526?','low','second digit with flag; third digit has a tail and may be 7'),
('HA',10,6,'3116','5116?','low','first digit small, single bowl with flag'),
('HA',10,10,'3063','3065','medium','last digit with flag; same group in 423:219 H01'),
('HA',11,6,'236','256?','low','middle digit flat bar'),
('HA',13,2,'387','587','high','first digit with clear flag'),
('HB',1,9,'2733','2753?','low','third digit has a dash to the right at the top'),
('HB',1,10,'1351','1551?','low','second digit 3-body with small tick (first reader read the same form as 1551 at 13:377 H12)'),
('HB',2,3,'1351','1551?','low','as H01'),
('HB',2,8,'3273','3275?','low','last digit with detached tick'),
('HB',3,5,'2333c','2335c','high','last digit with clear detached flag'),
('HB',3,7,'2321','2521?','low','second digit with bar to the right'),
('HB',3,14,'1337','1357?','low','third digit with flag'),
('HB',6,12,'1351','1551?','low','as H01'),
('HB',6,14,'333','353?','low','middle digit with dash to the right'),
('HB',7,3,'1351','1551?','low','as H01'),
('HB',7,7,'843','845','high','last digit with clear flag, as in 3005 at H05'),
('HB',10,7,'387','587?','medium','first digit with flag; same group corrected on the other three pages'),
('HB',10,8,'1243','1245','high','last digit with clear flag'),
('HB',10,15,'1336','1356?','low','third digit with flat bar'),
]
out={}
for k,(src,dst,tag) in files.items():
    L=open(T+src).read().split('\n'); out[k]=L
rows=[]
for k,ln,pos,old,new,conf,note in C:
    L=out[k]; idx=[i for i,l in enumerate(L) if l.startswith('H%02d '%ln)][0]
    p=L[idx].split(' ')
    assert p[pos]==old,(k,ln,pos,p[pos],old)
    p[pos]=new; L[idx]=' '.join(p)
    rows.append('\t'.join([files[k][1],'H%02d'%ln,str(pos),old,new,'view/v5q/%s_%02d.jpg'%(files[k][2],ln),conf,note]))
for k,(src,dst,tag) in files.items():
    assert not os.path.exists(T+dst), dst
    hdr='# v5 = %s with the 3/5 tick re-read of 3 Dec 2026 applied (one non-blind reader, AI; 3x-4x fifth-line crops in view/v5q). "?" = doubtful call. Changes listed in CHANGES_3v5.tsv. Not blind, not adjudicated, not used for any score.\n'%src
    open(T+dst,'w').write(hdr+'\n'.join(out[k]))
open(T+'CHANGES_3v5.tsv','w').write('file\tline\tposition\told\tnew\tcrop\tconfidence\tnote\n'+'\n'.join(rows)+'\n')
from collections import Counter
print(len(rows), Counter(r.split('\t')[0] for r in rows), Counter(r.split('\t')[6] for r in rows))
