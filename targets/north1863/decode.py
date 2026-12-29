#!/usr/bin/env python3
"""Decode the seven North and Mallory letters (Confederate Navy dictionary code, page.entry in Cobb's Miniature Lexicon).

    python targets/north1863/decode.py            write decryption/, reading/ and counts.tsv
    python targets/north1863/decode.py --check    fail if those files differ from what the key gives

ct/<letter>.txt   the letter as printed in 1921: clear words, and each number in braces, {page.entry^ending}
key.tsv           number -> the word at that page and entry, and how it was counted
groups.tsv        one row per number: the 1921 edition's word, the word of the reading, and how the number supports it
sister_letter.tsv 13 holes of Nos. 17 and 18 whose word the same sentence of the other letter gives: marked =, still holes
"""
import collections, csv, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
rows = lambda f: list(csv.DictReader(open(D / f, encoding='utf-8'), delimiter='\t'))
KEY = {r['number']: r['dictionary_word'] for r in rows('key.tsv')}
NAME = {r['number']: r['used_for_name'] for r in rows('key.tsv')}
GROUPS = collections.defaultdict(list)
for r in rows('groups.tsv'): GROUPS[r['letter']].append(r)
SISTER = {(r['letter'], r['n']) for r in rows('sister_letter.tsv')}
TOKEN = re.compile(r'\{([\d.]+)(?:\^(\w+))?\}')
HEAD_D = ('# {0}: decryption. The unedited output of key.tsv: every number is replaced by the dictionary word that stands at it,\n'
          '# with the ending written after it as +d, +s ... <...> = from a number; [n] = no such page or entry. Other words are clear in the edition.\n\n')
HEAD_R = '''# {0}: reading

<!-- Conventions
‹...› words written in number code; the rest is printed clear in the 1921 edition.
[?word] a hole: the number as printed does not give the word (wrong digit, one entry off, other form of the word, or not settled).
[?word°] the same, but the 1921 edition prints the word without brackets, so the text itself is not in doubt.
Endings not carried by the number (sending, contracts), names written by a similar word (Semmes = seem) and spelling
(draft, dispatch) follow the edition; key.tsv lists the names.{1}
-->

'''
SISTER_NOTE = '''
[?word°=] a hole whose word the same sentence of the other letter (No. 17 or No. 18) gives: sister_letter.tsv.'''


def reading_word(r):
    w, how = r['reading'], r['how']
    if how == 'number': return w
    sure = r['edition_print'] == 'plain' and how not in ('open', 'name not settled')
    return f"[?{w.strip('[]')}{'°' if sure else ''}{'=' if (r['letter'], r['n']) in SISTER else ''}]"


# words the number gives by another spelling, a figure, an abbreviation or a similar-sounding name: not endings
FIGURE = {'aug', 'sec', 'hon', 'lt', 'lieut', 'lieuts', 'j', '2', '5', '40', '000', '12th', '30th'}
SPELLING = {'armor', 'berth', 'dispatch', 'draft', 'favorable', 'honorable'}


def ending_supplied(r):
    """The number gives the base word, no letter marks an ending, and the edition supplies one (officer: officers)."""
    d, w = (re.sub('[^a-z0-9]', '', r[k].lower()) for k in ('dictionary_word', 'reading'))
    return r['how'] == 'number' and not r['ending'] and d != w and w not in FIGURE | SPELLING and not NAME[r['number']]


def build(letter):
    ct = (D / 'ct' / f'{letter}.txt').read_text(encoding='utf-8')
    g = GROUPS[letter]
    found = TOKEN.findall(ct)
    assert found == [(r['number'], r['ending']) for r in g], letter
    for r in g:
        assert KEY[r['number']] == r['dictionary_word'], r
    it = iter(g)
    dec = TOKEN.sub(lambda m: '<' + (KEY[m[1]] or f'[{m[1]}]') + ('+' + m[2] if m[2] else '') + '>', ct)
    red = TOKEN.sub(lambda m: '‹' + reading_word(next(it)) + '›', ct)
    red = re.sub(r'›([ ,;.:]*)‹', r'\1', red)
    return HEAD_D.format(letter) + dec, HEAD_R.format(letter, SISTER_NOTE if any(a == letter for a, _ in SISTER) else '') + red


def main():
    check, bad = '--check' in sys.argv, []
    out = {}
    cols = ['number', 'one entry off', 'slip', 'other form', 'name not settled', 'open']
    table = [['letter', 'groups', *cols, 'share_by_number_alone', 'ending_supplied']]
    tot = collections.Counter()
    for letter in GROUPS:
        out[f'decryption/{letter}.txt'], out[f'reading/{letter}.md'] = build(letter)
        c = collections.Counter(r['how'] for r in GROUPS[letter]); n = len(GROUPS[letter])
        h = sum(map(ending_supplied, GROUPS[letter]))
        assert n - c['number'] == sum(reading_word(r).startswith('[?') for r in GROUPS[letter])
        table.append([letter, n, *(c[k] for k in cols), f"{c['number'] / n:.3f}", h])
        tot.update(c); tot['n'] += n; tot['h'] += h
    n = tot['n']
    table.append(['all', n, *(tot[k] for k in cols), f"{tot['number'] / n:.3f}", tot['h']])
    out['counts.tsv'] = ''.join('\t'.join(map(str, r)) + '\n' for r in table)
    for f, t in out.items():
        p = D / f
        if check:
            if not p.exists() or p.read_text(encoding='utf-8') != t: bad.append(f)
        else:
            p.parent.mkdir(exist_ok=True); p.write_text(t, encoding='utf-8')
    print(out['counts.tsv'], end='')
    # beside the count, not part of it: the holes that the sister letter gives, added to the words the number gives
    for letter in ('north_17', 'north_18', 'all'):
        x = [r for k, g in GROUPS.items() if letter in (k, 'all') for r in g]
        k = sum(r['how'] == 'number' for r in x); s = sum((r['letter'], r['n']) in SISTER for r in x)
        print(f'with the sister letter: {letter} {k} + {s} = {k + s} of {len(x)} ({(k + s) / len(x):.3f})')
    if bad: sys.exit('differs: ' + ', '.join(bad))


if __name__ == '__main__':
    main()
