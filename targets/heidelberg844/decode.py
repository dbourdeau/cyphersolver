"""python decode.py [--check]: apply key.tsv to transcription.txt."""
import pathlib
import sys

H = pathlib.Path(__file__).resolve().parent
key = dict(r.split('\t')[:2] for r in (H / 'key.tsv').read_text(encoding='utf8').splitlines()[1:])
rows = [r.split() for r in (H / 'transcription.txt').read_text(encoding='utf8').splitlines() if not r.startswith('# Cod')]
text = ' '.join(''.join(key[s.strip('()')] for s in r) for r in rows)
print(text, '|', sum(map(len, rows)), 'signs,', len(rows), 'words')
if '--check' in sys.argv:
    assert text == (H / 'decryption.txt').read_text(encoding='utf8').strip()
    print('same as decryption.txt')
