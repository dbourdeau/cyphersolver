"""The three letters of Jose de Mendieta and the unsigned sheet Mss/2409 f. 66: key v9d applied to the copies, and the count of words.
    python scripts/mendieta.py            write decryption/<doc>_keyv9d.txt and print the counts
    python scripts/mendieta.py --check    compare with the files"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parents[1]
DOCS = ['2414n088', '2414n090', '2413f139', '2409n045']
K = {}
for l in (H / 'verification/key_v9d.tsv').read_text(encoding='utf-8').splitlines():
    p = l.split('\t')
    if len(p) >= 2: K[p[0]] = p[1]


def decode(line):
    out = []
    for t in re.findall('«[^»]*»|\\S+', line):
        if t[0] == '«': out.append(t); continue
        if t[0] == '~': continue                                   # struck out
        b = t.rstrip('?')
        if b == '#rep': out.append(out[-1] if out else '[#rep]'); continue
        if b in K: out.append((K[b] or '_') + ('?' if t.endswith('?') else ''))
        else: out.append('[' + b + ']')                            # no value, or partly covered
    return ' '.join(out)


def rows(p):
    return [l.split('\t', 1) for l in p.read_text(encoding='utf-8').splitlines() if l and not l.startswith('#')]


def count(doc):
    j = ''
    for r in rows(H / f'reading/{doc}_reading_keyv9d.txt'):
        t = re.sub('«[^»]*»|⟨[^⟩]*⟩', ' ', r[1] if len(r) > 1 else '').strip()
        j = j[:-1] + t if j.endswith('-') else j + ' ' + t
    ok = h = 0
    for t in re.findall(r'\[\.\.\.(?: \d+)?\]|\S*\[[^\]]*\]\S*|\S+', j):
        m = re.match(r'\[\.\.\.(?: (\d+))?\]', t)
        if m: h += int(m.group(1) or 1)
        elif '[' in t or ']' in t: h += len(t.split())
        elif re.search(r'[^\W_]', t): ok += 1
    return ok, h


if __name__ == '__main__':
    bad = a = b = 0
    for d in DOCS:
        s = f'# {d}: key_v9d.tsv applied, nothing corrected. _ = a sign without sound, [x] = no value or partly covered, v? = doubtful sign\n'
        s += ''.join(f'{r[0]}\t{decode(r[1])}\n' for r in rows(H / f'transcription/{d}_cipher.tsv'))
        f = H / f'decryption/{d}_keyv9d.txt'
        if '--check' in sys.argv: bad |= f.read_text(encoding='utf-8') != s
        else: f.write_text(s, encoding='utf-8', newline='\n')
        ok, h = count(d); a += ok; b += ok + h
        print(f'{d}: {ok} of {ok + h} words ({100 * ok / (ok + h):.1f}%), {h} holes')
    print(f'all four: {a} of {b}'); print('DIFFERS' if bad else 'same'); sys.exit(bad)
