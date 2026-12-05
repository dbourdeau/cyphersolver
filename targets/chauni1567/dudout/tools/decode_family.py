# Review round 12 (5 Dec 2026), written by the maintainer's reviewer, not by the contributor.
# Applies KEY-FAMILY-v2.json mechanically to the FROZEN blind transcription (transcription/RELEVE.txt), sign by sign:
# no retouching, no re-reading. Clear passages {..} are skipped; "/" ends a cipher group; a trailing "?" is dropped;
# a sign missing from the key prints "#". Output: DECODE-FAMILY-v2.txt.
# usage: python3 -I tools/decode_family.py KEY-FAMILY-v2.json transcription/RELEVE.txt > DECODE-FAMILY-v2.txt
import json, re, sys
K = {k: v for k, v in json.load(open(sys.argv[1], encoding='utf8'))['symboles'].items()}
for line in open(sys.argv[2], encoding='utf8'):
    if line.startswith('#') or not line.strip(): continue
    tag, s = line.rstrip('\n').split('\t', 1)
    s = re.sub(r'\{[^}]*\}', ' | ', s)
    out, g = [], []
    for t in s.split():
        if t in ('|', '/'):
            if g: out.append(''.join(g)); g = []
            continue
        t = t.rstrip('?') or '?'
        g.append(K.get(t, '#'))
    if g: out.append(''.join(g))
    print(tag + '\t' + ' | '.join(out))
