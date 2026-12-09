"""Builds key.tsv (key A, v5 transcription) and decodings/ from the files shipped in this folder.
Training uses ONLY the training pages (views 409-425). The reserved views 430-431 are not in this folder and are never read.
Run from anywhere:  python3 -I tools/make_key_v5.py      (paths are relative to this script)
Sure / probable rule (fixed here, applied after the fact; descriptive, not a test):
  sure     = >= 10 attestations and >= 0.70 of the aligned occurrences give the same value
  probable = otherwise (>= 3 attestations for a sign, >= 2 for a number, share >= 0.6 / 0.5 as in align_v4.py)
"""
import sys, os, glob, csv, collections
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import mesure_v2_av1 as _M2
sys.modules['mesure_v2'] = _M2  # AVENANT validation/avenants/AVENANT-1-0912.md : reading-order rule
import align_v4 as A4
_f = A4.files
A4.files = lambda: (sorted(glob.glob(ROOT + '/cle/v5/chiffre/*.tsv')), _f()[1])  # v5 transcription (marks: ~a, ~tau, ~c, ~h, hbar)
rows = [r for p in A4.LETTERS.values() for r in A4.rows_of(p)]
assert all(r[0] not in ('v430', 'v431') for r in rows)
c, A = A4.train(rows, ret_align=True)
K = A4.key_of(c)
NUM = A4.NUM
alias = A4.ALIAS
with open(ROOT + '/key.tsv', 'w') as o:
    o.write('# Key A (Du Maurier -> Puysieulx / the King, 23-29 Sept 1615), v5 transcription, trained on the glossed training pages (views 409-425).\n')
    o.write('# NOT FROZEN, NOT VALIDATED as a whole (cross-validation 0.845 corrected, threshold 0.88 not met; see NOTES.md).\n')
    o.write('# Columns: label, value (letters or syllable/word), status, attestations (value count / all aligned occurrences), top readings seen in the alignment\n')
    o.write('# status: sure = >=10 attestations and >=0.70 share; probable = weaker. "~x" = x with a mark above (bar); "~NN" = number with a bar. Labels = signs/ALPHABET-V5.md\n')
    for t in sorted(K, key=lambda x: (bool(NUM.match(x)), x)):
        cc = collections.Counter({v: n for v, n in c[t].items() if v != ''})
        tot = sum(cc.values()); n = cc[K[t]]
        st = 'sure' if (n >= 10 and n / tot >= 0.70) else 'probable'
        o.write(f"{t}\t{K[t]}\t{st}\t{n}/{tot}\t{' '.join(f'{v}:{k}' for v, k in cc.most_common(5))}\n")
print(len(K), 'labels')
# decodings: every row, key applied sign by sign (in-sample), against the glosses attached to the row
with open(ROOT + '/decodings/DECODING-VS-GLOSS-v5.tsv', 'w') as o:
    o.write('# In-sample decoding with key.tsv (the same pages built the key): a consistency table, NOT a test. ? = sign or number without a value in key.tsv.\n')
    o.write('view\trow\tdecoded (token by token)\tgloss words attached to the row (Fable reading, reading order)\n')
    for (p, k, toks, letters, ws) in rows:
        dec = ' '.join(K.get(t[0], '?') for t in toks)
        o.write(f"{p}\t{k}\t{dec}\t{' '.join(ws)}\n")
