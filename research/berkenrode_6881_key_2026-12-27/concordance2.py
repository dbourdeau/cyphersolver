"""Second concordance rule. Written and hashed after the first rule had been applied to 2 Oct 1755 (0.805, pass)
and 27 July 1755 (0.698 against 0.75, fail), and before any further letter of inv. 6881 was transcribed.
It is used only for letters transcribed after it. The two results of the first rule stand as they are:
27 July 1755 failed and gives no value to the key.

What changed, and why: in 27 July the misses were mostly groups used as syllables (ge-, on-, in-strueert) and
endings, which the first rule counted as wrong.
- Struck-figure affixes (values ge, be, ont, kon, zig, lijk of the s series) are not tested.
- PASS for a letter: at least 30 tested groups, agreement >= 0.65, and agreement >= best of 1,000 controls + 0.30.
Everything else (alignment, spelling, window, controls, seed) is as in concordance.py.

Rule for taking a value (word groups only; unmarked 1-240 never):
 V1 the group stands between groups whose values are known and agree with the copy, or between other groups placed
    with certainty, so that one word (or fixed phrase) of the copy is left for it, OR the same group stands for the
    same word in two or more places;
 V2 in the series n, 1, 2, 3, b, t, c, v below the number words, the value fits the alphabetical order of its
    neighbours in the key (nearest known value on each side), small local disorder of near-equal words allowed;
 V3 the shape of the group is not doubtful. A dash after a group marks an inflected form: the value is the lemma.
 A value that fails V2 is left out, or listed as open. Letters that fail the concordance give no value.
Check on the values taken: they are applied to 27 July 1755, which gave none of them; the agreement is reported
whatever it is, with the same controls (values dealt out at random among the new entries).
"""
import sys, random
from concordance import *
AFF = {'ge', 'be', 'ont', 'kon', 'zig', 'lijk'}
def run(keyp, cip, clp, name, only=None):
    key = load_key(keyp); ci = load_cipher(cip); words = load_clear(clp)
    use = {g: v for g, v in key.items() if not (g[0] == 's' and v in AFF) and (only is None or g in only)}
    tested = [(i, g.rstrip('-')) for i, g in enumerate(ci) if '?' not in g and g.rstrip('-') in use]
    real = score(tested, len(ci), {g: variants(v) for g, v in use.items()}, words)
    rng = random.Random(SEED); ks = list(use); best = 0; tot = 0
    for _ in range(N):
        vs = [use[k] for k in ks]; rng.shuffle(vs); sh = dict(zip(ks, vs))
        s = score(tested, len(ci), {g: variants(sh[g]) for _, g in tested}, words); best = max(best, s); tot += s
    n = max(len(tested), 1); a, b = real / n, best / n
    ok = n >= 30 and a >= 0.65 and a >= b + 0.30
    print(f'{name}: groups {len(ci)}, clear words {len(words)}, tested {len(tested)}, agree {real} = {a:.3f}; controls best {b:.3f}, mean {tot/N/n:.3f}; {"PASS" if ok else ("under 30, not decided" if n < 30 else "FAIL")}')
if __name__ == '__main__':
    run(*sys.argv[1:5])
