"""Lay the values of this round over key v5 (unchanged) and run the enlarged table over every Code No. 16 text of the target.

Run from targets/pinckney1793:   python3 beling/round_2026-12-22_lear1808/decode_enlarged.py
Table = key v5 + local_values.tsv (14 Nov) + local_values_1138.tsv (3 Dec) + code16_values_1808.tsv (this round; its "replaces"
values go over v5's). Writes in this folder: decode_1808.tsv (the four passages, group by group), changes.tsv (every place where the
enlarged table gives something other than v5 plus the older local values), coverage.tsv (groups with a value, before and after). Writes also ct/<id>.txt for the four passages of 1808-09 and texts/<id>_decryption.txt
for all six of Lear's passages of 1807-09 (for the two of 1807 it replaces the output of the script of 14 Nov, which knew fewer values).
A group with a doubtful or lost digit (? * _) gets no value. A mark after a group (+ ++ ^) is dropped before the lookup.
"""
import csv, hashlib, re
from pathlib import Path

R = Path(__file__).resolve().parent
T = R.parents[1]
V5 = T / 'beling/round_2026-11-11/code16_key_v5.tsv'
assert hashlib.sha256(V5.read_bytes()).hexdigest().startswith('17e3a2ef'), 'key v5 has changed'


def rd(p):
    return list(csv.DictReader([l for l in open(p, encoding='utf-8') if not l.startswith('#')], delimiter='\t'))


v5 = {r['group']: r['value'] for r in rd(V5)}
old = dict(v5)
for f in ('beling/round_2026-11-14_lear1807/local_values.tsv', 'local_values_1138.tsv'):
    for r in rd(T / f):
        if r['group'].isdigit() and r['group'] != '489': old[r['group']] = r['value']     # 489 was held as doubtful
new = dict(old)
for r in rd(R / 'code16_values_1808.tsv'):
    assert r['replaces'] == (v5.get(r['group']) or '-'), r
    new[r['group']] = r['value']


def look(tab, g):
    return None if re.search(r'[?*_]', g) else tab.get(re.sub(r'\D', '', g))


docs = []                                     # (document, [(place, group, gloss)])
for r in rd(R / 'passages.tsv'):
    docs.append((r['id'], [('', g, '') for g in r['groups'].split()]))
for name in ('lear_18071108', 'lear_18071231'):
    q = []
    for l in open(T / f'ct/{name}.txt', encoding='utf-8'):
        if re.match(r'P\d ', l): q += [(l[:2], g, '') for g in l[2:].split()]
    docs.append((name, q))
W = T / 'beling/witnesses'
for name, f, gk, wk, lk in (
        ('pinckney_179508', 'pinckney_1795_madrid/spans.tsv', 'groups', 'interlinear', ('frame', 'line')),
        ('pinckney_179510', 'pinckney_1795_oct-dec/spans.tsv', 'groups', 'interlinear', ('frame', 'page', 'line')),
        ('eaton_18010525', 'eaton_1801-05-25/spans.tsv', 'groups', 'interlinear', ('line',)),
        ('eaton_18021009', 'tunis_1802-09-08_enclosure/tunis_word_spans.tsv', 'groups', 'word', ('section',)),
        ('eaton_18021009', 'tunis_1802-09-08_enclosure/tunis_postscript_spans_v2.tsv', 'groups', 'word', ()),
        ('lear_181301', 'lear_1813-01/lear1813_spans.tsv', 'groups', 'interlinear', ('line',))):
    q = []
    for r in rd(W / f):
        place = ' '.join(r.get(k) or '' for k in lk) or 'postscript'
        for i, g in enumerate(re.findall(r'[\d?*_]+[+^]*', r[gk] or '')):
            if re.search(r'\d', g): q.append((place, g, (r[wk] or '') if i == 0 else '"'))
    docs.append((name, q))
q = []
for l in open(T / 'ct/eaton_18021022.txt', encoding='utf-8'):
    m = re.match(r'(L\d+)( A)?: (.*)', l)      # transcription A where the two differ
    if m: q += [(m[1], g, '') for g in re.findall(r'[\d?*]+', m[3]) if re.search(r'\d', g)]
