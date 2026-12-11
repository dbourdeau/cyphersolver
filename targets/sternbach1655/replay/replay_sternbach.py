"""Own replay of Viktor Kvant's Sternbach/Vellingk keys (Zenodo 10.5281/zenodo.24869553), 11 Dec 2026.

System 2 (1657): nyckel_sys2.tsv on corpus D (R0003532_00022-00026). For each CT page the decode is scored against the
interlinear glosses (word written at its first sign, '^' = continuation) with SequenceMatcher(autojunk=False) after his
normalisation (lower case, j>i, v>u, umlauts spelt out, a-z only); a sign marked '22?' is taken as 22. The bare page
00026 is decoded sign by sign.
System 1 (1655-56): his corpus D for the CT pages is not in the deposit, so the held-out pages 35 and 61 cannot be
replayed. nyckel_sys1.tsv is applied to the cipher passages of the ten C pages as listed in avkodade_C_sys1.json and
compared with his decodes there.
Writes transcription_sys2.txt and transcription_C_sys1.txt (signs per passage) for --measure, and
replay/decryption_C_sys1.txt and replay/decryption_sys2.txt (decode per passage; [?NN] = sign with no value).
Run from the repository root: python targets/sternbach1655/replay/replay_sternbach.py
"""
import ast, csv, json
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEP = ROOT / 'research' / 'kvant_zenodo_2026-12-05' / 'sternbach1655'
OUT = Path(__file__).resolve().parents[1]


def load(name):
    return {r['symbol']: r['varde'] for r in csv.DictReader(open(DEP / name, encoding='utf-8'), delimiter='\t')}


def norm(t):
    t = t.lower()
    for a, b in [('ſ', 's'), ('ß', 'ss'), ('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('ÿ', 'y'), ('j', 'i'), ('v', 'u')]:
        t = t.replace(a, b)
    return ''.join(c for c in t if 'a' <= c <= 'z')


k2 = load('nyckel_sys2.tsv')
val2 = lambda t: '' if k2.get(t.rstrip('?')) in (None, '<NULL>') else k2[t.rstrip('?')]
dec2 = ['# Sternbach 1657, system 2: decode with nyckel_sys2.tsv, one line per page ([?NN] = no value)']
lines = ['# Sternbach 1657, system 2, corpus D of Viktor Kvant (cipher signs only; KLAR text left out)']
print('System 2 key:', len(k2), 'signs')
for p in ['R0003532_00022', 'R0003532_00023', 'R0003532_00024', 'R0003532_00025', 'R0003532_00026']:
    rows = list(csv.DictReader(open(DEP / 'D_corpus' / 'D' / f'{p}.tsv', encoding='utf-8'), delimiter='\t'))
    ch = [r for r in rows if r['typ'] == 'CH']
    lines.append(f'== {p}')
    for i in range(0, len(ch), 25):
        lines.append(' '.join(r['tal'] for r in ch[i:i + 25]))
    pred = ''.join(val2(r['tal']) for r in ch)
    dec2 += [f'== {p}', ''.join(val2(r['tal']) if r['tal'].rstrip('?') in k2 else f"[?{r['tal']}]" for r in ch)]
    unk = sorted({r['tal'] for r in ch if r['tal'].rstrip('?') not in k2})
    gl = norm(' '.join(r['tolkning'] for r in ch if r['tolkning'] not in ('^', '')))
    role = 'held-out' if p.endswith('24') else ('bare (no gloss)' if p.endswith('26') else 'training')
    if gl:
        print(f'{p} {role:15s} signs {len(ch):3d}, not in key {len(unk)} {unk} | SM {SequenceMatcher(None, pred, gl, autojunk=False).ratio():.4f}')
    else:
        print(f'{p} {role:15s} signs {len(ch):3d}, not in key {unk}')
        print('   decode by sign:', ' '.join(f"{r['tal']}={val2(r['tal']) or '?'}" for r in ch))
(OUT / 'replay' / 'decryption_sys2.txt').write_text('\n'.join(dec2) + '\n', encoding='utf-8')
(OUT / 'transcription_sys2.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')

k1 = load('nyckel_sys1.tsv')
print('System 1 key:', len(k1), 'signs')
dec1 = ['# Sternbach and Vellingk 1655-56, system 1: decode of each C-page passage with nyckel_sys1.tsv ([?NN] = no value)']
lines = ['# Sternbach and Vellingk 1655-56, system 1: cipher signs of the ten C pages, one passage a line (from avkodade_C_sys1.json)']
for e in json.load(open(DEP / 'avkodade_C_sys1.json', encoding='utf-8')):
    segs = e['segment'] if isinstance(e['segment'], list) else ast.literal_eval(e['segment'])
    lines.append(f"== {e['bild']}")
    dec1.append(f"== {e['bild']}")
    n = same = 0
    for s in segs:
        if s['typ'] != 'CH':
            continue
        lines.append(' '.join(s['tal']))
        mine = ''.join('' if k1.get(t) == '<NULL>' else k1.get(t, f'[?{t}]') for t in s['tal'])
        n += 1; same += mine in (s['raw'], s['text'])
        dec1.append(mine)
    print(f"{e['bild']} passages {n:2d}, signs {e['tot_ch']:3d}, decode identical to his in {same} of {n}")
(OUT / 'replay' / 'decryption_C_sys1.txt').write_text('\n'.join(dec1) + '\n', encoding='utf-8')
(OUT / 'transcription_C_sys1.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
