"""Own replay (not the contributor's scripts) of Viktor Kvant's Malmö deposit (Zenodo 10.5281/zenodo.25002800), for one of
the three Sperling systems. The same file sits in targets/sperling1677, sperling1678 and sperling1679 (replay/); it reads
the folder it is in.

1. Re-decodes every cipher line of the contributor's line-by-line transcription (the `CT:` lines of his system file in
   contributor_kvant/) with his key (malmo_all4_keys.json), overlaying the image-checked transcription and reading fixes
   in transcription_fixes_image_only.tsv when that file is present (contributor_kvant/ itself is left untouched), and
   compares the result with his `PT:` line. A line changed by an overlay is not compared with his PT line.
2. Counts each document by the read bar: words of his coherent reading that stand for cipher (his [bracketed] clear text
   left out), holes = words he marks ({+x} a letter supplied for a slip, [?x] a guess, [code] unread) plus words where his
   reading departs from the mechanical decode without a mark (found by aligning the two letter strings). Departures judged
   here to be spelling or nomenclator inflection only are listed in NOT_HOLES with the reason and not counted.
3. sperling1678: compares the key with Carl Bonde's table in targets/bonde1676/key.tsv (Malcolm McBratney's key v3, built
   from the 1675 chancery gloss) under the shift the contributor states. sperling1679: lists breaks in the alphabetical
   order of the syllables 48-332.

Run from the repository root: python -I targets/<folder>/replay/replay_malmo.py
"""
import re, json, difflib, pathlib, collections, csv

HERE = pathlib.Path(__file__).resolve().parent.parent
FOLDER = HERE.name
SYS = {'sperling1677': ('2a', 'sys2a_sperling_1677_78.md'), 'sperling1678': ('2b', 'sys2b_sperling_jul1678.md'),
       'sperling1679': ('3', 'sys3_sperling_1678_79.md')}[FOLDER]
C = HERE / 'contributor_kvant'
K = json.load(open(C / 'malmo_all4_keys.json', encoding='utf-8'))
if SYS[0] == '2a':
    key = dict(K['system2a_sperling_letters']); key.update(K['system2a_sperling_nom'])
elif SYS[0] == '2b':
    key = dict(K['system2b_sperling_bonde'])
else:
    kv4_path = HERE / 'key_sperling1679_v4.tsv'
    if kv4_path.exists():
        key = {}
        with open(kv4_path, encoding='utf-8') as f:
            for row in csv.DictReader(f, delimiter='\t'):
                key[row['code']] = row['value']
    else:
        key = dict(K['system3_sperling_syllabary'])
val = lambda v: v['val'] if isinstance(v, dict) else v
NOM = r'Eders Kongl\. Maj:t[sz]?|Guarnizonen|Flottan|Landskrona|Christianstad'

# Image-checked overlays (contributor_kvant/ deposit left untouched)
ct_fixes = collections.defaultdict(list)
rd_fixes = collections.defaultdict(list)
fa_path = HERE / 'transcription_fixes_v4.tsv'
if not fa_path.exists():
    fa_path = HERE / 'transcription_fixes_image_only.tsv'
if fa_path.exists():
    with open(fa_path, encoding='utf-8') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            if row['old_ct'] != row['new_ct']:
                ct_fixes[(row['doc_id'], row['folio'], row['line'])].append((row['old_ct'], row['new_ct']))
            if row['old_reading'] != row['new_reading']:
                rd_fixes[row['doc_id']].append((row['old_reading'], row['new_reading']))

