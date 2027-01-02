"""Apply key.tsv to transcription.txt and write decryption.txt, sign by sign, nothing corrected.  python scripts/decode.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent.parent
KEY = {}
for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l[:1] != '#' and not l.startswith('sign\t'):
        sign, _, value, kind, grade, _ = l.split('\t'); KEY[sign] = (value, kind, grade)


def lines():
    """-> (line, [(sign, value, kind, grade)]); a word in clear has kind 'clear'."""
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if not l or l[0] == '#': continue
        ref, *t = l.split(); row, inside = [], False
        for s in t:
            inside = inside or s[0] == '['
            row.append((s, s.strip('[]'), 'clear', '') if inside else (s, *KEY[s]))
            if s[-1] == ']': inside = False
        yield ref, row


if __name__ == '__main__':
    f = {'clear': '({})', 'filler': '-', 'code word': '«{}»', 'sign': '{}'}
    s = '\n'.join(r + ' ' + ' '.join(f[k].format(v) for _, v, k, _ in row) for r, row in lines())
    (H / 'decryption.txt').write_bytes(('# key.tsv over transcription.txt, sign by sign, nothing corrected, written by scripts/decode.py. - = filler; « » = code word; ( ) = in clear.\n' + s + '\n').encode('utf-8'))
