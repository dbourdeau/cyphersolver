"""C5/C6 held-out files (verification/PROTOCOL_C5.md): the Constable's letter of 10 April 1675 (Mss/2414 ff. 183r-184r,
volume 7 images 186 R, 187 L-R), settled cipher (transcription/C0410_cipher_settled.tsv), against its translation of the
time (ff. 181r-v, images 184 R, 185 L; reader Y, transcription/raw/C0410_translation_RY.tsv), paired by monterrey1674's
scripts/letter_pair.py with this target's prep_tokens.py and prep_reference.py (the letter's own clear passages dropped
from the cipher and the matching words removed from the translation).
Run from the target folder: python3 -I scripts/build_holdout_C5.py OUTDIR"""
import json, os, subprocess, sys
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
out = subprocess.run([sys.executable, '-I', '../monterrey1674/scripts/letter_pair.py', '.', 'transcription/C0410_cipher_settled.tsv',
                      'transcription/raw/C0410_translation_RY.tsv'], check=True, capture_output=True, text=True)
sys.stderr.write(out.stderr); p = json.loads(out.stdout)
open(f'{O}/holdout_v5.txt', 'w').write(' '.join(p['tokens']) + '\n')
open(f'{O}/reference_v5.txt', 'w').write(p['plain'] + '\n')
print(len(p['tokens']), 'groups; reference', len(p['plain']), 'letters')
