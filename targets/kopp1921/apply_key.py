"""Key of Kopp's sheet of 16 April 1921 and Lutovinov's Nr 417: apply it, and count the words.

    python apply_key.py            rebuild the decryptions, the counts and the check on the older transcription; compare
    python apply_key.py --write    write decryption_*.txt and older_transcription.tsv

Key by prinz / GPT-6.3 Astra (issue #6194); this script was written for this folder.
A group is two pairs. The first pair names one of 12 rows, the second a place in the 28-letter alphabet of that row.
Rank of a pair: one digit beside a zero counts as itself; two digits xy count 9x + y.
"""
from pathlib import Path
import csv, sys

D = Path(__file__).resolve().parent


def rows(name):
    text = (D / name).read_text(encoding='utf-8')
    return list(csv.DictReader([l for l in text.splitlines() if not l.startswith('#')], delimiter='\t'))


def groups(name):
    text = (D / name).read_text(encoding='utf-8')
    return [g for l in text.splitlines() if not l.startswith('#') for g in l.split()]


TABLE = {int(r['row']): r['alphabet'] for r in rows('key.tsv')}
assert len(TABLE) == 12 and all(len(set(a)) == 28 for a in TABLE.values())


def rank(pair):
    d = [int(c) for c in pair if c != '0']
    return 0 if not d else d[0] if len(d) == 1 else 9 * d[0] + d[1]


def cell(r, c):
    return TABLE[r][c - 1] if 1 <= r <= 12 and 1 <= c <= 28 else None


def strict(group):
    """Letter by the ordinary rule, or None."""
    return cell(rank(group[:2]), rank(group[2:])) if group.isdigit() and len(group) == 4 else None


def padded(group):
    """Letter by the contributor's second rule (zeros dropped, one valid split only), or None."""
    if not group.isdigit(): return None
    d = group.replace('0', '')
    hits = [cell(rank(d[:i]), rank(d[i:])) for i in range(1, len(d)) if i <= 2 and len(d) - i <= 2]
    hits = [h for h in hits if h]
    return hits[0] if len(hits) == 1 else None


def decode(name):
    """One token per group: a letter, a letter with + (second rule), or ?"""
    out = []
    for g in groups(name):
        a = strict(g)
        b = None if a else padded(g)
        out.append(a or (b + '+' if b else '?'))
    return out


TEXTS = {'kopp': ('kopp_ct.txt', 'words_kopp.tsv', 'decryption_kopp.txt'),
         '417': ('lutowinoff417_ct.txt', 'words_417.tsv', 'decryption_417.txt')}
CONTEXT = {int(x) for x in (D / 'context_groups.txt').read_text(encoding='utf-8').split('\n\n')[-1].split()}


def words(key):
    """Word rows with the key output. state: sure, hole, or stop (punctuation, not counted)."""
    ct, tab, _ = TEXTS[key]
    dec = decode(ct)
    at, out = 1, []
    for r in rows(tab):
        a, b = int(r['first']), int(r['last'])
        if a == 0:                                   # the overtyped group before the first numbered one
            out.append(dict(r, key='?', state='hole')); continue
        assert a == at, (key, r); at = b + 1
        lit = ''.join(dec[a - 1:b])
        if r['kind'] in ('stop', 'repeat'): state = 'stop'
        else: state = 'sure' if lit == r['word'] else 'hole'
        out.append(dict(r, key=lit, state=state, context=sum(i in CONTEXT for i in range(a, b + 1)) if key == 'kopp' else 0))
    assert at == len(dec) + 1, (key, at, len(dec))
    return out


def count(key):
    """(sure words on the text as given, words)"""
    w = [r for r in words(key) if r['state'] != 'stop']
    return sum(r['state'] == 'sure' for r in w), len(w)


def in_ours(r, ours):
    """Does the project's older transcription spell this word of Kopp's sheet in full?"""
    return all(strict(ours.get(i, '?')) == c for i, c in zip(range(int(r['first']), int(r['last']) + 1), r['word']))


def counted_kopp():
    """Kopp's words with the state that is counted: a sure word that has a context-influenced group and that our older
    transcription does not spell is a hole as well (state 'author': sure on the contributor's figures only)."""
    ours = older()[1]
    return [dict(r, state='author') if r['state'] == 'sure' and r['context'] and not in_ours(r, ours) else r for r in words('kopp')]


def counted_files():
    rows_ = [r for r in counted_kopp() if r['state'] != 'stop']
    n = sum(r['state'] == 'sure' for r in rows_)
    text = [f"# Kopp's sheet as counted: {n} of {len(rows_)} words stand. [..] = a hole. Stops are left out. The contributor's fuller text is reading_kopp.txt."]
    text += [' '.join(r['word'] if r['state'] == 'sure' else '[..]' for r in rows_[i:i + 12]) for i in range(0, len(rows_), 12)]
    ct = groups('kopp_ct.txt'); tab = ['first\tlast\tword\tgroups to read again\tfigures of the contributor\tfigures of our older transcription']
    ours = older()[1]
    for r in rows_:
        if r['state'] != 'author': continue
        g = [i for i in range(int(r['first']), int(r['last']) + 1) if i in CONTEXT]
        tab.append('\t'.join([r['first'], r['last'], r['word'], ' '.join(map(str, g)), ' '.join(ct[i - 1] for i in g), ' '.join(ours.get(i, '-') for i in g)]))
    return {'counted_kopp.txt': '\n'.join(text) + '\n', 'words_to_recheck.tsv': '\n'.join(tab) + '\n'}


