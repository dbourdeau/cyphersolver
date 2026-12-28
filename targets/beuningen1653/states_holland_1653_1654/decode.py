"""Decode the three passages of transcription.txt with the folder's table, unchanged.
    python3 decode.py [key.tsv]      (default: ../supplement_2026-12-25/key_1653_1654.tsv)
Every number is replaced by its value; nothing is corrected. DOUBT lists the words not counted as sure."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
KEY = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, '..', 'supplement_2026-12-25', 'key_1653_1654.tsv')
DOUBT = {'zeeofficiren': '65 = z rests on alphabet order, no gloss',
         'haee': 'clear 18 (e) where haer needs 48 (r)',
         'ken': 'the sentence asks for kent'}
key = {}
for ln in open(KEY, encoding='utf-8').read().splitlines()[1:]:
    a = ln.split('\t')
    key[int(a[0])] = (a[1], a[2])
docs, cur = {}, None
for ln in open(os.path.join(H, 'transcription.txt'), encoding='utf-8'):
    if ln.startswith('=='):
        cur = ln[2:].split('|')[0].strip(); docs[cur] = ''
    elif cur and re.match(r'L\d+ ', ln):
        docs[cur] += re.sub(r'<[^>]*>', '', ln.split(' ', 1)[1]).strip() + ' '
tot = sure = 0
for d, t in docs.items():
    n = s = g = 0
    print('==', d)
    for w in re.sub(r',=\s*', ',', t).split(';'):
        nums = [int(x) for x in re.findall(r'\d+', w)]
        if not nums:
            continue
        out = ''.join(key[x][0] if x in key else '?' for x in nums)
        ok = out not in DOUBT and '?' not in out and all(key[x][1] == 'gloss_direct' for x in nums)
        print(','.join(map(str, nums)), out, 'sure' if ok else 'probable: ' + DOUBT.get(out, 'value without gloss'), sep='\t')
        n += 1; s += ok; g += len(nums)
    print(f'-- {g} numbers, {s} of {n} words sure ({100*s/n:.1f}%)')
    tot += n; sure += s
print(f'All: {sure} of {tot} words sure ({100*sure/tot:.1f}%)')
