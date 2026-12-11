"""Key replay adapter for docs/_replay.py, and a direct run: `python replay.py` applies key.json to
transcription.txt, writes decryption.txt and prints the counts (34 words, 83 digits, 48 clear letters)."""
import json, re, pathlib

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
LABEL = '5317'


def _key():
    return json.loads((HERE / 'key.json').read_text(encoding='utf-8'))['key']


def _ct():
    return (HERE / 'transcription.txt').read_text(encoding='utf-8')


def mechanical():
    key, words = _key(), []
    for w in re.findall(r'[A-Za-z0-9]+', _ct()):
        words.append([(c, key[c]) if c.isdigit() else (None, c.lower()) for c in w])
    return [(LABEL, words)]


def reading():
    text = (HERE / 'reading.md').read_text(encoding='utf-8')
    quote = ' '.join(l.lstrip('> ').strip() for l in text.splitlines() if l.startswith('>'))
    quote = quote.replace('[?there]', 'there').replace('[...]', '')
    return {LABEL: quote}


if __name__ == '__main__':
    ct = _ct()
    pt = ct.translate(str.maketrans(_key()))
    (HERE / 'decryption.txt').write_text(pt, encoding='utf-8')
    words = re.findall(r'[A-Za-z0-9]+', ct)
    print(pt)
    print('words', len(words), 'with a digit', sum(any(c.isdigit() for c in w) for w in words),
          'digits', sum(c.isdigit() for c in ct), 'clear letters', sum(c.isalpha() for c in ct))
