"""Run the two earlier Paris systems on synthetic dispatches and on the July rows."""
from collections import defaultdict
from difflib import SequenceMatcher
import random
import re
import sys

from solve import HERE, first, source, lm

sys.path.insert(0, str(HERE.parents[1] / 'morosini1588'))
import decrypt as morosini


def example(size, codes):
    """Encode from R18 up to the requested digit count, recording skips."""
    text = (HERE.parents[1]/'morosini1588/texts/R18_reading.md').read_text()
    text = text.split('## Reading\n')[1].split('\n##')[0]
    plain = lm.norm(re.sub(r'\[.*?\]', '', text), 'early', False)
    enc = defaultdict(list)
    for code, values in codes.items():
        for value, penalty in values:
            if penalty == 0:
                enc[value].append(code)
    rng = random.Random(881)
    # Only the reconstructed syllables available in F22b can be enciphered.
    # Preserve every encodable run, skipping unsupported characters.
    digits = ''
    expected = ''
    skipped = 0
    while len(digits) < size:
        assert plain
        for length in range(7, 0, -1):
            word = plain[:length]
            choices = [c for c in enc.get(word, []) if len(c)+len(digits) <= size]
            if choices:
                digits += rng.choice(choices)
                expected += word
                plain = plain[len(word):]
                break
        else:
            plain = plain[1:]
            skipped += 1
    return digits, expected, skipped


def main():
    for record in (5618, 5620):
        raw = ''.join(first(x) for _, row in source(record) for x in row)
        for label, codes in [('Meister 40', morosini.CODES), ('Lasry F22b', morosini.CODES_B)]:
            opts = dict(codes=codes, nulls=label == 'Meister 40', beam=25)
            digits, expected, skipped = example(len(raw.replace('?', '')), codes)
            out, score = morosini.decode(list(digits), **opts)
            similarity = SequenceMatcher(None, expected, out, autojunk=False).ratio()
            print(record, label, len(digits), 'control digits,', skipped, 'plaintext chars skipped,',
                  f'similarity {similarity:.3f}, score {score:.3f}', out[:70])
            for q in (['9', ''] if 'q' in raw else ['9']):
                # Split at the two omissions so no candidate spans lost material.
                results = [morosini.decode(list(run), **opts)
                           for run in raw.replace('q', q).split('?')]
                print(' q =', q or 'skip', 'scores by run',
                      [round(s, 3) for _, s in results], results[0][0][:100])


if __name__ == '__main__':
    main()
