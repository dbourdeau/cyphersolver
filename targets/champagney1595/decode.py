"""Applies key.tsv to transcription.txt, compares it with words.tsv and counts. Maintainers' own script; it reads data files only.

    python decode.py            writes decryption.txt and validation.tsv, prints the count
"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
KEY = {l.split('\t')[0]: l.split('\t')[1] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#' and not l.startswith('sign\t')}


def value(t):
    v = KEY.get(t.rstrip('*'), '?')
    return None if v == '?' else v


def lines():
    """(line, [word, ...]), word = [sign, ...]"""
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            n, r = l.split(' ', 1); yield n, [w.split() for w in r.split(' / ')]


def rows():
    return [l.split('\t') for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#' and not l.startswith('line\t')]


def show(t): return value(t) or ('.' + t[2:] + '.' if t[:2] == 'N:' else '?' if t == '??' else '<' + t + '>')


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    L = list(lines())
    (H / 'decryption.txt').write_text('# key.tsv on transcription.txt. ? = a sign in the binding or under a blot; <..> = a sign without a value; .33. = a number for a name\n' +
        ''.join(n + ' ' + ' '.join(''.join(map(show, w)) for w in ws) + '\n' for n, ws in L), encoding='utf-8', newline='\n')
    (H / 'validation.tsv').write_text('# model: es-golden-age\n# source: transcription.txt and key.tsv; signs not seen, smudged signs and numbers for names are left as ?\n' +
        ''.join(f'{t}\t{"?" if t.endswith("*") else value(t) or "?"}\n' for _, ws in L for w in ws for t in w), encoding='utf-8', newline='\n')
    flat = [(n, ' '.join(w)) for n, ws in L for w in ws]
    R = rows(); f = lambda s: s.replace('v', 'u')
    bad = [a for a, r in zip(flat, R) if (a[0], a[1]) != (r[0], r[1])]
    bad += [r for r in R if r[4] == '1' and f(''.join(value(t) or '#' for t in r[1].split())) != f(r[2])]
    ok = sum(r[4] == '1' for r in R)
    print('signs', sum(t != '??' and t[:2] != 'N:' for _, ws in L for w in ws for t in w), '; words that differ:', bad or 0)
    print(f'words {len(R)}, whole {ok} = {100 * ok / len(R):.1f}%')
