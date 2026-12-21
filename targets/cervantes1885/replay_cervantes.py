"""Coverage check for targets/cervantes1885 (DLI.2.333.1, Cervantes two-digit key).

Moved from targets/reyes1885/scripts/replay_1446.py (check_cervantes) on 21 Dec 2026, when DLI.2.333.1 was split
from reyes1885 (one key, one entry). Prints the eight cipher runs, the letters the key gives them, and two coverage
figures: positions with a value graded high, and positions whose value is attested in DLI.2.285.1 (the translated
telegram the key was seeded from). Neither figure is a held-out score of a reading: two words of DLI.2.333.1 were
used to grade five of the values.
"""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent


def load_key():
    key = {}
    for line in (HERE / 'key_cervantes_2digit.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        parts = line.split('\t')
        if len(parts) >= 4:
            key[parts[0].strip()] = (parts[1].strip(), parts[2].strip(), parts[3])
    return key


def runs():
    txt = (HERE / 'texts' / 'DLI.2.333.1.txt').read_text(encoding='utf-8')
    return [g.split('.') for g in re.findall(r'\d+(?:\.\d+){3,}', txt)]


def main():
    key = load_key()
    rs = runs()
    total = sum(len(r) for r in rs)
    high = {c for c, (p, conf, ev) in key.items() if conf == 'high'}
    seeded = {c for c in high if '2.285.1' in key[c][2]}
    for r in rs:
        print('.'.join(r), '->', ''.join(key[t][0] if t in high else '?' for t in r))
    n_high = sum(1 for r in rs for t in r if t in high)
    n_seed = sum(1 for r in rs for t in r if t in seeded)
    print(f"DLI.2.333.1: {len(rs)} runs, {total} two-digit groups")
    print(f"positions with a value graded high: {n_high}/{total} ({n_high/total*100:.1f}%)")
    print(f"positions whose value is attested in DLI.2.285.1: {n_seed}/{total} ({n_seed/total*100:.1f}%)")
    print("runs read as words: 2 of 8 (aprehendasele, aprehenderlo)")


if __name__ == '__main__':
    main()
