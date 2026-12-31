"""Key replay for docs/_replay.py: key_sheet.tsv applied to transcription_<REC>.txt, against reading_<REC>.md, the ten letters.

The rule of the key sheet: what stands between the star (*) and the three-ringed sign (A) means nothing. When two stars
come before one ring, the text is cancelled from the second star; a star or ring with no partner is a single null. In
R5518 the last star has no ring and cancels to the end (the contributor's choice). A star or ring that the contributor
takes as a single null against the rule is written *0 or A0.

    python replay.py             write decryption_<REC>.txt (unedited key output)
    python replay.py --rule      the same with *0 and A0 read as the sheet's rule wants: what would be lost, per letter
"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key_sheet.tsv', 'transcription': 'transcription_<REC>.txt', 'reading': 'reading_<REC>.md'}
RECS = ['R5505', 'R5503', 'R5506', 'R5504', 'R5502', 'R5514', 'R5517', 'R5422', 'R5515', 'R5518']


def key():
    out = {}
    for l in (HERE / 'key_sheet.tsv').read_text(encoding='utf-8').splitlines():
        f = l.split('\t')
        if not l.startswith('# ') and len(f) == 5 and f[0] != 'sign':
            out[f[0]] = f[1]
    return out


def signs(rec):
    """[(line, sign)]; clear text and the word division are left out ('/' is kept for the decryption)."""
    out = []
    for l in (HERE / f'transcription_{rec}.txt').read_text(encoding='utf-8').splitlines():
        if re.match(r'[A-Z]\d\d? ', l):
            n, _, b = l.partition(' ')
            out += [(n, t) for t in re.sub(r'\{[^}]*\}', ' ', b).split()]
    return out


def cancelled(toks, rec, rule=False):
    """indexes that the sheet's rule cancels, and the number of stretches"""
    s = [{'*0': '*', 'A0': 'A'}.get(t, t) if rule else t for _, t in toks]
    skip, runs = set(), 0
    for i, t in enumerate(s):
        if t == '*':
            j = i + 1
            while j < len(s) and s[j] not in ('*', 'A'):
                j += 1
            if j < len(s) and s[j] == 'A':
                skip |= set(range(i, j + 1)); runs += 1
            elif j == len(s) and rec == 'R5518':
                skip |= set(range(i, j)); runs += 1
    return skip, runs


def decrypt(rec, rule=False):
    k, toks = key(), signs(rec)
    skip, _ = cancelled(toks, rec, rule)
    lines = {}
    for i, (n, t) in enumerate(toks):
        s = lines.setdefault(n, [])
        if t == '/':
            s.append(' ')
        elif i not in skip:
            s.append(k.get(t, '_') if t != '?' else '?')
    return '\n'.join(f'{n} ' + ' '.join(''.join(s).split()) for n, s in lines.items())


def mechanical():
    k, out = key(), []
    for rec in RECS:
        toks = signs(rec)
        skip, _ = cancelled(toks, rec)
        w = [(t, k.get(t)) for i, (_, t) in enumerate(toks) if t != '/' and i not in skip]
        out.append((rec, [[(t, v.replace(' ', '') if v else v) for t, v in w if v != '']]))
    return out


def text(rec):
    """The cipher words of the reading: clear text out (also inside a word), word signs of several words joined."""
    s = (HERE / f'reading_{rec}.md').read_text(encoding='utf-8').split('## Reading')[1].split('## Notes')[0]
    s = re.sub(r'\{[^}]*\}', '\x01', s)
    s = re.sub(r'(?<=\w)\x01(?=\w)', '', s).replace('\x01', ' ')
    return re.sub(r'\[([^\]]*)\]', lambda m: m.group(1).replace(' ', ''), s)


def reading():
    def mark(m):
        r = m.group(1).strip()
        return ' ' + ' '.join('#' * len(w) for w in m.group(2).split()) + ' ' if r in ('...', '·') else f'[{r}]'
    return {rec: ' '.join(re.sub(r'<([^<>:]*):([^<>]*)>', mark, text(rec)).split()) for rec in RECS}


if __name__ == '__main__':
    for rec in RECS:
        if '--rule' in sys.argv:
            a, b = decrypt(rec), decrypt(rec, True)
            f = lambda s: sum(c.isalpha() for l in s.splitlines() for c in l.partition(' ')[2])
            print(rec, 'letters', f(a), '->', f(b))
            if a != b:
                for x, y in zip(a.splitlines(), b.splitlines()):
                    if x != y:
                        print('   ', x, ' | ', y)
        else:
            (HERE / f'decryption_{rec}.txt').write_text(
                f'# {rec}: unedited output of key_sheet.tsv on transcription_{rec}.txt (replay.py). ? = sign lost or not read, _ = sign not in the key; '
                'stretches that the sheet cancels are left out.\n' + decrypt(rec) + '\n', encoding='utf-8', newline='\n')
