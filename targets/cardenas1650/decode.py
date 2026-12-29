"""python decode.py          write decryption.txt: every cipher line with the values of key_A.tsv (letters 1-10) or key_B.tsv (11-37)
python decode.py --check  exit 1 if decryption.txt is out of date; compare the key output with period_text.txt, letter by letter"""
import difflib
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    return [l.split('\t') for l in (HERE / name).read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


KEY = {t: {r[0]: r[1] for r in rows(f'key_{t}.tsv')[1:]} for t in 'AB'}


def table(letter):
    return 'A' if int(letter) <= 10 else 'B'


def signs(line):
    """words in square brackets are clear text or struck out"""
    return [s for s in re.sub(r'\[[^\]]*\]', ' ', re.sub(r'\[claro:.*$', ' ', line)).split() if s != 'XX']


def base(s, t):
    """marks after a sign (bar, dot, commas, small letters above, ?) do not change its value"""
    if t == 'A':
        return re.sub(r"(=|\^o|'|\.|,,|,|\?)+$", '', s)
    s = re.sub(r"(=|\^\w|'|\.|,,|,|\?|//|/)+$", '', s)
    return '8-' if s == '4*' else s


def value(s, t):
    """a value; '-' = a sign without meaning (null); None = no value known"""
    return KEY[t].get(base(s, t)) or None


def text():
    out = '# key output; - = null; <x> = a sign without a value\n'
    for n, f, l in rows('transcription.txt'):
        t = table(n)
        ss = signs(l)
        if ss:
            out += f'{n}\t{f}\t{l}\n\t{t}\t' + ' '.join(value(s, t) or f'<{s}>' for s in ss) + '\n'
    return out


def norm(w):
    """no accents, no h, v = b = u, y = i, ç = z, ñ = n, no doubled letters"""
    w = ''.join(c for c in unicodedata.normalize('NFD', w.lower().replace('ç', 'z')) if unicodedata.category(c) != 'Mn')
    w = re.sub(r'[^a-z]', '', w).replace('h', '').translate(str.maketrans('vuy', 'bbi'))
    return re.sub(r'(.)\1+', r'\1', w)


def period(letter):
    """words of the decipherment of the time, without struck words, notes and copied clear text; with a doubt flag"""
    t = ' '.join(l for n, _, l in rows('period_text.txt') if n == letter)
    t = re.sub(r'\[(tachado|claro copiado|margen|encima|enmendado|entre renglones|subrayado|al margen|cortado|rasgo)[^\]]*\]|\([^)]*\)', ' ', t)
    t = re.sub(r'V\[uestra\]\s+E\[xcelencia\]', 'V.E.', t)
    t = re.sub(r'=\s+=|-\s+|=\s+(?=[a-z])', '', t)
    return [(w, bool(re.search(r'\?|mancha', w))) for w in t.split() if re.search(r'\w|¿', w)]


def check():
    tot = Counter()
    n_of = list(dict.fromkeys(r[0] for r in rows('transcription.txt')))
    print('letter\ttable\tsigns\twithout value\tperiod words\tsure\tshare\tletters given by the key\twords given exactly')
    for n in n_of:
        t = table(n)
        ss = [s for m, _, l in rows('transcription.txt') if m == n for s in signs(l)]
        a = norm(''.join((value(s, t) or '').replace('-', '') for s in ss))
        ws = period(n)
        plain = [norm(re.sub(r'\[|\]', '', w)) for w, _ in ws]
        b = ''.join(plain)
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        where = {}
        for i, j, k in sm.get_matching_blocks():
            for x in range(k):
                where[j + x] = i + x
        pos = exact = 0
        for x in plain:
            q = [where.get(p) for p in range(pos, pos + len(x))]
            exact += bool(x) and None not in q and q[-1] - q[0] == len(x) - 1
            pos += len(x)
        sure = sum(not d for _, d in ws)
        none = sum(value(s, t) is None for s in ss)
        c = dict(signs=len(ss), none=none, words=len(ws), sure=sure, hit=len(where), letters=len(b), exact=exact)
        tot.update({k + t: v for k, v in c.items()})
        print(f'{n}\t{t}\t{len(ss)}\t{none}\t{len(ws)}\t{sure}\t{sure / len(ws):.3f}\t{len(where) / len(b):.3f}\t{exact / len(ws):.3f}')
    for t in 'AB':
        g = lambda k: tot[k + t]
        print(f'table {t}: {g("signs")} signs, {g("none")} without a value; {g("sure")} of {g("words")} period words sure ({100 * g("sure") / g("words"):.1f}%); '
              f'the key gives {g("hit")} of {g("letters")} letters ({100 * g("hit") / g("letters"):.1f}%) and {g("exact")} words exactly ({100 * g("exact") / g("words"):.1f}%)')


if __name__ == '__main__':
    p = HERE / 'decryption.txt'
    if '--check' in sys.argv:
        check()
        same = p.read_text(encoding='utf-8') == text()
        print('decryption.txt', 'up to date' if same else 'OUT OF DATE')
        sys.exit(not same)
    p.write_text(text(), encoding='utf-8', newline='\n')
