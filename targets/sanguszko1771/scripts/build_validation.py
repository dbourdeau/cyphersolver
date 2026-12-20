"""Write validation.tsv (docs/_validate.py pairs file): every sign token of transcription/R7523_settled_v2.txt in text
order with its key/key_v2.json value; carets and struck-through signs left out, first choice of {a/b}; signs with no
value (punctuation, signs seen once) are '?'. Lines are joined in order (the cipher runs on)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(HERE); sys.path.insert(0, HERE)
from align import load_cipher
key = json.load(open(os.path.join(B, 'key', 'key_v2.json')))['key']
rows = ['# model: pl-1790', '# source: transcription/R7523_settled_v2.txt, key/key_v2.json',
        '# note: literal v2 key values (post-test); punctuation and signs seen once are gaps; French asides included']
for c in load_cipher(os.path.join(B, 'transcription', 'R7523_settled_v2.txt')):
    for t in c:
        if t in ('[^]', '?'): continue
        rows.append('%s\t%s' % (t, key.get(t, '?')))
open(os.path.join(B, 'validation.tsv'), 'w', encoding='utf-8', newline='\n').write('\n'.join(rows) + '\n')
