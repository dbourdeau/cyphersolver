"""Count the words of the three readings. [x] = put right from the draft, not counted as read. {x} = rests on a doubtful sign: counted
as read, but left out of the count from the image alone. Usage: python count.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
T = [0, 0, 0]
for y in ('1693', '1700', '1703'):
    w = [x for x in (H / f'reading_{y}.md').read_text(encoding='utf8').strip().splitlines()[-1].split()]
    fix = sum('[' in x for x in w); dou = sum('{' in x and '[' not in x for x in w); n = len(w)
    print('%s: words %d, read %d (%.3f), from the image alone %d (%.3f), put right from the draft %d' % (y, n, n - fix, 1 - fix / n, n - fix - dou, 1 - (fix + dou) / n, fix))
    T = [T[0] + n, T[1] + fix, T[2] + dou]
print('all: words %d, read %d (%.3f), from the image alone %d (%.3f)' % (T[0], T[0] - T[1], 1 - T[1] / T[0], T[0] - T[1] - T[2], 1 - (T[1] + T[2]) / T[0]))
