"""Key systems for the work2 annealer. Each has random_key, mutate (returns an undo or None), opts, describe."""
import random

NULLC = -0.7     # cost of a figure read as a null
CODEC = -2.5     # cost of a two-figure number outside the key, read as a code (emits nothing)
X0Y0C = -0.5     # cost of an X0Y0 group read as a code
FORCED = -4.0    # a lone figure that has no reading

class Flex:
    """Delfino type: one figure may be a vowel or the null, else it starts a two-figure number.
    mode 'col': two-figure numbers under the column rule (letters non-decreasing down each units column, cyclic start).
    mode 'meister': each units column holds one vowel-headed group (a-d, e-h, i-n, o-s, t-z) on consecutive tens,
                    or nothing; numbers off the group are codes. orient 1 swaps the roles of the two figures.
    singles: allow single-figure vowels (else only the null may stand alone)."""
    def __init__(self, LMd, mode='col', null=None, singles=True):
        self.L = LMd; self.mode = mode; self.null = null; self.singles = singles
        al = LMd['alpha']; self.A = LMd['A']
        self.VOW = [al.index(c) for c in 'aeiou']
        gs = ['abcd', 'efgh', 'ilmn', 'opqrs', 'tuxz']
        self.G = [[al.index(c) for c in g] for g in gs]

    def random_key(self, rng):
        single = [-1] * 10
        if self.null is not None: single[self.null] = -2
        if self.singles:
            for d in range(10):
                if single[d] == -1 and rng.random() < 0.3: single[d] = rng.choice(self.VOW)
        k = dict(single=single, start=[rng.randrange(10) for _ in range(10)], orient=0)
        if self.mode == 'col':
            k['col'] = [sorted(rng.randrange(self.A) for _ in range(10)) for _ in range(10)]
        else:
            k['grp'] = [rng.randrange(-1, 5) for _ in range(10)]
            k['orient'] = rng.randrange(2)
        return k

    def mutate(self, k, rng):
        mv = rng.random()
        if mv < 0.15 and self.singles:
            d = rng.randrange(10)
            if k['single'][d] == -2: return None
            old = k['single'][d]; k['single'][d] = rng.choice(self.VOW + [-1, -1])
            return lambda: k['single'].__setitem__(d, old)
        if mv < 0.35:
            u = rng.randrange(10); old = k['start'][u]; k['start'][u] = rng.randrange(10)
            return lambda: k['start'].__setitem__(u, old)
        if self.mode == 'col':
            u = rng.randrange(10); p = rng.randrange(10); col = k['col'][u]; old = col[p]
            lo = col[p - 1] if p > 0 else 0; hi = col[p + 1] if p < 9 else self.A - 1
            col[p] = rng.randint(lo, hi)
            return lambda: col.__setitem__(p, old)
        if mv < 0.38:
            old = k['orient']; k['orient'] = 1 - old
            return lambda: k.__setitem__('orient', old)
        u = rng.randrange(10); old = k['grp'][u]; k['grp'][u] = rng.randrange(-1, 5)
        return lambda: k['grp'].__setitem__(u, old)

    def pair(self, k, a, b):
        if self.mode == 'col':
            return k['col'][b][(a - k['start'][b]) % 10]
        t, u = (a, b) if k['orient'] == 0 else (b, a)
        g = k['grp'][u]
        if g < 0: return -1
        p = (t - k['start'][u]) % 10
        return self.G[g][p] if p < len(self.G[g]) else -1

    def opts(self, k, ri, run):
        n = len(run); out = []
        for i in range(n):
            d = run[i]; o = []
            s = k['single'][d]
            if s == -2: o.append((1, -1, NULLC))
            elif s >= 0: o.append((1, s, 0.0))
            if i + 1 < n and k['single'][run[i + 1]] != -2 and s != -2:
                x = self.pair(k, d, run[i + 1])
                o.append((2, x, 0.0) if x >= 0 else (2, -1, CODEC))
            if not o: o.append((1, -1, FORCED))
            out.append(o)
        return out

    def describe(self, k):
        al = self.L['alpha']
        sg = ' '.join(f"{d}={'null' if s == -2 else al[s]}" for d, s in enumerate(k['single']) if s != -1)
        if self.mode == 'col':
            cols = ' '.join(f"u{u}:s{k['start'][u]}:{''.join(al[x] for x in k['col'][u])}" for u in range(10))
        else:
            cols = f"orient {k['orient']} " + ' '.join(
                f"u{u}:{'-' if k['grp'][u] < 0 else ''.join(al[x] for x in self.G[k['grp'][u]])}@{k['start'][u]}" for u in range(10))
        return f"singles[{sg}] {cols}"


