"""Merge the two blind readings of decryption.txt and count words.  python3 count_words.py [--write]

sure     = the same word in both readings, starred (*) in neither, not an unread stretch
probable = the same word in both, with a one-letter repair (*) in one or both
hole     = the readings disagree or a stretch is unread; and every code number of three figures in decryption.txt
           (each occurrence one word: no code has a value). Codes are left out of the alignment, since the
           readers did not always copy codes that stand alone between clear words.
Writes reading.txt (one line per view) and COUNTS.json with --write."""
import re, sys, json, difflib, pathlib
H = pathlib.Path(__file__).resolve().parent

def parse(f):
    lines = (H / 'blind_readings' / f).read_text(encoding='utf-8').splitlines()
    out, pid = [], None
    for i, l in enumerate(lines):
        m = re.match(r'(\d{4}-[LR]-L\d+[ab]?)\s', l)
        if m:
            pid = m[1]
            if '=>' in l: out.append((pid, l.split('=>', 1)[1]))
        elif l.startswith('=>') and pid:
            out.append((pid, l[2:]))
    return out

def words(r):
    r = re.sub(r'\([^)]*\)', ' ', r)
    r = re.sub(r'\[\d{3,}\]', ' ', r)
    return [t.strip('.,;:').lower() for t in re.findall(r'‹[^›]*›|\S+', r) if t.strip('.,;:')]

def by_view(f):
    d = {}
    for pid, r in parse(f): d.setdefault(pid[:4], []).append(r)
    return [(v, ' '.join(rs)) for v, rs in sorted(d.items())]
B, C = by_view('reader_1.txt'), by_view('reader_2.txt')   # passage ids differ in a/b suffixes: align view by view
assert [p for p, _ in B] == [p for p, _ in C], 'views differ'
key = lambda w: w.replace('*', '').replace('~', '').replace('-', '').replace('ij', 'y').replace('ck', 'cc').replace('k', 'cc').replace('v', 'u')   # spelling only: the cipher has no k, v or j
sure = prob = hole = codes = 0; rows = []
for (pid, rb), (_, rc) in zip(B, C):
    b, c = words(rb), words(rc)
    sm = difflib.SequenceMatcher(None, [key(x) for x in b], [key(x) for x in c], autojunk=False)
    out = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            for k in range(i2 - i1):
                x, y = b[i1 + k], c[j1 + k]
                if x.startswith('['): codes += 1; hole += 1; out.append(x)
                elif x.startswith('‹') or y.startswith('‹'): hole += 1; out.append('‹' + key(x).strip('‹›') + '›')
                elif '*' in x or '*' in y: prob += 1; out.append('{' + key(x) + '}')
                else: sure += 1; out.append(key(x))
        else:
            n = max(i2 - i1, j2 - j1)
            cb = [x for x in b[i1:i2] if x.startswith('[')]
            codes += len(cb); hole += n
            out.append('‹' + ' '.join(b[i1:i2]) + ' | ' + ' '.join(c[j1:j2]) + '›')
    rows.append(f'{pid}\t' + ' '.join(out))
codes = len(re.findall(r'\[\d{3,}\]', (H / 'decryption.txt').read_text(encoding='utf-8'))); hole += codes
total = sure + prob + hole
res = dict(cipher_words=total, sure=sure, probable=prob, holes=hole, code_numbers=codes,
           sure_share=round(sure / total, 4), sure_or_probable_share=round((sure + prob) / total, 4))
print(json.dumps(res))
if '--write' in sys.argv:
    (H / 'reading.txt').write_text('# Words both blind readers gave alike. {word} = same word, one-letter repair; ‹a | b› = readers differ or unread; [nnn] = code, no value\n' + '\n'.join(rows) + '\n', encoding='utf-8')
    (H / 'COUNTS.json').write_text(json.dumps(res, indent=1) + '\n', encoding='utf-8')
