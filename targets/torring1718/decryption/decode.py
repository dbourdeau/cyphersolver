"""key.tsv applied number by number to the transcriptions, nothing corrected. Run from this folder: python decode.py
{ } = clear words of the sheet; | between numbers; (B), (C), (N) = grade of the value, A not marked; [n] = no value or a doubtful number.
Struck numbers and remarks are left out. Where the transcription has two versions of a line, the one after || is used (open 8)."""
import re, pathlib
D = pathlib.Path(__file__).resolve().parent.parent
K = {r[0]: (r[1], r[2]) for r in (l.split('\t') for l in (D / 'key.tsv').read_text(encoding='utf-8').splitlines()) if r[0].isdigit()}
def val(n):
    if n not in K: return f'[{n}]'
    v, g = K[n]; return v if g == 'A' else f'{v}({g})'
for name in ('minute-express', 'minute-29jan', 'minute-4jan1719', 'minute-19jan1719'):
    out = [f'# transcription/{name}.txt read with key.tsv, nothing corrected; written by decryption/decode.py. Marks: see the script.']
    for l in (D / f'transcription/{name}.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'(\d+[LR]\.\d+): (.*)', l)
        if not m: continue
        a, _, b = m[2].split(' # ')[0].partition('||'); ab = []
        for part in (a, b):
            part = re.sub(r'\{[^}]*\}', lambda q: q[0] if part is a else ' ', part)
            ab.append([t for t in re.findall(r'\{[^}]*\}|\[barre:[^\]]*\]|[\d?]+', part) if not t.startswith('[barre')])
        nums = iter(ab[1]); n_a = [t for t in ab[0] if t[0] != '{']
        if ab[1] and len(n_a) != len(ab[1]): seq = [t for t in ab[0] if t[0] == '{'] + ab[1]
        else: seq = [t if t[0] == '{' or not ab[1] else next(nums) for t in ab[0]]
        out.append((m[1] + ' ' + ' | '.join(t if t[0] == '{' else val(t) for t in seq)).rstrip())
    (D / f'decryption/{name}.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
