"""Apply key.tsv to the transcription, sign by sign, with nothing corrected.
    python decode.py            write the decryption file(s) and validation.tsv
    python decode.py --check    exit 1 unless the filed output is what the key gives; count signs and words
Transcription format: one cipher word on each line, signs apart by spaces. Lines "# clear:" hold clear text, "# struck:"
words the writer struck out (not counted), "# join" says that the next line goes on with the same word, and "# unsure"
says that the word above does not count as read. key.tsv: sign, value, scope (* or the documents where the value holds)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
KEY = {}
for ln in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if ln.strip() and not ln.startswith('#') and not ln.startswith('sign\t'):
        s, v, scope = ln.split('\t')[:3]
        for d in scope.split(','):
            KEY[s, d.strip()] = v
RULE = 'pairs'


def value(signs, i, doc):
    s = signs[i]
    if RULE == 'pq' and s == '\u25a1q' and i + 1 < len(signs) and signs[i + 1] == '\u028c':
        return 'q'
    if RULE == 'dot' and s == '\u00b7':
        return KEY[signs[i - 1], '*']
    if RULE == 'pairs':
        return '' if i % 2 == 0 else s
    return KEY.get((s, doc), KEY.get((s, '*')))


def run(doc, path):
    out, line, pairs, signs, words, unsure, joined = [], [], [], 0, 0, [], False
    for raw in path.read_text(encoding='utf-8').splitlines():
        s = raw.strip()
        if s.startswith('# Line') or s.startswith('=='):
            if line: out.append(' '.join(line))
            line = []
            out.append(s)
        elif s.startswith('# clear:'):
            line.append('(' + s[8:].strip() + ')')
        elif s.startswith('# struck:'):
            line.append('(struck out: ' + s[9:].strip() + ')')
        elif s == '# join':
            line[-1] += '='
            joined = True
        elif s == '# unsure':
            line[-1] += '?'
            unsure.append(line[-1])
        elif s and not s.startswith('#'):
            t = s.split()
            vals = [value(t, i, doc) for i in range(len(t))]
            pairs += [(a if (a, doc) not in KEY else a + '/' + doc, b) for a, b in zip(t, vals)]
            line.append(''.join(vals).upper())
            signs += len(t)
            words += 0 if joined else 1
            joined = False
    if line: out.append(' '.join(line))
    return out, pairs, signs, words, unsure


def main():
    ok, allpairs, tot = True, [], [0, 0, 0]
    for p in sorted(HERE.glob('transcription*.txt')):
        doc = p.stem.replace('transcription', '').strip('_') or '*'
        out, pairs, signs, words, unsure = run(doc, p)
        allpairs += pairs + [('gap', '?')]
        text = '# %s with key.tsv applied by decode.py, nothing corrected. ( ) is clear text; ? marks a word not counted as read.\n' % p.name + '\n'.join(out) + '\n'
        q = HERE / p.name.replace('transcription', 'decryption')
        if '--check' in sys.argv:
            same = q.exists() and q.read_text(encoding='utf-8') == text
            ok &= same
            print('%s: %s; %d signs, %d cipher words, %d not counted as read %s' % (q.name, 'reproduces' if same else 'DIFFERS', signs, words, len(unsure), unsure))
        else:
            q.write_text(text, encoding='utf-8', newline='\n')
        for i, x in enumerate((signs, words, len(unsure))): tot[i] += x
    if '--check' in sys.argv:
        print('total: %d signs, %d cipher words, %d not counted as read' % tuple(tot))
        sys.exit(0 if ok else 1)
    (HERE / 'validation.tsv').write_text('# model: la-letters\n# source: the transcription file(s) with key.tsv\n' + ''.join('%s\t%s\n' % (a, b.lower() or '-') for a, b in allpairs), encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
