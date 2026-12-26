"""decode.py: the key's output for each transcription, unedited.

    python decode.py            writes <id>_decryption.txt for every <id>_transcription.txt

Each sign is replaced by its value in key.tsv; a code (nnn) by [nnn: value] from codes.tsv, or [nnn: ?]; a sign the copies left
undecided, {a|b}, by {x/y}; a sign with no value by ?. Clear words of the letter, in [ ], are kept."""
import os, re, glob

HERE = os.path.dirname(os.path.abspath(__file__))
LETTERS = ['1635feb09', '1635mar07', '1635apr03', '1635may07', '1633dec10']
TOK = re.compile(r'\[[^\]]*\]|\([^)]*\)|\{[^}]*\}|\S+')


def table(name):
    out = {}
    for l in open(os.path.join(HERE, name), encoding='utf-8'):
        if l.startswith('#') or '\t' not in l or l.split('\t')[0] in ('sign', 'code'):
            continue
        f = l.rstrip('\n').split('\t')
        out[f[0]] = f[1]
    return out


def key():
    return table('key.tsv')


def codes():
    return table('codes.tsv')


def value(tok, k, c):
    if tok.startswith('['):
        return ' ' + tok + ' '
    if tok.startswith('('):
        n = re.sub(r'\D', '', tok)
        return ' [%s: %s] ' % (n, c.get(n, '?'))
    t = tok.rstrip('*')
    if t.startswith('{'):
        v = []
        for s in t[1:-1].split('|'):
            x = k.get(s.strip(), '?')
            if x not in v:
                v.append(x)
        return v[0] if len(v) == 1 else '{' + '/'.join(v) + '}'
    return k.get(t, '?')


def main():
    k, c = key(), codes()
    for x in LETTERS:
        src = os.path.join(HERE, x + '_transcription.txt')
        out = ['# %s: the key\'s output (decode.py), unedited; [nnn: value] = a code; {x/y} = a sign the copies left undecided; ? = no value' % x]
        for l in open(src, encoding='utf-8'):
            if l.startswith('#'):
                continue
            lab, _, body = l.rstrip('\n').partition(': ')
            out.append(lab + ': ' + re.sub(r' +', ' ', ''.join(value(t, k, c) for t in TOK.findall(body))).strip())
        open(os.path.join(HERE, x + '_decryption.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
        print(x, len(out) - 1, 'lines')


if __name__ == '__main__':
    main()
