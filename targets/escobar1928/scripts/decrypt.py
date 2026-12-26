"""Check readings.tsv against key.tsv and transcription.txt, and count clean cipher words.
python scripts/decrypt.py [--write]   (--write also makes texts/<shelfmark>_decryption.txt)

readings.tsv: shelfmark, run or runs joined by +, reading. {key output/reading} is a hole: the key output is not the
word meant, or the word is not known (?). Spaces and holes are ours; the letters are the key's.
Two counts: with the final key, and with the key as it was before the test (column "frozen value" of key.tsv)."""
import re, sys, pathlib, collections
H = pathlib.Path(__file__).resolve().parent.parent
tsv = lambda f: [l.rstrip('\n').split('\t') for l in open(H / f, encoding='utf-8') if l.strip() and l[0] != '#']
KEY = {a[0]: a[1] for a in tsv('key.tsv')}
FROZEN = {a[0]: a[2] for a in tsv('key.tsv')}
T = collections.OrderedDict(((a[0], a[1]), a[2].split('-')) for a in tsv('transcription.txt'))
val = lambda k, s: k.get(s, k.get(s.lower(), '·')) or '·'
dec = lambda k, g: ''.join(val(k, s) for s in g)
def words(s):
    """(word as spelled by the key, clean?, number of words) for each item of a reading"""
    for w in re.findall(r'\{[^}]*\}|\S+', s):
        if w[0] == '{': o, r = w[1:-1].split('/'); yield o, False, 1 if r[0] in '?(' else len(r.split())
        else: yield w, True, 1
def main():
    bad = 0; tot = collections.OrderedDict(); out = collections.OrderedDict(); used = set()
    for cote, runs, s in tsv('readings.tsv'):
        rs = [r for r in T if r[0] == cote and int(r[1].split('.')[1]) in {int(x) for x in runs.split('+')}]
        used |= set(rs); g = [x for r in rs for x in T[r]]; d = dec(KEY, g); f = dec(FROZEN, g); pos = 0
        if d != ''.join(w for w, _, _ in words(s)): bad += 1; print('MISMATCH', cote, runs, d, '|', s)
        t = tot.setdefault(cote, [0, 0, 0])
        for w, ok, n in words(s):
            t[0] += n; t[1] += ok; t[2] += ok and f[pos:pos + len(w)] == w; pos += len(w)
        out.setdefault(cote, []).append(f"{rs[0][1]}{'-' + rs[-1][1].split('.')[1] if len(rs) > 1 else ''}\t{s}")
    fl = lambda a, b: f'{a} of {b} ({int(a * 1000 / b) / 1000})'
    for c, t in tot.items(): print(c, 'clean words', fl(t[1], t[0]), '| key before the test', fl(t[2], t[0]))
    for r, g in T.items():
        if r not in used: print('not counted:', *r, dec(KEY, g)); out.setdefault(r[0], []).append(f'{r[1]}\t[not counted: {dec(KEY, g)}]')
    if '--write' in sys.argv:
        for c, l in out.items(): (H / f'texts/{c}_decryption.txt').write_text(f'# {c}: key output, run by run; {{key output/reading}} = hole\n' + '\n'.join(l) + '\n', encoding='utf-8')
    print('readings match the key' if not bad else f'{bad} readings do not match'); sys.exit(bool(bad))
main()
