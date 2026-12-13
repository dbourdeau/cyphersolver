"""Post-test reading of catalogue 446: decodes transcription_settled_v2 with scripts/key_posttest.json, applies the
reader's labels (S sure, P probable, H hole) and counts. Output: reading/READING_table.tsv and counts on stdout."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common446 import load_words_v2, BASE
key = json.load(open(os.path.join(BASE, 'key', 'key_posttest.json')))
W = load_words_v2()
# reading: index -> (label, word as read, note)
R = json.load(open(os.path.join(BASE, 'reading', 'labels.json')))
rows = []; cnt = {'S': 0, 'P': 0, 'H': 0}
for n, (lid, w) in enumerate(W):
    dec = ''.join(key.get(s, '[' + s + ']') for s in w)
    lab, word, note = R[str(n)]
    cnt[lab] += 1
    rows.append('\t'.join([str(n), lid, '.'.join(w), dec, lab, word, note]))
open(os.path.join(BASE, 'reading', 'READING_table.tsv'), 'w', encoding='utf-8').write(
    'n\tline\tsigns\tdecode\tlabel\tread_as\tnote\n' + '\n'.join(rows) + '\n')
tot = len(W)
print('cipher words', tot, cnt, 'strict share %.3f' % (cnt['S'] / tot), 'sure+probable %.3f' % ((cnt['S'] + cnt['P']) / tot))

# the decryption: the key applied sign by sign to every line of the settled v2 transcription, nothing corrected;
# a sign with no value is shown in brackets; clear words stay in <...>; words joined only across '='.
import re
from common446 import SETTLED_V2, first_choice
lines_out = ['# Decryption of catalogue 446 (targets/sanguszkowna1790): key/key_posttest.json applied unchanged to',
             '# transcription/transcription_settled_v2.txt (first choice of every {A/B}); nothing corrected. Made by scripts/reading446.py.']
for l in open(SETTLED_V2, encoding='utf-8'):
    l = l.rstrip('\n')
    if not l or l.startswith('#'): continue
    lid, body = l.split(':', 1); out = []
    for tok in re.findall(r'<[^>]*>|\S+', body):
        if tok.startswith('<'): out.append(tok); continue
        t = tok.strip('^')
        tail = '=' if t.endswith('=') else ''
        signs = re.findall(r'\{[^}]*\}|\[[^\]]*\]|[^.=_\-]', t)
        if not signs: out.append(t); continue
        s = ''
        for g in signs:
            g1 = first_choice(g)
            if g1 in ('[n5]', '[^]'): s += '̨' if g1 == '[n5]' else '^'; continue
            v = key.get(g1)
            s += v if v and '?' not in v else '[' + g1 + ']'
        out.append(s + tail)
    lines_out.append(lid.strip() + ': ' + ' '.join(out))
open(os.path.join(BASE, 'reading', 'DECRYPTION.txt'), 'w', encoding='utf-8').write('\n'.join(lines_out) + '\n')
