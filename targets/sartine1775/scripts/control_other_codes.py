"""After-the-fact control of the 1758 held-out test (added by the independent check of 10 Dec 2026; not pre-registered).

The frozen measure (verification/heldout_1758/frozen/measure.py, dict_fr.txt, --minlen 5) is run
 (a) with the keys of five other French numeric codes of 1737-1778 in this repository on the 1758 groups,
 (b) with this target's merged key on the cipher texts of four of those codes,
 (c) with each of those codes' own key on its own text (in-sample reference: what a right key scores),
 (d) with this key on the 1758 groups after every doubtful group whose digits are complete is taken at its first reading
     ('?' dropped, first of a|b; groups with an unread digit stay gaps): does leaving the doubtful groups out help?
K = 200 value-shuffled keys and 200 order shuffles each, seeds 1758/1759. Keys are cut to 'group<TAB>value' (numeric groups
only); texts to the measure's line format (a non-numeric token with a digit becomes a gap).
Usage, from targets/sartine1775:  python3 -I scripts/control_other_codes.py > <out.txt>   (about 1 minute)"""
import re, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
T = HERE.parent
F = HERE / 'verification' / 'heldout_1758' / 'frozen'
KEYS = ['villeneuve1737maurepas', 'bouille1778', 'champigny1744', 'tremais1759', 'bonnac1753']
TEXTS = {'villeneuve1737maurepas': 'transcription.txt', 'bouille1778': 'transcription.txt',
         'champigny1744': 'transcription.txt', 'tremais1759': 'ct.txt'}

def cut_key(t, out):
    n = 0
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('group\tvalue\n')
        for l in open(T / t / 'key.tsv', encoding='utf-8'):
            if l.startswith('#'):
                continue
            p = l.rstrip('\n').split('\t')
            if len(p) < 2 or not re.fullmatch(r'\d{1,4}', p[0]) or not p[1].strip():
                continue
            v = p[1].strip()
            f.write(f'{p[0]}\t{"0" if v.lower() in ("null", "nul", "-") else v}\n'); n += 1
    return n

def cut_text(t, out):
    lines, n = [], 0
    for i, l in enumerate(open(T / t / TEXTS[t], encoding='utf-8')):
        if l.startswith('#') or not l.strip():
            continue
        toks = re.split(r'[\s.]+', l.strip())
        if t != 'tremais1759' and toks and re.fullmatch(r'\d{1,3}', toks[0]) and '\t' in l:
            toks = toks[1:]                      # leading line-number column
        gs = []
        for g in toks:
            if re.fullmatch(r'\d{1,4}', g):
                gs.append(g); n += 1
            elif re.search(r'\d', g):
                gs.append('x?')
        if gs:
            lines.append(f'L{i + 1} ' + ' '.join(gs))
    Path(out).write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return n

def fill_doubtful(src, out):
    n, rows = 0, []
    for l in open(src, encoding='utf-8'):
        if l.startswith('#') or l.startswith('CLEAR') or not l.strip():
            rows.append(l); continue
        parts = l.rstrip('\n').split('  #')[0].split(); new = [parts[0]]
        for g in parts[1:]:
            if re.search(r'[x?|]', g) and '{' not in g:
                g1 = re.sub(r'\|[0-9x]+', '', g.replace('?', ''))
                if 'x' not in re.split(r'[_^]', g1)[0]:
                    g = g1; n += 1
            new.append(g)
        rows.append(' '.join(new) + '\n')
    Path(out).write_text(''.join(rows), encoding='utf-8')
    return n

def measure(key, text):
    r = subprocess.run([sys.executable, '-I', str(F / 'measure.py'), str(key), str(F / 'dict_fr.txt'), str(text),
                        '--minlen', '5', '--k', '200', '--seed', '1758'], capture_output=True, text=True, check=True)
    return '\n'.join(r.stdout.split('\n')[1:5])

def main():
    with tempfile.TemporaryDirectory() as d:
        run(Path(d))

def run(tmp):
    print('# After-the-fact controls of the 1758 held-out test (not pre-registered). Frozen measure.py and dict_fr.txt,')
    print('# --minlen 5, K=200, seeds 1758/1759. Other targets read by repository path.')
    print("## (a) other codes' keys on the 1758 settled groups")
    for t in KEYS:
        cut_key(t, tmp / f'k_{t}.tsv')
        print(f'key {t}'); print(measure(tmp / f'k_{t}.tsv', F / 'S_1758.txt'))
    print("## (b) the sartine1775 merged key on other codes' texts")
    for t in TEXTS:
        cut_text(t, tmp / f't_{t}.txt')
        print(f'text {t}'); print(measure(F / 'key.tsv', tmp / f't_{t}.txt'))
    print("## (c) reference: each code's own key on its own text (in-sample)")
    for t in TEXTS:
        print(f'own {t}'); print(measure(tmp / f'k_{t}.tsv', tmp / f't_{t}.txt'))
    print("## (d) this key on the 1758 groups with the doubtful groups of complete digits taken at their first reading")
    n = fill_doubtful(F / 'S_1758.txt', tmp / 'S_filled.txt')
    print(f'doubtful groups filled {n}'); print(measure(F / 'key.tsv', tmp / 'S_filled.txt'))

if __name__ == '__main__':
    main()