def decryption(key):
    dec = decode(TEXTS[key][0])
    return '\n'.join('%03d  %s' % (i + 1, ' '.join(dec[i:i + 15])) for i in range(0, len(dec), 15)) + '\n'


OLD = (('kopp0876_ct.txt', 0, 411), ('kopp0877_ct.txt', 411, 606))


def align(old, new):
    """Pairs (place in old, place in new) with the fewest different figures; a group missing on one side costs 3."""
    n, m = len(old), len(new)
    cost = lambda x, y: sum(a != b for a, b in zip(x, y))
    t = [[3 * (i + j) if not i or not j else 0 for j in range(m + 1)] for i in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            t[i][j] = min(t[i-1][j-1] + cost(old[i-1], new[j-1]), t[i-1][j] + 3, t[i][j-1] + 3)
    out, i, j = [], n, m
    while i and j:
        if t[i][j] == t[i-1][j-1] + cost(old[i-1], new[j-1]): i, j = i - 1, j - 1; out.append((i, j))
        elif t[i][j] == t[i-1][j] + 3: i -= 1
        else: j -= 1
    return out[::-1]


def older():
    """The project's transcriptions of 2 November 2026, made before the key was known, beside the contributor's text.
    Returns the table and, for Kopp, {group number of the contributor: our figures}."""
    out = ['file\tgroups\tletter by the strict rule\tsame figures as the contributor\tsame letter as the contributor']
    kopp, ours = groups('kopp_ct.txt'), {}
    for f, a, b in OLD + (('lutowinoff417_ct.txt', None, None),):
        old = groups(f); new = groups('lutowinoff417_ct.txt') if a is None else kopp[a:b]
        pairs = align(old, new)
        if a is not None: ours.update({a + j + 1: old[i] for i, j in pairs})
        out.append('%s\t%d\t%d\t%d\t%d' % (f, len(old), sum(bool(strict(g)) for g in old),
                   sum(old[i] == new[j] for i, j in pairs), sum(bool(strict(old[i])) and strict(old[i]) == strict(new[j]) for i, j in pairs)))
    return '\n'.join(out) + '\n', ours


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    made = {TEXTS[k][2]: decryption(k) for k in TEXTS}
    made['older_transcription.tsv'], ours = older()
    made.update(counted_files())
    for name, text in made.items():
        if '--write' in sys.argv: (D / name).write_text(text, encoding='utf-8', newline='\n')
        assert (D / name).read_text(encoding='utf-8') == text, name
    print('decryptions agree with the files')
    for k in TEXTS:
        s, n = count(k); d = decode(TEXTS[k][0])
        print(f'{k}: {len(d)} groups, {sum(len(x) == 1 and x != "?" for x in d)} by the strict rule, '
              f'{sum("+" in x for x in d)} by the second rule, {d.count("?")} none; {s} of {n} words sure on the text as given = {s / n:.1%}')
    c = [r['state'] for r in counted_kopp() if r['state'] != 'stop']
    print(f"kopp, as counted: {c.count('sure')} of {len(c)} = {c.count('sure') / len(c):.1%}; holes {c.count('hole')} + {c.count('author')} that stand on the contributor's figures only")
    w = [r for r in words('kopp') if r['state'] == 'sure']
    print('kopp: sure words with at least one context-influenced group:', sum(r['context'] > 0 for r in w), 'of', len(w))
    whole = lambda r: all(strict(ours.get(i, '?')) == c for i, c in zip(range(int(r['first']), int(r['last']) + 1), r['word']))
    print('kopp: sure words that our older transcription spells in full as well:', sum(map(whole, w)),
          '; of those with a context-influenced group:', sum(whole(r) for r in w if r['context']))
    print('   ', ' '.join(r['word'] for r in w if whole(r)))
    print('kopp: sure words that rest on a context-influenced group and that our transcription does not spell:',
          ' '.join(r['word'] for r in w if r['context'] and not whole(r)))
    w = [r for r in words('kopp') if r['state'] == 'hole']
    print('kopp: words that fail only for a + letter:', [r['key'] for r in w if r['key'].replace('+', '') == r['word']])
    print(made['older_transcription.tsv'])
    for f in ('kopp0876_ct.txt', 'kopp0877_ct.txt', 'lutowinoff417_ct.txt'):
        print(f, ''.join(strict(g) or '?' for g in groups(f)), '\n')