# departures from the decode that are not holes (judged by reading the two strings side by side, 9 Dec 2026)
NOT_HOLES = {
    ('5665', 'winna.'): 'the writer wrote "uinne" twice (kunne uinne uinna); the word itself is in the cipher',
    ('5665', 'blifuer'): 'the departure is the t of säkerhete{+n}, already a hole',
    ('5666', 'kunskap.'): 'the second copy (00351R) repeats the passage; the reading gives it once',
    ('5871', 'Churfürstens'): 'ö written for ü, spelling',
    ('5873', 'M:tz'): 'genitive z added to the code 335 (K. M:t), inflection of a nomenclator word',
    ('5873', 'hafver'): 'the departure is the u of meh{+r}, already a hole',
    ('5873', 'alt'): 'the departure is the ö of d{+y}rt, already a hole',
    ('5873', 'hielpas;'): 'the reading drops "ut" (uthielpas) by mistake; the word is in the cipher',
    ('5873', 'svărt.'): 'typing slip in the reading for svårt; the cipher has it',
    ('5891', 'tillbaka'): 'll for l, spelling',
}


def norm(s):
    s = s.lower().replace('w', 'u').replace('v', 'u').replace('j', 'i')
    return re.sub(r'[^a-zåäöü#]', '', s)


docs, cur, mism, unkeyed = collections.OrderedDict(), None, 0, collections.Counter()
lines = open(C / SYS[1], encoding='utf-8').read().split('\n')
last, last_overlaid = None, False
for i, l in enumerate(lines):
    m = re.match(r'## Document \d+: Target #(\d+)', l)
    if m:
        cur = m.group(1); docs[cur] = {'pt': '', 'tokens': 0, 'claim': ''}
    if cur and 'Word count' in l and not docs[cur]['claim']:
        docs[cur]['claim'] = re.sub(r'[*`]', '', l.split(':', 1)[1]).strip()
    if cur and l.startswith('### Coherent Reading'):
        rd = lines[i + 1]
        for old_r, new_r in rd_fixes.get(cur, []):
            assert old_r in rd, f'File A reading fix not found in #{cur}: {old_r!r}'
            rd = rd.replace(old_r, new_r, 1)
        docs[cur]['rd'] = rd
    m = re.match(r'(\S+) (L\d+) \| CT: `(.*)`', l)
    if m:
        folio, lineno, ct_str = m.group(1), m.group(2), m.group(3)
        toks = [t for t in re.split(r'[\s.]+', re.sub(r'\[[^\]]*\]', ' ', ct_str)) if t]
        last_overlaid = (SYS[0] == '3' and (HERE / 'key_sperling1679_v4.tsv').exists())
        for old_c, new_c in ct_fixes.get((cur, folio, lineno), []):
            idx = len(toks) - 1 - toks[::-1].index(old_c)
            toks[idx:idx + 1] = [x for x in new_c.split('.') if x]
            last_overlaid = True
        out = []
        for t in toks:
            docs[cur]['tokens'] += 1
            if t in key:
                v = val(key[t]); out.append('#' if len(v) > 4 and v[0].isupper() else ('och' if t in ('1', 'I') else v))
            elif t == 'I':
                out.append('och')
            else:
                unkeyed[t] += 1; out.append('')
        last = ''.join(out)
    m = re.match(r'(\S+) (L\d+) \| PT: (.*)', l)
    if m:
        p = re.sub(r'\[PLAIN:[^\]]*\]|\[SYM:[^\]]*\]|\[CUT:[^\]]*\]', '', m.group(3))
        p = re.sub(r'\[(' + NOM + r')\]', '#', p).replace('[och]', 'och')
        p = re.sub(r'\{[A-Z]\}|·', '', p).replace(' ', '')
        if not last_overlaid and norm(p) != norm(last):
            mism += 1; print('  decode differs:', cur, m.group(1), m.group(2), p, '|', last)
        docs[cur]['pt'] += (last if last_overlaid else p)
print(f'{FOLDER}: system {SYS[0]}, {sum(d["tokens"] for d in docs.values())} cipher tokens in {len(docs)} documents; '
      f'lines whose decode differs from his PT line (unoverlaid): {mism}; tokens with no key value (nulls, stray letters, unread codes): '
      f'{sum(unkeyed.values())} {dict(unkeyed)}')