class Poly:
    """Elio type polyphonic: every letter belongs to one figure; each figure 1-9 (0 too if zero_letters) holds 1-3 letters.
    0 a null (if not zero_letters). x0y0: an X0Y0 group may be read as a nomenclator code (as in alessandrino1568)."""
    def __init__(self, LMd, zero_letters=False, x0y0=False, maxlet=3):
        self.L = LMd; self.zl = zero_letters; self.x0y0 = x0y0; self.maxlet = maxlet
        self.LET = list(range(LMd['A']))
        self.FIG = list(range(0 if zero_letters else 1, 10))

    def _ok(self, owner):
        c = {d: 0 for d in self.FIG}
        for x, d in owner.items(): c[d] += 1
        return all(1 <= v <= self.maxlet for v in c.values())

    def random_key(self, rng):
        while True:
            owner = {x: rng.choice(self.FIG) for x in self.LET}
            if self._ok(owner): return owner

    def mutate(self, owner, rng):
        x = rng.choice(self.LET); old = owner[x]
        if rng.random() < 0.5:
            owner[x] = rng.choice(self.FIG); undo = lambda: owner.__setitem__(x, old)
        else:
            y = rng.choice(self.LET); oy = owner[y]; owner[x], owner[y] = oy, old
            undo = lambda: (owner.__setitem__(x, old), owner.__setitem__(y, oy))
        if not self._ok(owner): undo(); return None
        return undo

    def opts(self, owner, ri, run):
        a = {d: [] for d in range(10)}
        for x, d in owner.items(): a[d].append(x)
        n = len(run); out = []
        for i in range(n):
            d = run[i]
            if d == 0 and not self.zl: o = [(1, -1, NULLC)]
            else: o = [(1, x, 0.0) for x in a[d]]
            if self.x0y0 and i + 3 < n and run[i] != 0 and run[i + 1] == 0 and run[i + 2] != 0 and run[i + 3] == 0:
                o.append((4, -1, X0Y0C))
            out.append(o)
        return out

    def describe(self, owner):
        al = self.L['alpha']; a = {d: '' for d in self.FIG}
        for x, d in sorted(owner.items()): a[d] += al[x]
        return ' '.join(f"{d}={v}" for d, v in a.items())


class PairHom:
    """Fixed cut into pairs from the start of each run (runs given with the null already removed); each pair one
    letter, free homophonic map; an odd last figure reads as nothing."""
    def __init__(self, LMd):
        self.L = LMd; self.A = LMd['A']
    def random_key(self, rng):
        return {(a, b): rng.randrange(self.A) for a in range(10) for b in range(10)}
    def mutate(self, k, rng):
        p = (rng.randrange(10), rng.randrange(10)); old = k[p]; k[p] = rng.randrange(self.A)
        return lambda: k.__setitem__(p, old)
    def opts(self, k, ri, run):
        n = len(run); out = []
        for i in range(n):
            if i % 2: out.append([]); continue
            out.append([(2, k[(run[i], run[i + 1])], 0.0)] if i + 1 < n else [(1, -1, -1.0)])
        return out
    def describe(self, k):
        return ''
