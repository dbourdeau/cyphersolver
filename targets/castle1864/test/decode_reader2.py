# Decode Castle stroke groups and four-element digit groups (Myer 1868 p.68 GSC, p.107 four-element table)
GSC={'22':'A','2112':'B','121':'C','222':'D','12':'E','2221':'F','2211':'G','122':'H','1':'I','1122':'J','2121':'K','221':'L','1221':'M','11':'N','21':'O','1212':'P','1211':'Q','211':'R','212':'S','2':'T','112':'U','1222':'V','1121':'W','2122':'X','111':'Y','2222':'Z','1111':'&','2212':'ing','1112':'tion'}
FOUR={'11':'A','1423':'B','234':'C','111':'D','23':'E','1114':'F','1142':'G','231':'H','2':'I','2231':'J','1434':'K','114':'L','2314':'M','22':'N','14':'O','2343':'P','2342':'Q','142':'R','143':'S','1':'T','223':'U','2311':'V','2234':'W','1431':'X','222':'Y','1111':'Z','2222':'&','1143':'ing','2223':'tion'}
def strokes_to_gsc(s): return ''.join({'/':'1','\\':'2'}[c] for c in s)
def strokes_to_four(s):
    out=[];prev=None
    for c in s:
        side='R' if c=='/' else 'L'
        if prev is None or prev==side: out.append('2' if side=='R' else '1')
        else: out.append('4' if side=='R' else '3')
        prev=side
    return ''.join(out)
# consistency check: every four-element letter collapses to the same GSC letter
coll={'1':'2','3':'2','2':'1','4':'1'}
bad=[k for k,v in FOUR.items() if GSC.get(''.join(coll[d] for d in k))!=v]
print('four->GSC collapse mismatches:',bad)
import sys
rows=[]
# passage, page, line, group_no, written(normalised strokes), doubt
P=[
('a_strokes','223(+224 angled)','A(top stroke line; seen only on p224)',1,'?/','partial group at photo edge; unread'),
('a_strokes','224 angled','A',2,'/',''),
('a_strokes','224 angled','A',3,'\\\\/',''),
('a_strokes','224 angled','A',4,'\\\\/','then -5- (end of word)'),
('a_strokes','224 angled','A',5,'\\\\','doubtful: strokes near page curl, back-lean slight; then -5-'),
('a_strokes','224 angled','B(second stroke line; seen only on p224)',1,'//','first stroke at photo edge; more may precede'),
('a_strokes','224 angled','B',2,'///\\','doubtful: no dash before the inverted-V; followed by blot+")" read as blotted (5)'),
('a_strokes','224 angled','B',3,'/\\\\','doubtful: followed by a second blot with tail (5? or blotted stroke)'),
('a_strokes','224 angled','B',4,'\\/','perspective view'),
('a_strokes','224 angled','B',5,'\\\\//','doubtful: faint, near page edge (\\// = R also possible)'),
('a_strokes','224 angled','B',6,'\\?','cut by page edge; unread'),
('a_strokes','223','C(=p223 line 1)',1,'/\\\\/','top of strokes touch frame edge'),
('a_strokes','223','C',2,'\\\\',''),
('a_strokes','223','C',3,'\\\\/',''),
('a_strokes','223','C',4,'\\','followed by (5) written "/5)": the "/" is the opening parenthesis (same habit on p366)'),
('a_strokes','223','C',5,'\\\\/',''),
('a_strokes','223','C',6,'/',''),
('a_strokes','223','C',7,'/\\//',''),
('a_strokes','223','C',8,'//\\',''),
('a_strokes','223','C',9,'\\/',''),
('a_strokes','223','C',10,'\\//','last stroke crosses ruled margin'),
('a_strokes','223','D(=p223 line 2)',1,'\\/\\','then "." and 5-5-5 (end of message)'),
]
with open('transcription.tsv','w') as f:
    f.write('passage\tpage\tline\tgroup_no\twritten\telement_digits\tletter\tdoubt\n')
    for pa,pg,ln,g,w,d in P:
        if '?' in w:
            f.write(f'{pa}\t{pg}\t{ln}\t{g}\t{w}\t\t?\t{d}\n'); continue
        gs=strokes_to_gsc(w); fe=strokes_to_four(w)
        L=GSC.get(gs,'?'); L2=FOUR.get(fe,'?'); assert L==L2,(w,L,L2)
        f.write(f'{pa}\t{pg}\t{ln}\t{g}\t{w}\tGSC {gs} = 4el {fe}\t{L}\t{d}\n')
    D=[('b_digits','366','0',None,'(bottoms of ~4 digits + 1 blot only)','unread; line mostly above photo frame'),
       ('b_digits','366','1',1,'2314',''),('b_digits','366','1',2,'11',''),('b_digits','366','1',3,'1',''),('b_digits','366','1',4,'1',''),('b_digits','366','1',5,'2',''),('b_digits','366','1',6,'23','no (5) written after this group'),
       ('b_digits','366','1',7,'2343',''),('b_digits','366','1',8,'142',''),('b_digits','366','1',9,'14',''),('b_digits','366','1',10,'2314',''),
       ('b_digits','366','2',11,'2',''),('b_digits','366','2',12,'143',''),('b_digits','366','2',13,'23',''),('b_digits','366','2',14,'111','then (5)'),
       ('b_digits','366','2',15,'1','doubtful: heavy 1 written over another figure (2?)'),('b_digits','366','2',16,'14','then (5)'),
       ('b_digits','366','2',17,'1423','then (5); B alone = Myer abbreviation b; context wants "be"'),
       ('b_digits','366','3',18,'2314','doubtful first figure (faint at margin; 1314 is not a valid group)'),('b_digits','366','3',19,'222','then (5); first 2 slightly malformed'),
       ('b_digits','366','3',20,'2234',''),('b_digits','366','3',21,'2',''),('b_digits','366','3',22,'1114',''),('b_digits','366','3',23,'23','then 555 underlined (end of message)'),
       ('c_digits','369','0',None,'(one ink tail at far left)','line above frame; unread'),
       ('c_digits','369','1',1,'1423',''),('c_digits','369','1',2,'11',''),('c_digits','369','1',3,'234',''),('c_digits','369','1',4,'234',''),('c_digits','369','1',5,'14','then 5-5-5 underlined (end of message)')]
    for pa,pg,ln,g,w,d in D:
        if g is None: f.write(f'{pa}\t{pg}\t{ln}\t\t{w}\t\t?\t{d}\n'); continue
        f.write(f'{pa}\t{pg}\t{ln}\t{g}\t{w}\t4el {w}\t{FOUR.get(w,"?")}\t{d}\n')
