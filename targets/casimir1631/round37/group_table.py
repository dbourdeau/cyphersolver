"""Round 37 (10 Dec 2026, issue #1574 item N9): a group table for the Casimir letter cipher from the whole 5 March 1632
alignment (alignment_0305_original_doublet.tsv: the bare original 00163-00164 against the glossed Doublet 00166-00168),
and a measure of what it leaves unvalued in the five catalogued letters.

Letters are tallied only from aligned words whose original has as many letter groups as the Doublet word has letters
(the Doublet is decoded with its own gloss-learned key, column 4), so each group meets one letter. Unequal words are
left out (no DP alignment here; Dudout's K2 used one). u/v/w folded to u, i/j/y to i.
Run from the repository root: python targets/casimir1631/round37/group_table.py
"""
import collections, pathlib, re
H = pathlib.Path(__file__).resolve().parent.parent
FOLD = str.maketrans({'v': 'u', 'w': 'u', 'j': 'i', 'y': 'i'})
tab = collections.defaultdict(collections.Counter)
codes = collections.defaultdict(collections.Counter)
used = skipped = 0
for l in open(H / 'alignment_0305_original_doublet.tsv', encoding='utf8'):
    if l.startswith('#'):
        continue
    p = l.rstrip('\n').split('\t')
    orig, dec, gloss = p[1], p[3], p[4]
    g = orig.split('.')
    if len(g) == 1 and g[0].isdigit() and len(g[0]) >= 3:
        codes[g[0]][(gloss if gloss != '--' else dec)] += 1
        continue
    word = re.sub(r'[^a-zäöüß?]', '', dec.lower()).translate(FOLD)
    if len(word) != len(g) or '?' in g:
        skipped += 1
        continue
    used += 1
    for c, ch in zip(g, word):
        if ch != '?':
            tab[c][ch] += 1
out = ['# Group table from the 5 March 1632 alignment (round 37, group_table.py): code, letters met with counts, total.',
       f'# {used} aligned words of equal length used, {skipped} unequal or with an unread group left out.',
       'code\tletters\ttotal']
for c in sorted(tab, key=int):
    out.append(f"{c}\t{' '.join(f'{k}:{v}' for k, v in tab[c].most_common())}\t{sum(tab[c].values())}")
out.append('# word codes met (code, gloss or Doublet decode, count)')
for c in sorted(codes, key=int):
    out.append(f"{c}\t{'; '.join(f'{k} x{v}' for k, v in codes[c].most_common())}")
(H / 'round37' / 'group_table_0305.tsv').write_text('\n'.join(out) + '\n', encoding='utf8')

# the five letters: groups with no letter in the table, and the cipher words they touch
valued = set(tab)
rep = []
for doc in ('5436', '5437', '5392', '5348', '5349'):
    words = tokens = unval_tok = unval_words = codew = 0
    miss = collections.Counter()
    for l in open(H / f'transcription_{doc}.txt', encoding='utf8'):
        if l.startswith('#') or '\t' not in l:
            continue
        body = re.sub(r'\[PLAIN:[^\]]*\]', ' ', l.split('\t', 1)[1])
        for w in body.split():
            g = [x for x in w.split('.') if x]
            if not g:
                continue
            words += 1
            if len(g) == 1 and len(g[0]) >= 3:
                codew += 1
                if g[0] not in codes:
                    unval_words += 1
                continue
            tokens += len(g)
            bad = [x for x in g if x not in valued]
            unval_tok += len(bad)
            miss.update(bad)
            if bad:
                unval_words += 1
    rep.append(f'{doc}\tcipher words {words} (word codes {codew})\tletter groups {tokens}\tgroups with no value in the table '
               f'{unval_tok}\twords touched by an unvalued group or unmet code {unval_words}\tmost missed: '
               + ', '.join(f'{k}x{v}' for k, v in miss.most_common(8)))
(H / 'round37' / 'coverage_five_letters.tsv').write_text(
    '# The five catalogued letters (his transcriptions) against group_table_0305.tsv (round 37).\n' + '\n'.join(rep) + '\n',
    encoding='utf8')
print('\n'.join(out[:3])); print(len(tab), 'letter groups valued;', len(codes), 'word codes met'); print('\n'.join(rep))
