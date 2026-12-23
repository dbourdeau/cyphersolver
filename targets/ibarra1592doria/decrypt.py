"""Applies key.tsv to the transcription of no. 47, sign by sign, and corrects nothing. Nos. 48-50, in another cipher: ../ibarra1592.
python3 decrypt.py   writes decryption_no47.txt and COUNTS.json

Signs keep the notation of the transcription header. The end marks are stripped before the lookup:
~ damaged, = lost and taken from the text of the sister copies, ? doubtful. Output: a doubtful sign is {code?};
a lost sign stands in ( ), since the sister copies and not this leaf give it."""
import json
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent


def load(name):
    key, layer = {}, {}
    for row in (HERE / name).read_text(encoding='utf-8').splitlines()[1:]:
        c, v, l = row.split('\t')[:3]
        key[c], layer[c] = v, l
    return key, layer


KEY, LAYER = load('key.tsv')
LAYERS = ('table', 'gloss', 'sister', 'copy')
NOS = ('no47',)


def sign(tok):
    """token -> (value or None, layer, state); state is '', 'damaged', 'lost' or 'doubtful'. A token is a letter with its marks, a code, or a number in ordinary figures (#). The layer is the latest one used."""
    state = 'doubtful' if '?' in tok else 'lost' if '=' in tok else 'damaged' if '~' in tok else ''
    t = tok.strip('?').replace('~', '').replace('=', '')
    if t[0] == '#':
        return t[1:], 'table', state
    if t in KEY:
        return KEY[t], LAYER[t], state
    if t[0] not in KEY or any('mark ' + m not in KEY for m in t[1:]):
        return None, 'open', state
    v, layers = KEY[t[0]], [LAYER[t[0]]] + [LAYER['mark ' + m] for m in t[1:]]
    vowel = ''
    for m in t[1:]:
        if m == '#':
            v, vowel = '', ''
            break
        if m == '_':
            v = KEY['mark _']
        elif m == '%':
            v = 'ñ' if v == 'n' else v + v
        else:
            vowel += KEY['mark ' + m]
    return v + vowel, max(layers, key=LAYERS.index), state


def lines(no):
    out = []
    for ln in (HERE / f'transcription_{no}.txt').read_text(encoding='utf-8').splitlines():
        if ln.strip() and not ln.startswith('#'):
            lab, *toks = ln.split()
            out.append((lab, toks))
    return out


def main():
    counts = {}
    for no in NOS:
        n, out = Counter(), [f'# {no}: key.tsv applied to transcription_{no}.txt, sign by sign, nothing corrected (decrypt.py).',
                             '# {x} = no value or a doubtful sign; (x) = sign lost on this leaf and supplied from the other copies; words run on in the cipher.']
        opened = []
        for lab, toks in lines(no):
            row = []
            for t in toks:
                v, l, s = sign(t)
                if v is None or s == 'doubtful':
                    n['open'] += 1
                    opened.append(f'{lab} {t}')
                    row.append('{' + t.rstrip('!') + '}')
                elif s:
                    n[s] += 1
                    row.append(f'({v})' if s == 'lost' else v)
                else:
                    n[l] += 1
                    row.append(v)
            out.append(lab + ' ' + ' '.join(x for x in row if x))
        (HERE / f'decryption_{no}.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
        total = sum(n.values())
        run, cum = 0, {}
        for k in LAYERS + ('damaged',):
            run += n[k]
            cum[k] = [run, round(run / total, 4)]
        counts[no] = {'groups': total, 'each_layer': {k: n[k] for k in LAYERS + ('damaged', 'lost', 'open')},
                      'cumulative_without_lost_or_open': cum, 'open_groups': opened}
    old = HERE / 'COUNTS.json'
    prev = json.loads(old.read_text(encoding='utf-8')) if old.exists() else {}
    prev['groups'] = counts
    old.write_text(json.dumps(prev, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    for no in NOS:
        print(no, json.dumps(counts[no], ensure_ascii=False))


if __name__ == '__main__':
    main()
