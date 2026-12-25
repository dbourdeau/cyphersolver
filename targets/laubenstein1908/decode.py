"""Apply key.tsv to transcription.txt sign by sign, nothing corrected; prints what decryption.txt holds.
    python decode.py            print
    python decode.py --check    exit 1 unless the output equals decryption.txt, and count signs and words
In transcription.txt / divides the pieces between spaces; aw|fully, did|nt and m|ind are one word each, so 40 pieces are 37 words. ? is a sign that could not be read."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
rows = [l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]
KEY = {r[0]: r[1] for r in rows[1:]}
KEY['?'] = '?'


def main():
    out, signs, words, holes = [], 0, 0, []
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if not ln or ln.startswith('#'):
            continue
        lab, rest = ln.split(' ', 1)
        ws = [''.join(KEY[s] for s in w.split()) for w in rest.split(' / ')]
        signs += sum(len(w.split()) for w in rest.split(' / '))
        words += len(ws)
        holes += [w for w in ws if '?' in w]
        out.append(lab + ' ' + ' '.join(ws))
    p = HERE / 'decryption.txt'
    head = [l for l in p.read_text(encoding='utf-8').splitlines() if l.startswith('#')]
    text = '\n'.join(head + out) + '\n'
    if '--check' not in sys.argv:
        sys.stdout.write(text)
        return
    ok = text == p.read_text(encoding='utf-8')
    print('decryption.txt reproduces' if ok else 'decryption.txt DIFFERS from the key output')
    print('signs %d, pieces %d, pieces with an unread sign %d %s' % (signs, words, len(holes), holes))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
