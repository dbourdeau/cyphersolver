"""Write validation.tsv for docs/_validate.py: every group of the French passages in text order with the value
key/key_v1.tsv gives it (nulls '-', codes, numbers not in the key and doubtful groups '?'). The German run 4 of
03-0139 is left out (the model is French). Usage: python scripts/mk_validation.py (from targets/flemming1716/)"""
import csv, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / 'scripts'))
from decode import load_key, tokens
key = load_key(HERE / 'key' / ('key_v2.tsv' if '--v2' in sys.argv else 'key_v1.tsv'))
out = ['# model: fr-1600-letters', '# source: transcription/*_settled.tsv with key/%s (unedited key values)' % ('key_v2.tsv' if '--v2' in sys.argv else 'key_v1.tsv'),
       '# note: German run 4 of 03-0139 left out']
for t in sorted((HERE / 'transcription').glob('*_settled.tsv')):
    with open(t, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if t.name.startswith('03-0139') and r['run_no'] == '4':
                continue
            for k, v in tokens(r['numbers']):
                if k != 'N':
                    out.append('?\t?')
                    continue
                kind, val = key[v] if v in key else ("", None)
                out.append('%d\t%s' % (v, '-' if kind == 'null' else val if kind == 'letter' else '?'))
(HERE / ('validation_v2.tsv' if '--v2' in sys.argv else 'validation.tsv')).write_bytes(('\n'.join(out) + '\n').encode('utf-8'))
print(len(out) - 3, 'tokens')
