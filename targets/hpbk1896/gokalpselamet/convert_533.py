"""Convert cells_533.tsv (our cell file of HPBK 533, both pages) to this folder's transcription format.

Our reading wrote the clerk's riq'a sign as 2 where impossiblebearclaw/transcription_v1.txt reads 3. On the 13 front rows,
52 of the 53 two-digit cells we read as 2x are their 3x (22 -> 33, 24 -> 34, 25 -> 35 ... 29 -> 39). The script applies that rule
to two-digit cells only; three-digit codes are left as we read them. A trailing ? marks a cell we were unsure of.
Run: python convert_533.py  (writes transcription_533_page2.txt and decode_533_page2.txt, the unedited output of
impossiblebearclaw/key.tsv on it, and prints the front-page comparison).
"""
import csv, re, pathlib
HERE = pathlib.Path(__file__).parent
UP = HERE.parent / 'impossiblebearclaw' / 'transcription_v1.txt'

def cells(body):
    body = body.split('#')[0]
    out, buf = [], ''
    for tok in body.split():
        buf = f'{buf} {tok}' if buf else tok
        if buf.count('[') == buf.count(']'):
            out.append(buf); buf = ''
    return out

def number(cell):
    n = cell.split('=')[0]
    if n.startswith('['):
        return None
    q = '?' if n.endswith('?') else ''
    n = n.rstrip('?')
    if re.fullmatch(r'2\d', n):
        n = '33' if n == '22' else '3' + n[1]
    return n + q

def gloss(cell):
    return cell.split('=', 1)[1] if '=' in cell else ''

rows = {}
for line in (HERE / 'cells_533.tsv').read_text(encoding='utf-8').splitlines():
    m = re.match(r'([FB]\d\d)\t(.*)', line)
    if m:
        rows[m.group(1)] = cells(m.group(2))

up = {}
for line in UP.read_text(encoding='utf-8').splitlines():
    m = re.match(r'HPBK_533_L(\d+): (.*)', line)
    if m:
        up[int(m.group(1))] = [t for t in re.findall(r'\{[^}]*\}|\S+', m.group(2)) if not t.startswith('{')]

same = diff = 0
for i in range(1, 14):
    ours = [number(c) for c in rows[f'F{i:02d}']]
    ours = [n for n in ours if n]
    if len(ours) != len(up[i]):
        print(f'L{i:02d}: {len(ours)} cells against {len(up[i])}, not compared')
        continue
    for c, (a, b) in enumerate(zip(ours, up[i]), 1):
        if a.rstrip('?') == b:
            same += 1
        else:
            diff += 1
            print(f'L{i:02d} cell {c}: ours {a}, theirs {b}')
print(f'front page: {same} cells agree, {diff} differ')

out = ['# HPBK 533 page 2 (Koc image HPBK:532), our transcription converted to the digit convention of',
       '# impossiblebearclaw/transcription_v1.txt by convert_533.py. ? = unsure cell. The second line of each row',
       '# gives the clerk\'s interlinear letters or words as we read them, cell for cell (- = none read).']
for i in range(1, 19):
    cs = [c for c in rows[f'B{i:02d}'] if number(c)]
    out.append(f'HPBK_533_P2_L{i:02d}: ' + ' '.join(number(c) for c in cs))
    out.append(f'# clerk L{i:02d}: ' + ' | '.join(gloss(c).strip('[]').replace('W:', '') or '-' for c in cs))
(HERE / 'transcription_533_page2.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')

KEY = {r['code']: r for r in csv.DictReader((HERE.parent / 'impossiblebearclaw' / 'key.tsv').open(encoding='utf-8'),
                                              delimiter='\t')}
dec = ['# HPBK 533 page 2: unedited output of impossiblebearclaw/key.tsv on transcription_533_page2.txt. Not a reading.',
       '# [n] = code open in the key; (word) = a code word; single letters run together.']
for line in out:
    if line.startswith('HPBK_533_P2_'):
        lid, body = line.split(': ', 1)
        vals = []
        for n in body.split():
            k = KEY.get(n.rstrip('?'))
            v = k['ottoman'] if k and k['status'] != 'open' else f'[{n}]'
            vals.append(v if len(v) < 3 or v.startswith('[') else f'({v})')
        dec.append(f'{lid}: ' + ''.join(vals))
(HERE / 'decode_533_page2.txt').write_text('\n'.join(dec) + '\n', encoding='utf-8')
