"""Apply key.tsv to transcription.txt sign by sign, nothing corrected; prints what decryption.txt holds.
    python decode.py            print
    python decode.py --check    exit 1 unless the output equals decryption.txt"""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent


def key():
    rows = [l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]
    head = rows[0]
    return {r[0]: dict(zip(head, r)) for r in rows[1:]}


def units(tokens, k):
    """Group the tokens into key units: a key row whose sign has a space ('x x') is one unit."""
    multi = sorted((s.split() for s in k if ' ' in s), key=len, reverse=True)
    i, out = 0, []
    while i < len(tokens):
        for m in multi:
            if tokens[i:i + len(m)] == m:
                out.append(' '.join(m)); i += len(m); break
        else:
            out.append(tokens[i]); i += 1
    return out


def lines():
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if ln and not ln.startswith('#'):
            lab, *t = ln.split()
            yield lab, t


def value(u, k):
    """The key's value, or None where the key gives none (an open sign)."""
    v = k[u]['value']
    return None if v in ('', '?') else v


def render(tokens, k):
    s = ''
    for u in units(tokens, k):
        if u == '/':
            s += ' '; continue
        if k[u].get('kind') == 'point':
            s += '.'; continue
        v = value(u, k)
        if v is None:
            s += '<' + u + '>'
        elif k[u].get('kind') == 'code':
            s += ' ' + v + ' '
        else:
            s += v
    return re.sub(r' +', ' ', s).strip()


def main():
    k = key()
    head = [l for l in (HERE / 'decryption.txt').read_text(encoding='utf-8').splitlines() if l.startswith('#')]
    out = '\n'.join(head + [lab + ' ' + render(t, k) for lab, t in lines()]) + '\n'
    if '--check' in sys.argv:
        ok = out == (HERE / 'decryption.txt').read_text(encoding='utf-8')
        print('decryption.txt reproduces' if ok else 'decryption.txt DIFFERS from the key output')
        sys.exit(0 if ok else 1)
    sys.stdout.write(out)


if __name__ == '__main__':
    main()
