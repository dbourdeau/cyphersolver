"""test.py [build|held]: the one test. For each telegram of the set that has a printed text (coverage 0.35 or more):
 code words = words of the printed list (hours, blind words after the signature and homographs left out);
 GIVEN = the table has a meaning; RIGHT = the meaning stands in the print at that place; WRONG = other words stand there; UNPLACED = no reliable alignment.
 Control: the meanings shuffled 1,000 times among the printed lines of the table (both words of a line keep one meaning).
 Marks set before the run: given 85% of code words; right 90% of those that can be placed; control below 10%."""
import sys,csv,random,collections; sys.path.insert(0,'output/cipher_no10_2026-12-22')
from decode import *; from verify_table import segs,R,TT,EX; from make_table import RX,MEAN
S=sys.argv[1]; ids=[i for i,r in R.items() if r['book']=='10' and float(r['coverage'])>=.35 and ((r['set']=='held') if S=='held' else (r['set']!='held' and i not in EX))]
occ=[];rows=[];cnt=collections.Counter();missed=[]
for i in ids:
    w,t=tokens(TT[i]['text']); f=align.find(w)[0]; s=segs(w,f[3])
    for p,(x,b,k,v) in enumerate(t):
        if k in('code','open'):
            cnt['codewords']+=1
            if k=='open': cnt['open']+=1; rows.append((i,x,b,'','OPEN',(s[p] or ('',''))[1][:60])); continue
            if s[p] is None or s[p][0]=='same' or (s[p][0] in('head','tail') and not RX[b].search(s[p][1])) or not s[p][1]: st='UNPLACED'
            else: st='RIGHT' if RX[b].search(s[p][1]) else 'WRONG'
            cnt[st]+=1; cnt[st+' '+TAB[b]['class']]+=1; rows.append((i,x,b,v,st,(s[p] or ('',''))[1][:60]))
            if s[p] and s[p][0]!='same' and s[p][1]: occ.append((b,s[p][1]))
        elif k in('plain','homo') and s[p] and s[p][0]=='mid' and s[p][1] and x not in s[p][1]: missed.append((i,x,k,s[p][1][:40]))
g=cnt['codewords']-cnt['open']; pl=cnt['RIGHT']+cnt['WRONG']
print(S,'telegrams',len(ids),dict(cnt)); print(f"given {g}/{cnt['codewords']} = {g/cnt['codewords']:.3f}; right {cnt['RIGHT']}/{pl} = {cnt['RIGHT']/pl:.3f}; unplaced {cnt['UNPLACED']}")
line=lambda b:tuple(sorted((b,MATE[b]))); L=sorted({line(b) for b in TAB}); rnd=random.Random(10); res=[]
for _ in range(1000):
    q=L[:]; rnd.shuffle(q); m=dict(zip(L,q)); res.append(sum(bool(RX[m[line(b)][0]].search(s)) for b,s in occ)/len(occ))
print(f"control (shuffled lines, {len(occ)} places): mean {sum(res)/1000:.3f}, highest {max(res):.3f}; true table on the same places {sum(bool(RX[b].search(s)) for b,s in occ)/len(occ):.3f}")
csv.writer(open(O+f'test_{S}.tsv','w'),delimiter='\t',lineterminator='\n').writerows([('telegram','ledger_word','code_word','table','result','print')]+rows)
csv.writer(open(O+f'test_{S}_other_replacements.tsv','w'),delimiter='\t',lineterminator='\n').writerows(missed)
if S=="show": [print(r) for r in rows if r[4] in('OPEN','WRONG')]
