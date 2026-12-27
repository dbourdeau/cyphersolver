"""Put the settled signs and the three new values into the main files of beling/ (25 Dec 2026).

Reads the state of 12 Nov 2026 (../beling_2026-11-12/), blind_transcription.txt, corrections.tsv, shape_sort.tsv and
sample_check.tsv. Writes, in ../beling/: the six transcription files the key is applied to, transcription/changes_2026-12-25.tsv,
key/key_full.tsv, key/construction_overrides.tsv, results/build_key_full.txt; and ../validation.tsv.
Then run beling/scripts/full_decrypt.py, which is unchanged, for the decryption and the count.
Usage: python -I -B update_main.py      (standard library only; it always starts from the old files, so it can be repeated)"""
import collections, contextlib, difflib, io, sys
from pathlib import Path
H = Path(__file__).resolve().parent; OLD = H.parent / 'beling_2026-11-12'; NEW = H.parent / 'beling'
sys.path.insert(0, str(OLD / 'scripts'))
import build_key_v2 as bk
ns = {}; argv, sys.argv = sys.argv, ['compare.py', str(OLD), str(H / 'blind_transcription.txt')]
with contextlib.redirect_stdout(io.StringIO()): exec((H / 'compare.py').read_text(encoding='utf-8'), ns)
sys.argv = argv
mine, old, sign = ns['mine'], ns['theirs'], ns['sign']
read = lambda p: [r for r in p.read_text(encoding='utf-8').splitlines() if r.strip() and not r.startswith('#')]
def write(p, t):
    with open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(t)
names = lambda s: [] if s == '-' else [None if x == 'None' else x for x in s.split()]
cor = {(p[0], int(p[1]), int(p[2])): (p[5], names(p[6]), p[3]) for p in (r.split('\t') for r in read(H / 'corrections.tsv')[1:])}
# sample_check.tsv: places seen again on 25 Dec 2026; "unsure" -> marked doubtful, "other reading" -> open again (existing sign kept)
again = {(p[0], int(p[1]), int(p[2])): p[7] for p in (r.split('\t') for r in read(H / 'sample_check.tsv')[1:])}
raw = {(p[0], int(p[1])): p[2].split() for p in (r.split('\t') for r in read(H / 'blind_transcription.txt'))}
crossed = {}
for r in read(H / 'shape_sort.tsv')[1:]:
    p = r.split('\t')
    if p[6] == 'crossed': crossed[(p[2], int(p[3]), sum(sign(t) != '' for t in raw[(p[2], int(p[3]))][:int(p[4])]))] = 'yy+' if p[0] == 'P' else '6b+'
doubt = lambda t: t if '?' in t or '|' in t else t + '?'
def rename(tok, new):
    """New sign name on an existing token; its marks (^ # m: and a final ?) stay."""
    if sign(tok) == new: return tok
    pre = ''
    for q in ('m:', '#', '^'):
        if tok.startswith(q) and len(tok) > len(q): pre += q; tok = tok[len(q):]
    return pre + new + ('?' if tok.endswith('?') and '|' not in new else '')
log = []
def new_line(k, toks):
    """Tokens of one line of the main file; toks = the old tokens. Returns the new tokens and the open places without a sign."""
    live = [i for i, t in enumerate(toks) if sign(t) != '']; a, b = mine[k], old[k]; out = []; empty = []; at = 0
    assert [sign(toks[i]) for i in live] == b, k
    def upto(i):       # struck tokens keep their place
        nonlocal at
        while at < i:
            if sign(toks[at]) == '': out.append(toks[at])
            at += 1
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        prev = [toks[live[j]] for j in range(j1, j2)]
        if j1 < len(live): upto(live[j1])
        c = cor.get((*k, i1)) if tag != 'equal' and k != ('406r', 13) else None
        why = 'shape sorted'
        if c:
            v, s, _ = c; chk = again.get((*k, i1), ''); y = ['yu|y' if x == 'y' else x for x in b[j1:j2]]
            if chk == 'other reading' or v == 'open':
                seg = [doubt(rename(t, x)) if x else t for t, x in zip(prev, y)]; why = 'open'
                if not seg: empty.append((len(out), c[2]))
            elif v == 'existing': seg = [rename(t, x) if x else t for t, x in zip(prev, y)]; why = 'existing kept'
            else: seg = ['[?]' if x is None else x for x in s]; why = {'blind': 'second reading', 'other': 'third reading'}[v]
            if chk == 'unsure': seg = [doubt(t) for t in seg]; why += ', doubtful'
        elif i2 - i1 == j2 - j1: seg = [rename(t, x) if x in ('yu', 'y') and sign(t) in ('yu', 'y') else t for t, x in zip(prev, a[i1:i2])]
        else: seg = list(prev)
        if i2 - i1 == len(seg):
            seg = [t if (*k, i1 + n) not in crossed or sign(t) == crossed[(*k, i1 + n)] else rename(t, crossed[(*k, i1 + n)]) for n, t in enumerate(seg)]
        if seg != prev or why == 'open':
            if len(seg) == len(prev):
                for n, (o, s) in enumerate(zip(prev, seg)):
                    if o != s or why == 'open': log.append((k[0], k[1], len(out) + n + 1, o, s, why))
            else: log.append((k[0], k[1], len(out) + 1, ' '.join(prev) or '-', ' '.join(seg) or '-', why))
        out += seg
        if j2 > j1: at = live[j2 - 1] + 1
    upto(len(toks))
    return out, empty
