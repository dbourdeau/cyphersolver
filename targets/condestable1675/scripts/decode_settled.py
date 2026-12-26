"""decode_settled.py KEY.tsv SETTLED.tsv -> decode with the counting rules of scripts/judge.py: a cancelled group ~(g) is left out, #rep gives
the value of the group before it, a|b has a value only if both readings give it. '_' = blank sign, [code] = no value, [?] = lost.
Used for the decryption/*_keyv9d.txt files (26 Dec 2026)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import judge
key = judge.load_key(sys.argv[1]); G, _ = judge.load_groups(sys.argv[2]); n = k = 0
for (page, line), toks in G.items():
    out = []
    for t in toks:
        v = judge.val_of(key, t); n += 1; k += v is not None
        out.append('[?]' if t == '?' else f'[{t}]' if v is None else v or '_')
    if out: print(f'{page}{line:02d} ' + ' '.join(out))
print(f'# groups {n}, with a value {k} ({k / max(n, 1):.3f})')
