"""sanzi1938: rebuild the three worked examples of the 1938 三字密碼 from their cipher side, with controls.

    python decode.py            # decryption.tsv and a summary; controls as frozen in PREREG.md

Cipher side of each example (transcription.txt): section, page, table, 電晶 (remainder) and the eight-digit 電鑰.
Key (key.json): divisor, section start values, table layout, and the row of each digit in columns 2-8.
Plain code: targets/sunyatsen/tw.csv (standard telegraph code, traditional characters).
"""
import csv, json, os, random, re, sys

H = os.path.dirname(os.path.abspath(__file__))
TW = os.path.join(H, '..', 'sunyatsen', 'tw.csv')
if not os.path.exists(TW):  # working copy outside the repository
    TW = os.environ.get('SUNYATSEN_TW', TW)


def load():
    key = json.load(open(os.path.join(H, 'key.json'), encoding='utf-8'))
    ex = []
    for line in open(os.path.join(H, 'transcription.txt'), encoding='utf-8'):
        if not line.startswith('EX '):
            continue
        f = dict(p.strip().split(' ', 1) for p in line.split('|'))
        ex.append({'n': f['EX'], 'clear': f['clear'], 'plain': f['plain'].split(), 'quotient': int(f['quotient']),
                   'remainder': int(f['remainder']), 'page': int(f['page']), 'table': int(f['table']),
                   'section': f['section'], 'key': f['key']})
    tw = {r['code']: r['character'] for r in csv.DictReader(open(TW, encoding='utf-8'))}
    return key, ex, tw


def quotient(e, key, rows=None, digit_of_row=None):
    rows = rows or key['rows']
    if digit_of_row is None:
        inv = {v: k for k, v in key['digit_columns']['row_of_digit'].items()}
        digit_of_row = [inv] * 7
    start = key['sections'][e['section']]['first_value']
    base = start + 10 * key['tables_per_page'] * (e['page'] - 1) + 10 * (e['table'] - 1)
    high = base + rows.index(e['key'][0])
    low = ''.join(digit_of_row[i][c] for i, c in enumerate(e['key'][1:]))
    return int(str(high) + low)


def plain(q, divisor, remainder, tw):
    n = str(q * divisor + remainder)
    n = n.zfill(-(-len(n) // 4) * 4)
    groups = [n[i:i + 4] for i in range(0, len(n), 4)]
    return groups, ''.join(tw.get(g, '□') for g in groups)


def score(text, clear):
    return sum(a == b for a, b in zip(text, clear)) if len(text) == len(clear) else \
        sum(a == b for a, b in zip(text[-len(clear):], clear))


def main():
    key, ex, tw = load()
    out, total, qok = [], 0, 0
    for e in ex:
        q = quotient(e, key)
        groups, text = plain(q, key['divisor'], e['remainder'], tw)
        qok += q == e['quotient']
        total += score(text, e['clear'])
        out.append((e, q, groups, text))
    with open(os.path.join(H, 'decryption.tsv'), 'w', encoding='utf-8') as f:
        f.write('example\tsection\tpage\ttable\t電晶\t電鑰\tquotient\tplain_code\treading\tclear_on_image\n')
        for e, q, groups, text in out:
            f.write('\t'.join([e['n'], e['section'], str(e['page']), str(e['table']), str(e['remainder']).zfill(4),
                               e['key'], str(q), ' '.join(groups), text, e['clear']]) + '\n')
    n_chars = sum(len(e['clear']) for e in ex)
    print(f'real key: quotients {qok}/{len(ex)}, characters {total}/{n_chars}')
    for e, q, groups, text in out:
        print(f'  EX {e["n"]}: {" ".join(groups)} -> {text}  (image: {e["clear"]})')

    rnd = random.Random(1938)
    best_t = 0
    for _ in range(1000):
        rows = key['rows'][:]
        rnd.shuffle(rows)
        cols = []
        for _c in range(7):
            perm = key['rows'][:]
            rnd.shuffle(perm)
            cols.append({r: str(d) for d, r in enumerate(perm)})
        s = 0
        for e in ex:
            _g, text = plain(quotient(e, key, rows, cols), key['divisor'], e['remainder'], tw)
            s += score(text, e['clear'])
        best_t = max(best_t, s)
    best_d = 0
    for d in range(9000, 9999):
        s = 0
        for e in ex:
            _g, text = plain(quotient(e, key), d, e['remainder'], tw)
            s += score(text, e['clear'])
        best_d = max(best_d, s)
    print(f'controls: best of 1000 shuffled tables {best_t}/{n_chars}; best wrong divisor 9000-9998 {best_d}/{n_chars}')
    ok = qok == len(ex) and total == n_chars and best_t <= 1 and best_d <= 1
    print('PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
