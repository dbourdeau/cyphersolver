# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
"""After the one decode run (prereg s4-s6, C5), v1.0 4Dec2026: decoy decodes and reader folders.
    python -I make_reader_packs.py KEY.tsv DECODER.py COPIES_DIR DECODE_DIR BATCHES.tsv N3.tsv BRIEF.md OUT_DIR
For each decoy row of BATCHES.tsv: a permuted key (S/P values shuffled among S/P codes with random.Random(perm_seed);
status, T, N and punctuation kept) is written to OUT_DIR/decoy_keys/ and the decoder is run on that piece's copy with it.
Each reader folder OUT_DIR/batch<b>/ gets: R<nn>_DECODE.txt for its labels (real pieces from DECODE_DIR, decoys from the
permuted run), with copy line labels replaced by neutral labels L01, L02 ... (map kept in OUT_DIR/maps/, never given to
readers), the decoder's header line removed; key_v8.tsv; N3_FALLBACK.tsv rows for its real pieces with lines relabelled;
the brief. The coordinator-only files (maps, decoy keys, BATCHES) stay outside the batch folders."""
import sys, os, random, subprocess, shutil, re
keyf, dec, cdir, ddir, batf, n3f, brief, out = sys.argv[1:9]
hdr = [l for l in open(keyf, encoding='utf-8') if l.startswith('#') or l.startswith('code\t')]
rows = [l.rstrip('\n').split('\t') for l in open(keyf, encoding='utf-8') if not l.startswith('#') and not l.startswith('code\t') and l.strip()]
B = [l.rstrip('\n').split('\t') for l in open(batf, encoding='utf-8') if not l.startswith('#') and not l.startswith('label\t')]
N3 = [l.rstrip('\n').split('\t') for l in open(n3f, encoding='utf-8') if not l.startswith('#') and not l.startswith('piece\t')]
for d in ('decoy_keys', 'decoy_decode', 'maps'): os.makedirs(os.path.join(out, d), exist_ok=True)
def permuted(seed):
    sp = [i for i, r in enumerate(rows) if len(r) > 2 and r[2] in ('S', 'P')]
    vals = [rows[i][1] for i in sp]; random.Random(int(seed)).shuffle(vals)
    new = [list(r) for r in rows]
    for i, v in zip(sp, vals): new[i][1] = v
    return ''.join(hdr) + '\n'.join('\t'.join(r) for r in new) + '\n'
for lab, b, kind, piece, seed in B:
    bd = os.path.join(out, 'batch%s' % b); os.makedirs(bd, exist_ok=True)
    if kind == 'decoy':
        kf = os.path.join(out, 'decoy_keys', 'key_perm_%s_%s.tsv' % (lab, seed)); open(kf, 'w', encoding='utf-8', newline='\n').write(permuted(seed))
        lf = os.path.join(out, 'decoy_decode', 'LIST_%s.tsv' % lab); open(lf, 'w', encoding='utf-8').write('%s\t%s\n' % (piece, os.path.join(cdir, 'CIPHER_No%s.txt' % piece)))
        od = os.path.join(out, 'decoy_decode', lab); subprocess.run([sys.executable, '-I', dec, kf, lf, od], check=True)
        src = os.path.join(od, 'DECODE_No%s.txt' % piece)
    else:
        src = os.path.join(ddir, 'DECODE_No%s.txt' % piece)
    lines = [l for l in open(src, encoding='utf-8') if not l.startswith('#')]
    mp = []; o = []
    for k, l in enumerate(lines, 1):
        lab0, rest = l.split(None, 1) if len(l.split(None, 1)) == 2 else (l.strip(), '\n')
        mp.append('L%02d\t%s' % (k, lab0)); o.append('L%02d  %s' % (k, rest))
    open(os.path.join(out, 'maps', '%s.tsv' % lab), 'w', encoding='utf-8', newline='\n').write('\n'.join(mp) + '\n')
    open(os.path.join(bd, '%s_DECODE.txt' % lab), 'w', encoding='utf-8', newline='\n').write(''.join(o))
    if kind == 'real':
        m = dict((b2, a) for a, b2 in (x.split('\t') for x in mp))
        with open(os.path.join(bd, 'N3_FALLBACK.tsv'), 'a', encoding='utf-8', newline='\n') as f:
            for r in N3:
                if r[0] == piece: f.write('\t'.join([lab, m.get(r[1], '?'), r[2], r[3], r[4], r[5], r[6]]) + '\n')
for b in sorted(set(r[1] for r in B)):
    bd = os.path.join(out, 'batch%s' % b); shutil.copy(keyf, os.path.join(bd, 'key_v8.tsv')); shutil.copy(brief, os.path.join(bd, 'READER_BRIEF.md'))
    open(os.path.join(bd, 'N3_FALLBACK.tsv'), 'a').close()
print('reader packs written to', out)
