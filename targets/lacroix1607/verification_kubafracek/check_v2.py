"""Check groups_v2.tsv sign by sign, count it, and compare it with the clear slip on f. 62.

A group is
  key     every sign has a value from a gloss of 1607 (key.tsv, or a 'gloss' row of new_values.tsv) and they spell the reading;
  slip    at least one value rests on the slip alone;
  open    bracketed in groups_v2.tsv: not read.
A 'key' reading is separately marked as 'same' or 'differs' against the slip. Control: the same key with its values shuffled
among the signs, scored by the longest common subsequence of letters with the slip. Writes groups_v2_checked.tsv.
"""
import csv, itertools, random, re, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(p):
    with p.open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def fold(s):
    s = unicodedata.normalize('NFD', s.lower().replace('œ', 'oe'))
    return ''.join(c for c in s if 'a' <= c <= 'z').replace('j', 'i').replace('v', 'u')


def spellings(signs, table):
    """All readings the table allows for one group (some signs have competing values)."""
    out = {''}
    for s in signs:
        if s == 'REP':
            out = {o + o[-1] for o in out if o}
        else:
            out = {o + v for o in out for v in table.get(s, ())}
    return out


def lcs(a, b):
    """Length of the longest common subsequence (bit-parallel)."""
    masks = defaultdict(int)
    for i, c in enumerate(a):
        masks[c] |= 1 << i
    full = (1 << len(a)) - 1
    v = full
    for c in b:
        u = v & masks[c]
        v = ((v + u) | (v - u)) & full
    return len(a) - bin(v).count('1')


def main():
    gloss, slip, often = defaultdict(set), defaultdict(set), {}
    for r in rows(HERE.parent / 'main_20261211' / 'key.tsv'):
        gloss[r['sign']].add(fold(r['value']))
        if int(r['occurrences']) > often.get(r['sign'], (0,))[0]:
            often[r['sign']] = (int(r['occurrences']), fold(r['value']))
    for r in rows(HERE / 'new_values.tsv'):
        (slip if r['source'] == 'slip' else gloss)[r['sign']].add(fold(r['value']))
    for s in ('@fagnea', '@padda', '@avoine', '@avane'):
        gloss.pop(s, None)  # names whose reading is corrected here
    both = defaultdict(set)
    for t in (gloss, slip):
        for s, v in t.items():
            both[s] |= v
    text = fold(re.sub(r'<[^>]*>|\([^)]*\)', '', ' '.join(
        l.split('\t')[1] for l in (HERE / 'slip_f62.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))))
    count, out, bad, chosen = Counter(), [], [], []
    for r in rows(HERE / 'groups_v2.tsv'):
        signs, want = r['cipher'].split(), fold(r['reading_v2'])
        if r['reading_v2'].startswith('['):
            basis = 'open'
        elif want in spellings(signs, gloss):
            basis = 'key'
        elif want in spellings(signs, both):
            basis = 'slip'
        else:
            basis = 'open'
            bad.append((r['id'], r['cipher'], r['reading_v2'], sorted(spellings(signs, both))[:4]))
        count[basis, r['slip']] += 1
        count['main ' + r['main_status'], basis] += 1
        if r['main_status'] == 'strict' and fold(r['main_reading']) != want:
            count['strict readings changed'] += 1
        if basis == 'key':
            chosen.append((signs, r['main_status']))
        out.append([r['id'], r['cipher'], basis, r['slip'], r['reading_v2'], r['note']])
    with (HERE / 'groups_v2_checked.tsv').open('w', encoding='utf-8', newline='\n') as f:
        f.write('id\tcipher\tbasis\tslip\treading\tnote\n')
        f.writelines('\t'.join(x) + '\n' for x in out)
    print('groups', len(out))
    for k, n in sorted(count.items(), key=str):
        print(' ', k, n)
    print('spelling not derivable:', bad)

    first = {s: often[s][1] if s in often else sorted(v)[0] for s, v in gloss.items()}  # commonest value

    def stream(table, which):
        res = ''
        for signs, status in chosen:
            if status in which:
                for s in signs:
                    res += res[-1:] if s == 'REP' else table[s]
        return res

    for label, which in (('all key groups', ('strict', 'open')), ('only groups open in the main file', ('open',))):
        used = sorted({s for signs, st in chosen if st in which for s in signs if s != 'REP'})
        letters = [s for s in used if len(first[s]) == 1]
        codes = [s for s in used if len(first[s]) > 1]
        real = stream(first, which)
        score = lcs(real, text) / len(real)
        rng, null = random.Random(1607), []
        for _ in range(1000):
            t = dict(first)
            for part in (letters, codes):
                vals = [first[s] for s in part]
                rng.shuffle(vals)
                t.update(zip(part, vals))
            x = stream(t, which)
            null.append(lcs(x, text) / len(x))
        print(f'{label}: {len(real)} letters, share found in order in the slip {score:.3f}; '
              f'1000 shuffled keys mean {sum(null) / 1000:.3f}, best {max(null):.3f}')


if __name__ == '__main__':
    main()
