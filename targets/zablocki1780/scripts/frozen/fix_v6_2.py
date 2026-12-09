# Applies the calls in transcription/v62parts/DIFF_CALLS_v6_2.tsv to a COPY of the frozen align_v6_1_pairs.txt -> transcription/align_v6_2_base.txt. The frozen file is not touched.
import sys
FIX=[('200 14s240:L24',"2764=d'autant/T","2754=d'autant/T"),
     ('200 14s240:L19','1264c?=-d/X','1254c=sa-/T'),
     ('200 14s240:L19','1637=savoir/T','1637=voir/T'),   # follows from 1254c = sa- (v6.1 already has 1637 = voir from Nos 201 and 207)
     ('200 14s241:L22','2835?=donn-/X','2855=donn-/P'),
     ('201 14s243:L14','2436=concili-/T','2436?=concili-/X'),
     ('201 14s243:R19','1010sub3=?/N','1010=?/N'),
     ('207 14s252:L03','2176?=appuy-/X','2176=appuy-/X'),
     ('201 14s242:L18','1254c=-d/T','1254c=sa-/T'),   # value only (same phrase 'on pretend savoir que'); reading unchanged
     ('201 14s242:L18','1637=savoir/P','1637=voir/P')]
out=[]; done=[0]*len(FIX)
for l in open('transcription/align_v6_1_pairs.txt',encoding='utf8'):
    for i,(p,a,b) in enumerate(FIX):
        if l.startswith(p+' |'):
            t=l.rstrip('\n').split(' '); assert t.count(a)==1,(p,a,t.count(a)); t[t.index(a)]=b; l=' '.join(t)+'\n'; done[i]+=1
    out.append(l)
assert done==[1]*len(FIX),done
out.insert(0,'# align_v6_2_base.txt = align_v6_1_pairs.txt (frozen, unchanged on disk) with the 9 token changes of scripts/fix_v6_2.py (calls: transcription/v62parts/DIFF_CALLS_v6_2.tsv). 3 Dec 2026.\n')
open('transcription/align_v6_2_base.txt','w',encoding='utf8').write(''.join(out)); print('fixed',sum(done),'tokens; lines',len(out))
