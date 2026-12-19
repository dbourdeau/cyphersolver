"""(v2, 19 Dec 2026: key/key_v2.json on transcription/R7523_settled_v2.txt.) Strict count for R7523: full post-test key decode of every cipher line aligned with reading/reading_lines.txt;
a bare [..] counts as one unread word (README Conventions); a reading word counts as read only if it is not bracketed AND every one of its letters is matched by the same decoded
letter. Writes reading/READING_table.tsv and reading/DECRYPTION.txt."""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(HERE); sys.path.insert(0, HERE)
from align import load_cipher, align
key = json.load(open(os.path.join(B, 'key', 'key_v2.json')))['key']
C = [[t for t in c if t not in ('[^]', '?')] for c in load_cipher(os.path.join(B, 'transcription', 'R7523_settled_v2.txt'))]
R = [l.split(':', 1)[1].split() for l in open(os.path.join(B, 'reading', 'reading_lines.txt'), encoding='utf-8') if not l.startswith('#') and ':' in l]
rows = []; tot = ok = 0; dec_lines = []
for i, (c, words) in enumerate(zip(C, R), 1):
    dec = ''.join(key.get(t, '?') for t in c); dec_lines.append('C%02d: %s' % (i, ''.join(key.get(t, '[' + t + ']') for t in c)))
    clean = [re.sub('[^a-z]', '', w) for w in words]
    letters = ''.join(clean)
    pairs = align(list(dec), list(letters), {ch: ch for ch in 'abcdefghijklmnopqrstuvwxyz'})
    match = [s == l for s, l in pairs if l != '-']
    pos = 0
    for w, cw in zip(words, clean):
        if not cw:
            if w.strip() in ('[..]', '[...]', '[…]'): tot += 1; rows.append('\t'.join(['C%02d' % i, w, 'hole']))  # a bare hole is one unread word
            continue
        tot += 1; sure = (not w.startswith('[')) and all(match[pos:pos + len(cw)])
        ok += sure; rows.append('\t'.join(['C%02d' % i, w, 'sure' if sure else 'hole'])); pos += len(cw)
open(os.path.join(B, 'reading', 'READING_table.tsv'), 'w', encoding='utf-8').write('line\tword\tlabel\n' + '\n'.join(rows) + '\n')
open(os.path.join(B, 'reading', 'DECRYPTION.txt'), 'w', encoding='utf-8').write(
    '# key/key_v2.json applied to transcription/R7523_settled_v2.txt, nothing corrected; [x] = sign with no value\n' + '\n'.join(dec_lines) + '\n')
print('reading words', tot, 'sure', ok, 'share %.3f' % (ok / tot)); print('\n'.join(r for r in rows if r.endswith('hole')))
