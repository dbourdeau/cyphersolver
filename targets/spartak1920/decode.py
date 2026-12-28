"""Spartak key over the three radiograms.
  python decode.py          write decryption.txt
  python decode.py --check  exit 1 if decryption.txt is out of date or a word marked "key" in words.tsv is not in the key output

The figures of a run are cut in pairs; the first, third ... pair takes the first table, the others the second. START gives
the runs that do not begin with the first table on the first figure: a figure or a pair was lost in reception."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
START = {'59.1': 1}                     # figures to skip
SWITCH = {'65.2': 7, '59.4c': 7, '59.6b': 11}   # from this pair on (counted from 0) the tables change places: a pair was lost


def load():
    key = {}
    for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        c, a, ga, b, gb = l.split('\t')[:5]
        key[c] = ((a, ga), (b, gb))
    runs = []
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0].isdigit():
            r, f = l.split('\t')[:2]
            runs.append((r, f.replace(' ', '')))
    return key, runs


def decode():
    key, runs = load()
    out = []
    for r, f in runs:
        f = f[START.get(r, 0):]
        cells = []
        for i in range(0, len(f) - 1, 2):
            n = i // 2
            t = n % 2
            if SWITCH.get(r) and n >= SWITCH[r]:
                t = 1 - t
            v, g = key[f[i:i + 2]][t]
            cells.append((f[i:i + 2], v, g))
        out.append((r, cells))
    return out


def text():
    s = '# Key output, pair by pair. No mark: the value is on the sheet of 1920 and stands in a word that reads here;\n'
    s += '# + value from the sense (not on the sheet); * value of the sheet that is not confirmed here (zeros at the end only fill the group).\n'
    for r, cells in decode():
        s += r + '\t' + ' '.join(c for c, _, _ in cells) + '\n\t' + ' '.join(v + {'S': '', 'P': '+', 'U': '*'}[g] for _, v, g in cells) + '\n'
    return s


def check():
    bad = 0
    out = {r: ''.join(v if g != 'P' or v == 'от' else '#' for _, v, g in cells) for r, cells in decode()}
    n = {}
    for l in (HERE / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        d, r, w, state = l.split('\t')[:4]
        n.setdefault(d, [0, 0])
        n[d][1] += 1
        if state == 'key':
            n[d][0] += 1
            if w not in out[r]:
                bad += 1
                print('not in the key output:', r, w)
    for d, (a, b) in n.items():
        print(f'no. {d}: {a} of {b} words ({100 * a / b:.1f}%)')
    return bad


if __name__ == '__main__':
    p = HERE / 'decryption.txt'
    if '--check' in sys.argv:
        b = check()
        same = p.read_text(encoding='utf-8') == text()
        print('decryption.txt', 'up to date' if same else 'OUT OF DATE')
        sys.exit(bool(b or not same))
    p.write_text(text(), encoding='utf-8', newline='\n')
