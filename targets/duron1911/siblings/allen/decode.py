"""Mechanical decryption of the coded words of the three outgoing González Garza documents (transcription.txt) with the
Hernandez card (CEHM CMXV.16.1557.1 scan 16; '../../../hernandez1911/key.tsv': l-a n-e r-i s-o t-u swap both ways).
Run: python3 decode.py > decryption.txt     (standard library only; same swap as ../decode.py)
"""
from pathlib import Path

SW = dict(zip('alenirostu', 'lanerisout'))
def swap(w): return ''.join(SW.get(c, c) for c in w.lower())

print('# Hernandez swap card applied to the coded words of each document (cipher -> plain). Unedited output of the key.')
doc = None
for line in open(Path(__file__).with_name('transcription.txt'), encoding='utf-8'):
    if line.startswith('== '):
        doc = line[3:].split()[0]
        print('\n==', doc)
    elif line.startswith('coded:'):
        words = line.split()[1:]
        for w in words:
            print(f'{w}\t{swap(w)}')
        print('joined:', ' '.join(swap(w) for w in words), f'({len(words)} coded words, {sum(len(w) for w in words)} letters)')
