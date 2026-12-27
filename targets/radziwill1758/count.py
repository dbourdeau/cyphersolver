"""count.py: check A_words.tsv and B_words.tsv against the transcriptions and key.tsv, and print the counts.
The count (rule of 26 Dec 2026): read = yes and image clear, or image 'shortlist' (two or more shapes frozen by the blind reader before decoding, of which only the one written gives a fitting word under the independent key). The image-only figure counts read = yes and image clear."""
import csv, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import decode
K = decode.key()
def groups(x):
    out = []
    with open(os.path.join(HERE, x + '_transcription.txt'), encoding='utf-8') as f:
        for line in f:
            if line.startswith('#'): continue
            tag, _, rest = line.rstrip('\n').partition(' ')
            for g in re.sub(r'<<.*?>>', '', rest).split():
                if re.fullmatch(r'\d[\d?]+', g) and not g.isdigit(): continue   # a number with an illegible figure, in the null range
                if g.isdigit() and (K.get(g) == '-' or (int(g) >= 830 and g not in K)): continue
                if out and out[-1][1].endswith('='): out[-1] = (out[-1][0], out[-1][1] + g); continue
                out.append((tag, g))
    return out
def rows(x):
    with open(os.path.join(HERE, x + '_words.tsv'), encoding='utf-8') as f:
        return [r for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t')]
bad = 0; total = [0, 0, 0]
for x in ('A', 'B'):
    R = rows(x); G = groups(x)
    if [(r['line'], r['groups']) for r in R] != G: print(x, 'words.tsv does not follow the transcription'); bad = 1
    for r in R:
        kg = decode.group(r['groups'], K).strip('[]')
        if r['groups'].isdigit() and r['groups'] not in K: kg = ''
        if kg != r['key_gives']: print(x, r['n'], 'key gives', kg, 'not', r['key_gives']); bad = 1
        if r['read'] == 'yes' and r['word'] != r['key_gives']: print(x, r['n'], 'counted read but the word differs from the key'); bad = 1
    c = len(R); y = sum(r['read'] == 'yes' and r['image'] in ('clear', 'shortlist') for r in R); s = sum(r['read'] == 'yes' and r['image'] == 'clear' for r in R)
    total = [total[0] + c, total[1] + y, total[2] + s]
    print(f'{x}: {c} cipher words; count {y} ({y/c:.3f}); image only {s} ({s/c:.3f})')
print(f'A+B: {total[0]} words; count {total[1]} ({total[1]/total[0]:.3f}); image only {total[2]} ({total[2]/total[0]:.3f})')
sys.exit(bad)
