"""Whole-word recount of the counted letters of condestable1675, monterrey1674 and monterrey1675 (26 Dec 2026).
scripts/judge.py takes "[?: 27] uanto" (quanto) as one hole and one strict word. Here the pieces listed in
reading/split_words_2026-12-26.tsv are one word, strict only if every piece is. Three counts are printed per letter: as judge.py
counts; with the split words joined; and with the halves of words broken at a line end joined as well (judge.py counts them
once per half). The judge, the keys, the transcriptions and the readings are not changed.
Usage (from the target folder): python3 -I scripts/count_whole_words.py [KEY for condestable1675, default verification/key_v9c.tsv; the figures of PR #4213 are for key_v9.tsv]"""
import os, subprocess, sys
KEY = sys.argv[1] if len(sys.argv) > 1 else 'verification/key_v9c.tsv'
SETS = [('condestable1675', KEY, 'transcription/%s_cipher_settled.tsv', 'reading/%s_reading_keyv9.md',
         '0913 0619 0828 1120 2409n123 2409n054 2409n144 2409n156 2414n073 2414n034 2414n089 2410n040 2411f001', {}),
        ('monterrey1674', 'verification/key_v5.tsv', 'transcription/judge/%s_merged.tsv', 'reading/judge/%s.md',
         '0509 0629 04xx 09xx_f247 undated_343R 0505', {'KEEP_TILDE': '1'}),
        ('monterrey1675', 'verification/key_v5.tsv', 'transcription/%s_cipher_settled.tsv', 'reading/%s_keyv5_reading.md',
         '0814 0703 0717', {})]
joins = {}
for l in open('reading/split_words_2026-12-26.tsv', encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) == 6 and f[2].isdigit(): joins.setdefault((f[0], f[1]), []).append((int(f[2]), int(f[3]), f[5].split(' | ')))
def count(items, js, halves):
    link = [False] * len(items)          # link[i]: item i continues item i - 1
    for a, b, _ in js:
        for i in range(a + 1, b + 1): link[i] = True
    for i in range(1, len(items) if halves else 0):
        if 'unread' not in (items[i][1], items[i - 1][1]) and (items[i - 1][2].endswith('-') or items[i][2].startswith('-')):
            link[i] = True
    words = []
    for it, k in zip(items, link):
        if k: words[-1].append(it[3] == 'strict')
        else: words.append([it[3] == 'strict'])
    return sum(map(all, words)), len(words)
print('letter | judge.py | split words joined | line-end halves joined too')
for target, key, tr, rd, letters, env in SETS:
    tot = [0] * 6
    for d in letters.split():
        out = subprocess.run([sys.executable, '-I', '-X', 'utf8', 'scripts/judge.py', key, tr % d, rd % d, '--list'], cwd=os.path.join('..', target),
                             capture_output=True, text=True, encoding='utf-8', check=True, env=dict(os.environ, **env)).stdout
        items = [l.split('\t') for l in out.splitlines()[:-1]]; js = joins.get((target, d), [])
        for a, b, pieces in js:
            if [x[2] for x in items[a:b + 1]] != pieces: sys.exit(f'{target} {d} {a}-{b}: the reading has changed, check the join')
        c = count(items, [], False) + count(items, js, False) + count(items, js, True)
        tot = [x + y for x, y in zip(tot, c)]
        print(target, d, *(f'| {c[i]}/{c[i + 1]} {c[i] / c[i + 1]:.4f}' for i in (0, 2, 4)))
    print('TOTAL', target, *(f'| {tot[i]}/{tot[i + 1]} {tot[i] / tot[i + 1]:.4f}' for i in (0, 2, 4)))
