"""Held-out measure for the frozen Sartine-La Vallee key (see PREREG_heldout.md).
Usage: python3 -I heldout_measure.py key.tsv test_cipher_tokens.txt test_reference.txt [label]
key.tsv: group<TAB>value  ('0' or empty = null).  test_cipher_tokens.txt: groups separated by whitespace.
test_reference.txt: plain text; [..] spans removed before scoring."""
import sys, re, random, difflib, unicodedata
def norm(s):
    s = re.sub(r'\[\.\.\]', '', s)
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z?]', '', s.lower().replace('&', 'et'))
def decode(key, toks):
    out = []
    for g in toks:
        if g in key: out.append(key[g])
        else: out.append('?')
    return ''.join(out)
def score(dec, ref):
    sm = difflib.SequenceMatcher(a=ref, b=dec, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) / len(ref)
key = {}
for line in open(sys.argv[1], encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    g, _, v = line.rstrip('\n').partition('\t'); key[g] = '' if v in ('0', '') else norm(v)
toks = open(sys.argv[2]).read().split()
ref = norm(re.sub(r'^#.*$', '', open(sys.argv[3], encoding='utf-8').read(), flags=re.M))
dec = decode(key, toks)
S = score(dec, ref)
cov = sum(1 for g in toks if g in key) / len(toks)
rng = random.Random(1775); groups = list(key); vals = [key[g] for g in groups]; nulls = []
for _ in range(1000):
    rng.shuffle(vals); k2 = dict(zip(groups, vals)); nulls.append(score(decode(k2, toks), ref))
nulls.sort()
lab = sys.argv[4] if len(sys.argv) > 4 else ''
print(f'{lab} tokens {len(toks)} coverage {cov:.3f} S {S:.4f} null max {nulls[-1]:.4f} null 99% {nulls[989]:.4f} null mean {sum(nulls)/1000:.4f} PASS {S >= 0.70 and S > nulls[-1]}')
print('decode:', dec)
