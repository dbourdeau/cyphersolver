# Alphabetical audit, build step 2 of key v6.1 (asked for by the main chat before the freeze). Reads key/key_v6_1_preaudit.tsv, writes key/key_v6_1.tsv and key/key_v6_1_alpha_audit.txt.
# Premise (measured by the adviser, not by this script): one-part alphabetical code, A-G on about 1806-3334, H-Y on 22-1776; stops 3371-3383 and numerals 34xx stand outside.
# Rule: put the S and P codes in table order (codes 1800-3369 first, then 1-1799; a lettered code sits at its bare number, after it). Sort key of a value = its FIRST LETTER (the letter section of the table)
# A two-letter sort key was tried first (output kept as key/key_v6_1_alpha_audit_2letter_REJECTED.txt: 71 drops, among them au, ce, dans, du, en, et, je, on, ou, si) and rejected before the freeze:
# each letter section opens with a block of syllables and short words (d, di, do, du, dra ... then dans, de; e, en, er, es, et, eu ...), so order inside a section is not plain alphabetical.
# I and J, and U and V, are taken as one letter each, as in tables of the time (41 j', 44 je, 53 j'ai, 55 ici, 62 il, 131 jour, 141 -it; 1557 un, 1577 -ve, 1615a ver-): without this the first-letter run dropped j', je, jamais, j'ai, jour (18 drops).
# after lower-casing, stripping accents, hyphens, apostrophes, spaces. Keep the longest non-decreasing chain of sort keys (ties: first found by the standard O(n^2) dynamic programme, earliest
# predecessor). Every S or P code outside that chain "is outside its alphabetical bracket" and drops to T. T and N codes are not touched. No 3/5 twin codes are merged. No value is changed or added.
import re, unicodedata
def k2(v):
    v=unicodedata.normalize('NFD',v.lower()); v=''.join(c for c in v if c.isalpha() and unicodedata.category(c)!='Mn'); return v[:1].replace('j','i').replace('v','u')
head=[]; rows=[]
for l in open('key/key_v6_1_preaudit.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('code\t'): head.append(l); continue
    rows.append(l.rstrip('\n').split('\t'))
def pos(g):
    n=int(re.match(r'\d+',g).group()); return (0 if 1800<=n<3370 else 1, n, g)
cand=sorted([r for r in rows if r[2] in 'SP' and not (3370<=int(re.match(r'\d+',r[0]).group())) and k2(r[1])],key=lambda r:pos(r[0]))
skipped=[r[0] for r in rows if r[2] in 'SP' and r not in cand]
n=len(cand); L=[1]*n; prev=[-1]*n
for i in range(n):
    for j in range(i):
        if k2(cand[j][1])<=k2(cand[i][1]) and L[j]+1>L[i]: L[i]=L[j]+1; prev[i]=j
i=max(range(n),key=lambda i:L[i]); keep=set()
while i>=0: keep.add(cand[i][0]); i=prev[i]
moves=[r for r in cand if r[0] not in keep]
pairs_ok=sum(1 for a,b in zip(cand,cand[1:]) if k2(a[1])<=k2(b[1]))
out=open('key/key_v6_1.tsv','w',encoding='utf8')
for h in head:
    if h.startswith('code\t'):
        out.write('# After the alphabetical audit (scripts/audit_alpha_v6_1.py): S/P codes outside the longest alphabetical chain are set to T; column audit = kept / dropped(from S|P) / not_audited.\n'); out.write(h.rstrip('\n')+'\taudit\n')
    else: out.write(h.replace('Built by scripts/build_v6_1.py','Built by scripts/build_v6_1.py and scripts/audit_alpha_v6_1.py'))
mv={r[0] for r in moves}
for r in rows:
    if r[0] in mv: a='dropped(from %s)'%r[2]; r=r[:2]+['T']+r[3:]
    elif r[0] in keep: a='kept'
    else: a='not_audited'
    out.write('\t'.join(r)+'\t'+a+'\n')
out.close()
import collections
c=collections.Counter(l.split('\t')[2] for l in open('key/key_v6_1.tsv',encoding='utf8') if l[:1].isdigit())
R=['alphabetical audit of key v6.1 (pre-audit file key/key_v6_1_preaudit.tsv)',
 'S/P codes audited: %d (not audited, stops/marks/numerals or no letters: %d: %s)'%(n,len(skipped),' '.join(skipped)),
 'adjacent S/P pairs in alphabetical order before the audit (first letter): %d of %d'%(pairs_ok,n-1),
 'longest alphabetical chain: %d; dropped to T: %d'%(len(keep),len(moves)),
 'key after audit: %d codes: S %d, P %d, T %d, N %d'%(sum(c.values()),c['S'],c['P'],c['T'],c['N']),
 '3/5 twin codes merged: 0 (none attempted). Class I (interpolated) values: none made.','moves (code, value, old status -> T):']
R+=['  %s\t%s\t%s -> T'%(r[0],r[1],r[2]) for r in moves]
open('key/key_v6_1_alpha_audit.txt','w',encoding='utf8').write('\n'.join(R)+'\n'); print('\n'.join(R))
