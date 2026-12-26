"""Decode transcription.txt with key.tsv, nothing edited, and check the counts.

  python targets/mandell1720/decode.py            writes decryption.txt
  python targets/mandell1720/decode.py --check    exits 1 if decryption.txt or a count differs
number=value; [?] = the key has no value; a run of numbers whose words are known but not their division is joined by +."""
import collections, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def rows(fn):
    return [l.split('\t') for l in (HERE / fn).read_text(encoding='utf-8').splitlines() if l and l[0] != '#']


KEY = {r[0]: r[1] for r in rows('key.tsv')[1:]}
RUNS = {tuple(k.split()): v for k, v in KEY.items() if ' ' in k}


def units(toks):
    i = 0
    while i < len(toks):
        n = next((len(r) for r in RUNS if tuple(toks[i:i + len(r)]) == r), 1)
        k = toks[i:i + n]
        yield k, KEY.get(' '.join(k))
        i += n


def lines():
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            yield l.split(': ', 1)


def decode():
    out = ['# Output of decode.py with key.tsv, unedited. [ ] = clear words of the writer.']
    for label, body in lines():
        row = []
        for part in re.findall(r'\[[^\]]*\]|[^\[]+', body):
            row += [part] if part[0] == '[' else ['+'.join(k) + '=' + (v or '[?]') for k, v in units(part.split())]
        out.append(label + ':  ' + '  '.join(row))
    return '\n'.join(out) + '\n'


def words():
    """(word in the contemporary hand's spelling, numbers, values from the key or None)"""
    for r in rows('words.tsv'):
        if len(r) > 1:
            g = r[1].split()
            yield r[0], g, [v for _, v in units(g)]


def counts():
    toks = [t for _, b in lines() for t in re.sub(r'\[[^\]]*\]', ' ', b).split()]
    w = list(words())
    assert [t for _, g, _ in w for t in g] == toks, 'words.tsv and transcription.txt differ'
    c = collections.Counter(toks)
    n = sum(len(x[0].split()) for x in w)
    miss = [x[0] for x in w if None in x[2]]
    run = sum(len(x[0].split()) for x in w if tuple(x[1]) in RUNS)
    bare = {'L11', 'L12', 'L13', 'L14', 'L18', 'L19'}
    inb, out = [], set()
    for label, b in lines():
        t = re.sub(r'\[[^\]]*\]', ' ', b).split()
        if label == 'L15':
            inb += t[:2]; out |= set(t[2:])
        elif label in bare:
            inb += t
        else:
            out |= set(t)
    return dict(groups=len(toks), different=len(c), repeated=sum(v > 1 for v in c.values()), groups_with_repeated=sum(v for v in c.values() if v > 1),
                cipher_words=n, words_not_given_by_key_alone=miss, words_known_only_as_a_run=run,
                groups_in_lines_with_nothing_above=len(inb), of_these_met_elsewhere=sum(t in out for t in inb))


if __name__ == '__main__':
    f, text = HERE / 'decryption.txt', decode()
    print(counts())
    if '--check' in sys.argv:
        ok = f.exists() and f.read_text(encoding='utf-8') == text
        print('decryption.txt', 'reproduces' if ok else 'DIFFERS')
        sys.exit(not ok)
    f.write_text(text, encoding='utf-8')
