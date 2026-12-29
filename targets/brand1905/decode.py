"""HCPortal 1099 (issue #4962): apply key.tsv to transcription.txt, write decryption.txt, count the words of reading.md."""
from pathlib import Path
import re
H = Path(__file__).resolve().parent
rd = lambda f: (H / f).read_text(encoding='utf-8').splitlines()
K = {p[0]: p[1] for p in (l.split('\t') for l in rd('key.tsv')[1:])}
L = [l for l in rd('transcription.txt') if l[0] != '#']
signs = [s for l in L for s in l.split() if s != '.']
out = [re.sub(' +', ' ', ' '.join(''.join(K.get(s, s) for s in g.split()) for g in l.split('  '))) for l in L]
(H / 'decryption.txt').write_text('# key.tsv applied to transcription.txt, nothing corrected; spaces as on the card\n' + '\n'.join(out) + '\n', encoding='utf-8', newline='\n')
words = re.findall(r'\*\*(.+?)\*\*', '\n'.join(rd('reading.md')))[1].split()
clean = re.sub(r'[^a-zü?]', '', re.sub(r'\{.\}', '?', ' '.join(words).lower()))
print('\n'.join(out)); print(len(signs), 'signs,', len(set(signs)), 'different;', len(words), 'words,', sum('{' in x for x in words), 'open')
print('reading follows the key:', clean == re.sub(r'[^a-zü?]', '', ''.join(out)))
