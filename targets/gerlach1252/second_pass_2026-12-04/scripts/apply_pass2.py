"""apply_pass2.py: apply IMAGE_CHECK_L.tsv to the frozen blind transcription of batch L -> BLIND_L_pass2.tsv.
Each row: page, line, old token (as in BLIND.tsv), occurrence of that token in the line, new label(s)."""
import os
os.chdir('/home/claude/fr_gerlach/L2')
R=[l.rstrip('\n').split('\t') for l in open('IMAGE_CHECK_L.tsv') if l.strip()][1:]
rows=[l.rstrip('\n').split('\t') for l in open('/home/claude/gerlach_next/L/BLIND.tsv')]
hdr,body=rows[0],rows[1:]
idx={(r[0],r[1]):i for i,r in enumerate(body)}
plan={}
for p,l,old,occ,new,cls,note in R:
    i=idx[(p,l)]; toks=body[i][2].split()
    pos=[k for k,t in enumerate(toks) if t==old]
    assert len(pos)>=int(occ),(p,l,old,occ)
    plan.setdefault(i,[]).append((pos[int(occ)-1],new,old))
n=0
for i,ch in plan.items():
    toks=body[i][2].split()
    for k,new,old in sorted(ch,reverse=True):
        assert toks[k]==old
        if new!=old: toks[k:k+1]=new.split(); n+=1
    body[i][2]=' '.join(toks)
open('BLIND_L_pass2.tsv','w').write('\n'.join('\t'.join(r) for r in [hdr]+body)+'\n')
print('rows',len(R),'token edits',n)
