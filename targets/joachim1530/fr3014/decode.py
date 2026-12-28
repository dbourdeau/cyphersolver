"""Apply the key to the fr. 3014 copy. The letters come from the key alone; every local change is listed in key.json.

python targets/joachim1530/fr3014/decode.py
"""
from pathlib import Path
import json, re

HERE = Path(__file__).resolve().parent


def load():
    lines = {}
    for s in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines():
        if not s.strip() or s.startswith('#'):
            continue
        k, v = s.split(':', 1)
        lines[k] = [w.strip() for w in v.split('|')]
    return lines


def run():
    key = json.loads((HERE / 'key.json').read_text(encoding='utf-8'))
    alpha, codes = key['alphabet'], key['codes']
    fix = {(e['line'], e['word']): e for e in key['emendations']}
    n = letters = code = changed = 0
    out = []
    for k, words in load().items():
        row = []
        for i, w in enumerate(words, 1):
            if w.startswith('{'):
                row.append(w); continue
            s = ''
            for t in w.split():
                if t == ',':
                    s += '-'; continue
                n += 1
                if t in codes:
                    s += '[' + codes[t]['meaning'] + ']'; code += 1
                elif t in alpha:
                    s += alpha[t]; letters += 1
                else:
                    raise SystemExit(f'{k} word {i}: no value for {t}')
            if (k, i) in fix:
                e = fix[(k, i)]
                if e['key_gives'] != s.replace('-', ''):
                    raise SystemExit(f'{k} word {i}: key gives {s}, not {e["key_gives"]}')
                s = e['read'] + ('-' if s.endswith('-') else '')
                changed += e.get('signs', 1); fix.pop((k, i))
            row.append(s)
        out.append(f'{k}: ' + ' '.join(row))
    if fix:
        raise SystemExit(f'emendations not placed: {list(fix)}')
    (HERE / 'decode.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    print('\n'.join(out))
    signs = [' '.join(t for w in ws if not w.startswith('{') for t in w.split() if t != ',') for ws in load().values()]
    (HERE / 'signs.txt').write_text('\n'.join(signs) + '\n', encoding='utf-8', newline='\n')
    print(f'signs {n}; by the alphabet {letters}; code signs {code}; signs changed by hand {changed}')


if __name__ == '__main__':
    run()
