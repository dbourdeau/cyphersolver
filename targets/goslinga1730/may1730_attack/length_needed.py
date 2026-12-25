"""Added after the run of PROTOCOL.md (not in the protocol): does the solver work at all, and how much text would it need?
Dutch passages enciphered with random homophones for each letter, places shared out like the July table (65 letter
groups), runs of 8 groups. Usage: python3 length_needed.py NL_CORPUS.txt ./anneal"""
import sys, re, random, subprocess, collections, statistics
from concurrent.futures import ThreadPoolExecutor
corp, exe = sys.argv[1:3]; random.seed(31)
txt = re.sub('[^a-z]', '', open(corp, encoding='utf-8').read().lower().replace('v', 'u').replace('j', 'i'))
fr = collections.Counter(txt)
def job(a):
    n, H, seed = a; r = random.Random(seed); i = r.randrange(len(txt)-n); pt = txt[i:i+n]
    ids = {}; k = {c: max(1, round(H*fr[c]/len(txt))) for c in fr}
    ct = [ids.setdefault((c, r.randrange(k[c])), len(ids)) for c in pt]
    runs = [ct[j:j+8] for j in range(0, n, 8)]
    o = subprocess.run([exe, corp, '20', str(seed)], input=''.join('%d %s\n' % (len(x), ' '.join(map(str, x))) for x in runs), capture_output=True, text=True).stdout.split()[1].replace('/', '')
    return sum(x == y for x, y in zip(pt, o))/n
for H, ns in ((1, (300,)), (65, (81, 200, 400, 800, 1600))):
    for n in ns:
        with ThreadPoolExecutor(6) as ex: v = list(ex.map(job, [(n, H, s) for s in range(1, 13)]))
        print('homophones for %d places, %d letters: median accuracy %.2f (min %.2f, max %.2f), 12 passages' % (H, n, statistics.median(v), min(v), max(v)), flush=True)
