# MIT licence. Blind-reader alignment of BLIND-MQS-02c (compare/compare.py), paths changed to the target folder; writes the mapped file to $TMPDIR copy.
# Run from the target folder: python scripts/compare_blind.py
import os
OUT=os.path.join(os.environ.get('TMPDIR','/tmp'),'MINE_MAPPED_L1toL5_check.txt')
import sys, difflib, re
mp={}
for r in open('blind/LABELMAP_v1.0.tsv'):
    f=r.rstrip('\n').split('\t')
    if f[0]=='mine': continue
    mp[f[0]]=f[1].split()
mine={}
for r in open('blind/TRANSCRIPTION_BLIND_MQS02c_v1.0.txt'):
    if r.startswith('L'):
        k,v=r.rstrip('\n').split('\t'); mine[k]=sum((mp[t] for t in v.split()),[])
th={}
for r in open('transcription/TRANSCRIPTION_MQSCMP02_v1.0.txt'):
    m=re.match(r'(H\d): (.*)',r)
    if m: th[m[1]]=m[2].split()
TM=TA=TB=0
for i in range(1,6):
    a=mine[f'L{i}']; b=th[f'H{i}']
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    M=sum(x.size for x in sm.get_matching_blocks())
    TM+=M;TA+=len(a);TB+=len(b)
    print(f'L{i}~H{i}: mine {len(a)} theirs {len(b)} matched {M}; 2M/(a+b) = {2*M}/{len(a)+len(b)} = {2*M/(len(a)+len(b)):.1%}')
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!='equal': print('   ',op,' '.join(a[i1:i2]) or '-','|',' '.join(b[j1:j2]) or '-')
print(f'TOTAL L1-L5 vs H1-H5: mine {TA} theirs {TB} matched {TM}; 2M/(a+b) = {2*TM}/{TA+TB} = {2*TM/(TA+TB):.1%}; M/theirs = {TM}/{TB} = {TM/TB:.1%}')
with open(OUT,'w') as f:
    f.write('# blind BLIND-MQS-02c transcription L1-L5 mapped to MQS-CMP-02 labels via LABELMAP_v1.0.tsv\n')
    for i in range(1,6): f.write(f'H{i}: '+' '.join(mine[f"L{i}"])+'\n')
print('L6 units (no counterpart):',len(mine['L6']))
