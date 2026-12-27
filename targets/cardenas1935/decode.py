"""Apply key.tsv to transcription.txt (standard library only).

    python decode.py            print the key's output, line by line
    python decode.py --check    check decryption.txt, then compare the key's output with the cipher words of
                                reading.md letter by letter and list every place where they differ

One cipher letter for one plain letter; hyphens (line-end breaks) are dropped; a sign the key lacks prints as ?.
The words of the reading are compared over letters (accents, case and punctuation dropped), so groups the
encipherer ran together (FMBKSUG = al señor) or split differently do not count as differences.
"""
import sys, re, difflib, unicodedata
from pathlib import Path

HERE = Path(__file__).parent
# Every difference the reading makes from the key's output, by telegram: (key output, reading). Each is a slip on
# the telegram as received, mended and marked [ ] in reading.md, and each is given by the period copy (NOTES.md).
MENDED = {
    'n227': [('motiuoq', 'motiuos'), ('susitiuye', 'sustituye'), ('entieuistar', 'entreuistar')],
    'c0418': [('infunqados', 'infundados')],
    'n190': [('sy', 'su'), ('espro', 'espero')],
    'c0424': [('prudnte', 'prudente')],
    'n7': [('enfere', 'entere'), ('mensaii', 'mensaie')],
}


def rows(name):
    return [l.rstrip('\n').split('\t') for l in (HERE / name).read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.startswith('#')]


KEY = {c: p for c, p in rows('key.tsv')}


def decipher(group):
    return ''.join(KEY.get(c, '?') for c in group.replace('-', ''))


def output():
    return ''.join(f'{lab}\t{pg}\t' + ' '.join(map(decipher, g.split())) + '\n' for lab, pg, g in rows('transcription.txt'))


def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isascii() and c.isalpha())
    return s.replace('v', 'u').replace('j', 'i')


def reading_words():
    """{label: [reading words in cipher]}: sections '## <label>' of reading.md, clear words in { } removed."""
    out, lab = {}, None
    for l in (HERE / 'reading.md').read_text(encoding='utf-8').splitlines():
        m = re.match(r'## (\S+)', l)
        if m:
            lab = m.group(1); out[lab] = []
        elif lab and l.strip() and l[0] not in '>(#':
            out[lab] += re.sub(r'\{[^}]*\}', ' ', l).split()
    return out


def compare():
    """-> {label: [(key output, reading) for each differing stretch, widened to whole reading words]}."""
    mech = {}
    for lab, pg, g in rows('transcription.txt'):
        mech.setdefault(lab, []).extend(decipher(x) for x in g.split())
    diffs = {}
    for lab, words in reading_words().items():
        r = ''.join(fold(w) for w in words)
        k = fold(''.join(mech[lab]))
        bounds, pos = [], 0                      # reading-letter span of each word
        for w in words:
            bounds.append((pos, pos + len(fold(w)))); pos += len(fold(w))
        ops = difflib.SequenceMatcher(None, k, r, autojunk=False).get_opcodes()

        def kpos(y):                             # key position matching reading position y (a word boundary)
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
            item = (k[kpos(s):kpos(e)], r[s:e])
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
    print(f'all: {total} reading words in cipher, {sum(map(len, diffs.values()))} mended')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
