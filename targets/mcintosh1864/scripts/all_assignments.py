# Added after the fact; not part of the hashed criterion (CRITERE.md) and without effect on its verdict.
# Tries ALL 9! = 362,880 assignments of the nine letters a e i o u l m n r to the nine figures 1..9 and counts,
# for each, the groups of transcription B that are dictionary words (the same test as mesure.py, same word list).
# Deterministic: no random numbers; ties are listed in the lexicographic order of the assignment.
# Usage: python3 -I -B scripts/all_assignments.py TRANSCRIPTION-B.txt
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import mesure
A = mesure.load(sys.argv[1]); T = [t for _, t in A]
letters = 'aeioulmnr'
musty = dict(zip('123456789', letters))
def count(k): return sum(mesure.ok(mesure.dec(t, k)) for t in T)
base = count(musty)
print('groups', len(T), '| Musty table (first):', base, 'of', len(T), '= %.4f' % (base / len(T)))
best = []
n = 0
for p in itertools.permutations(letters):
    k = dict(zip('123456789', p))
    c = count(k); n += 1
    if c >= base - 6: best.append((c, ''.join(p)))
best.sort(key=lambda x: (-x[0], x[1]))
print('assignments tried:', n)
print('assignments with a count >= Musty\'s - 6, best first:')
for c, p in best[:12]: print(' ', c, '=', '%.4f' % (c / len(T)), p, '(Musty)' if p == letters else '')
rest = [x for x in best if x[1] != letters]
print('best other assignment:', rest[0][0], 'of', len(T), '= %.4f' % (rest[0][0] / len(T)), rest[0][1])
print('assignments with a count >= Musty\'s:', sum(1 for c, p in best if c >= base))
sw = dict(musty); sw['6'], sw['7'] = sw['7'], sw['6']
print('l and m swapped:', count(sw), 'of', len(T))
d = [(t, mesure.dec(t, musty), mesure.dec(t, sw)) for t in T if mesure.dec(t, musty) != mesure.dec(t, sw)]
print('groups changed by the l/m swap:', len(d), '| different words:', len({x[1] for x in d}))
v = [x for x in d if mesure.ok(x[1]) != mesure.ok(x[2])]
print('groups whose dictionary verdict changes:', len(v), '| lost:', sum(mesure.ok(x[1]) for x in v), '| gained:', sum(mesure.ok(x[2]) for x in v))
for t, a, b in v: print(' ', a, '->', b, '(lost)' if mesure.ok(a) else '(gained)')
