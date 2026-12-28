"""Neighbour-pair check of PROTOCOL_A1_test.md (held-out check for a letter without clear copy).
  python3 code/a1_check.py KEY CIPHER [extra clear files ...]
Reference text (EXCLUDE=B3_clear.txt leaves a clear copy out, for plants): transcripts/B2_clear.txt, transcripts/B3_clear.txt, extra files given, and the machine text of
1.01.02 inv. 12103 and 11785 (local read-only SQLite; inv. 11787 is never read)."""
import sys, os, random, sqlite3, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from a2_test import read_key, read_cipher, alternatives, norm
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = 'file:/Volumes/SSK%20SSD/Historical_Ciphers_downloads_2026-12-23/states_general_1.01.02/pages.sqlite?mode=ro'

def reference(extra):
    texts = [open(H + '/transcripts/' + f, encoding='utf8').read() for f in ('B2_clear.txt', 'B3_clear.txt') if f not in os.environ.get('EXCLUDE', '')]
    texts += [open(f, encoding='utf8').read() for f in extra]
    c = sqlite3.connect(DB, uri=True)
    for inv, t in c.execute("select inv, text from p where (inv=12103 or inv='12103' or inv=11785 or inv='11785') and inv!=11787 and inv!='11787'"):
        texts.append(t)
    pairs = set()
    for t in texts:
        w = [norm(x) for x in re.sub(r'[^\w\s]', ' ', t).split()]; w = [x for x in w if x]
        pairs.update(zip(w, w[1:]))
    return pairs

def counted(x, K):
    return x in K and not (x[0] == 'n' and int(x[1:]) <= 240 and len(K[x].strip()) == 1)

def score(seq, V, pairs):
    """seq: list of groups; V: key dict. Pair = neighbouring groups both counted."""
    tot = hit = 0
    for a, b in zip(seq, seq[1:]):
        if a in V and b in V:
            wa = alternatives(V[a]); wb = alternatives(V[b])
            if not wa or not wb: continue
            tot += 1
            if any((x[-1], y[0]) in pairs for x in wa for y in wb): hit += 1
    return hit, tot

if __name__ == '__main__':
    K = read_key(sys.argv[1]); g = read_cipher(sys.argv[2]); pairs = reference(sys.argv[3:])
    V = {x: K[x] for x in set(g) if counted(x, K)}
    s, n = score(g, V, pairs)
    types = sorted(V); rnd = random.Random(17551019); cs = []
    for _ in range(1000):
        v = [V[x] for x in types]; rnd.shuffle(v); cs.append(score(g, dict(zip(types, v)), pairs)[0])
    cs.sort()
    print(f'{os.path.basename(sys.argv[2])} with {os.path.basename(sys.argv[1])}: reference pairs {len(pairs)}; pairs {n}, found in reference {s} = {100*s/max(n,1):.1f}%; '
          f'controls mean {100*sum(cs)/1000/max(n,1):.1f}%, max {100*cs[-1]/max(n,1):.1f}%; ' + ('PASS (above every control)' if s > cs[-1] else 'FAIL'))
