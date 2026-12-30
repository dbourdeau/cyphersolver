"""SWET radiogram no. 182: apply the published table and the published order 006p to transcription.txt.

    python targets/kopp1921no182/replay.py            # print the decode; exit 1 if decryption.txt differs
    python docs/_replay.py kopp1921no182              # compare the decode with reading.md

Table: ../swet1921/key.tsv, unchanged. Order: key.json, which names its source. Nothing is fitted here.
"""
import csv, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': '../swet1921/key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
# docs/_replay.py compares a-z only and folds u=v, i=j: each Cyrillic letter gets its own code without v, j, y
LATIN = dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюя',
                 'a b w g d e xz z i i k l m n o p r s t u f xh xc xk xs xq q xw q xe xu xa'.split()), ё='e')


def groups():
    return [g for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines()
            if not l.startswith('#') for g in l.split()]


def table():
    with open(HERE / SOURCES['key'], encoding='utf-8', newline='') as f:
        return {r['pair']: r['text'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}


def stream(gs, meta):
    fr = meta['framing']
    out_of_text = {fr['opener_group_index'], *fr['counter_group_indices'], *fr['struck_group_indices']}
    body = [g for i, g in enumerate(gs) if i not in out_of_text]
    late = [len(body) + i for i in fr['late_indicator_body_groups_from_end']]
    out = []
    for i, g in enumerate(body):
        if i in late: continue
        out.append(g[:2] + g[3:] if i < fr['early_indicator_groups'] else g)
    return ''.join(out)[:fr['payload_digits']]                # the terminal fill is dropped


def pairs(digits, order):
    n, row, pos = len(digits), [None] * len(digits), 0
    for col in order:
        for i in range(col, n, len(order)):
            row[i] = digits[pos]; pos += 1
    return [row[i] + row[i + 1] for i in range(0, n, 2)]


def values():
    meta, key = json.loads((HERE / 'key.json').read_text(encoding='utf-8')), table()
    return [(p, key.get(p, '?')) for p in pairs(stream(groups(), meta), meta['wire_block_to_grid_col_zero_based'])]


def latin(s):
    return ''.join(LATIN.get(c, c) for c in s.lower())


def mechanical():
    return [('L01', [[(p, None if v == '?' else latin(v)) for p, v in values()]])]


def reading():
    # each hole [...] is given the length of its word in the key output, so that the comparison does not take letters of
    # the neighbouring words into the hole
    text = ' '.join(re.findall(r'^> (.+)$', (HERE / 'reading.md').read_text(encoding='utf-8'), re.M))
    with open(HERE / 'two_readers.tsv', encoding='utf-8', newline='') as f:
        holes = [r['key_output'] for r in csv.DictReader(f, delimiter='\t') if r['result'] == 'hole']
    for h in holes:
        text = text.replace('[...]', '#' * len(latin(h)), 1)
    return {'L01': latin(text)}


if __name__ == '__main__':
    out = ''.join(v for _, v in values())
    print(out)
    same = (HERE / 'decryption.txt').read_text(encoding='utf-8').strip() == out
    print('decryption.txt:', 'same' if same else 'DIFFERENT'); sys.exit(0 if same else 1)
