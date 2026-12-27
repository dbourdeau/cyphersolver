"""Build key-stage2.tsv, the key fixed for the No 17 test (PROTOCOL.md), from table v4 and our stage-one key.

python3 make_key.py      (standard library only; run from anywhere)

Rules (PROTOCOL.md, "The key"):
- Every value of table v4 (../../key.tsv) with status sure or probable and letters in it enters, its code written in
  our marks. Source "v4".
- Each of our 122 values (../key-stage1.tsv), its code written in v4's marks as PR #4013 matched them:
  - v4 has the code and the same value (compare_vienna.py's rule): source "both".
  - v4 has the code and another value: the verdict in ../vanhaeften-differences.tsv decides. "same word": source
    "both", v4's spelling. "ours fits": our value replaces v4's, source "ours". "v4 fits", "mark misread", "open":
    v4's value stays, source "v4", and ours is not used.
  - v4 does not have the code: our value enters, source "ours".
  - Our tilde (one value) has no v4 mark: our value enters, source "ours".
  - Values entered under a misread mark (NOTES.md, "Transcription doubts") are not used: 22+, 640: and 88:.
  - A value of ours that v4 gives for the same number under another mark counts as "both": our mark may be a
    misreading of v4's, and a hit there must not be read as ours alone.
"""
import collections, pathlib, re, unicodedata

D = pathlib.Path(__file__).resolve().parent
V4, OURS, DIFF = D.parent.parent / 'key.tsv', D.parent / 'key-stage1.tsv', D.parent / 'vanhaeften-differences.tsv'
OUT = D / 'key-stage2.tsv'


def norm(s):   # the rule of compare_vienna.py (PR #4013)
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if 'a' <= c <= 'z').replace('j', 'i').replace('v', 'u').replace('y', 'i')
    return s.replace('ii', 'i')


TO_V4 = {'#': '+', '+': '-', ':': '°', 'o': '"', 'v': ''}      # our mark -> v4's mark (PR #4013)
FROM_V4 = {b: a for a, b in TO_V4.items()}
MISREAD = {'22+', '640:', '88:'}

v4 = {}
for line in open(V4, encoding='utf-8'):
    p = line.rstrip('\n').split('\t')
    m = re.fullmatch(r'(\d+)([-"°+]?)', p[0])
    if m and len(p) > 2 and p[2] in ('sure', 'probable') and norm(p[1]):
        code = m[1] + FROM_V4[m[2]]
        assert code not in v4, code
        v4[code] = dict(v4_code=p[0], value=p[1], status=p[2])

ours = {}
for line in open(OURS, encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    g, t, c, ev = line.rstrip('\n').split('\t')
    ours[g] = dict(value=t, cls=c)

verdict = {}
for line in open(DIFF, encoding='utf-8'):
    if line.startswith('#') or line.startswith('code\t') or not line.strip():
        continue
    p = line.rstrip('\n').split('\t')
    verdict[p[0]] = p[6]

# PR #4013's classes, as a check that the matching here is the same as theirs
cls = collections.Counter()
for g, o in ours.items():
    k = v4.get(g) if g[-1] in TO_V4 else None
    cls['mark not matched' if g[-1] not in TO_V4 else 'absent' if not k else
        ('equal ' if norm(k['value']) == norm(o['value']) else 'different ') + k['status']] += 1
assert set(verdict) == {g for g, o in ours.items() if g[-1] in TO_V4 and g in v4 and norm(v4[g]['value']) != norm(o['value'])}

rows = {g: dict(value=x['value'], source='v4', v4_code=x['v4_code'], v4_value=x['value'], v4_status=x['status'], our_value='',
                our_class='', note='') for g, x in v4.items()}
for g, o in ours.items():
    r = rows.get(g)
    if r:
        r.update(our_value=o['value'], our_class=o['cls'])
    if g in MISREAD:
        if r:
            r['note'] = 'ours not used: entered under a misread mark (NOTES.md)'
        continue
    if g[-1] not in TO_V4:
        rows[g] = dict(value=o['value'], source='ours', v4_code='', v4_value='', v4_status='', our_value=o['value'],
                       our_class=o['cls'], note='our tilde has no v4 mark')
    elif not r:
        rows[g] = dict(value=o['value'], source='ours', v4_code='', v4_value='', v4_status='', our_value=o['value'],
                       our_class=o['cls'], note='not in v4')
    elif norm(r['value']) == norm(o['value']):
        r['source'] = 'both'
    elif verdict[g] == 'same word':
        r.update(source='both', note='same word, spelled or cut otherwise (vanhaeften-differences.tsv)')
    elif verdict[g] == 'ours fits':
        r.update(note=f"v4's {r['value']} not used: ours fits (vanhaeften-differences.tsv)", value=o['value'], source='ours')
    elif verdict[g] in ('v4 fits', 'mark misread', 'open'):
        r['note'] = f"ours not used: {verdict[g]} (vanhaeften-differences.tsv)"
    else:
        raise SystemExit(f'no verdict for {g}')

for g, r in rows.items():
    if r['source'] == 'ours':
        for h, x in v4.items():
            if h != g and h[:-1] == g[:-1] and norm(x['value']) == norm(r['value']):
                r.update(source='both', note=r['note'] + f"; v4 gives the same value for {h} (its {x['v4_code']}), so our mark may be that one")

src = collections.Counter(r['source'] for r in rows.values())
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('# Key fixed for the No 17 test (PROTOCOL.md), built by make_key.py from table v4 (../../key.tsv, B. Dudout) and our\n'
            '# stage-one key (../key-stage1.tsv, Team CIARA), with the verdicts of ../vanhaeften-differences.tsv. Claude Code for Team\n'
            '# CIARA, 26 Dec 2026; not checked by a person. Codes in our marks: o ring, + cross, # double cross, v, : two dots, ~ tilde.\n'
            "# source: v4 = the value is table v4's and we did not find it; ours = ours, not in v4 or preferred to v4's; both = the\n"
            "# two keys give it independently. v4_value and v4_status: table v4's own value, sure or probable. our_class: X, X- or S\n"
            '# in key-stage1.tsv. value is the one used; it differs from v4_value only where ours fits better.\n')
    f.write('code\tvalue\tsource\tv4_code\tv4_value\tv4_status\tour_value\tour_class\tnote\n')
    for g in sorted(rows, key=lambda c: (int(c[:-1]), '#+:ov~'.index(c[-1]))):
        r = rows[g]
        f.write('\t'.join([g, r['value'], r['source'], r['v4_code'], r['v4_value'], r['v4_status'], r['our_value'], r['our_class'],
                           r['note']]) + '\n')
print('PR #4013 classes of our values:', dict(sorted(cls.items())))
print('key-stage2.tsv:', len(rows), 'values;', dict(sorted(src.items())))
