"""make_third.py: applies the verdicts of the third blind reading (transcriptions/third/THIRD_CALLS.tsv, rule RULE_THIRD.md) to the transcription
in use and writes <page>_p.tsv. Group numbers in that file are those of the transcription before this step; additions and removals are made last, from the
end of each run, and the group numbers of the looks (CHECKS) are moved with them. The frozen files are not touched."""
from pathlib import Path
import csv
H=Path(__file__).resolve().parent.parent; F=H.parent/'kirchmann_fix4_2026-12-21'
T=H.parent/'flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/transcriptions'; O=H/'pkg/transcriptions'
C=list(csv.DictReader(open(F/'THIRD_CALLS.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
# two groups stay as they are: four and three earlier blind calls did not agree there (0087L run 4 group 56; 0061R run 16 group 31). H and the lead's look read struck 204
# and struck 219 there, which would give 'de' and 'sur'; one more reader does not settle them, so they stay holes for a person's look (NOTES, Remaining gaps).
OPEN={('0087L','4','56'),('0061R','16','31')}
assert len([c for c in C if (c['page'],c['run'],c['group']) in OPEN])==2
C=[c for c in C if c['action']!='keep' and (c['page'],c['run'],c['group']) not in OPEN]
MAP={}; CH=set()          # (page,run) -> list old index -> new index or None ; changed groups
def row(r,pg,a,n,x): return '\t'.join({'run_no':r,'frame':pg[:4],'page':pg[4] if 'frame' in hd else pg,'anchor_words':a,'numbers':n}.get(h,x if 'note' in h else '') for h in hd)
for pg in sorted({c['page'] for c in C}):
    src=O/f'{pg}_p.tsv'
    if not src.exists(): src=next(d/f'{pg}_{s}.tsv' for s in('c','final','settled') for d in(T,O) if (d/f'{pg}_{s}.tsv').exists())
    out=[]; hd=None
    for l in open(src,encoding='utf-8'):
        f=l.rstrip('\n').split('\t')
        if hd is None: hd=f; I=f.index('numbers')
        t=f[I].split() if len(f)>I else []
        if f[0]!='run_no':
            me=[c for c in C if c['page']==pg and c['run']==f[0]]; idx=list(range(len(t)))
            for c in me:
                if c['action'] in('change','settle'):
                    g=int(c['group']); assert t[g]==c['before'],(c,t[g]); t[g]=c['now']; CH.add((pg,f[0],g))
            for c in sorted((c for c in me if c['action'] in('insert after','remove')),key=lambda c:-int(c['group'])):
                g=int(c['group'])
                if c['action']=='remove': assert t[g]==c['before'],c; del t[g]; idx=[None if i==g else (i if i is None or i<g else i-1) for i in idx]
                else:
                    a=c['now'].split(); t[g+1:g+1]=a; idx=[i if i is None or i<=g else i+len(a) for i in idx]
            MAP[pg,f[0]]=idx; f[I]=' '.join(t)
            if (pg,f[0])==('0059R','1'): out.append(row('0',pg,'Copie de la lettre de','131','heading'))
        out.append('\t'.join(f))
        if (pg,f[0])==('0059R','7'): out.append(row('7a',pg,'grand point de vuë de','198','between clear words'))
    (O/f'{pg}_p.tsv').write_text('\n'.join(out)+'\n',encoding='utf-8')
ALL=list(csv.DictReader(open(F/'THIRD_CALLS.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
def remap(rows,head,pages):
    r=[]; seen=set()
    for c in rows:
        k=(c['page'],c['run']); g=int(c['group'])
        if (*k,g) in CH: continue          # the group was corrected: the old look no longer applies
        if k in MAP:
            g=MAP[k][g]
            if g is None: continue
        seen.add((*k,g)); r.append('\t'.join([c['page'],c['run'],str(g),*[c.get(h) or '' for h in head[3:]]]))
    for c in [c for c in ALL if (c['page'],c['run'],c['group']) not in OPEN]:   # every group of the third reading's list was looked at on the frame: value on the paper as transcribed
        if c['page'] not in pages or c['action'] not in('change','settle','keep') or '{' in c['now'] or c['now'][0]=='~': continue
        k=(c['page'],c['run']); g=int(c['group']); g=MAP[k][g] if k in MAP else g
        if g is None or (*k,g) in seen: continue
        r.append('\t'.join([*k,str(g),'slip','','looked at after the third reading (THIRD_CALLS.tsv): '+c['look']]))
    return '\t'.join(head)+'\n'+'\n'.join(r)+'\n'
N1='0059R 0060L 0060R 0061L 0061R 0062L 0062R'.split(); P8=[c for c in {c['page'] for c in ALL} if c not in N1]
# looks of 21 Dec 2026 at the places the new count asks for (value one digit from the one the word needs). Reader H, who knew nothing of the words, had given the
# same value; the lead saw it on the frame (kirchmann_fix4 strips l0-l3). Not taken: 0056R r5 g56 (last digit a blot), 0058L r1 g164 (struck 214 or 217).
E='0056R:4:16 0059R:9:1 0059R:9:28 0060L:18:2 0060L:2:15 0060L:5:18 0060R:10:7 0060R:13:26 0061L:20:4 0068R:4:42 0068R:5:22 0068R:5:37 0068R:6:13 0069L:5:20 0069L:7:17 0069R:1:116 0069R:1:2 0084L:5:22 0084R:1:0 0085L:2:4 0086L:1:68 0094L:1:39 0094R:1:29 0096R:3:10'.split()
if __name__=='__main__':
    p=H/'pkg/reading/CHECKS_papers.tsv'; R=list(csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)); s=remap(R,['page','run','group','verdict','value','note'],set(P8)); p.write_text(s,encoding='utf-8')
    K=T.parent/'reading/CHECKS_N1.tsv'; R=list(csv.DictReader((l for l in open(K,encoding='utf-8') if l[0]!='#'),delimiter='\t',quoting=csv.QUOTE_NONE))
    for r in R: r['note']=r['seen']
    s+=remap(R,['page','run','group','verdict','value','note'],set(N1)).split('\n',1)[1]
    for x in E: a,b,g=x.split(':'); s+=f"{a}\t{b}\t{g}\tslip\t\tthe value stands on the paper as transcribed: reader H, blind, and the lead's look, 21 Dec 2026\n"
    p.write_text(s,encoding='utf-8')
    print(len(C),'verdicts applied on',len({c['page'] for c in C}),'pages; checks left',s.count('\n')-1)
