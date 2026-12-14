"""Prepare a Russian character model and integer cipher stream for the trial."""
from collections import Counter
from html.parser import HTMLParser
from math import log
from pathlib import Path
import struct
import sys

here = Path(__file__).resolve().parent
alphabet = 'абвгдежзийклмнопрстуфхцчшщъыьэюяѣі'
if len(sys.argv) != 4 or sys.argv[1] not in {'old', 'modern', 'modern-clean'}:
    sys.exit('usage: make_model.py MODE GOLIKOV_TEXT SOLOVYOV_HTML')
mode = sys.argv[1]
golikov, solovyov = map(Path, sys.argv[2:])
normal = str.maketrans('ёѳѵ', 'ефи')
if mode.startswith('modern'):
    alphabet = alphabet[:-2]
    normal = str.maketrans('ёѳѵѣі', 'ефиеи')

class PageText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
    def handle_data(self, data):
        self.parts.append(data)

page = PageText()
page.feed(solovyov.read_bytes().decode('utf-8' if mode.endswith('-clean') else 'cp1251', errors='replace'))
training = golikov.read_text(encoding='utf-8') + ' '.join(page.parts)
source = ''.join(c for c in training.lower().translate(normal) if c in alphabet)
trigrams = Counter(source[i:i+3] for i in range(len(source) - 2))
quads = Counter(source[i:i+4] for i in range(len(source) - 3))
prefix = Counter()
for trigram, count in trigrams.items():
    prefix[trigram[:2]] += count

with (here / f'model-{mode}.bin').open('wb') as out:
    pack = struct.Struct('<f').pack
    out.write(struct.pack('<I', len(alphabet)))
    for a in alphabet:
        for b in alphabet:
            for c in alphabet:
                history = a + b + c
                tail = b + c
                denom = trigrams[history] + 14
                for d in alphabet:
                    backoff = (trigrams[tail + d] + 0.6) / (prefix[tail] + 0.6 * len(alphabet))
                    out.write(pack(log((quads[history + d] + 14 * backoff) / denom)))
(here / f'alphabet-{mode}.txt').write_text(alphabet + '\n')

rows = [line.split('\t')[1] for line in (here / 'berlin-transcription.tsv').read_text().splitlines()[1:]]
cipher = ''.join(rows).replace(' ', '').replace('o', '0').replace('u', '7')
signs = ''.join(sorted(set(cipher)))
(here / 'trial-signs.txt').write_text(signs + '\n')
(here / 'trial-cipher.txt').write_text(' '.join(str(signs.index(sign)) for sign in cipher) + '\n')
print(mode, len(source), len(quads), len(cipher), len(signs))