FILES = dict.fromkeys(f for f, _, _ in ns["SRC"])
for f in FILES:
    rows = (OLD / f).read_text(encoding='utf-8').splitlines(); res = []; noted = False
    pages = {pg: first for g, pg, first in ns['SRC'] if g == f}
    for r in rows:
        p = r.split('\t')
        if not r.startswith('#') and len(p) >= 3:
            if not noted:
                res.append('# 25 Dec 2026 (KubaFracek with Claude): signs settled against a second blind reading; list: beling/transcription/changes_2026-12-25.tsv. New names:\n'
                           '#   yu = y with a u-shaped head, y = with a v-shaped head (yu|y = not sorted); yy+ = yy with a crossbar; 6b+ = 6b with a bar on top.\n'
                           '#   x? also marks a place still open after both readings. Notes in the last column are the first reader\'s. Old file: beling_2026-11-12/.'); noted = True
            k = (p[0].strip(), int(''.join(c for c in p[1] if c.isdigit()) or 0))
            if k in old and k[1] >= min(pages.get(k[0], 99), 13 if k == ('406r', 13) else 99) and k != ('406r', 13):
                t, empty = new_line(k, p[2].split()); p[2] = ' '.join(t)
                if empty:
                    if len(p) < 4: p.append('')
                    p[3] = '; '.join(filter(None, [p[3], *(f'[25 Dec 2026] open: a sign may stand after token {n} (second reading: {"illegible" if x == "None" else x})' for n, x in empty)]))
                r = '\t'.join(p)
        res.append(r)
    write(NEW / f, '\n'.join(res) + '\n')
write(NEW / 'transcription/changes_2026-12-25.tsv',
      '# Every token of the main cipher transcription that changed on 25 Dec 2026, and every place still open. Written by verification_kubafracek/update_main.py.\n'
      '# token = position in the new row (1-based); "-" = no sign. why: second reading / third reading = decided on the image (corrections.tsv); shape sorted = new name\n'
      '# from shape_sort.tsv; existing kept = first reading kept, sign renamed; doubtful = not confirmed in the sample of 25 Dec 2026; open = not decided, first reading kept.\n'
      'page\tline\ttoken\told\tnew\twhy\n' + ''.join('\t'.join(map(str, x)) + '\n' for x in log))
