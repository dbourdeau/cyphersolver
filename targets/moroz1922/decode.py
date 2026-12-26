"""Write decryption.txt: the unedited output of key.tsv for every copy in transcription.txt. A dot is a null.
A group that does not have six figures is left as it is, in [ ]."""
import pathlib
D = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split('\t') for l in (D / 'key.tsv').read_text(encoding='utf-8').splitlines()
           if l[:2].isdigit())


def rows():
    for l in (D / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            yield l.split('|')


def group(g):
    if g[0] == '<':
        return f' {g} '
    if len(g) != 6 or not g.isdigit():
        return f'[{g}]'
    return ''.join(KEY.get(g[i:i + 2], '\u00b7') for i in (0, 2, 4))


if __name__ == '__main__':
    out = [f'{a}|{w}|' + ''.join(group(g) for g in s.split()) for a, w, s in rows()]
    (D / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    print('\n'.join(x for x in out if '|edition|' in x))
