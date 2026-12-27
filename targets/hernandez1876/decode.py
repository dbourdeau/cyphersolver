"""Apply key.tsv to transcription.txt (standard library only).

    python decode.py            print the key's output, one line per telegram (cipher signs only)
    python decode.py --check    check decryption.txt, then compare the key's output with the cipher words of
                                reading.md letter by letter and list every place where they differ

Simple substitution, one letter for one letter; ll and ñ are single signs. Signs are separated by spaces in the
transcription. Clear words { } are left out; a sign in ( ) is written on the form but superfluous and has no key
value. A sign with no value in key.tsv comes out as ?. Runs of cipher between two clear passages are separated by
" / " in the output.
"""
import sys, re, difflib, unicodedata
from pathlib import Path

HERE = Path(__file__).parent
# Every difference the reading makes from the key's output: (key output, reading), per telegram. Each is marked
# [ ] in reading.md; NOTES.md says, for each, what the image shows and whether a period copy gives the word.
MENDED = {
    's1031': [('vichnte', 'vicente')],
    's1025': [('dechil', 'debil'), ('zauatecas', 'zacatecas'), ('tamchien', 'tambien'), ('ma', 'mi'), ('siduacion', 'situacion')],
    's0930': [('derrotfpdo', 'derrotado'), ('mutfo', 'muerto'), ('derrofpdo', 'derrotado'), ('cpdenp', 'cadena'), ('spntfp', 'santa'), ('clprp', 'clara'), ('tutfpo', 'tuvo'), ('lugpr', 'lugar'), ('pccion', 'accion')],
    's0927': [('atchado', 'atacado'), ('tulahalli', 'tulaalli'), ('sochre', 'sobre'), ('sxpedicionar', 'expedicionar'), ('enuie', 'envie'), ('fueroa', 'fuerza')],
    's0919': [('ñ', 'de')],
    's0918': [('linutas', 'lasminutas'), ('e', 'de'), ('cdrriyo', 'carrillo'), ('facilidar', 'facilitar'), ('chihudhuamecdura', 'chihuahua'), ('confucionjfxampudia', 'confucionampudia'), ('mancdfieste', 'manifieste')],
    's0907': [('cincieenta', 'cincuenta'), ('presoca', 'presos')],
    's0905': [('expedienten', 'expedientes'), ('portugan', 'portugal')],
    's0831': [('escrichi', 'escribi'), ('prejidente', 'presidente'), ('legisatura', 'legislatura')],
}


def rows(name):
    return [l.rstrip('\n').split('\t') for l in (HERE / name).read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.startswith('#')]


KEY = {r[0]: r[1] for r in rows('key.tsv')}


def runs(text):
    """Cipher runs of a transcription line: [[(sign, plain or None), ...], ...]; clear words { } split the runs."""
    return [[(s.strip('()'), v) for s, v in run] for run in runs_marked(text)]


def decipher(text):
    return ' / '.join(''.join(p if p else ('' if s.startswith('(') else '?') for s, p in run)
                      for run in runs_marked(text))


def runs_marked(text):
    """As runs(), but a superfluous sign keeps its parentheses so that decipher() can leave it out."""
    out = []
    for part in re.split(r'\{[^}]*\}', text):
        run = []
        for tok in part.split():
            if tok.startswith('(') and tok.endswith(')'):
                run.append((tok, None))
            else:
                run.append((tok, KEY.get(tok.lower())))
        if run:
            out.append(run)
    return out


def output():
    return ''.join(f'{lab}\t{pg}\t{decipher(t)}\n' for lab, pg, t in rows('transcription.txt'))


def fold(s):
    s = unicodedata.normalize('NFD', s.lower().replace('ñ', 'n~'))
    return ''.join(c for c in s if (c.isascii() and c.isalpha()) or c in '?~')


def reading_words():
    """{label: [reading words in cipher]}: sections '## <label>' of reading.md, clear words in { } removed."""
    out, lab = {}, None
    for l in (HERE / 'reading.md').read_text(encoding='utf-8').splitlines():
        m = re.match(r'## (\S+)', l)
        if m:
            lab = m.group(1); out[lab] = []
        elif lab and l.strip() and l[0] not in '>(#':
            out[lab] += [w for w in re.sub(r'\{[^}]*\}', ' ', l).split() if fold(w) or '\u2026' in w]
    return out


def compare():
    mech = {lab: decipher(t).replace(' / ', '') for lab, pg, t in rows('transcription.txt')}
    diffs = {}
    for lab, words in reading_words().items():
        r = ''.join(fold(w) for w in words)
        k = fold(mech[lab])
        bounds, pos = [], 0
        for w in words:
            bounds.append((pos, pos + len(fold(w)))); pos += len(fold(w))
        ops = difflib.SequenceMatcher(None, k, r, autojunk=False).get_opcodes()

        def kpos(y):
            for op, a1, a2, b1, b2 in ops:
                if b1 <= y < b2 or (y == b2 == len(r)):
                    return a1 + (y - b1) if op == 'equal' else (a1 if y == b1 else a2)
            return len(k)
        out = []
        for op, a1, a2, b1, b2 in ops:
            if op == 'equal':
                continue
            hit = [i for i, (s, e) in enumerate(bounds) if s < max(b2, b1 + 1) and e > b1 - (b1 == b2)]
            s, e = bounds[hit[0]][0], bounds[hit[-1]][1]
            item = (k[kpos(s):kpos(e)].replace('n~', 'ñ'), r[s:e].replace('n~', 'ñ'))
            if item not in out:
                out.append(item)
        diffs[lab] = out
    return diffs


def main():
    text = output()
    if '--check' not in sys.argv:
        print(text, end='')
        return 0
    kept = ''.join('\t'.join(r) + '\n' for r in rows('decryption.txt'))
    ok = kept == text
    print('decryption.txt matches the key output:', ok)
    diffs = compare()
    total = 0
    for lab, words in reading_words().items():
        n = len(words); total += n
        d = diffs.get(lab, [])
        flag = 'as declared' if d == MENDED.get(lab, []) else 'NOT AS DECLARED'
        print(f'{lab}: {n} reading words in cipher; {len(d)} differ from the key output ({flag}): {d}')
        ok &= d == MENDED.get(lab, [])
    print(f'all: {total} reading words in cipher, {sum(map(len, diffs.values()))} differ from the key output')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
