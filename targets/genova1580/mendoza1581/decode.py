"""Pedro de Mendoza to Philip II, Genoa, 1581: cipher Cp.30 (key.tsv, key-additions.tsv). Standard library only.
python decode.py          writes decryption_NNN.txt, the key's output line by line, nothing corrected
python decode.py count    checks words_NNN.txt against the key's output and against reading_NNN.md, and prints the counts
transcription_NNN.txt: line, tab, signs; <...> clear text; / punctuation.
words_NNN.txt: the key's output cut into words; ? = a hole; ^ = a hole that reads with the sign of another blind reader (doubts_NNN.tsv).
{...} in a transcription is a syllable code, such as {fom} or {xul}.
reading_NNN.md: {clear text}; [word] = a hole: the key gives something else, and the word is the one the sense or the clerk's decipherment wants."""
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
LETTERS = ('004', '016', '022', '026', '032', '038', '040', '043', '046', '049', '051', '053', '054',
           '057', '060', '063', '067', '071', '074', '076', '078', '085', '089', '093', '095', '099',
           '107', '109', '111', '115', '117', '123', '146', '151', '153', '161', '163', '165', '167',
           '168', '176', '177', '240', '242')
SIGN = re.compile(r"^(\.?\d+|[a-zA-Z]|/|\\|-)([+.@e|]?)((?:~v|[`'^v_:])*)(=?)$")


def load_key():
    k = {'base': {}, 'mark': {}, 'sup': {}, 'code': {}}
    for n in ('key.tsv', 'key-additions.tsv'):
        for l in (HERE / n).read_text(encoding='utf8').splitlines():
            if l.strip() and l[0] != '#':
                kind, sign, val = l.split('\t')[:3]
                k[kind][sign] = val
    return k


def value(t, k):
    """Letters for one sign; '' for clear text or punctuation; None when the key has no value."""
    if t in ('/', '//') or '~2' in t or '~3' in t or t[0] == '<':
        return ''
    if t in k['code']:
        return k['code'][t]
    if re.match(r'^\d+&$', t):   # a looped bar: the figure itself
        return t[:-1]
    m = SIGN.match(t)
    if not m:
        return None
    b, line, above, under = m.groups()
    v = k['base'].get(b + under)
    if v is None:
        return None
    if ':' in above:
        v = v[0] + v                                    # two dots double the consonant
    if line:
        v += '' if v == 'qu' and line == '|' else k['mark'][line]
    return v + ''.join(k['sup'][x] for x in above.replace('~v', 'v').replace(':', ''))


def lines(n):
    k = load_key()
    for l in (HERE / f'transcription_{n}.txt').read_text(encoding='utf8').splitlines():
        if '\t' in l:
            name, body = l.split('\t', 1)
            yield name, [(t, value(t, k)) for t in body.split()]


def fold(w):
    w = w.lower().replace('ñ', 'nn')
    w = ''.join(c for c in unicodedata.normalize('NFD', w) if c.isascii() and c.isalnum())
    return w.replace('v', 'u').replace('j', 'i')


def words(n):
    return [w for l in (HERE / f'words_{n}.txt').read_text(encoding='utf8').splitlines() if l[:1] != '#' for w in l.split()]


def reading(n):
    """[(word, hole?)] of the cipher passages."""
    t = (HERE / f'reading_{n}.md').read_text(encoding='utf8').split('\n\n', 2)[2]
    t = re.sub(r'\{[^}]*\}', ' ', t).replace('V. Md.', 'VMd')
    return [(m[1] or m[2], bool(m[1])) for m in re.finditer(r'\[([^\]]+)\]|(\w+)', t)]


def count(n):
    stream, spans = '', []
    doubts = {tuple(l.split('\t')[:2]) for l in (HERE / f'doubts_{n}.tsv').read_text(encoding='utf8').splitlines()[1:]}
    for name, row in lines(n):
        for i, (t, v) in enumerate(row, 1):
            v = '_' if v is None else v.replace(' ', '')
            spans.append((len(stream), len(stream) + len(v), (name, str(i)) in doubts))
            stream += v
    ws, rd, at = words(n), reading(n), 0
    assert ''.join(w.lstrip('?^') for w in ws) == stream, f'{n}: words file is not the output of the key'
    assert len(ws) == len(rd), (n, len(ws), len(rd))
    tot = holes = second = disputed = 0
    for w, (r, hole) in zip(ws, rd):
        raw, size = w.lstrip('?^'), 2 if w in ('V.Md.', 'susantidad') else 1    # the codes 145* and 107* are two words each
        assert hole == (raw != w), (n, w, r)
        assert hole or fold(raw) == fold(r), (n, w, r)
        tot += size
        holes += hole
        second += w[0] == '^'
        disputed += (not hole) and any(d and a < at + len(raw) and b > at for a, b, d in spans)
        at += len(raw)
    return tot, holes, second, disputed


if __name__ == '__main__':
    for n in LETTERS:
        o = [f'# Output of key.tsv and key-additions.tsv over transcription_{n}.txt, line by line, nothing corrected. [sign] = no value; <...> = clear text.']
        o += [name + '\t' + ' '.join(t if t[0] == '<' else f'[{t}]' if v is None else v for t, v in row if v != '' or t[0] == '<') for name, row in lines(n)]
        (HERE / f'decryption_{n}.txt').write_text('\n'.join(o) + '\n', encoding='utf8', newline='\n')
    if sys.argv[1:] == ['count']:
        T = [0, 0, 0, 0]
        for n in LETTERS:
            c = count(n)
            T = [a + b for a, b in zip(T, c)]
            print(f'no. {int(n)}: {c[0] - c[1]} of {c[0]} cipher words ({(c[0] - c[1]) / c[0]:.1%}); {c[1]} holes, {c[2]} of which read with another reader\'s sign; {c[3]} read words hold a sign the readers differ on')
        print(f'all: {T[0] - T[1]} of {T[0]} ({(T[0] - T[1]) / T[0]:.1%}); {T[1]} holes, {T[2]}; {T[3]}')