docs.append(('eaton_18021022', q))
fix = {(r['frame'], r['line'], r['n']): r['new'] for r in rd(R / 'm30_image_corrections.tsv')}
m30, n, last = {}, 0, None
for r in rd(T / 'transcription/pinckney_m30.tsv'):
    n = n + 1 if (r['frame'], r['line']) == last else 1; last = (r['frame'], r['line'])
    g = fix.get((r['frame'], r['line'], str(n)), r['group'])
    for x in g.split(): m30.setdefault(r['frame'], []).append((r['line'], x, r['interlinear_word'] or ''))
docs += [(f'M30 frame {f}', m30[f]) for f in sorted(m30)]

ch, cov = [], []
for name, q in docs:
    a = b = 0
    for i, (place, g, gl) in enumerate(q):
        o, w = look(old, g), look(new, g)
        a += o is not None; b += w is not None
        if o == w: continue
        ctx = lambda tab: ' '.join(('>' if j == i else '') + (look(tab, q[j][1]) or f'[{q[j][1]}]') for j in range(max(0, i - 3), min(len(q), i + 4)))
        k = i
        while k > 0 and q[k][2] == '"': k -= 1
        ch.append((name, place, g, o or '-', w, q[k][2], ctx(old), ctx(new)))
    cov.append((name, len(q), sum(look(v5, g) is not None for _, g, _ in q), a, b))


def out(name, head, rows):
    with open(R / name, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(head) + '\n'); f.writelines('\t'.join(map(str, r)) + '\n' for r in rows)


out('changes.tsv', ('document', 'place', 'group', 'old', 'new', 'word_of_the_time', 'old_context', 'new_context'), ch)
out('coverage.tsv', ('document', 'groups', 'v5', 'v5_and_older_local', 'enlarged'), cov)
out('decode_1808.tsv', ('document', 'n', 'group', 'v5', 'enlarged'),
    [(name, i, g, look(v5, g) or '', look(new, g) or '') for name, q in docs[:4] for i, (_, g, _) in enumerate(q, 1)])
PASS = {r['id']: r for r in rd(R / 'passages.tsv')}
WHO = {'lear_18080309': ('Algiers, 9 March 1808', 'James Madison'), 'lear_18080526': ('Algiers, 26 May 1808', 'James Madison'),
       'lear_18080812': ('Algiers, 12 August 1808', 'James Madison'), 'lear_18090312': ('Algiers, 12 March 1809', 'the Secretary of State'),
       'lear_18071108': ('Algiers, 8 November 1807', 'James Madison'), 'lear_18071231': ('Algiers, 31 December 1807', 'James Madison')}
for name, q in docs[:6]:
    date, to = WHO[name]
    if name in PASS:
        (T / f'ct/{name}.txt').write_text(f'# Tobias Lear to {to}, {date} (Code No. 16): code groups of the one coded passage, as settled from the readings\n'
            f'# described in beling/round_2026-12-22_lear1808/README.md. Clear text is left out. Source: NARA {PASS[name]["frames"]}.\n'
            f'P1 {PASS[name]["groups"]}\n', encoding='utf-8', newline='\n')
    lines = {}
    for place, g, _ in q:
        w = look(new, g); k = re.sub(r'\D', '', g)
        same = v5.get(k) == w
        if w and '^' in g: w += w[-1]                # the caret doubles the last letter
        lines.setdefault(place or 'P1', []).append(f'{g}=' + ('?' if w is None else w if same else f'<{w}>'))
    (T / f'texts/{name}_decryption.txt').write_text(f'# Tobias Lear to {to}, {date} (Code No. 16), group=value: the unedited output of the table.\n'
        '# group=value from key v5 (beling/round_2026-11-11/code16_key_v5.tsv, unaltered); group=<value> from the local value files\n'
        '# (beling/round_2026-11-14_lear1807/local_values.tsv, local_values_1138.tsv, beling/round_2026-12-22_lear1808/code16_values_1808.tsv);\n'
        '# group=? no value. Built by beling/round_2026-12-22_lear1808/decode_enlarged.py.\n'
        + ''.join(f'{k} ' + ' '.join(v) + '\n' for k, v in lines.items()), encoding='utf-8', newline='\n')
for c in cov: print('%-22s groups %4d  v5 %4d  +older local %4d  enlarged %4d' % c)
print(len(ch), 'changed places')
