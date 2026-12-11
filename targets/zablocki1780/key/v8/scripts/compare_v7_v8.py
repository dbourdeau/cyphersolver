#!/usr/bin/env python3
"""compare_v7_v8.py: every code whose value or status differs between frozen key v7 and key v8, new codes, gone codes. Read-only.
Run: python3 -I compare_v7_v8.py <key_v7.tsv> <key_v8.tsv> <out.tsv>"""
import sys, collections, re, unicodedata
a,b,o=sys.argv[1:4]
def load(p):
    k={}
    for l in open(p,encoding='utf8'):
        f=l.rstrip('\n').split('\t')
        if len(f)>3 and f[0][:1].isdigit(): k[f[0]]=f
    return k
def norm(v): return unicodedata.normalize('NFC',v).strip().lower()
k7,k8=load(a),load(b)
srt=lambda g:(int(re.match(r'\d+',g).group()),g)
c7=collections.Counter(f[2] for f in k7.values()); c8=collections.Counter(f[2] for f in k8.values())
tr=collections.Counter(); vch=[]; rows=[]
for g in sorted(set(k7)|set(k8),key=srt):
    if g not in k8: rows.append([g,'gone',k7[g][1],k7[g][2],'','']); continue
    if g not in k7: rows.append([g,'new','','',k8[g][1],k8[g][2]]); continue
    v=norm(k7[g][1])!=norm(k8[g][1]); s=k7[g][2]!=k8[g][2]
    if s: tr[(k7[g][2],k8[g][2])]+=1
    if v: vch.append(g)
    if v or s: rows.append([g,'+'.join(x for x,y in (('value',v),('status',s)) if y),k7[g][1],k7[g][2],k8[g][1],k8[g][2]])
new=[r for r in rows if r[1]=='new']; gone=[r for r in rows if r[1]=='gone']
cn=collections.Counter(r[5] for r in new)
sp=[g for g in vch if k7[g][2] in 'SP' or k8[g][2] in 'SP']
spboth=[g for g in vch if k7[g][2] in 'SP' and k8[g][2] in 'SP']
with open(o,'w',encoding='utf8') as f:
    f.write('# key v7 (frozen) against key v8: every changed, new or gone code\ncode\tchange\tv7_value\tv7_status\tv8_value\tv8_status\n')
    for r in rows: f.write('\t'.join(r)+'\n')
print('v7 codes %d: S %d P %d T %d N %d; S+P %d'%(len(k7),c7['S'],c7['P'],c7['T'],c7['N'],c7['S']+c7['P']))
print('v8 codes %d: S %d P %d T %d N %d; S+P %d'%(len(k8),c8['S'],c8['P'],c8['T'],c8['N'],c8['S']+c8['P']))
print('new codes %d (S %d P %d T %d N %d; lettered %d); gone %d'%(len(new),cn['S'],cn['P'],cn['T'],cn['N'],sum(1 for r in new if not r[0].isdigit()),len(gone)))
print('status changes on common codes %d: %s'%(sum(tr.values()),', '.join('%s->%s %d'%(x,y,n) for (x,y),n in sorted(tr.items()))))
print('value changes on common codes %d; S or P in v7 or v8: %d; S or P in both: %d'%(len(vch),len(sp),len(spboth)))
print('S/P value changes (both S/P): '+'; '.join('%s %s/%s->%s/%s'%(g,k7[g][1],k7[g][2],k8[g][1],k8[g][2]) for g in spboth))
