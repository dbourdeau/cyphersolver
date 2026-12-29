"""Build key.tsv: the letter table of corona1871 (Precatio, PR #3116), made from three other telegrams of Corona
(AHSEDENA 10846 pp. 31-32, 36 and 9288 p. 22), plus the values in clear_values.tsv, each given by a clear copy of the
time in 10844. Python standard library only.

    python derive_key.py            writes key.tsv
    python derive_key.py --check    exits 1 if key.tsv differs from what this script makes"""
import csv, pathlib, sys
H = pathlib.Path(__file__).resolve().parent


def rows(p): return list(csv.DictReader([l for l in p.read_text(encoding='utf-8').splitlines() if l[:1] != '#'], delimiter='\t'))


def build():
    out = ['# Key for corona1872. source: corona1871 = the letter table of targets/corona1871/key.tsv (Precatio), built without these',
           '# telegrams; clear copy = a value given by the Ministry of War clear copies in 10844 (clear_values.tsv). Made by derive_key.py.',
           'cipher\tplain\tsource']
    seen = {}
    for r in rows(H.parent / 'corona1871' / 'key.tsv'):
        seen[r['code']] = r['plain']
        out.append(f"{r['code']}\t{r['plain']}\tcorona1871")
    for r in rows(H / 'clear_values.tsv'):
        assert r['cipher'] not in seen, r
        out.append(f"{r['cipher']}\t{r['plain']}\tclear copy")
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    if '--check' in sys.argv:
        sys.exit(0 if (H / 'key.tsv').read_text(encoding='utf-8') == build() else 'key.tsv differs from derive_key.py')
    open(H / 'key.tsv', 'w', encoding='utf-8', newline='\n').write(build())
