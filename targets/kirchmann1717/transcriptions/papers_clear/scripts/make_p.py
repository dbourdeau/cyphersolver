"""make_p.py: transcriptions/<page>_p.tsv = the transcription in use, with the groups settled by a blind reader or judge on 21 Dec 2026
(reading/NUMBERS_papers.tsv) corrected. The frozen files are not touched."""
from pathlib import Path
H=Path(__file__).resolve().parent.parent; T=H.parent/'flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/transcriptions'; O=H/'pkg/transcriptions'
C=[l.rstrip('\n').split('\t') for l in open(H/'pkg/reading/NUMBERS_papers.tsv') if l[0]=='0']
for f in O.glob('*_p.tsv'): f.unlink()
for pg in sorted({c[0] for c in C}):
    s=next(s for s in('c','final','settled') for d in(T,O) if (d/f'{pg}_{s}.tsv').exists()); src=T/f'{pg}_{s}.tsv'
    out=[]
    for l in open(src if src.exists() else O/f'{pg}_{s}.tsv',encoding='utf-8'):
        f=l.rstrip('\n').split('\t')
        for c in C:
            if c[0]==pg and c[1]==f[0]:
                t=f[3].split(); assert t[int(c[2])]==c[3],c; t[int(c[2])]=c[4]; f[3]=' '.join(t)
        out.append('\t'.join(f))
    (O/f'{pg}_p.tsv').write_text('\n'.join(out)+'\n',encoding='utf-8')
print(len(C),'groups corrected on',len({c[0] for c in C}),'pages')
