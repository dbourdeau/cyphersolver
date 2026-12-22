#!/usr/bin/env python3
"""Decode the cipher passages of Edwin De Leon's despatches Nos. 13 and 14 (simple substitution, one sign a letter).

    python targets/deleon1864/decode.py            write decryption/, reading/ and counts.tsv
    python targets/deleon1864/decode.py --check    fail if those files differ from what the key gives

ct/<letter>.txt  clear words, and each cipher word in braces, one character a sign (names in key.tsv); . = a sign lost in a hole
"""
import csv, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
ROWS = list(csv.DictReader(open(D / 'key.tsv', encoding='utf-8'), delimiter='\t'))
KEY = {r['sign']: r['letter'] for r in ROWS}
BY13 = {r['sign'] for r in ROWS if r['source'].endswith('No. 13')}  # the 17 values T. C. De Leon's translation fixes
WORD = re.compile(r'\{([^}]*)\}')
# Words as read, in order. A word the signs do not give in full is a hole, [?word]; [?word°] when the same sentence stands whole in No. 13.
ITEM = 'my letter intercepted good advertisement bought opinion national other enemies since'.split()
READ = {'deleon_13': ITEM, 'deleon_14': [{'intercepted': '[?intercepted°]', 'opinion': '[?opinion°]'}.get(w, w) for w in ITEM] + ('more money should spent [?this] way sum is needed to carry out pledges [?to] prevent reaction [?] more [?] would do').split()}
HEAD = '''# {0}: reading

<!-- Conventions
‹...› words in cipher, in modern spelling; the rest is clear in the letter. The writer's own spelling is in decryption/.
[?word] a hole: the signs do not give the word in full. ° the word stands whole in No. 13. [?] nothing can be said.
-->

'''


def plain(w): return ''.join('·' if c == '.' else KEY[c] or '?' for c in w)


def main():
    check, bad, out, table, tw, th = '--check' in sys.argv, [], {}, [['letter', 'cipher_words', 'signs', 'signs_lost', 'holes', 'share_read', 'words_by_17_values', 'signs_by_17_values', 'signs_by_h_u_w']], 0, 0
    for n, words in READ.items():
        ct = (D / 'ct' / f'{n}.txt').read_text(encoding='utf-8'); found = WORD.findall(ct); assert len(found) == len(words), (n, len(found), len(words))
        for i, w in enumerate(found):
            assert ('·' in plain(w) or '?' in plain(w)) <= words[i].startswith('[?'), w
        out[f'decryption/{n}.txt'] = f'# {n}: decryption. The unedited output of key.tsv. <...> = from cipher; · = a sign lost in a hole; ? = a sign without a value.\n\n' + WORD.sub(lambda m: '<' + plain(m[1]) + '>', ct)
        it = iter(words); red = WORD.sub(lambda m: '‹' + next(it) + '›', ct).replace('››', '› ›').replace('›‹', '› ‹')
        out[f'reading/{n}.md'] = HEAD.format(n) + re.sub(r'› ‹', ' ', red)
        h = sum(w.startswith('[?') for w in words); s = ''.join(found); tw += len(words); th += h
        table.append([n, len(words), len(s), s.count('.'), h, f'{1 - h / len(words) + 1e-9:.3f}',
                      sum(all(c in BY13 or c == '.' for c in w) and not x.startswith('[?') for w, x in zip(found, words)), sum(c in BY13 for c in s), sum(KEY[c] in 'huw' and KEY[c] != '' for c in s if c != '.')])
    table.append(['all', tw, '', '', th, f'{1 - th / tw + 1e-9:.3f}', '', '', ''])
    out['counts.tsv'] = ''.join('\t'.join(map(str, r)) + '\n' for r in table)
    for f, t in out.items():
        p = D / f
        if check: bad += [f] if not p.exists() or p.read_text(encoding='utf-8') != t else []
        else: p.parent.mkdir(exist_ok=True); p.write_text(t, encoding='utf-8')
    print(out['counts.tsv'], end='')
    if bad: sys.exit('differs: ' + ', '.join(bad))


if __name__ == '__main__': main()