print('changes:', len(log), dict(collections.Counter(x[5] for x in log)))
# --- key: old values, three new ones, counts made again from the new files
import importlib.util
def module(root):
    s = importlib.util.spec_from_file_location('m_' + root.name.replace('-', '_'), OLD / 'scripts/build_key_v2.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); m.HERE = root; return m
new = module(NEW)
head = [r for r in (OLD / 'key/key_full.tsv').read_text(encoding='utf-8').splitlines() if r.startswith('#')]
okey = {p[1]: p for p in (r.split('\t') for r in read(OLD / 'key/key_full.tsv'))}
val = {s: (None if p[0] == '?' else '' if p[0] == 'null' else p[0]) for s, p in okey.items()}
tom = {s: p[4] for s, p in okey.items()}; tom.update({'yu': 'o', 'y': 'y', '6b+': 'n', 'yy+': '-'})
val.update({'yu': 'o', 'y': 'y', 'yy+': 'mm', '6b+': 'nn'})
data = {L: (new.tokens('r1', L) + new.tokens('r2', L), new.r1_copy(L) + new.copy_text(new.COPY_R2[L])) for L in ('406', '410')}
use = {s: v for s, v in val.items() if v is not None}
stats, readers = new.collect(data, use)
rows = ['# Maisse Cipher 2, full key. Values: scripts/build_key_v2.py --all (12 Nov 2026, Andrew Beling; rule in PREREG_round2.md step 2), plus three of 25 Dec 2026',
        '# (KubaFracek with Claude): y split into yu = o and y = y, yy+ = mm, 6b+ = nn. Counts made again from the settled transcription by verification_kubafracek/update_main.py.', head[1]]
for s in sorted(set(stats) | set(val), key=lambda x: (-sum(stats[x].values()), x)):
    c = stats.get(s, collections.Counter()); n = sum(c.values()); v = val.get(s)
    others = ', '.join(f'{k or "-"}:{m}' for k, m in c.most_common(5) if k != v)[:90]
    rows.append(f'{"?" if v is None else (v or "null")}\t{s}\t{n}\t{c[v] / n if n and v is not None else 0:.2f}\t{tom.get(s, "-")}\t{others}\t{"".join(sorted(readers.get(s, ())))}')
write(NEW / 'key/key_full.tsv', '\n'.join(rows) + '\n')
ov = (OLD / 'key/construction_overrides.tsv').read_text(encoding='utf-8').splitlines()
ov = ['6b\ta\t8 places without a bar on top: "a" 5, never "nn"; the 4 barred ones are 6b+ = nn (key_full.tsv), which is Tomokiyo\'s sign under n (25 Dec 2026)' if r.startswith('6b\t') else r for r in ov]
write(NEW / 'key/construction_overrides.tsv', '\n'.join(ov) + '\n')
# what the mechanical rule of 12 Nov 2026 gives on the new files (a check, not used)
k1 = new.load_tomokiyo(); k = dict(k1); out = []
for r in range(new.ROUNDS):
    st, _ = new.collect(data, k); nk = new.rule(st, k1); ch = sorted(s for s in set(nk) | set(k) if nk.get(s) != k.get(s))
    out.append(f'round {r + 1}: changed {len(ch)}: {ch}')
    if not ch: break
    k = nk
diff = sorted((s, k.get(s), val.get(s)) for s in set(k) | set(val) if s is not None and k.get(s) != val.get(s) and stats.get(s))
out += ['the rule of build_key_v2.py run on the settled transcription; for the new names it gives ' + ', '.join(f'{s} = {k.get(s)}' for s in ('yu', 'y', 'yy+', '6b+')),
        'other signs where it differs from key_full.tsv (sign, rule, key): ' + (str([d for d in diff if d[0] not in ('yu', 'y', 'yy+', '6b+')]))]
print('\n'.join(out)); write(NEW / 'results/build_key_full.txt', '\n'.join(out) + '\n\n' + '\n'.join(rows) + '\n')
# --- validation.tsv, same form as before
for r in ov:
    if r.strip() and not r.startswith('#'): p = r.split('\t'); val[p[0]] = p[1]
def vrows(m, L, v): return [f'{s or "[?]"}\t{"?" if v.get(s) is None else v[s] or "-"}' for s in (x[2] for x in m.tokens('r1', L) + m.tokens('r2', L))]
ovl = {s: (None if p[0] == '?' else '' if p[0] == 'null' else p[0]) for s, p in okey.items()}
for r in read(OLD / 'key/construction_overrides.tsv'): p = r.split('\t'); ovl[p[0]] = p[1]
o = module(OLD); before = vrows(o, '406', ovl) + vrows(o, '410', ovl); now = vrows(new, '406', val) + vrows(new, '410', val)
write(H.parent / 'validation.tsv', '# model: fr-1600-letters\n'
      f'# source: beling/key/key_full.tsv plus key/construction_overrides.tsv applied to the {len(now):,} signs of the settled transcription of ff. 406 and 410-411 (25 Dec 2026), round 1 then round 2 (build_key_v2.tokens); unvalued and "?" signs are unread; null = "-". The key was fitted to these same signs.\n'
      '# note: first written at the integration check of 12 Nov 2026 from the 6,238 signs of beling_2026-11-12/; written again by verification_kubafracek/update_main.py; f. 406 block then ff. 410-411 block\n' + '\n'.join(now) + '\n')
print('validation.tsv: old', len(before), 'new', len(now))
