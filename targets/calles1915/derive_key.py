"""Build key.tsv from the clear copy of the time. Python standard library only.

The cipher words of each telegram (transcription.txt) are set against the words of the clear copy filed with it (clear_copy.txt:
vol. 1 p. 177 for 30 January, vol. 2 p. 48 for 17 March). Every number then gets a letter. The numbers fall into rows of 26 (1-26, 27-52, 53-78, 79-100), and inside each row
a number one higher is the next letter of the alphabet. The script finds the letter at the start of each row from each telegram
separately, checks that every attested number agrees with it and that the two telegrams give the same rows, and writes the table.
Row 4 (79-100) is attested only on 17 March.

    python derive_key.py            writes key.tsv
    python derive_key.py --check    exits 1 if key.tsv differs from what this script makes"""
import pathlib, string, sys
H = pathlib.Path(__file__).resolve().parent
A = string.ascii_lowercase
BASES = [1, 27, 53, 79]
# cipher numbers and the letters the clear copy gives for them. "ochocientos" is ocho (cipher) + CIENTO (clear) + s (cipher).
# Trujillo has 7 numbers for 8 letters (one i left out) and is not used.
PAIRS = {'30 January': [('47 13 10 33 12 27 25', 'colonia'), ('11 13 16 49 30 59 63', 'morelos'), ('33 47 52 33', 'ocho'), ('17', 's'),
                        ('20 27 30 56 53 17 18 25 37', 'villistas')],
         # 17 March: the words the cipher and the clear copy share letter for letter (not fuente, abastecimiento, campaña,
         # combinada, which differ or are missing in the copy; con is missing in the cipher, and precisos, spelt presisos in the copy).
         '17 March': [('63 53 38 65 71 47 27 33 58', 'situacion'), ('48 49 37 75 91 60 75 62 99 58 64 75', 'desesperante'),
                      ('48 75 72 49 58 37 75', 'debense'), ('64 62 75 53 58 64 99', 'treinta'), ('57 53 84', 'mil'),
                      ('48 33 56 84 45 62 63', 'dollars'), ('35 39 49', 'que'), ('65 62 77 75', 'urge'), ('63 53 38 65 45 62', 'situar'),
                      ('54 49 76 75', 'jefe'), ('78 71 47 27 75 58 74 99', 'hacienda'), ('75 63 64 71', 'esta'), ('66 53 71', 'via'),
                      ('43', 'y'), ('47 62 49 48 53 64 87', 'credito'), ('47 49 16 36 71 74 59', 'cerrado'),
                      ('47 33 31 39 32 53 47 45 58 74 59', 'comunicando'), ('57 75', 'me'), ('53 38 65 62 72 75', 'iturbe'),
                      ('34 45 62 71', 'para'), ('75 57 88 62 49 58 74 75 90', 'emprender'), ('31 27 37', 'mis'),
                      ('31 33 40 53 57 53 49 58 38 33 37', 'movimientos'), ('63 49 62 45 86', 'seran'),
                      ('48 27 30 71 38 99 48 59 63', 'dilatados'), ('34 49 62 59', 'pero')]}


def row(n): return max(i for i, b in enumerate(BASES) if n >= b)


def starts(pairs):
    st, seen = {}, {}
    for nums, word in pairs:
        ns = [int(x) for x in nums.split()]
        assert len(ns) == len(word), (nums, word)
        for n, c in zip(ns, word):
            r = row(n); s = (A.index(c) - (n - BASES[r])) % 26
            assert st.setdefault(r, s) == s, f'number {n} = {c} breaks row {r + 1}'
            seen.setdefault(n, set()).add(c)
    assert all(len(v) == 1 for v in seen.values())
    return st, {n: len([1 for nums, w in pairs for x in nums.split() if int(x) == n]) for n in seen}


def table():
    (s1, a1), (s2, a2) = starts(PAIRS['30 January']), starts(PAIRS['17 March'])
    assert all(s1[r] == s2[r] for r in s1), (s1, s2)   # the two telegrams give the same rows
    st = {**s2, **s1}
    return st, {n: a1.get(n, 0) + a2.get(n, 0) for n in set(a1) | set(a2)}


def build():
    st, att = table()
    out = ['# Key for calles1915, made by derive_key.py from the clear copies of the time (clear_copy.txt). Rows of 26 numbers, each',
           '# counting forward through a-z from its first letter: row 1 (1-26) from ' + A[st[0]] + ', row 2 (27-52) from ' + A[st[1]]
           + ', row 3 (53-78) from ' + A[st[2]] + ', row 4 (79-104) from ' + A[st[3]] + ' (17 March only).',
           '# basis: attested n = the number occurs n times in words shared with the clear copies; table = given by the row it is in.',
           'cipher\tplain\tbasis']
    for r in range(4):
        for n in range(BASES[r], BASES[r] + 26):
            out.append(f'{n}\t{A[(st[r] + n - BASES[r]) % 26]}\t' + (f'attested {att[n]}' if n in att else 'table'))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    if '--check' in sys.argv:
        sys.exit(0 if (H / 'key.tsv').read_text(encoding='utf-8') == build() else 'key.tsv differs from derive_key.py')
    open(H / 'key.tsv', 'w', encoding='utf-8', newline='\n').write(build())
