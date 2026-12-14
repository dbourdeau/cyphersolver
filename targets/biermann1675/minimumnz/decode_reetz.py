"""decode_reetz.py <key.tsv> <transcription.txt>: apply the contributor's Reetz (Spain) working key to a
transcription of the 24 June 1675 letter. Clear words are in <angle brackets>; a trailing ? on a token marks an
uncertain glyph (printed as {value}); a token with no value is printed as [token]. Same output format as the
contributor's literal output (1675-06-24_reetz_decryption.txt)."""
import re, sys
key = {}
dups = {}
for ln in open(sys.argv[1], encoding='utf-8'):
    if ln.startswith('#') or not ln.strip():
        continue
    k, v = ln.rstrip('\n').split('\t')[:2]
    if k in key and key[k] != v:
        dups[k] = (key[k], v)
    key[k] = v
if dups:
    print('# conflicting key entries:', dups, file=sys.stderr)
tot = mapped = doubt = unk = 0
for ln in open(sys.argv[2], encoding='utf-8'):
    if ln.startswith('#') or not ln.strip():
        continue
    ref, body = ln.rstrip('\n').split('\t', 1)
    out = []
    for tok in re.findall(r'<[^>]*>|\S+', body):
        if tok.startswith('<'):
            out.append(tok)
            continue
        tot += 1
        q = tok.endswith('?')
        t = tok.rstrip('?')
        if t in key:
            if q:
                out.append('{?' + key[t] + '}'); doubt += 1
            else:
                out.append(key[t]); mapped += 1
        else:
            out.append('[' + t + ']'); unk += 1
    print(ref + '\t' + ' '.join(out))
print(f'# groups {tot}; mapped {mapped}; doubtful {doubt}; unvalued {unk}', file=sys.stderr)
