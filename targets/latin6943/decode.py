"""Apply key.tsv to cipher.txt; print, or write decrypt.txt (--write). Also checks the weekday of the date."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l for l in (H/f).read_text(encoding='utf8').splitlines() if l and l[0] != '#']
key = dict(l.split('\t') for l in rows('key.tsv'))
lines = [l.split()[1:] for l in rows('cipher.txt')]
out = [' '.join(''.join(key.get(c, c) if c != '-' else '-' for c in w) for w in ws) for ws in lines]
L = [c for ws in lines for w in ws for c in w if c != '-']
if __name__ == '__main__':
    s = '# key.tsv applied to cipher.txt, nothing supplied.\n' + ''.join(f'R{i+1} {t}\n' for i, t in enumerate(out))
    if '--write' in sys.argv: (H/'decrypt.txt').write_text(s, encoding='utf8', newline='\n')
    y, m, d = 1326, 8, 30; a = (14 - m) // 12; Y = y + 4800 - a; M = m + 12 * a - 3
    jdn = d + (153 * M + 2) // 5 + 365 * Y + Y // 4 - 32083            # Julian calendar
    print(s, len(L), 'letters,', len(set(L)), 'kinds; 30 August 1326 (Julian):', ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][jdn % 7])
