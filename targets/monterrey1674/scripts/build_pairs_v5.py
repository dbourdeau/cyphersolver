"""Key v4 alignment input for monterrey1674 (PROTOCOL_v4.md): key_build/pairs_v4.json (the key v3 pairs) + the H3
held-out (verification/holdout_v3.txt against reference_v3.txt, breaks dropped) + 23 Sep 1674 copy 2 (reader R3,
transcription/raw/0923_266R_R3.tsv) against its clear f. 281r-v (reader H) + the 1 Sep 1674 French memorandum
(transcription/0901_cipher_settled.tsv) against its clear f. 166r-v (reader X, pivot; MEMO argument). Letter pairs by
scripts/letter_pair.py. Run from the target folder: python3 -I build_pairs_v5.py MEMO.tsv OUT.json"""
import json, subprocess, sys
P = json.load(open('key_build/pairs_v4.json'))
h = [x for x in open('verification/holdout_v3.txt').read().split() if x not in ('|', '?')]
P.append({'tokens': h, 'plain': open('verification/reference_v3.txt').read().strip()})
for c, t in (('transcription/raw/0923_266R_R3.tsv', 'transcription/raw/0923_clear_f281_H.tsv'),
             ('transcription/0901_cipher_settled.tsv', sys.argv[1])):
    out = subprocess.run([sys.executable, '-I', 'scripts/letter_pair.py', '.', c, t], check=True, capture_output=True, text=True)
    sys.stderr.write(out.stderr); P.append(json.loads(out.stdout))
json.dump(P, open(sys.argv[2], 'w'))
print([(len(p['tokens']), len(p['plain'])) for p in P])
