"""heldout7.py: score of test 6 (c531/t6/TEST_PLAN_test6.md); same scoring as heldout6.py, but the decode is the reader's cipher passages (inside ‹ ›) of a reading file; [x] dropped, [..] and {n} dropped, † ignored.
Old doc: score of test 5 (c531/TEST_PLAN_test5.md). Usage: python3 scripts/heldout6.py c531/test5_decode.txt c531/test5_interline.txt
Score = matched interline letters / interline letters by edit-distance alignment of the normalised strings; control: 200 keys with
the letter values permuted among the letter numbers, applied to the same division (c531/test5_numbers.tsv)."""
import sys, re, unicodedata, random, json, os
def norm(s):
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if not unicodedata.combining(c)).lower()
    s = re.sub(r'[^a-z]', '', s.replace('v', 'u').replace('j', 'i')).replace('h', '')
    return re.sub(r'(.)\1+', r'\1', s)
def matched(a, b):
    n, m = len(a), len(b); prev = list(range(m + 1)); M = [[0] * (m + 1) for _ in range(n + 1)]
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for j in range(m + 1): D[0][j] = j
    for i in range(1, n + 1):
        D[i][0] = i
        for j in range(1, m + 1):
            best = (D[i-1][j-1] + (0 if a[i-1] == b[j-1] else 1), M[i-1][j-1] + (a[i-1] == b[j-1]))
            for c, mm in ((D[i-1][j] + 1, M[i-1][j]), (D[i][j-1] + 1, M[i][j-1])):
                if c < best[0] or (c == best[0] and mm > best[1]): best = (c, mm)
            D[i][j], M[i][j] = best
    return M[n][m]
_t = ''.join(l for l in open(sys.argv[1]) if not l.startswith('#')).split('*Translation.*')[0]
_t = ' '.join(re.findall(r'‹(.*?)›', _t, re.S))
_t = re.sub(r'\[[^\]]*\]', '', re.sub(r'\{[^}]*\}', '', _t))
dec = norm(_t)
gl = norm(''.join(l.split(':', 1)[-1] for l in open(sys.argv[2]) if not l.startswith('#')))
real = matched(gl, dec)
print(f'interline letters {len(gl)}, decode letters {len(dec)}, matched {real} = {100 * real / max(1, len(gl)):.1f}%')
nums = os.path.join(os.path.dirname(sys.argv[1]), 'numbers.tsv')
if os.path.exists(nums):
    U = [l.rstrip('\n').split('\t') for l in open(nums) if l.strip() and not l.startswith('#')]
    letters = sorted({u[0] for u in U if u[1] and len(norm(u[1])) == 1 and u[0].isdigit() and int(u[0]) >= 4})
    vals = {u[0]: u[1] for u in U}
    random.seed(20261222); sc = []
    for _ in range(200):
        perm = letters[:]; random.shuffle(perm); mp = dict(zip(letters, [vals[p] for p in perm]))
        s = norm(''.join(mp.get(u[0], u[1]) or '' for u in U)); sc.append(100 * matched(gl, s) / max(1, len(gl)))
    print(f'control: 200 permuted keys, mean {sum(sc) / len(sc):.1f}%, best {max(sc):.1f}%')
