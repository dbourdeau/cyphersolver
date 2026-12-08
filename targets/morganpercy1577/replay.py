from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'cipher.txt', 'reading': 'reading.txt'}


def mechanical():
    key = json.loads((HERE / SOURCES['key']).read_text(encoding='utf8'))
    result = []
    for number, block in enumerate((HERE / SOURCES['transcription']).read_text().strip().split('\n\n'), 1):
        signs = [(token, None if key[token] == '?' else key[token]) for token in block.split()]
        result.append((str(number), [signs]))
    return result


def reading():
    text = (HERE / SOURCES['reading']).read_text(encoding='utf8')
    return {str(n): passage.replace('&', 'and') for n, passage in enumerate(text.strip().split('\n\n'), 1)}

