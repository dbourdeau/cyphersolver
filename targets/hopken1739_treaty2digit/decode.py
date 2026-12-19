"""Apply key.tsv to the two transcriptions and compare with the decryption files (stdlib only; run from the repository root):
python targets/hopken1739_treaty2digit/decode.py"""
D = 'targets/hopken1739_treaty2digit/'
key = {}
for l in open(D + 'key.tsv', encoding='utf-8'):
    if l.startswith('#') or l.startswith('code'):
        continue
    c, v = l.split()
    key[int(c)] = v
for name in ('288L', '293LR'):
    tr = [l.rstrip('\n').split('\t') for l in open(D + f'transcription_{name}.txt', encoding='utf-8') if not l.startswith('#') and l.strip()]
    de = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(D + f'decryption_{name}.txt', encoding='utf-8') if not l.startswith('#') and l.strip()}
    n = ok = bad = 0
    for lab, toks in tr:
        t = [int(x) for x in toks.split()]
        got = ''.join(key.get(x, '?') for x in t)
        n += len(t)
        ok += sum(1 for x in t if x in key)
        if got != de[lab].replace(' ', ''):
            bad += 1
            print('line differs:', lab, got, de[lab])
    print(name, 'groups', n, 'with a key value', ok, 'lines that differ from the decryption file', bad)
