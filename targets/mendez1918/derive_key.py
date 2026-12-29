"""Build key.tsv from the clear texts of the time (clear_copies.txt). Python standard library only.

The numbers fall into rows of 26 (1-26, 27-52, 53-78, 79-100, with 00 = 100), and inside each row a number one higher is the next
letter of the alphabet: the four-row tables of the Carranza and Obregón traffic (Prabal Gupta), used here as in Bernardo Montalvo's
"Clave Méndez" of 1919 (targets/ahsedena1914), with other row letters. The cipher words of two telegrams are set against the
ministry's clear texts: the decipherment of 21 September (vol. 1, p. 176) and the pencil note on 30 September (p. 113). The script
finds the first letter of each row, checks that every attested number agrees, and writes the table. The telegram of 10 August,
which has no clear copy, is not used: it is read with the table.

    python derive_key.py            writes key.tsv
    python derive_key.py --check    exits 1 if key.tsv differs from what this script makes"""
import pathlib, string, sys
H = pathlib.Path(__file__).resolve().parent
A = string.ascii_lowercase
BASES = [1, 27, 53, 79]
# numbers and the letters of the clear text of the time. Left out: the 11th number of seiscientos (a doubtful sign, 37 or 57),
# cuatrocientos (12 numbers for 13 letters; its 2nd number is a doubtful sign) and the last s of maussers (the copy has mausser).
PAIRS = [('12 24 02 37 22 27 24 07 13 08', 'seisciento'), ('38 36 24 60', 'tres'), ('60 49 27 12', 'seis'),
         ('06 45 39 12 37 49 11', 'mausser'),
         ('06 02 05', 'mil'), ('08 22 01 33 47 27 24 07 13 56 12', 'ochocientos'), ('70 20 11 38 14 96 75 08 60', 'cartuchos')]


def row(n): return max(i for i, b in enumerate(BASES) if n >= b)


def table():
    st, att = {}, {}
    for nums, word in PAIRS:
        ns = [int(x) or 100 for x in nums.split()]
        assert len(ns) == len(word), (nums, word)
        for n, c in zip(ns, word):
            r = row(n); s = (A.index(c) - (n - BASES[r])) % 26
            assert st.setdefault(r, s) == s, f'number {n} = {c} breaks row {r + 1}'
            att[n] = att.get(n, 0) + 1
    return st, att


def build():
    st, att = table()
    out = ['# Key for mendez1918, made by derive_key.py from the clear texts of the time (clear_copies.txt). Rows of 26 numbers, each',
           '# counting forward through a-z from its first letter: ' + ', '.join(f'row {r + 1} ({BASES[r]}-{BASES[r] + 25}) from {A[st[r]]}' for r in range(4)) + '.',
           '# basis: attested n = the number occurs n times in words of the clear texts; table = given by the row it is in.',
           'cipher\tplain\tbasis']
    for r in range(4):
        for n in range(BASES[r], min(BASES[r] + 26, 101)):
            out.append(f'{n % 100:02d}\t{A[(st[r] + n - BASES[r]) % 26]}\t' + (f'attested {att[n]}' if n in att else 'table'))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    if '--check' in sys.argv:
        sys.exit(0 if (H / 'key.tsv').read_text(encoding='utf-8') == build() else 'key.tsv differs from derive_key.py')
    open(H / 'key.tsv', 'w', encoding='utf-8', newline='\n').write(build())
