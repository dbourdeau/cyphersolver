"""Generate token/key pairs for the repository's post-fit validation."""

import json
import re
import sys
from itertools import groupby
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common446 import BASE, SETTLED_V2, load_words_v2


def main():
    base = Path(BASE)
    transcript = Path(SETTLED_V2)
    key = json.loads((base / 'key/key_posttest.json').read_text(encoding='utf-8'))
    gap = '[clear-gap]'
    source = transcript.read_text(encoding='utf-8').replace('{<się>/W}', '<się?>')
    marked = re.sub(r'<[^>]+>', f' {gap} ', source)

    with TemporaryDirectory() as temp:
        path = Path(temp) / transcript.name
        path.write_text(marked, encoding='utf-8')
        sequence = [sign for _, word in load_words_v2(path) for sign in word]

    words = load_words_v2()
    original = [sign for _, word in words for sign in word]
    if len(words) != 141 or len(original) != 727 or original != [s for s in sequence if s != gap]:
        raise ValueError('Cipher sign sequence differs from the published reading input')

    rows = [
        '# model: pl-1790',
        '# source: transcription/transcription_settled_v2.txt, key/key_posttest.json',
        '# note: literal post-test key values; clear runs and unknown values are gaps',
    ]
    for is_gap, run in groupby(sequence, key=lambda sign: sign == gap):
        if is_gap:
            rows.append(f'{gap}\t?')
            continue
        for sign in run:
            value = key[sign]
            rows.append(f'{sign}\t' + ('?' if '?' in value else value))

    (base / 'validation.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
