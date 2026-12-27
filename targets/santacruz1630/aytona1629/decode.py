"""Decode the two letters with K6A (../key_K6A.tsv and its two addition files, later files only add signs) and key_additions.tsv.

python decode.py    writes decryption_letter1.txt and decryption_letter2.txt and prints the counts.
A sign without a value stays as ‹sign›; · = null. Nothing else is changed. Written in the review of issue #4441."""
import pathlib
H = pathlib.Path(__file__).resolve().parent
def key():
    k = {}
    for n in ('key_K6A.tsv', 'key_K6A_additions.tsv', 'key_K6A_additions_EM.tsv'):
        for l in (H.parent / n).read_text(encoding='utf-8').splitlines():
            f = l.split('\t')
            if len(f) > 1 and not l.startswith('#') and f[0] not in ('token', 'sign'): k.setdefault(f[0], f[1])
    base = dict(k)
    for l in (H / 'key_additions.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        s, v, *_ = l.split('\t')
        if s == 'R': k.pop('R', None)
        else: k[s] = v or '∅'
    return base, k
if __name__ == '__main__':
    base, k = key()
    for c in '12':
        out, n, v = [], 0, 0
        for l in (H / f'transcription_letter{c}.txt').read_text(encoding='utf-8').splitlines():
            if not l or l.startswith('#'): continue
            lab, *t = l.split(); t = [x.rstrip('?') for x in t]; n += len(t); v += sum(x in k for x in t)
            out.append(lab + '\t' + ' '.join('·' if k.get(x) == '∅' else k.get(x, f'‹{x}›') for x in t))
        (H / f'decryption_letter{c}.txt').write_text('# Output of decode.py, unedited. ‹x› = no value; · = null.\n' + '\n'.join(out) + '\n', encoding='utf-8', newline='\n')
        print('letter', c, n, 'groups,', v, 'with a value,', n - v, 'without')
