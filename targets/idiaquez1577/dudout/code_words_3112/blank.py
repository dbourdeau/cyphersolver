"""blank.py make          -> blind_items.md (shuffled, seed 5632) and order.tsv
   blank.py score A.tsv B.tsv -> the count of PROTOCOL.md, part 2 (printed)"""
import csv, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORDS = ['alguno', 'grande', 'gente', 'guerra', 'infantería', 'luego', 'merced', 'mitad', 'mucho', 'ninguno', 'nuestro', 'otro', 'para', 'presto']
OLD = {'pam': 'nuestro', 'som': 'luego', 'fom': None, 'Tam': None, 'ril': None}
NEW = {'pam': 'mucho', 'som': 'ninguno', 'fom': 'luego', 'Tam': 'nuestro', 'ril': 'gente'}


def rows(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def make():
    items = rows('items.tsv')
    random.Random(5632).shuffle(items)
    out = ['# Fill the blank', '',
           'Extracts of Spanish letters of 1577-1582, in modernised spelling. One word is missing in each: `____`. An ending after the blank '
           '(`-a`, `-s`, `-as`) belongs to the missing word. `[?]` is a word that could not be read; other text in square brackets is damaged.', '',
           'Choose for each blank one word of this list (in the form the sentence needs), or `cannot tell`:', '',
           ', '.join(WORDS), '']
    with open(os.path.join(HERE, 'order.tsv'), 'x', encoding='utf-8') as f:
        f.write('n\tid\n')
        for n, r in enumerate(items, 1):
            f.write(f"{n}\t{r['id']}\n")
            out.append(f"{n}. {r['context']}")
    with open(os.path.join(HERE, 'blind_items.md'), 'x', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')


def score(a, b):
    ids = {r['n']: r['id'] for r in rows('order.tsv')}
    items = {r['id']: r for r in rows('items.tsv')}
    ans = [{ids[r['n']]: r['word'].strip() for r in rows(x)} for x in (a, b)]
    for x in ans:
        assert set(x) == set(items), 'an answer is missing'
        assert all(w in WORDS + ['cannot tell'] for w in x.values()), 'a word is not in the list'
    for s in NEW:
        c = {'for': [], 'against': [], 'split': [], 'not usable': []}
        for i in items:
            if items[i]['sign'] != s: continue
            w = (ans[0][i], ans[1][i])
            if 'cannot tell' in w: k = 'not usable'
            elif w == (NEW[s],) * 2: k = 'for'
            elif OLD[s] and w == (OLD[s],) * 2: k = 'against'
            else: k = 'split'
            c[k].append(i + ('' if k in ('for', 'against') else f' ({w[0]} / {w[1]})'))
        u = len(c['for']) + len(c['against']) + len(c['split'])
        if len(c['against']) > len(c['for']): v = 'CONTRADICTED'
        elif u >= 3 and 3 * len(c['for']) >= 2 * u and not c['against']: v = 'the reader part of SUPPORTED is met'
        else: v = 'OPEN'
        print(f"{s}: {sum(map(len, c.values()))} places, {u} usable; for {NEW[s]} {len(c['for'])}, against ({OLD[s] or 'no old value'}) {len(c['against'])}, split {len(c['split'])}: {v}")
        for k in c:
            if c[k]: print(f"   {k}: {', '.join(c[k])}")


if __name__ == '__main__':
    make() if sys.argv[1] == 'make' else score(sys.argv[2], sys.argv[3])
