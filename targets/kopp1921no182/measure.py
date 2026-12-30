"""The one measurement made on no. 182, repeated from the files of this repository.

Q = share of the four-letter runs of the decode (cut at every hole, full stop and quotation mark) whose count in the
Russian four-gram model ../swet1921/dvp.u32.gz is 8 or more, on the last 60% of the pairs. Controls: 200 random orders
of width 26 on the same digits. Pass = Q >= 0.85 and Q >= best control + 0.30, fixed before the decode.
The 5 digits filled after the measurement are masked again here.
"""
import array, csv, gzip, json, random, re
import replay as R

ABC = 'абвгдежзиклмнопрстуфхцчшщыьэюя'
IX = {c: i for i, c in enumerate(ABC)}
MODEL = array.array('I'); MODEL.frombytes(gzip.decompress((R.HERE / '../swet1921/dvp.u32.gz').read_bytes()))
FILLED_LATER = {4: '1?7?8', 9: '3392?', 64: '??338', 124: '71?03'}


def q(text):
    text = text.lower().replace('ё', 'е').replace('й', 'и').replace('ъ', 'ь')
    runs = [r[i:i + 4] for r in re.split(f'[^{ABC}]+', text) for i in range(len(r) - 3)]
    def count(w):
        n = 0
        for c in w: n = n * 30 + IX[c]
        return MODEL[30 + 900 + 27000 + n]
    return sum(count(w) >= 8 for w in runs) / len(runs), len(runs)


meta, key = json.loads((R.HERE / 'key.json').read_text(encoding='utf-8')), R.table()
digits = R.stream([FILLED_LATER.get(i, g) for i, g in enumerate(R.groups())], meta)


def text(order):
    return [key.get(p, '?') for p in R.pairs(digits, order)]


def tail(order):
    t = text(order)
    return ''.join(t[int(.4 * len(t)):])


score, runs = q(tail(meta['wire_block_to_grid_col_zero_based']))
controls = []
for i in range(200):
    order = list(range(26)); random.Random(f'swet3012/m182/{i}').shuffle(order); controls.append(q(tail(order))[0])
best = max(controls)
print(f'digits {len(digits)}  runs {runs}  Q {score:.4f}  controls: best {best:.4f}, mean {sum(controls) / 200:.4f}  '
      f'lead {score - best:.4f}')
print('criterion:', 'pass' if score >= .85 and score >= best + .30 else 'FAIL', '(Q >= 0.85 and lead >= 0.30)')

# The choice between the order named by the indicators (007) and the one used (006p), on the other 40% of the pairs only
with open(R.HERE / '../swet1921/pool.tsv', encoding='utf-8', newline='') as f:
    bank = {r['code']: [int(x) for x in r['order'].split()] for r in csv.DictReader(f, delimiter='\t')}
for code in ('006p', '007'):
    t = text(bank[code])
    print(f'order {code}: Q on the opening 40% of the pairs {q("".join(t[:int(.4 * len(t))]))[0]:.3f}')
