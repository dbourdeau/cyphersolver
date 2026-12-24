"""Build the kana table from its rule, write key.tsv, and decode ciphertext.tsv to decryption.txt.
Usage: python decode.py            (run in this folder)
The rule (Andrew Sabo, issue #3531): the iroha without WI, O and WE, then N. After each kana its p-form (ha row
only) and its voiced form. There is no separate voiced SHI. The signs go down columns of ten, from 02."""
import pathlib
HERE = pathlib.Path(__file__).parent
IROHA = 'イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセスン'
VOICED = dict(zip('カキクケコサスセソタチツテトハヒフヘホ', 'ガギグゲゴザズゼゾダヂヅデドバビブベボ'))
P_FORM = dict(zip('ハヒフヘホ', 'パピプペポ'))

def table():
    signs = []
    for k in IROHA:
        signs.append(k)
        if k in P_FORM: signs.append(P_FORM[k])
        if k in VOICED: signs.append(VOICED[k])
    return {'%d%d' % (i % 10, 2 + i // 10): s for i, s in enumerate(signs)}

def messages():
    out = {}
    for l in (HERE / 'ciphertext.tsv').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            name, pairs = l.split('\t'); out[name] = pairs.split()
    return out

if __name__ == '__main__':
    t, m = table(), messages()
    seen = {p for ps in m.values() for p in ps}
    rows = ['pair\tkana\tstatus'] + ['%s\t%s\t%s' % (p, k, 'in the telegrams' if p in seen else 'from the rule only') for p, k in t.items()]
    rows.append('60\t(end)\tin the telegrams')
    (HERE / 'key.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
    out = ['%s: %s' % (n, ''.join('(end)' if p == '60' else t.get(p, '?') for p in ps)) for n, ps in m.items()]
    (HERE / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    print(len(t), 'signs;', len(seen), 'different pairs;', {n: len(ps) for n, ps in m.items()})
    print('\n'.join(out))
