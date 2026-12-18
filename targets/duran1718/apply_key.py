"""Apply the key of issue #2537 to the transcription of this folder (stdlib only; run from the repository root):
python targets/duran1718/apply_key.py
Prints the number of groups and types that have a value (457 of 520 groups, 120 of 176 types on 17 Dec 2026), the groups without one, the
singleton entries, the entries absent from the transcription and the occurrences of the four null codes."""
import csv, collections
D = 'targets/duran1718/'
key = {}
for l in open(D + 'key_ciphertext_only.tsv', encoding='utf-8'):
    if l.startswith('#') or l.startswith('code'):
        continue
    c, v, n, flag = l.rstrip('\n').split('\t')
    key[int(c)] = '' if v == '(empty)' else v
rows = list(csv.DictReader(open(D + 'ciphertext.tsv', encoding='utf-8'), delimiter='\t'))
cnt = collections.Counter(int(r['value']) for r in rows)
used = [v for v in cnt if v in key]
print('groups', sum(cnt.values()), 'with a value', sum(cnt[v] for v in used), 'types', len(cnt), 'with a value', len(used))
print('groups without a value', sum(c for v, c in cnt.items() if v not in key), 'types', len([v for v in cnt if v not in key]))
print('singleton entries', sum(1 for v in used if cnt[v] == 1), 'entries absent from the transcription', [v for v in key if v not in cnt])
print('null codes (n)', {v: cnt.get(v, 0) for v in key if key[v] == ''})
