import re,csv,unicodedata,collections,sys
K={}
for r in csv.reader(open('<workdir>/zablocki1780/key/key_v6_1.tsv',encoding='utf-8'),delimiter='\t'):
    if not r or r[0].startswith('#') or r[0]=='code': continue
    K[r[0]]=(r[1],r[2],r[4])
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return ''.join(c for c in s if c.isalpha())
def comp(a,b): return bool(a) and bool(b) and (a.startswith(b) or b.startswith(a))
PUN={'3378':',','3377':':','3381':'.','3380':';','3371':'[¶]'}
# values seen in the frozen P83 file (own earlier pair), S/P/T only
P83=collections.defaultdict(set)
for l in open('<workdir>/zablocki_pairs/P83/align_No83.txt',encoding='utf-8'):
    if l.startswith('83 '):
        for t in l.split('|',1)[1].split():
            m=re.fullmatch(r'~?(\d+[a-z]?)=(.+)/([SPT])',t)
            if m: P83[m.group(1)].add(norm(m.group(2)))
lines=[l.rstrip('\n') for l in open('draft_No96.txt',encoding='utf-8')]
here=collections.defaultdict(list)
for l in lines:
    if l.startswith('14s'):
        for t in l.split('|',1)[1].split():
            m=re.fullmatch(r'(~?\d+[a-z]?)=(.+?)(/[SPTXN])?',t)
            if not m: sys.exit('BAD '+t)
            if m.group(3) not in ('/X','/N'): here[m.group(1)].append(norm(m.group(2)))
out=[]
for l in lines:
    if not l.startswith('14s'): out.append(l); continue
    h,b=l.split('|',1); ts=[]
    for t in b.split():
        c,v,cf=re.fullmatch(r'(~?\d+[a-z]?)=(.+?)(/[SPTXN])?',t).groups()
        if not cf:
            nv=norm(v)
            if c in PUN: cf='/S' if v==PUN[c] else '/P'
            elif c in K and K[c][1] in 'SP' and comp(nv,norm(K[c][0])): cf='/S'
            elif sum(comp(nv,x) for x in here[c])>=2 or any(comp(nv,x) for x in P83.get(c,())) or (c in K and K[c][1]=='T' and comp(nv,norm(K[c][0]))): cf='/P'
            else: cf='/T'
        ts.append(f'{c}={v}{cf}')
    out.append('96 '+h.strip()+' | '+' '.join(ts))
hdr=['# align_No96.txt: training pair No 96, Berlin 17 Apr 1790. Cipher = ZbPop 14 s70 (right page) + s71 (left and right) + s72 (left page only). Clear copy = ZbPop 372 s535-537 (clear_No96.txt). One stream. Read by one AI reader, 3 Dec 2026; no person has checked it.',
'# Token: group[sub]=value/conf, format of align_v6_1_pairs.txt. "~" before a group = straight underline (none seen in this despatch). conf: S sure (value agrees with an S or P value of key v6.1, or a stop), P probable (same value twice or more in this despatch, or the same value in pair No 83, or agreeing with a T value of the key),',
'#  T tentative split or single guess, X cipher and clear copy disagree or the group reading is unsure (kept out), N no counterpart in the clear copy. Conf set by scripts/build.py from draft_No96.txt unless written there by hand.',
'# Evidence: 2x band crops view/s70R_b*, s71L_b*, s71R_b*, s72L_b*; zooms view/zz_*.jpg. Key v6.1 was used to anchor the alignment (not edited).']
open('align_No96.txt','w',encoding='utf-8').write('\n'.join(hdr+out)+'\n')
