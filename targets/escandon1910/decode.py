"""Apply key.tsv to the copied sheets. python decode.py writes texts/<doc>_decryption.txt; --check compares and counts.

The sheets are the files of dudout/ ([ ] = clear words, ? = doubtful figure, # = remark). The readings are
texts/<doc>_reading.md: ** ** = in cipher on the sheet, [ ] = a letter that the key does not give."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
DOCS = {'2284': 'dudout/sheets/2284.txt', '3729': 'dudout/sheets/3729.txt', '4257': 'dudout/hd/sheets/4257.txt', '4644': 'dudout/hd/sheets/4644.txt', '4670': 'dudout/sheets/4670.txt', '4754': 'dudout/sheets/4754.txt', '4755': 'dudout/hd/sheets/4755.txt', '4914': 'dudout/sheets/4914.txt'}


def text(p): return (H / p).read_text(encoding='utf-8')


def key(): return {r['cipher']: r['plain'] for r in csv.DictReader(text('key.tsv').splitlines(), delimiter='\t')}


def parts(doc):
    """[(clear?, text or list of numbers)] in the order of the sheet"""
    s = ' '.join(l for l in text(DOCS[doc]).splitlines() if not l.startswith('#')); out = []
    for m in re.finditer(r'\[([^\]]*)\]|(\S+)', s):
        if m.group(1) is not None: out.append((True, m.group(1)))
        elif out and not out[-1][0]: out[-1][1].append(m.group(2).rstrip('?'))
        else: out.append((False, [m.group(2).rstrip('?')]))
    return out


def fold(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ñ', '\1'))
    return re.sub('[^a-zñ]', '', ''.join(c for c in s if not unicodedata.combining(c)).replace('\1', 'ñ'))


def decryption(doc):
    K = key()
    return ('# Mechanical output of key.tsv on ' + DOCS[doc] + '. { } = in clear on the sheet, ? = no value.\n'
            + ' '.join('{' + p + '}' if c else ''.join(K.get(g, '?') for g in p) for c, p in parts(doc)) + '\n')


def cipher_words(doc):
    """words of the reading that are in cipher, whole or in part"""
    s = [l for l in text(f'texts/{doc}_reading.md').splitlines() if l.strip() and not l.startswith('#')]
    out, on = [], False
    for tok in ' '.join(s).split():
        bits = tok.split('**'); w = ''
        for i, b in enumerate(bits):
            if i: on = not on
            if on: w += b
        if fold(w): out.append(w)
    return out


if __name__ == '__main__':
    K = key(); W = H0 = G = 0
    for d in DOCS:
        p = H / f'texts/{d}_decryption.txt'
        if '--check' not in sys.argv: p.write_text(decryption(d), encoding='utf-8', newline='\n')
        assert text(f'texts/{d}_decryption.txt') == decryption(d), d
        w = cipher_words(d); h = sum('[' in x for x in w); g = [x for c, q in parts(d) if not c for x in q]
        assert all(x in K for x in g), d
        W += len(w); H0 += h; G += len(g)
        print(f'  {d}: {len(w) - h} of {len(w)} cipher words, {len(g)} numbers')
    print(f'OK: {W - H0} of {W} cipher words from the key, {H0} with a letter it does not give; {G} numbers')
