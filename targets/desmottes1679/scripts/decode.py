"""Apply key.tsv to transcription.txt and write decryption.txt, sign by sign, nothing corrected.  python scripts/decode.py"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent.parent
KEY = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l[:1] != '#' and not l.startswith('sign\t'):
        sign, value, grade, _ = l.split('\t'); KEY[sign] = (value, grade)


def lines():
    """-> (line, [(group, value or None, doubtful copy)]); clear text is ('|text|', text, False)."""
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if not l or l[0] == '#': continue
        ref, t = l.split('\t'); row = []
        for p in re.split(r'(\|[^|]*\|)', t):
            if p[:1] == '|': row.append((p, p[1:-1], False)); continue
            for g in p.split():
                if g in (',', '.', '?', '[..]'): row.append((g, None, False)); continue
                row.append((g, KEY.get(g.replace('?', ''), (None,))[0], '?' in g))
        yield ref, row


def show(g, v, q):
    if g[0] == '|' or g in (',', '.', '?', '[..]'): return g
    return ('[' + g.rstrip('?') + ']' if v is None else v) + ('?' if q else '')


if __name__ == '__main__':
    s = '\n'.join(r + '\t' + ' '.join(show(*x) for x in row) for r, row in lines())
    (H / 'decryption.txt').write_bytes(('# key.tsv over transcription.txt, sign by sign, nothing corrected, written by scripts/decode.py.\n# | | = in clear; ? = doubtful sign in the copy; [sign] = no value; a single ? = a sign that cannot be made out; [..] = hidden in the fold.\n' + s + '\n').encode('utf-8'))
