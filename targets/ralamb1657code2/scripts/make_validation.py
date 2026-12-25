"""validation.tsv: one cipher token and its reading per line, from transcription.txt and key.tsv."""
from common import HERE, load_key, parts
k = load_key('key.tsv')
rows = ['# model: sv-modern', '# source: transcription.txt with key.tsv'] + [f'{x}\t{k[x]}' for v in parts().values() for x in v]
(HERE / 'validation.tsv').write_bytes(('\n'.join(rows) + '\n').encode('utf-8'))
