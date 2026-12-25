"""Apply key.json to transcription.txt; print the letters line by line and write validation.tsv.
  python decode.py          print the decode (x? damaged sign, _ lost sign, ^ above the line)
  python decode.py --tsv    also write validation.tsv (undamaged and damaged signs; lost signs as '?')"""
import json, pathlib, sys, collections
H = pathlib.Path(__file__).parent
K = json.loads((H/'key.json').read_text(encoding='utf8'))['key']
def lines():
    for l in (H/'transcription.txt').read_text(encoding='utf8').splitlines():
        if l and l[0] != '#': yield l.split('\t')
if __name__ == '__main__':
    n = collections.Counter(); pairs = []; words = 0
    for ref, t in lines():
        print(ref, ''.join(K.get(c, c) for c in t)); words += len(t.split())
        for i, c in enumerate(t):
            if c in K: n[c] += 1; pairs.append((c, K[c]))
            elif c == '_': pairs.append(('_', '?'))
    dam = sum(t.count('?') for _, t in lines()); lost = sum(t.count('_') for _, t in lines())
    print(f'# signs {sum(n.values())}, distinct {len(n)}, damaged {dam}, lost {lost}, word pieces {words}', file=sys.stderr)
    if '--tsv' in sys.argv:
        (H/'validation.tsv').write_text('# model: ar-mamluk\n# source: transcription.txt + key.json (decode.py)\n' + ''.join(f'{a}\t{b}\n' for a, b in pairs), encoding='utf8', newline='\n')
