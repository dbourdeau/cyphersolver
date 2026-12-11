# Hand classification of every gap ([code] = no key value, [?code] = doubtful group) in the twelve decodes of batch B3a.
# cat: B = bounded guess (key order + sentence); W = sentence guess, key order only approximate;
#      D = doubtful group, the key value of the digits as read fits the sentence;
#      D2 = doubtful group, read with one digit changed to a neighbouring valued code;
#      O = left open; N = left open, opening/closing group with no place in the sentence.
# (cat, guess, remark)
NULLS={c:('N','','opening/closing group') for c in
 '1686 2500 1640 3078 3088 2370 350 2160 2141 168 550 440 557 230 1820 2142 1181 3226x 2350 2000 2700 3028'.split()}
G={}
import glob,os
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'src','No*.gaps.py'))):
    exec(open(_f,encoding='utf-8').read())
for d in G:
    for c,v in NULLS.items(): G[d].setdefault(c,v)
