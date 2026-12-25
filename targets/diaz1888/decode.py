"""Apply key.tsv to transcription.txt and repeat the shift test.   python decode.py [--check]"""
import csv, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent
rows = lambda p: list(csv.DictReader([l for l in p.read_text(encoding='utf-8').splitlines() if not l.startswith('#')], delimiter='\t'))
key = {r['code']: r['word'] for r in rows(H / 'key.tsv')}
body = '\n'.join(l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
head, text = body.split('No obstante', 1)
text = 'No obstante' + text.replace('61\n12.', '\n6112.').replace('24\n54.', '\n2454.').replace('?', '')  # broken over two lines
nums = re.findall(r'\b\d{3,4}\b', text)
out = '# key.tsv applied by decode.py; nothing corrected. cs and q\'s q\'s = verb and plural marks.\n' + re.sub(r'\b\d{3,4}\b', lambda m: '⟦%s⟧' % key.get(m[0], '?'), text) + '\n'
p = H / 'decryption.txt'
if '--check' in sys.argv:
    print('same' if p.read_text(encoding='utf-8') == out else 'DIFFERENT')
else:
    p.write_text(out, encoding='utf-8', newline='\n')
table = {r['code'] for r in rows(H.parent / 'diaz1886' / 'KEY_FROZEN.tsv')}
hits = sorted(((sum(str(int(n) - s) in table for n in nums), s) for s in range(-2000, 2001)), reverse=True)
print(len(nums), 'numbers; best shifts (numbers that meet the 1886 table, shift):', hits[:3])
