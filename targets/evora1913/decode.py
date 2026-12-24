"""Decode the 12 telegrams with the page rule and key.tsv.
    python decode.py            write decryptions/*.txt
    python decode.py --check    check the rule against key.tsv, the files, and count
Rule (joaocpst-code, issue #3318), for a group d1 d2 d3 d4 d5 with d2 not 0:
    page = 476 - 9 * (10 * d4 + d3) - d2,  row = 10 * d1 + d5
in the Diccionario Cryptographico (Lisbon, 1890). Nothing is corrected: a group with no entry prints as [?group].
OPEN holds two groups that do give a page and row but are slips or smudged, and stay open."""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
OPEN = {'38836', '14440', '58341', '00030'}


def rule(g):
    d = [int(c) for c in g]
    return (476 - 9 * (10 * d[3] + d[2]) - d[1], 10 * d[0] + d[4]) if d[1] else None


KEY = {}
for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if line[:5].isdigit():
        g, p, r, w, _ = line.split('\t')
        KEY[g] = w
        assert rule(g) == (int(p), int(r)), g


def main():
    check, bad, total, done = '--check' in sys.argv, 0, 0, 0
    for f in sorted((HERE / 'transcriptions').glob('*.txt')):
        body = [l for l in f.read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
        groups = re.findall(r'\b\d{5}(?=\D|$)', re.sub(r'\[[^\]]*\]', '', '\n'.join(body)))
        n = sum(g in KEY and g not in OPEN for g in groups)
        out = '# key.tsv applied by decode.py to transcriptions/%s. {entry of the book}; [?group] = open.\n' % f.name
        out += re.sub(r'\b(\d{5})(?=\D|$)', lambda m: '{%s}' % KEY[m[1]] if m[1] in KEY and m[1] not in OPEN else '[?%s]' % m[1], re.sub(r'\[(?!p\d)[^\]]*\] ?', '', '\n'.join(body))) + '\n'
        p = HERE / 'decryptions' / f.name
        if check:
            bad += p.read_text(encoding='utf-8') != out
        else:
            p.write_text(out, encoding='utf-8', newline='\n')
        total, done = total + len(groups), done + n
        print(f.stem, '%d of %d groups' % (n, len(groups)))
    print('total %d of %d groups; %d different groups in key.tsv; files that differ: %d' % (done, total, len(KEY), bad))
    sys.exit(bool(bad))


if __name__ == '__main__':
    main()
