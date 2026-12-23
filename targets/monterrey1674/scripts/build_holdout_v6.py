"""H6 held-out files (verification/PROTOCOL_v6.md): the 23 Sep 1674 letter, copy 2 (f. 262r-v, reader R3,
transcription/raw/0923_266R_R3.tsv) against its clear f. 281r-v as settled (transcription/settling/0923_clear_f281_settled.tsv)
from line 284R4 to the end, paired by scripts/letter_pair.py (the cipher's own clear passages dropped, the matching
words removed from the clear). Run from the target folder: python3 -I scripts/build_holdout_v6.py OUTDIR"""
import json, os, subprocess, sys
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
src = [l for l in open('transcription/settling/0923_clear_f281_settled.tsv', encoding='utf-8') if l.count('\t') >= 3]
body = [l for l in src if not (l.startswith('284\tR\t') and int(l.split('\t')[2]) <= 3)]
assert len(src) - len(body) == 3
open(f'{O}/reference_source_v6.tsv', 'w', encoding='utf-8').write(''.join(body))
out = subprocess.run([sys.executable, '-I', 'scripts/letter_pair.py', '.', 'transcription/raw/0923_266R_R3.tsv', f'{O}/reference_source_v6.tsv'],
                     check=True, capture_output=True, text=True)
sys.stderr.write(out.stderr); p = json.loads(out.stdout)
open(f'{O}/holdout_v6.txt', 'w').write(' '.join(p['tokens']) + '\n')
open(f'{O}/reference_v6.txt', 'w').write(p['plain'] + '\n')
print(len(p['tokens']), 'groups; reference', len(p['plain']), 'letters')
