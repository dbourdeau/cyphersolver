"""decryption.txt = transcription.txt with key.tsv applied, letter for sign, no word division. An open sign prints as [sign]."""
from common import HERE, load_key, read
k = load_key('key.tsv'); out = []
for l in read('transcription.txt').splitlines():
    lid, rest = l.split(' ', 1)
    out.append(lid + ' ' + ' | '.join(''.join(k[x] if k[x] != '?' else f'[{x}]' for x in p.split()) for p in rest.split('|')))
(HERE / 'decryption.txt').write_bytes(('\n'.join(out) + '\n').encode('utf-8'))
print(len(out), 'lines')
