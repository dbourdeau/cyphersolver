"""Decode transcription.txt with key.tsv, group by group, nothing edited, and count the words the key gives.

  python targets/saldanha1815/decode.py            writes decryption.txt and prints the counts
  python targets/saldanha1815/decode.py --check    exits 1 if decryption.txt is not this output
number=value; [?] = no value; + joins the two groups whose word is known but not its division; the group after 1205 is a number in clear."""
import collections, csv, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
STOPS = {'.', ',', ';'}


def table(fn):
    with open(HERE / fn, encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('# ')), delimiter='\t', quoting=csv.QUOTE_NONE))


def key():
    return {r['code']: r['value'] for r in table('key.tsv')}


def lines():
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            label, t = l.split(': ', 1)
            yield label, t.split()


def units(k):
    """(label of the line, groups, value or None) in order; runs may cross a line end"""
    flat = [(label, g) for label, t in lines() for g in t]
    i = 0
    while i < len(flat):
        label, g = flat[i]
        if g == '1205':
            yield label, [g, flat[i + 1][1]], flat[i + 1][1]
            i += 2
        elif i + 1 < len(flat) and g + ' ' + flat[i + 1][1] in k:
            yield label, [g, flat[i + 1][1]], k[g + ' ' + flat[i + 1][1]]
            i += 2
        else:
            yield label, [g], k.get(g)
            i += 1


def output():
    rows = collections.OrderedDict()
    for label, g, v in units(key()):
        rows.setdefault(label, []).append('+'.join(g) + '=' + (v or '[?]'))
    return '\n'.join(['# Output of decode.py: key.tsv applied to transcription.txt, nothing edited. [?] = no value.'] + [a + ': ' + '  '.join(b) for a, b in rows.items()]) + '\n'


def counts():
    k, w = key(), table('words.tsv')
    groups = [g for _, t in lines() for g in t]
    assert groups == [g for r in w for g in r['groups'].split()], 'words.tsv and transcription.txt differ'
    n = collections.Counter(groups)
    print('%d groups, %d different; %d occur once' % (len(groups), len(n), sum(v == 1 for v in n.values())))
    tot = 0; good = 0
    for letter, name in (('A', '16 January'), ('B', '20 May')):
        r = [x for x in w if x['letter'] == letter and x['kind'] == 'word']
        yes = sum(x['read'] == 'yes' for x in r); tot += len(r); good += yes
        print('%s: words given by the key %d of %d (%.3f)' % (name, yes, len(r), yes / len(r)))
    print('both: %d of %d (%.3f)' % (good, tot, good / tot))
    print('groups without a value: ' + ' '.join(g for _, u, v in units(k) if v is None for g in u))


if __name__ == '__main__':
    f = HERE / 'decryption.txt'
    counts()
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == output(); print('decryption.txt', 'is' if ok else 'is NOT', 'the output of the key'); sys.exit(not ok)
    f.write_text(output(), encoding='utf-8')
