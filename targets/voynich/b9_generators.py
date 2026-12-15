"""b9_generators.py -- T9: b8's S2 (no plaintext, C7 machinery) plus an edge habit and a line-start habit.  b9_PREREG.md."""
import os, sys, math, random
_HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _HERE)
import b5_generators as g5, b7_generators as g7, b8_generators as g8

GAL = set('ktpf')


class Habit9(g8.Invented7):
    def __init__(self, seed=19, kappa=0.0, gamma=0.0, **par):
        super().__init__(seed, **par)
        self.kappa = kappa; self.gamma = gamma
        ts = os.environ.get('B9_TABLE_SEED')          # b10: one preference table for every seed
        r = random.Random(int(ts) if ts else seed * 41 + 9); al = 'abcdefghijklmnopqrstuvwxyz'
        self.A = {a: {b: r.gauss(0, 1) for b in al} for a in al}

    def habit_token(self, unit, lang, prev, first):
        rng = self.rng
        t = self.token(unit, lang)                       # C7's own draw (null, sticky or uniform form)
        forms = self.table[lang].get(unit)
        if not forms or t not in forms: return t         # a null: left as it is
        if first:
            g = [f for f in forms if f[0] in GAL]
            if g and rng.random() < self.gamma: t = rng.choice(g); self.last_h[(lang, unit)] = t
            return t
        if self.kappa > 0 and prev:
            row = self.A[prev[-1]]; w = [math.exp(self.kappa * row[f[0]]) for f in forms]
            t = rng.choices(forms, w)[0]; self.last_h[(lang, unit)] = t
        return t

    def generate(self, skel, metas):
        gens = {}; pages = []
        for pl, (hand, lang, sect) in zip(skel, metas):
            lg = 'B' if lang == 'B' else 'A'; st = g5.SECTION_BOOKS.get(sect, 'herb')
            if self.p_jump > 0 and self.rng.random() < self.p_jump:
                self.cursor[st] = self.rng.randrange(len(self.streams[st]))
            g = gens.setdefault(st, self.units(st)); lines = []
            for (n, _, ps) in pl:
                ws = []
                for i in range(n):
                    ws.append(self.habit_token(next(g), lg, ws[-1] if ws else None, i == 0))
                lines.append({'words': ws, 'para_start': ps})
            pages.append({'folio': '', 'lang': lang, 'lines': lines})
        return pages


def make_T9(seed, kappa=0.0, gamma=0.0, **par):
    skel, metas = g7._real(); return Habit9(seed, kappa=kappa, gamma=gamma, **par).generate(skel, metas)
