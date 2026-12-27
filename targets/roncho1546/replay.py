"""Adapter for docs/_replay.py: key.tsv applied letter by letter to the cipher words of transcription.txt, against the
marked reading in reading_la.md (the text between the replay markers of each passage). A unit is one cipher letter and its
value the clear letter the key gives; the cipher marks word division. Clear words of the manuscript are in {braces} in the
reading and carry no unit."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works under python -I too
import decode
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading_la.md'}
POLYPHONY = {}


def mechanical():
    """Cipher words from transcription.txt with the key's value per letter; the clear words of the manuscript, taken in
    order from the {braces} of the reading, are put between them as units None, only to anchor the alignment."""
    key = decode.load_key()
    rd = reading()
    out = []
    for lab, words in decode.passages():
        ciph = iter(words)
        seq, inclear = [], False
        for tok in rd[lab].split():
            opens, closes = tok.startswith('{'), tok.rstrip('.,;:').endswith('}')
            if opens or inclear:
                letters = [c for c in tok if c.isalpha()]
                seq.append([(None, c.lower()) for c in letters])
                inclear = not closes
                continue
            w = next(ciph)
            seq.append([(ch, decode.letter(ch, key).lower()) for ch in w])
        assert next(ciph, None) is None, lab
        out.append((lab, seq))
    return out


def reading():
    s = open(os.path.join(HERE, 'reading_la.md'), encoding='utf-8').read()
    out = {}
    for lab, _ in decode.passages():
        body = s.split('<!-- replay %s -->' % lab)[1].split('<!-- /replay -->')[0]
        out[lab] = ' '.join(body.split())
    return out
