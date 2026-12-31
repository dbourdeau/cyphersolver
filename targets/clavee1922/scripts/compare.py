"""Compare our transcription and decode with George Lasry's groups=values (his file of 30 Dec 2026,
research/ww1ciphers_lasry_2026-12-30b/records.json), unit by unit. Writes comparison.tsv.
python scripts/compare.py [letter ...]   (default: every letter in transcription.txt)
Verdicts: agree / transcription differs / key differs / his only / ours only. A row's verdict can be
overridden in verdicts.tsv (letter, our index, his index, verdict, note) after a recheck on the image."""
import json, pathlib, re, sys, difflib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from decode import runs, val, T
R = json.loads((T.parent.parent / 'research/ww1ciphers_lasry_2026-12-30b/records.json').read_text(encoding='utf-8'))
def his(q):
    slug = 'cehm-' + q.lower().replace('.', '-')
    for m in R:
        if m['title'].endswith(slug):
            return [tuple(u.replace('I', '1').split('=', 1)) if re.fullmatch(r'[0-9I]+=.*', u) else tuple(u.split('=', 1)) for u in m['fields']['Groups (unit=value, · = not read)'].split()]
    raise KeyError(q)
OV = {}
vf = T / 'verdicts.tsv'
if vf.exists():
    for l in vf.read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            f = l.split('\t'); OV[(f[0], f[1] or 'h' + f[2])] = (f[3], f[4] if len(f) > 4 else '')
import unicodedata
def norm(v): return ''.join(c for c in unicodedata.normalize('NFD', v.rstrip('*')) if unicodedata.category(c) != 'Mn')
def same(ov, hv): return norm(hv) in norm(ov).split('/')
def compare(q):
    ours = [(g, val(q, g)) for qq, r, gs in runs() if qq == q for g in gs if not g.startswith('(')]
    h = [u for u in his(q) if u[0].isdigit() or '?' in u[0]]   # his non-numeric units (&, ch) are clear on the paper
    sm = difflib.SequenceMatcher(None, [g for g, _ in ours], [g for g, _ in h], autojunk=False)
    rows = []
    def row(i, j, verdict):
        og, ov = ours[i] if i is not None else ('', '')
        hg, hv = h[j] if j is not None else ('', '')
        if verdict is None:
            verdict = 'agree' if same(ov, hv) else ('his only' if ov in ('·', '?') or ov.endswith('*') and hv != '·' and not same(ov, hv) else
                      'ours only' if hv == '·' else 'key differs')
        key = (q, str(i + 1 if i is not None else ''), str(j + 1 if j is not None else ''))
        note = ''
        k2 = (q, key[1] or 'h' + key[2])
        if k2 in OV: verdict, note = OV[k2]
        rows.append([q, key[1], key[2], og, hg, ov, hv, verdict, note])
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            for k in range(i2 - i1): row(i1 + k, j1 + k, None)
        elif op == 'replace' and i2 - i1 == j2 - j1:
            for k in range(i2 - i1):   # his "(?)" on the same figure is not a disagreement
                row(i1 + k, j1 + k, None if ours[i1 + k][0] == h[j1 + k][0].replace('(?)', '') else 'transcription differs')
        else:
            for i in range(i1, i2): row(i, None, 'transcription differs')
            for j in range(j1, j2): row(None, j, 'transcription differs')
    return rows, len(ours), len(h)
if __name__ == '__main__':
    qs = sys.argv[1:] or list(dict.fromkeys(q for q, _, _ in runs()))
    hdr = 'letter\tour_index\this_index\tour_group\this_group\tour_value\this_value\tverdict\tnote'
    f = T / 'comparison.tsv'
    old = [l for l in f.read_text(encoding='utf-8').splitlines()[1:] if l.split('\t')[0] not in qs] if f.exists() else []
    new = []
    for q in qs:
        rows, no, nh = compare(q)
        new += ['\t'.join(r) for r in rows]
        c = {}
        for r in rows: c[r[7]] = c.get(r[7], 0) + 1
        print(q, f'ours {no} units, his {nh};', c)
        for r in rows:
            if r[7] != 'agree': print('  ', r)
    f.write_text(hdr + '\n' + '\n'.join(sorted(old + new, key=lambda l: (l.split('\t')[0], int(l.split('\t')[1] or 0), int(l.split('\t')[2] or 0)))) + '\n', encoding='utf-8')
