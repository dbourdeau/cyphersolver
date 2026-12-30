"""Count the cipher words of kassel1585 twice: by the key alone, and with the readings written above them at the time.
    python count_glosses.py      print the two counts and the open words
The rule is in README.md. It reads ../../transcription.txt and ../../key.tsv and changes nothing."""
import sys
from pathlib import Path
T = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
KEY = dict(l.split('\t')[:2] for l in (T / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l.strip())
KNOWN = {'colofonie'}  # readings above open words that are a known word: NOTES.md calls this one certain, the others unexplained
place, total, strict, withgloss, literal = '', 0, 0, 0, 0
for l in (T / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('# @'):
        place = l[3:].strip()
    elif l.strip() and not l.startswith('#'):
        w, g, *q = l.split('\t')
        signs = w.split()
        out = ''.join(KEY.get(s, '[?]') for s in signs)
        gloss = '' if g == 'no gloss' else g.replace('gloss = ', '')
        total += 1
        if not q and '[?]' not in out and (not gloss or gloss.replace('v', 'u') == out):
            strict += 1; withgloss += 1; literal += 1
            continue
        letters = len(gloss.replace(' ', ''))
        ok = gloss in KNOWN and letters == len(signs)
        withgloss += ok; literal += bool(gloss)
        print(place, out, f'{len(signs)} signs', gloss or '(nothing above)', f'{letters} letters', 'counts' if ok else 'open', sep='\t')
for name, n in (('key alone', strict), ('with colofonie above it (blind reading of the scan: colofanie)', withgloss), ('every reading above, for information', literal)):
    print(f'{name}: {n} of {total} ({100 * n / total:.1f}%)')
