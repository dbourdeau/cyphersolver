"""Tolentino's telegram of 3 June 1879 with Plata's key: every number + 4 is looked up in key.tsv. Standard library only.

    python decode_tolentino.py           writes decryption_tolentino.txt
    python decode_tolentino.py --check   checks the shifts of key_shifts.tsv and the saved output
"""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
def rows(n): return list(csv.DictReader([l for l in (H / n).read_text(encoding='utf-8').splitlines() if l[:1] != '#'], delimiter='\t'))
K = {l: {r['cipher']: r['plain'] for r in rows('key.tsv') if r['layer'] == l} for l in ('num_letter', 'code_num', 'code_word')}
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha())
def output():
    t = ' '.join(l for l in (H / 'transcription_tolentino.txt').read_text(encoding='utf-8').splitlines() if l[:1] != '#')
    o = []
    for x in re.findall(r'[{][^}]*[}]|\S+', t):
        if x[:1] == '{': o.append(x); continue
        n = str(int(x) + 4) if x.isdigit() else x
        o.append(K['num_letter'].get(n) or (K['code_num'].get(n) or K['code_word'].get(n) or '').upper() or f'[{x}]')
    return '# Output of the key with the shift 4, not corrected. Small letters = letters; capitals = words; [ ] = no value; { } = in clear.\n' + ' '.join(o) + '\n'
if __name__ == '__main__':
    if '--check' not in sys.argv:
        open(H / 'decryption_tolentino.txt', 'w', encoding='utf-8', newline='\n').write(output()); sys.exit()
    assert (H / 'decryption_tolentino.txt').read_text(encoding='utf-8') == output()
    S = rows('key_shifts.tsv')
    for g in ('Tolentino', 'Canales'):
        R = [r for r in S if r['general'] == g]; best = {}
        for s in range(-15, 16):
            best[s] = sum(fold(K['code_num'].get(str(int(r['number']) + s), '-'))[:3] == fold(r['word'])[:3] for r in R)
        top = sorted(best, key=best.get, reverse=True)
        print(f'{g}: shift {top[0]}: {best[top[0]]} of {len(R)} words; next best shift {top[1]}: {best[top[1]]}')
