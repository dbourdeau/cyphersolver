"""Key replay adapter for docs/_replay.py, and a direct run: `python replay.py` writes decryption_f24r.txt."""
import json, re, pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription_f24r.txt', 'reading': 'reading_f24r.md'}
LABEL = 'f24r'


def _key():
    return {k: v['value'] for k, v in json.loads((HERE / 'key.json').read_text(encoding='utf-8'))['signs'].items()}


def mechanical():
    key = _key()
    ct = (HERE / 'transcription_f24r.txt').read_text(encoding='utf-8')
    return [(LABEL, [[(c, key.get(c)) for c in w] for w in re.findall(r'[A-Z]+', ct)])]


def reading():
    text = (HERE / 'reading_f24r.md').read_text(encoding='utf-8')
    m = re.search(r'^Literal: (.*)$', text, re.M)
    return {LABEL: m.group(1)}


if __name__ == '__main__':
    ct = (HERE / 'transcription_f24r.txt').read_text(encoding='utf-8')
    pt = ct.translate(str.maketrans(_key()))
    (HERE / 'decryption_f24r.txt').write_text(pt, encoding='utf-8')
    print(pt)
