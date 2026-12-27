#!/usr/bin/env python3
"""Check words.tsv against signs.tsv and write transcription.txt, decryption.txt, key.tsv, validation.tsv and counts.txt."""
import os, re, collections
H = os.path.dirname(os.path.abspath(__file__)); P = lambda n: os.path.join(H, n)
SIG = [l.split('\t') for l in open(P('signs.tsv'), encoding='utf-8').read().splitlines()[1:]]
KEY = {s[0]: [x for x in s[2].split() if x != '?'] for s in SIG}
DIGIT = {s[0]: s[3] for s in SIG if len(s) > 3 and s[3]}
ROWS = [dict(zip('ref signs read english other note'.split(), (l + '\t' * 6).split('\t'))) for l in open(P('words.tsv'), encoding='utf-8').read().splitlines() if re.match(r'f\d', l)]
def pairs(r):
    """[(sign, letter or ?, marked)], letters supplied for signs that are not there given as (None, letter)."""
    s = r['signs'].split(); t = r['read']
    if t == 'ا[لم]سحوق': return [('A', 'ا'), (None, '[ل]'), ('9', '[م]')] + list(zip(s[2:], 'سحوق'))
    if t == 'الن[ا]س': return list(zip(s[:3], 'الن')) + [(None, '[ا]'), (s[3], 'س')]
    if '[..]' in t: return list(zip(s[:3], 'الك')) + [('K', '?'), (s[4], 'ج')]
    assert len(s) == len(t), r
    return list(zip(s, t))
def main():
    tr, de, va, n, seen = {}, {}, [], 0, collections.defaultdict(collections.Counter)
    for r in ROWS:
        ps = pairs(r); tr.setdefault(r['ref'], []).append(r['signs'])
        de.setdefault(r['ref'], []).append(' '.join('/'.join(KEY[s]) or '?' for s in r['signs'].split()))
        for s, c in ps:
            if s:
                n += 1; va.append((s, c))
                if c not in '?' and '[' not in c:
                    assert c in KEY[s], (r, s, c); seen[s][c] += 1
    head = '# BnF Arabe 2828, sign cipher: the signs by name (signs.tsv), first sign first. " / " = word end added here. Leaves: f. 76v = view 77,\n# f. 139r = view 137, f. 141r = view 139, ff. 141v and 142r = view 140, f. 142v = view 141.\n'
    w = lambda f, t: open(P(f), 'w', encoding='utf-8', newline='\n').write(t)
    w('transcription.txt', head + ''.join(f'{k}: {" / ".join(v)}\n' for k, v in tr.items()))
    w('decryption.txt', '# The key applied sign by sign; a sign that stands for more than one letter shows them all. Nothing corrected.\n' + ''.join(f'{k}: {" | ".join(v)}\n' for k, v in de.items()))
    w('key.tsv', 'sign\tvalue\tnotes\n' + ''.join(f'{s[0]}\t{"/".join(KEY[s[0]]) or "null"}\t{sum(1 for a, _ in va if a == s[0])} times; {s[1]}\n' for s in SIG if KEY[s[0]]))
    w('validation.tsv', '# model: ar-mamluk\n# source: words.tsv through build.py\n# note: letters supplied for signs left out on the page are not listed\n' + ''.join(f'{s}\t{c}\n' for s, c in va))
    tot = collections.Counter(s for s, _ in va); dg = sum(v for s, v in tot.items() if s in DIGIT)
    main_ = {s: c.most_common(1)[0][0] for s, c in seen.items()}
    off = sum(v for s, c in seen.items() for l, v in c.items() if l != main_[s])
    ok = sum('[' not in r['read'] for r in ROWS)
    out = [f'words {len(ROWS)}: given exactly by the key {ok}, corrected {sum("[" in r["read"] and "[..]" not in r["read"] for r in ROWS)}, partly unread {sum("[..]" in r["read"] for r in ROWS)}',
           f'signs {n} in {len(tot)} shapes; abjad digits {dg} ({dg/n:.0%}); other signs {n-dg}', f'readings that are not the commonest value of their sign: {off} of {sum(sum(c.values()) for c in seen.values())}']
    w('counts.txt', '\n'.join(out) + '\n'); print('\n'.join(out))
if __name__ == '__main__': main()
