"""Find the rule from the ciphertext alone: 75 rules scored alike with the repository's English letter model.

Families, each with every shift 1-25:
  all      every letter is moved on by k places in the alphabet
  vowels   the vowels a e i o u (and y) stay, the other letters are moved on by k places in the alphabet
  slide    every letter runs in the reversed alphabet (Atbash family)
In "vowels" a cipher vowel can be itself or a moved consonant; the letter model picks the path (beam search), and
every shift has the same freedom. A cipher letter with no value left in the family (j, v, b, f, p at shift 1) is
taken as moved on, whatever it was. --check asserts the result; --control scores 200 random consonant keys."""
import pathlib, random, re, sys
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1]))
from lang import lm
A = 'abcdefghijklmnopqrstuvwxyz'
V = 'aeiouy'
M = lm.load('en-modern', order=4, spaces=False)
IX = {c: int(M.encode(c)[0]) for c in A}
memo = {}


def gram(g):
    if g not in memo:
        memo[g] = float(M.score_idx(M.encode(g)))
    return memo[g]


def beam(ct, opts, width=60):
    b = [(0.0, '')]
    for c in ct:
        n = []
        for s, t in b:
            for p in opts[c]:
                u = t + p
                n.append((s + (gram(u[-4:]) if len(u) >= 4 else 0), u))
        n.sort(reverse=True)
        seen, b = set(), []
        for s, u in n:
            if u[-3:] not in seen:
                seen.add(u[-3:]); b.append((s, u))
            if len(b) == width:
                break
    return b[0][0] / (len(ct) - 3), b[0][1]


def vowel_opts(back):
    o = {}
    for c in A:
        v = ([c] if c in V else []) + ([back[c]] if back[c] not in 'aeiou' else [])
        o[c] = v or [back[c]]
    return o


def main():
    ct = ''.join(re.sub('[^a-z]', '', l.lower()) for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    r = []
    for k in range(1, 26):
        back = {c: A[(i - k) % 26] for i, c in enumerate(A)}
        r.append((*beam(ct, {c: [back[c]] for c in A}), 'all %d' % k))
        r.append((*beam(ct, vowel_opts(back)), 'vowels %d' % k))
        r.append((*beam(ct, {c: [A[(k - i) % 26]] for i, c in enumerate(A)}), 'slide %d' % k))
    r.sort(reverse=True)
    for s, t, n in r[:4]:
        print('%-10s %.3f  %s' % (n, s, t))
    if '--check' in sys.argv:
        assert r[0][2] == 'vowels 1' and r[0][0] - r[1][0] > 0.5
    if '--control' in sys.argv:
        rng = random.Random(18910620); z = []
        for _ in range(200):
            v = list(A); rng.shuffle(v)
            z.append(beam(ct, vowel_opts(dict(zip(A, v))))[0])
        m = sum(z) / len(z); sd = (sum((x - m) ** 2 for x in z) / len(z)) ** .5
        print('control: 200 random keys mean %.3f sd %.3f best %.3f; the rule %.3f, z %.1f' % (m, sd, max(z), r[0][0], (r[0][0] - m) / sd))


if __name__ == '__main__':
    main()
