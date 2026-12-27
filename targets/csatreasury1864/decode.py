"""Apply key.tsv to transcription.txt (standard library only).

    python decode.py            print the key's output, one line per telegram (cipher groups only, as written)
    python decode.py --check    check decryption.txt, then compare the key's output with the cipher words of
                                reading.md letter by letter and list every place where they differ

Vigenere: the key phrase runs on through the letters of the cipher groups only and restarts with each telegram.
Clear words { }, superfluous letters ( ) and struck letters < > do not move it.
"""
import sys, re, difflib
from pathlib import Path

HERE = Path(__file__).parent
# Every difference the reading makes from the key's output: (key output, reading). Each is a slip on the telegram,
# mended and marked [ ] in reading.md, and each is given by the decipherment or translation of the time (NOTES.md).
MENDED = {
    'ingersoll': [('lteamers', 'steamers'), ('uqon', 'upon'), ('largo', 'cargo'), ('restrwjtions', 'restrictions')],
    'duncan': [('shalm', 'shall'), ('boags', 'bonds'), ('ia', 'in')],
    'memminger': [],
    'wagner': [('ment', 'meet'), ('eovernmnnt', 'government')],
}


def rows(name):
    return [l.rstrip('\n').split('\t') for l in (HERE / name).read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.startswith('#')]


KEY = {lab: (k, rule) for lab, k, rule in rows('key.tsv')}


def groups(text):
    """Cipher groups of a transcription line, clear words removed; each group a list of (letter, counts)."""
    out = []
    for g in re.sub(r'\{[^}]*\}', ' ', text).split():
        units, skip = [], None
        for c in g:
            if c in '(<':
                skip = c
            elif c in ')>':
                skip = None
            else:
                units.append((c, skip is None))
        out.append(units)
    return out


def units(lab, text):
    """[[(cipher letter, plain letter or None), ...] per group]; None for superfluous or struck letters."""
    k, rule = KEY[lab]
    sign = 1 if rule == 'plus' else -1
    pos, out = 0, []
    for g in groups(text):
        w = []
        for c, counts in g:
            if counts:
                w.append((c, chr((ord(c.lower()) - 97 + sign * (ord(k[pos % len(k)]) - 65)) % 26 + 97)))
                pos += 1
            else:
                w.append((c, None))
        out.append(w)
    return out


def decipher(lab, text):
    return ' '.join(''.join(p for c, p in w if p) for w in units(lab, text))


def output():
    return ''.join(f'{lab}\t{pg}\t{decipher(lab, t)}\n' for lab, pg, t in rows('transcription.txt'))


def fold(s):
    return ''.join(c for c in s.lower() if c.isascii() and c.isalpha())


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
    mech = {lab: decipher(lab, t).split() for lab, pg, t in rows('transcription.txt')}
    diffs = {}
    for lab, words in reading_words().items():
        r = ''.join(fold(w) for w in words)
        k = fold(''.join(mech[lab]))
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
