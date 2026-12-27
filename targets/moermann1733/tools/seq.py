"""Print the counted numbers (nulls left out) of each page of the new copy, to check the division into words."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from copies import tokens, bare
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NULLS = {'Q', 'O', '24', '25', '26', '27', '28', '29', '39', '60', '61', '62', '63'}


def null(x):
    return x in NULLS or x.isdigit() and int(x) >= 5000


def pages(d):
    out = {}
    for f in sorted(glob.glob(d + '/*.txt')):
        t = open(f, encoding='utf-8').read()
        for part in re.split(r'(?m)^# (?=\d)', t)[1:]:
            h, _, body = part.partition('\n')
            m = re.match(r'(\d+)/(\d+)\s+([LR])', h)
            k = f'{m[1]}-{m[2]} {m[3]}'
            out[k] = [(a, x) for a, x in tokens(body)]
    return out


if __name__ == '__main__':
    for k, l in pages(sys.argv[1]).items():
        s = [x for a, x in l if a == 'C' and not null(bare(x))]
        if s:
            print('@' + k, len(s))
            if '-v' in sys.argv:
                print(' '.join(s))
