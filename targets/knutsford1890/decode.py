"""Apply key.tsv to transcription.txt word by word, nothing corrected; prints what decryption.txt holds.
    python decode.py            print
    python decode.py --check    exit 1 unless the output equals decryption.txt, and count the words
A word that is not in the key stands as it is (clear text). A row of forms.tsv gives the key words inside a joined or
mistyped word, for example "vlasboer +is" for VLASBOERIS (+ = clear text). An empty value is an open code word <...>."""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent


def table(name):
    p = HERE / name
    if not p.exists():
        return []
    rows = [l.split('\t') for l in p.read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]
    return [dict(zip(rows[0], r)) for r in rows[1:]]


KEY = {r['code'].lower(): r['value'] for r in table('key.tsv')}
FORMS = {r['written'].lower(): r['parts'].split() for r in table('forms.tsv')}


def lines():
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if ln and not ln.startswith('#'):
            lab, *t = ln.split()
            yield lab, t


def main():
    out, n, code, opened, clear = [], 0, 0, 0, 0
    for lab, toks in lines():
        s = []
        for t in toks:
            parts = FORMS.get(t.lower(), [t.lower()])
            n += 1
            if any(p in KEY for p in parts):
                code += 1
                if any(KEY.get(p) == '' for p in parts):
                    opened += 1
            else:
                clear += 1
            for p in parts:
                s.append(p[1:] if p.startswith('+') else (KEY[p] or '<' + p + '>') if p in KEY else t if len(parts) == 1 else p)
        out.append(lab + ' ' + ' | '.join(s))
    head = [l for l in (HERE / 'decryption.txt').read_text(encoding='utf-8').splitlines() if l.startswith('#')] if (HERE / 'decryption.txt').exists() else []
    text = '\n'.join(head + out) + '\n'
    if '--check' in sys.argv:
        ok = text == (HERE / 'decryption.txt').read_text(encoding='utf-8')
        print('decryption.txt reproduces' if ok else 'decryption.txt DIFFERS from the key output')
        print('words %d: code %d (open %d), clear %d' % (n, code, opened, clear))
        sys.exit(0 if ok else 1)
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
