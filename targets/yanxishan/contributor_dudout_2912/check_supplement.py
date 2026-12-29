"""Rebuild the merged 1926 table (code 通密) and recount every figure of NOTES-supplement.md.

    python3 -X utf8 -I -B check_supplement.py            # prints the counts; exit 1 if the stored table differs
    python3 -X utf8 -I -B check_supplement.py --print    # prints the merged table only

The replay of the 1924 test is separate (frozen/tests-2912/mesure.py, see the notes).
Written after the tests: it checks counts and is not a new test.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, 'frozen')
SHEETS = '013 025 032 036 038 041 049'.split()
# public-code groups of the address, preamble and signature in the seven 心密 sheets (1800 = the code name 心)
PUBLIC = set('7051 4206 6511 7003 1378 1800 6874 0702 0160 1318 0392 0441 4612 4920 5674 0337 5333 0502'.split())


def rows(*p):
    with open(os.path.join(F, *p), encoding='utf-8') as f:
        return [l.rstrip('\n').split('\t') for l in f][1:]


def merged():
    """group -> {(character, status): set of documents}, private part only, groups with four legible digits."""
    t = {}
    for doc in ('0621-005', '0622-007'):
        for r in rows('tongmi-1926', f'TRANSCRIPTION-{doc}.tsv'):
            if r[1] == 'private' and r[2].isdigit():
                t.setdefault(r[2], {}).setdefault((r[3], r[4]), []).append(doc)
    return t


def render(t):
    out = ['group\tcharacter\tstatus\toccurrences\tdocuments\tother_doubtful_character']
    for g in sorted(t):
        net = [c for c, s in t[g] if s == 'net']
        assert len(net) <= 1, g
        chars = net or sorted({c for c, s in t[g]})
        assert len(chars) == 1, g
        docs = [d for v in t[g].values() for d in v]
        other = sorted({c for c, s in t[g]} - set(chars))
        out.append('\t'.join([g, chars[0], 'net' if net else 'doubtful', str(len(docs)), ','.join(sorted(set(docs))), '/'.join(other) or '-']))
    return '\n'.join(out) + '\n'


def main():
    t = merged()
    text = render(t)
    if '--print' in sys.argv:
        sys.stdout.write(text)
        return
    with open(os.path.join(F, 'tongmi-1926', 'TABLE-tongmi-1926.tsv'), encoding='utf-8') as f:
        same = f.read() == text
    print('merged table identical to the stored one:', same)
    net = {l.split('\t')[0] for l in text.splitlines()[1:] if l.split('\t')[2] == 'net'}
    print(f'merged table: {len(t)} groups, {len(net)} net, {len(t) - len(net)} doubtful')
    for doc in ('0621-005', '0622-007'):
        r = [x for x in rows('tongmi-1926', f'TRANSCRIPTION-{doc}.tsv') if x[1] == 'private']
        full = {x[2] for x in r if x[2].isdigit()}
        n = [x[2] for x in r if x[4] == 'net']
        print(f'  {doc}: {len(r)} private cells, {len(full)} distinct four-digit groups; {len(n)} net cells, {len(set(n))} distinct')
    print('  in both documents:', [(g, sorted({c for c, s in t[g]})) for g in sorted(t) if len({d for v in t[g].values() for d in v}) == 2])
    with open(os.path.join(F, 'tests-2912', 'frozen', 'cibles.txt'), encoding='utf-8') as f:
        targets = [l.split() for l in f if l.strip()]
    for name, *g in targets:
        print(f'  {name}: all {sum(x in t for x in g)}/{len(g)}, net only {sum(x in net for x in g)}/{len(g)}, chance (all) {len(g) * len(t) / 10000:.2f}')

    # the 真密 target of 28 December (criterion-frozen) differs from the 29 December reading in four groups
    with open(os.path.join(HERE, '..', 'criterion-frozen', 'CIBLE-0478-062-groupes.txt'), encoding='utf-8') as f:
        old = re.findall(r'\b\d{4}\b', ''.join(l for l in f if not l.startswith('#')))
    z = next(g for n, *g in targets if n.startswith('Z_'))
    print('0478-062, 28 Dec against 29 Dec:', [(a, b) for a, b in zip(old, z) if a != b])
    for tab in ('xinmi', 'changmi'):
        k = {r[0] for r in rows('tests-2912', 'frozen', f'v195-taiwan-table-{tab}.tsv')}
        print(f'  {tab}: {sum(x in k for x in old)}/20 on the 28 Dec reading, {sum(x in k for x in z)}/20 on the 29 Dec reading')
    print(f'  tongmi 1926: {sum(x in t for x in old)}/20 on the 28 Dec reading')

    # how much of one 心密 telegram do the six others cover?
    G = {}
    for s in SHEETS:
        with open(os.path.join(F, 'sheets', f'v195-taiwan-0462-{s}.md'), encoding='utf-8') as f:
            G[s] = [g for l in f if not l.startswith(('Recoup', 'Contr')) for g in re.findall(r'(\d{4})=', l) if g not in PUBLIC]
    k = {r[0] for r in rows('tests-2912', 'frozen', 'v195-taiwan-table-xinmi.tsv')}
    print('心密 sheets give the same groups as the table:', set().union(*G.values()) == k, len(k))
    hit = tot = 0
    for s in SHEETS:
        o = set().union(*(G[x] for x in SHEETS if x != s))
        h = sum(g in o for g in G[s]); hit += h; tot += len(G[s])
        print(f'  sheet {s}: {h}/{len(G[s])} net private groups covered by the other six ({len(o)} groups)')
    print(f'  all sheets: {hit}/{tot} = {hit / tot:.3f}')
    if not same: sys.exit(1)


if __name__ == '__main__':
    main()
