"""Decodes the group files used with key v6 (transcription/reread_2026-12-26/<letter>_prepared.tsv) by the rules of scripts/judge.py.
Output: page and line, then the value of each group; _ = sign without a value of its own, [code] = no value in the key,
[?] = lost at the binding. Repeat signs are already replaced by the group they repeat; code' = stem before a vowel sign.
Usage (from the target folder): python3 -I scripts/decode_keyv6.py [OUTPUT FOLDER/]   (default decryption/)"""
import glob, os, sys
sys.path.insert(0, 'scripts')
os.environ['KEEP_TILDE'] = '1'   # in this set a bar over the number makes another code
import judge
OUT = sys.argv[1] if len(sys.argv) > 1 else 'decryption/'
key = judge.load_key('verification/key_v6.tsv')
for p in sorted(glob.glob('transcription/reread_2026-12-26/*_prepared.tsv')):
    d = os.path.basename(p)[:-len('_prepared.tsv')]; G, _ = judge.load_groups(p); n = k = 0; L = []
    for (page, line), toks in G.items():
        out = []
        for t in toks:
            v = judge.val_of(key, t); n += 1; k += v is not None
            out.append('[?]' if t == '?' else f'[{t}]' if v is None else v or '_')
        L.append(f'{page}{line:02d}  ' + ' '.join(out))
    open(OUT + d + '_keyv6.txt', 'w', encoding='utf-8').write('\n'.join(L) + f'\n# groups {n}, with a value in key v6 {k} ({k / n:.3f})\n')
