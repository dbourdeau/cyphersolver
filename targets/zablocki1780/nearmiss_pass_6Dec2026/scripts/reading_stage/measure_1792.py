# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
"""Measure the 1792 readings with the repo counter (prereg s6): research/reading_audit/v10_relabel.py measure_text,
no declaration. python -I -X utf8 measure_1792.py REPO_ROOT BATCHES.tsv READ_DIR RAW_ROOT OUT.tsv
Runs once per label on the linted reading (figure of record) and, beside it, on the reader's raw file."""
import sys, json, hashlib
root, batf, rdir, raw, out = sys.argv[1:6]
sys.path.insert(0, root + '/research/reading_audit')
import v10_relabel as v
h = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
print('v10_relabel.py', h(root + '/research/reading_audit/v10_relabel.py'))
print('v2_score.py', h(root + '/research/reading_audit/v2_score.py'))
rows = [l.rstrip('\n').split('\t') for l in open(batf, encoding='utf-8') if l.startswith('R')]
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.write('# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person. Counter: v10_relabel.measure_text, no declaration.\n')
    f.write('label\tbatch\tkind\tpiece\twords\tholes\tdoubtful\tshare\tsum\traw_words\traw_holes\traw_share\tsplit\tmarks\n')
    for lab, b, kind, piece, seed in rows:
        m = v.measure_text(open('%s/READING_%s.md' % (rdir, lab), encoding='utf-8').read())
        r = v.measure_text(open('%s/batch%s/READING_%s.md' % (raw, b, lab), encoding='utf-8').read())
        s = '1 - (%d + %d) / (%d + %d)' % (m['holes'], m['doubtful'], m['words'], m['holes'])
        f.write('\t'.join(map(str, [lab, b, kind, piece, m['words'], m['holes'], m['doubtful'], m['share'], s,
                                    r['words'], r['holes'], r['share'], m['split'], ','.join(m['marks'])])) + '\n')
print('written', out)
