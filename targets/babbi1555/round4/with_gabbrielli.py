"""Round 4 against Gabbrielli's table of 1865 (gabbrielli_r6095.tsv). Made after the readings were posted; changes none of their counts.

    python3 targets/babbi1555/round4/with_gabbrielli.py

1. Our key, built without the table, compared with it sign by sign. 2. The signs our key leaves open, looked up in the table, and a second count.
3. Lead 2330 (427 cc. 48r, 237r) on Jason Alan Merchant's transcriptions, no image opened: the holes the table fills.
"""
import csv
import round4 as r4

T = {}
for r in csv.DictReader((l for l in open(r4.H / 'gabbrielli_r6095.tsv', encoding='utf-8') if l[0] != '#'), delimiter='\t'):
    T[(r['sign'], r['dot'])] = r['value']
SAME = {'quel': 'quello', 'V.Ecc.a': 'V. Eccellenza', 'Venetia': 'Venezia', 'Monsignor': 'Monsignore'}


def main():
    agree, other = 0, []
    for k, (v, _) in r4.KEY.items():
        t = T.get(k)
        if t is not None and t.lower() == SAME.get(v, v).lower():
            agree += 1
        else:
            other.append(f"{k[0]} ({k[1]}) ours {v}, table {t}")
    print(f'{len(r4.KEY)} signs in our key: {agree} agree; ' + '; '.join(other))
    tot = [0] * 4
    lab = {'.': 'below', '^': 'above'}
    for page in r4.PAGES:
        rows = r4.words(page)
        n, own, full, img = len(rows), 0, 0, 0
        for line, w, signs, st, _ in rows:
            own += st != 'hole'
            ok = st != 'hole'
            if w == '#' and ' ' not in signs:
                s = signs.rstrip('?')
                v = T.get((s.rstrip('.^'), lab.get(s[-1], 'none')))
                print(f'  {page} {line} {signs}: {v or "not in the table"}')
                ok = bool(v)
            full += ok
            img += ok and '?' not in signs
        print(f'{page}: {n} words; our key {own} ({own / n:.1%}); with the table {full} ({full / n:.1%}), image alone {img} ({img / n:.1%})')
        tot = [a + b for a, b in zip(tot, (n, own, full, img))]
    n, own, full, img = tot
    print(f'both: {n} words; our key {own} ({own / n:.1%}); with the table {full} ({full / n:.1%}), image alone {img} ({img / n:.1%})')

    lead2330()


# page, line, sign, word of the reading it gives
FILL = {'48r': [('L01', '36^', 'del Marchese'), ('L02', '72^', 'et non qui'), ('L05', '72^', 'del Lodrone e qui'), ('L08', '73^', 'quando seruiua'), ('L08', '69', 'Francesi')],
        '237r': [('L09', '75', 'preso in fortezza'), ('L13', '53^', 'et perche'), ('L14', '73^', 'quando li non fusse'), ('L18', '72^', 'di qui'), ('L18', '31^', 'a la Mirandola')]}


def lead2330():
    import contextlib, io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        import recount_427_237r as q
    src = {'237r': q.dec, '48r': {l[:3]: l.replace('[3^6]', '[36^]').replace('[7^2]', '[72^]').replace('[7^3]', '[73^]')
                                  for l in open(r4.H.parent / 'lead2330' / 'decryption_427_48r.txt', encoding='utf-8')}}
    for page, fs in FILL.items():
        for line, s, w in fs:
            assert f'[{s}]' in src[page][line], (page, line, s)
            print(f"  427 c. {page} {line} {s}: {T[(s.rstrip('^'), 'above' if '^' in s else 'none')]} ({w})")
    a, b = q.n - q.holes, len(FILL['237r'])
    print(f'427 c. 237r, strict: {a} of {q.n} ({a / q.n:.1%}) with our key, {a + b} ({(a + b) / q.n:.1%}) with the table')
    # 48r: 101 words, 10 holes on the count of 10 Dec; 52 without a dot (capitano) is in our own key, 69 and the four dotted signs in the table
    print(f'427 c. 48r, count of 10 Dec: 91 of 101; with our key 92 (capitano); with the table {92 + len(FILL["48r"])} ({(92 + len(FILL["48r"])) / 101:.1%})')


if __name__ == '__main__':
    main()
