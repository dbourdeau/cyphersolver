"""Decode the coded part of L. de Marteville's letter of 8 October 1754. Standard library only.
python decode.py          writes decryption.txt: key.tsv over transcription.txt, nothing corrected
python decode.py count    also sets every cipher word of reading.md against that output, writes words.tsv and prints the strict count
transcription.txt: line, tab, signs; {clear text}; / = word division, where the cipher has it; ? after a sign = doubtful.
key.tsv: sign, value, source; value - = null or cancelled sign; ? = no value.
reading.md: {clear text}; [word] = a wrong, missing or unread letter, or a word not understood; [word*] = every letter fits, but a sign is
doubtful or a code word is only probable. Both are holes. A word outside the marks must be given whole by the key.
"""
import re
import sys
import unicodedata
from pathlib import Path

H = Path(__file__).resolve().parent
SAME = {'v': 'u', 'j': 'i'}
ALPHABET = 'abcdefghiklmnopqrstuwxyz'
TABLES = '13 14 15 16 17 42 43 44 45 46 72 73 74 75 99 100 101 102 103 128 129 130 131 132'.split()   # in the text: go to this table; the alphabet moves on one letter a table
WEAK = set()          # code words that are only probable


def key():
    return dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf8').splitlines() if l and l[:2] != '# ' and not l.startswith('sign\t'))


def texts():
    """{document: [(line, [(sign, value, sure?)])]}; {clear} parts as ('{clear}', None, True). Value '' = null, '?' = no value."""
    k, out, doc, table = key(), {}, 'letter', 0
    for l in (H / 'transcription.txt').read_text(encoding='utf8').splitlines():
        if l.startswith('## '):
            doc = l[3:].split(' ')[0]
        if not l or l[:2] in ('# ', '##'):
            continue
        n, body = l.split('\t')
        row = []
        for t in re.findall(r'\{[^}]*\}|\S+', body):
            if t[0] == '{' and len(t) > 1 or t == '/':
                row.append((t, None, True))
                continue
            s = t[:-1] if t.endswith('?') and len(t) > 1 else t
            v = k.get(s, '?')
            if s in TABLES:
                table = TABLES.index(s)
            elif len(v) == 1 and v in ALPHABET:
                v = ALPHABET[(ALPHABET.index(v) + table) % 24]
            row.append((s, '' if v == '-' else v, s == t and s not in WEAK))
        out.setdefault(doc, []).append((n, row))
    return out


def norm(t):
    t = t.lower().replace('ñ', '~').replace('ç', 'c')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if 'a' <= c <= 'z' or c == '~').replace('~', 'ñ')
    for a, b in SAME.items():
        t = t.replace(a, b)
    return t


def words(section):
    s = re.sub(r'\{[^}]*\}', ' ', section)
    out = []
    for m in re.finditer(r'\[([^\]]*)\]|([^\W\d_]+(?:\.[^\W\d_]\.)?)', s):
        w = m[1] if m[2] is None else m[2]
        out.append((w, '') if m[2] else (w[:-1], '*') if w[-1:] == '*' else (w, 'x'))
    return out


def align(dec, ws):
    """dec: [(letter, sure?)]; for each word (what the key gives, '' or '*' or 'x')."""
    R = [(c, i) for i, w in enumerate(ws) for c in (norm(w) or '#')]
    n, m, back = len(dec), len(R), []
    prev = list(range(m + 1))
    back.append(bytes([2] * (m + 1)))
    for i in range(1, n + 1):
        cur, b, x = [i] + [0] * m, bytearray(m + 1), dec[i - 1][0]
        b[0] = 1
        for j in range(1, m + 1):
            y = R[j - 1][0]
            c, up, le = prev[j - 1] + (0 if x == y else 0.7 if x == '?' or y == '#' else 1.1), prev[j] + 1, cur[j - 1] + 1
            cur[j], b[j] = (c, 0) if c <= up and c <= le else (up, 1) if up <= le else (le, 2)
        prev = cur
        back.append(bytes(b))
    got, i, j = [['', ''] for _ in ws], n, m

    def mark(k, s):
        if s == 'x' or not got[k][1]:
            got[k][1] = s
    while i or j:
        b = back[i][j]
        if b == 0:
            c, k = R[j - 1]
            got[k][0] = dec[i - 1][0] + got[k][0]
            if dec[i - 1][0] != c:
                mark(k, 'x')
            elif not dec[i - 1][1]:
                mark(k, '*')
            i, j = i - 1, j - 1
        elif b == 1:
            k = R[j - 1][1] if j else 0
            got[k][0] = dec[i - 1][0] + got[k][0]
            mark(k, 'x')
            i -= 1
        else:
            mark(R[j - 1][1], 'x')
            j -= 1
    return got


def letters(rows):
    return [(c, sure) for _, row in rows for _, v, sure in row if v for c in (norm(v) or ('' if v.isdigit() else '?'))]


def sections():
    t = (H / 'reading.md').read_text(encoding='utf8')
    return {s.split()[0].strip('.,'): s.split('\n\n', 1)[1] for s in t.split('\n## ')[1:]}


def status(doc, ws):
    return align(letters(texts()[doc]), [w for w, _ in ws])


def show(row):
    out, w = [], []
    div = any(s == '/' for s, _, _ in row)
    for s, v, _ in row:
        if s == '/' or s[0] == '{' and v is None:
            out += [''.join(w)] if div else w
            out += [] if s == '/' else [s]
            w = []
        else:
            w.append(v or ('' if div else '-'))
    return ' '.join(x for x in out + ([''.join(w)] if div else w) if x)


if __name__ == '__main__':
    o = ['# Output of key.tsv over transcription.txt, line by line, nothing corrected. {clear text}; ? = no value; - = null or cancelled sign.']
    for d, rows in texts().items():
        o.append(f'\n## {d}\n')
        o += [n + '\t' + show(row) for n, row in rows]
    (H / 'decryption.txt').write_text('\n'.join(o) + '\n', encoding='utf8', newline='\n')
    if sys.argv[1:] == ['count']:
        out, all_ = ['document\tkey_gives\treading\tstatus'], [0, 0, 0]
        for d, sec in sections().items():
            ws, c = words(sec), [0, 0, 0]
            for (w, mk), (g, s) in zip(ws, status(d, ws)):
                if s and s != mk and mk != 'x' or mk == '*' and s != '*':
                    print('mark differs:', d, w, repr(mk), repr(s), g)
                c[{'': 0, '*': 1}.get(mk or s, 2)] += 1
                out.append(f"{d}\t{g}\t{w}\t{mk or s or '='}")
            all_ = [a + b for a, b in zip(all_, c)]
            print(f'{d}: {c[0]} of {sum(c)} cipher words ({c[0] / sum(c):.1%}); {c[1]} on a doubtful sign or a probable code word, {c[2]} other holes')
        print(f'all: {all_[0]} of {sum(all_)} ({all_[0] / sum(all_):.1%})')
        (H / 'words.tsv').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')
