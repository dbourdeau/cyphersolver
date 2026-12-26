"""Applies key.tsv to transcription.txt. Prints the unedited output (texts/decryption.txt) and the counts.
   python targets/sanluis1879/decode.py            print output and counts
   python targets/sanluis1879/decode.py --write    also write texts/decryption.txt and validation.tsv"""
import collections, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
WORDS = 'zacatecas jaquis plajiario santiago luna niño noriega tendra su familia va en su busca aprehension luna'.split()

def key(attested_only=True):
    rows = [l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l]
    return {r[0]: r[1] for r in rows if r[3] == 'telegram' or not attested_only}

def lines():
    """-> [[(kind, text, doubtful)]] for each manuscript line; kind is 'clear', 'sign' or 'dash'."""
    out = []
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or not l.strip(): continue
        out.append([('clear', m[1], False) if m[1] is not None else ('sign', m[2], bool(m[3])) if m[2] else ('dash', m[0], False)
                    for m in re.finditer(r'\[([^\]]*)\]|(\d\d)(\?)?|[=-]', l)])
    return out

def signs():
    return [(t, d) for l in lines() for k, t, d in l if k == 'sign']

def decryption():
    k = key(); out = []
    for l in lines():
        s = ''
        for kind, t, _ in l:
            s += k.get(t, '‹%s›' % t).upper() if kind == 'sign' else (' [%s] ' % t if kind == 'clear' else t)
        out.append(' '.join(s.split()))
    return ('# Unedited output of key.tsv. CAPITALS = cipher, one letter for each number; [ ] = clear words of the draft; = and - = dashes of the clerk.\n'
            '# The cipher does not divide words.\n' + '\n'.join(out) + '\n')

if __name__ == '__main__':
    k, s = key(), signs(); c = collections.Counter(t for t, _ in s)
    text = ''.join(k.get(t, '?') for t, _ in s)
    assert text == ''.join(WORDS), text
    print(decryption())
    owner = [i for i, w in enumerate(WORDS) for _ in w]
    bad = {owner[i] for i, (_, d) in enumerate(s) if d}
    print(f'numbers {len(s)}, with a value {sum(t in k for t, _ in s)}, one possible shape on the image {sum(not d for _, d in s)}')
    print(f'different numbers {len(c)}, used once {sum(n == 1 for n in c.values())}: {" ".join(sorted(t for t in c if c[t] == 1))}')
    print(f'cipher words {len(WORDS)}, with no doubtful number {len(WORDS) - len(bad)}; with one: {", ".join(WORDS[i] for i in sorted(bad))}')
    if '--write' in sys.argv:
        (HERE / 'texts/decryption.txt').write_bytes(decryption().encode())
        (HERE / 'validation.tsv').write_bytes(('# model: es-modern\n# source: transcription.txt with key.tsv\n' + ''.join(f'{t}\t{k[t]}\n' for t, _ in s)).encode())
