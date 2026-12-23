# Derive WORDS files (one per series) from words_raw.tsv. Written 23/12/2026 16:58 CET, before any score, keys unopened.
# Keep kind word/number; drop sig, struck, note and any token containing "[...]". Keep "written>corrected" as is.
import sys,csv
raw,tel,outdir=sys.argv[1:4]
ser={r['tid']:r['series'] for r in csv.DictReader(open(tel),delimiter='\t')}
out={s:open('%s/words_%s.tsv'%(outdir,s),'w') for s in ('s1','s2','s3')}
for f in out.values(): f.write('telegram\trank\ttoken\n')
n={}
for r in csv.DictReader(open(raw),delimiter='\t'):
    if r['kind'] not in ('word','number') or '[...]' in r['token']: continue
    s=ser[r['tid']]; n[s]=n.get(s,0)+1
    out[s].write('%s\t%s\t%s\n'%(r['tid'],r['rank'],r['token'].strip()))
print(n)
