"""targets_I.py: every sign to check on the image, built before any image is opened = doubt-marked (LABEL?), inside a judged
slip (slips_I.tsv, E and N), or a Kohn-sheet sign not yet checked on an image (UPA, ZH, 4C: kind 'rare'; NOTES 'Transcription
doubts'). idx = 0-based index among lettered sign tokens of the line (as apply_F.py counts). -> targets_I.tsv"""
W='/home/claude/gsp/I'
NL={',','=',';',':','.','#'}
RARE={'UPA','ZH','4C','II','LX','4X'}
rows=[l.rstrip('\n').split('\t') for l in open(f'{W}/first_pass/BLIND.tsv',encoding='utf-8')][1:]
sl={}
for l in open(f'{W}/slips_I.tsv',encoding='utf-8').read().split('\n')[1:]:
    f=l.split('\t')
    if len(f)>5: sl[(f[0],f[1],int(f[2]))]=(f[3],f[4],f[5])
dec={}
for l in open(f'{W}/I_v2.tsv',encoding='utf-8').read().split('\n')[1:]:
    f=l.split('\t')
    if len(f)>3: dec[(f[0],f[1])]=f[2]
out=[];nd=ns=nb=nr=0
for r in rows:
    if len(r)<3 or not r[2].strip(): continue
    toks=[t for t in r[2].split() if not (t in NL or t.startswith('{') or t.startswith('['))]
    for i,t in enumerate(toks):
        d=t.endswith('?'); s=(r[0],r[1],i) in sl; q=t.rstrip('?') in RARE
        if d or s or q:
            kind='both' if d and s else ('doubt' if d else ('slip' if s else 'rare'))
            nd+=d; ns+=s; nb+=d and s; nr+=(q and not d and not s)
            ctx=' '.join(toks[max(0,i-3):i])+' ['+t+'] '+' '.join(toks[i+1:i+4])
            out.append([r[0],r[1],str(i),t,kind,sl.get((r[0],r[1],i),('','',''))[2],ctx,dec.get((r[0],r[1]),'')])
open(f'{W}/targets_I.tsv','w',encoding='utf-8').write('page\tline\tidx\ttoken\tkind\tslipkind\tcontext\tdecode_line\n'+'\n'.join('\t'.join(x) for x in out)+'\n')
print('targets',len(out),'doubt',nd,'slip',ns,'both',nb,'rare only',nr)
