"""Don Juan Jose de Austria, 23 October 1677: key_v2.tsv applied to the letter, the count, and the same key on the six Vienna dispatches.
    python letter1677.py            write texts/1677-10-23/mechanical.txt, print the count and the comparison
    python letter1677.py --check    compare with the file
    python letter1677.py --pairs    write validation.tsv, the signs and their values for docs/_validate.py"""
import csv, difflib, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
X = H / 'texts/1677-10-23'


def key(name):
    with (H / name).open(encoding='utf-8', newline='') as f:
        return {r['code']: {'<NULL>': '', '<PUNCT>': ''}.get(r['value'], r['value']) for r in csv.DictReader(f, delimiter='\t')}


K = key('key_v2.tsv')


def lines():
    """-> [(line, [token])]; a clear passage is one token in « »."""
    for l in (X / 'cipher.txt').read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            a, t = l.split('\t', 1)
            yield a, re.findall('«[^»]*»|[^\\s|]+', t)


def value(t):
    """-> the key's value; None for a sign without one or covered; '' for one struck out."""
    if t.startswith('~'): return ''
    return K.get(t.rstrip('?')) if re.fullmatch(r'\d+\??', t) else None


def output():
    o = ['# key_v2.tsv applied to cipher.txt, nothing corrected. [N] = a number without a value, [..] = a sign that is covered or not read, v? = a doubtful sign. Numbers struck out are left out.']
    for a, ts in lines():
        w = []
        for t in ts:
            if t[0] == '«': w.append(t); continue
            v = value(t)
            if v is None: w.append('[' + t.rstrip('?') + ']' if re.fullmatch(r'\d+\??', t) else '[..]')
            elif v: w.append(v + ('?' if t.endswith('?') else ''))
        o.append(a + '\t' + ' '.join(w))
    return '\n'.join(o) + '\n'


def pairs():
    o=['# model: es-golden-age','# source: texts/1677-10-23/cipher.txt and key_v2.tsv, one cipher number per line (letter1677.py --pairs)','# 1677-10-23']
    for _, ts in lines():
        for t in ts:
            if t[0] in '«~': continue
            v = value(t); o.append(f"{t.rstrip('?')}\t{'?' if v is None else v or '-'}")
    return '\n'.join(o) + '\n'


def joined():
    """The reading without the clear passages, words that run on joined."""
    j = ''
    for l in (X / 'reading.txt').read_text(encoding='utf-8').splitlines():
        if not l.strip() or l[0] == '#' or '\t' not in l: continue
        t = re.sub('«[^»]*»', ' ', l.split('\t', 1)[1]).replace('[rúbrica]', ' ').rstrip()
        j = j[:-1] + t.lstrip() if j.endswith('-') else j + ' ' + t
    return j


def count():
    ok = holes = 0
    for t in re.findall(r'\[\.\.\.(?: \d+)?\]|\S*\[[^\]]*\]\S*|\S+', joined().replace('⟨?⟩', ' ')):
        m = re.match(r'\[\.\.\.(?: (\d+))?\]', t)
        if m: holes += int(m.group(1) or 1)
        elif '[' in t: holes += len(t.split())
        elif re.search(r'\w', t): ok += 1
    return ok, holes


def plain(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha() and not unicodedata.combining(c))
    return s.translate(str.maketrans('vjyz', 'uiic', 'h'))


def dispatches():
    for d in sorted((H / 'texts').iterdir()):
        if d == X: continue
        ref = plain((d / 'period.txt').read_text(encoding='utf-8'))
        groups = [t for l in (d / 'cipher.txt').read_text(encoding='utf-8').splitlines() for t in l.split()[1:] if not t.startswith('~')]
        s = [difflib.SequenceMatcher(None, plain(' '.join(k.get(t.rstrip('?'), '') for t in groups)), ref, autojunk=False).ratio() for k in (key('key.tsv'), K)]
        yield d.name, s


if __name__ == '__main__':
    if '--pairs' in sys.argv: (H / 'validation.tsv').write_text(pairs(), encoding='utf-8', newline='\n'); sys.exit()
    text, f = output(), X / 'mechanical.txt'
    if '--check' in sys.argv:
        same = f.read_text(encoding='utf-8') == text; print('same' if same else 'DIFFERS')
        if not same: sys.exit(1)
    else: f.write_text(text, encoding='utf-8', newline='\n')
    ok, h = count(); print(f'{ok} of {ok + h} words ({100 * ok / (ok + h):.1f}%), {h} holes')
    for d, (a, b) in dispatches(): print(d, f'key.tsv {a:.3f}  key_v2.tsv {b:.3f}')
