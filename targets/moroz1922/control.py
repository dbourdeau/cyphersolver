"""Control: 5,000 random orders of the 27 letters (n and n+27 keep the same letter, nulls stay), each telegram apart.
Score: mean log probability of three-letter runs, from the Russian readings of other folders of this repository.
Run from the repository root."""
import collections, math, pathlib, random, re, statistics
from decode import KEY, rows
D = pathlib.Path(__file__).resolve().parent
A = 'абвгдежзиклмнопрстуфхчшщыюя'
FOLD = str.maketrans({'ё': 'е', 'й': 'и', 'ц': 'ч', 'ъ': '', 'ь': '', 'э': 'е'})
tri = collections.Counter()
for f in sorted(D.parent.glob('*19[12]*/reading*')):
    if f.is_file() and f.parent != D and f.parent.name != 'karmen1922':
        for run in re.findall('[а-яё ,.]{40,}', f.read_text(encoding='utf-8', errors='ignore').lower()):
            s = re.sub('[^а-я]', '', run.translate(FOLD))
            tri.update(s[i:i + 3] for i in range(len(s) - 2))
N = sum(tri.values())
S = lambda x: math.log((tri[x] + 0.1) / (N + 0.1 * 27 ** 3))
random.seed(1922)
perms = [random.sample(A, 27) for _ in range(5000)]
print(N, 'runs of three letters in the model')
for lab, wit, line in rows():
    if wit != 'edition':
        continue
    runs, cur = [], []
    for g in line.split():
        if len(g) == 6 and g.isdigit():
            cur += [int(g[i:i + 2]) for i in (0, 2, 4)]
        else:
            runs.append(cur); cur = []
    runs = [[(n - 1) % 27 for n in r if 1 <= n <= 54] for r in runs + [cur]]
    sc = lambda p: statistics.mean(S(p[r[i]] + p[r[i + 1]] + p[r[i + 2]]) for r in runs for i in range(len(r) - 2))
    t = sc(A); z = [sc(p) for p in perms]; rot = sorted((sc(A[k:] + A[:k]) for k in range(27)), reverse=True)
    print(f'{lab}: {t:.3f}; random mean {statistics.mean(z):.3f}, best {max(z):.3f}, z {(t - statistics.mean(z)) / statistics.stdev(z):.1f}, '
          f'{sum(x >= t for x in z)} of 5000 as good; best of the 27 shifts: {"this one" if rot[0] == t else rot[0]}')