if fa_path.exists():
    print(f'  overlays applied: {sum(len(v) for v in ct_fixes.values())} transcription fixes, {sum(len(v) for v in rd_fixes.values())} reading fixes '
          f'({fa_path.name}; key: {"key_sperling1679_v4.tsv" if (HERE / "key_sperling1679_v4.tsv").exists() else "malmo_all4_keys.json"})')

tot_w = tot_h = 0
for d, v in docs.items():
    rd = v['rd'].replace('Margin:', '')
    rd = re.sub(r'\[\?(Landskrona|Christianstad)\]', '[?#]', rd)
    rd = re.sub(r'Eders Kongl\. Maj:t[sz]?', 'EKM', rd)
    rd = re.sub(r'\[(\d+)\]', r'[?\1]', rd)                      # an unread code, e.g. [189]
    words = [w for w in re.sub(r'\[(?!\?)[^\]]*\]', ' ', rd).split() if re.search(r'\w|#', w)]
    marked = {i for i, w in enumerate(words) if re.search(r'\{|\[\?', w)}

    def wn(w):
        w = re.sub(r'\{\+[^}]*\}', '', w).replace('[?#]', '#').replace('EKM', '#')
        w = re.sub(r'^\[\?\d+\]', '', w)
        w = re.sub(r'^(Guarnizonen|Flottan)', '#', w)
        return norm(w)
    nw = [wn(w) for w in words]
    pos = [i for i, w in enumerate(nw) for _ in w]
    a, b = norm(v['pt']), ''.join(nw)
    bad = set()
    for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if t == 'equal': continue
        bad.update(pos[j1:j2] if j2 > j1 else [pos[min(j1, len(pos) - 1)]])
    unmarked = sorted(i for i in bad - marked if (d, words[i]) not in NOT_HOLES)
    excused = sorted(i for i in bad - marked if (d, words[i]) in NOT_HOLES)
    holes = marked | set(unmarked)
    n = len(words); tot_w += n; tot_h += len(holes)
    print(f'\n#{d}: {n} cipher words, {len(holes)} holes, read {n - len(holes)} = {100 * (n - len(holes)) / n:.1f}%'
          f'   (his count: {v["claim"]})')
    print('   marked by him:', [words[i] for i in sorted(marked)])
    print('   departures from the decode he did not mark (counted as holes):', [words[i] for i in unmarked])
    print('   departures not counted:', [(words[i], NOT_HOLES[(d, words[i])]) for i in excused])
print(f'\n{FOLDER} total: {tot_w} cipher words, {tot_h} holes, read {tot_w - tot_h} = {100 * (tot_w - tot_h) / tot_w:.1f}%')

if SYS[0] == '2b':
    b = {}
    for l in open(HERE.parent / 'bonde1676' / 'key.tsv', encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if not l.startswith('#') and len(p) > 1 and p[0].isdigit(): b[int(p[0])] = p[1]
    sh = lambda n: n + 13 if 6 <= n <= 98 else n + 12 if 99 <= n <= 118 else n + 11 if 120 <= n <= 156 else None
    f = lambda x: x.replace('w', 'v').replace('j', 'i')
    pairs = [(int(k), v, sh(int(k)), b[sh(int(k))]) for k, v in key.items() if sh(int(k)) in b]
    same = [p for p in pairs if f(p[1]) == f(p[3])]
    print(f'\nBonde comparison (bonde1676/key.tsv, shift -13 for 6-98, -12 for 99-118, -11 for 120-156): {len(pairs)} values '
          f'compared, {len(same)} the same; different: {[(p[0], p[1], p[2], p[3]) for p in pairs if p not in same]}')
if SYS[0] == '3':
    A = 'abcdefghijklmnopqrstuvwxyzåäöü'
    ks = lambda s: [A.index(c) if c in A else 99 for c in s]
    items = sorted((int(k), val(v)) for k, v in key.items() if 48 <= int(k) <= 332)
    br = [(a, x, b2, y) for (a, x), (b2, y) in zip(items, items[1:]) if ks(y) < ks(x)]
    print(f'\nSyllables 48-332: {len(items)} values, {len(br)} breaks in alphabetical order: {br}')
