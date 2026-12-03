# Can ANY vowelling of the letter skeleton of verse 2 scan as tawil?  No lexicon: every consonant may take a short
# vowel, sukun, or shadda; alif, waw, ya may be long vowels; '.' is an unknown letter (consonant, or waw/ya).
import itertools, sys, collections
def word_scans(sk, wasl=False):
    """-> set of (weights, wasl, end) ; end: S open short, V long vowel, C closed"""
    out = set(); n = len(sk)
    def rec(i, syl, end, prev_suk):
        if i == n:
            if syl: out.add((''.join(syl), end))
            return
        c = sk[i]
        # long vowel reading
        if i > 0 and (c == 'ا' or c in 'وي.' ) and end == 'S':
            rec(i + 1, syl[:-1] + ['L'], 'V', True)
        if c == 'ا' and i > 0: return                      # medial/final alif is only a vowel here
        # consonant with short vowel
        rec(i + 1, syl + ['S'], 'S', False)
        # consonant with sukun (closes the previous short syllable)
        if i > 0 and end == 'S':
            rec(i + 1, syl[:-1] + ['L'], 'C', True)
        # shadda + vowel (closes previous short syllable, opens a new one)
        if i > 0 and end == 'S':
            rec(i + 1, syl[:-1] + ['L', 'S'], 'S', False)
        # final tanwin
        if i == n - 1:
            rec(i + 1, syl + ['L'], 'C', False)
    if wasl:                                              # initial alif of al- / ibn: dropped in juncture
        rest = sk[1:]
        sub = set()
        def rec2(i, syl, end):
            pass
        # treat as: first consonant has sukun and joins the previous word
        tmp = word_scans('X' + rest)                       # X stands for the helping vowel syllable
        for w, e in [(a, b) for a, _, b in tmp]:
            if w[0] == 'L' and len(rest) >= 1: out.add((w, e))   # X + first consonant closed
        return {(w, True, e) for w, e in out if True}
    rec(0, [], None, False)
    return {(w, False, e) for w, e in out}
def join(seq, end, w, wasl):
    if not wasl: return seq + w
    if not seq: return w                                  # line-initial: helping vowel pronounced
    if end == 'S': return seq[:-1] + 'L' + w[1:]          # CV + C -> CVC
    if end == 'V': return seq + w[1:]                     # long vowel shortened/kept long, first cons closes it
    return seq[:-1] + 'SL' + w[1:]                        # tanwin/closed + helping vowel
F = ['SL.SL.LSL.SLSL', 'L.SL.LSL.SLSL']
LINES = [a + b[:-1] + '.' for a in F for b in F]
def fit(s, p, final):
    if len(s) > len(p) or (final and len(s) != len(p)): return False
    return all(q == '.' or q == c for c, q in zip(s, p))
def run(words, label):
    sets = [word_scans(w, wasl=(w.startswith('ال') or w == 'ابن')) for w in words]
    found = collections.Counter(); ex = {}
    for p in LINES:
        beam = {('', 'C'): [()]}
        for i, S in enumerate(sets):
            new = {}
            for (seq, end), hist in beam.items():
                for w, wasl, e in S:
                    s2 = join(seq, end, w, wasl)
                    if fit(s2[:-1] if i < len(sets) - 1 else s2, p, i == len(sets) - 1) and len(s2) <= len(p):
                        new.setdefault((s2, e), hist)
                        if len(new[(s2, e)]) < 1: new[(s2, e)] = [h + (w,) for h in hist][:1]
                        else: new[(s2, e)] = [hist[0] + (w,)] if not new[(s2, e)] else new[(s2, e)]
            beam = {k: v for k, v in new.items()}
            if not beam: break
        if beam:
            found[p] += len(beam)
            ex[p] = list(beam.items())[:3]
    print(label, '->', 'FITS' if found else 'no vowelling scans', dict(found) if found else '')
    for p, items in ex.items():
        for (s, e), h in items: print('    ', p, s, h[0] if h else '')
T = [('.تي', 'شري.', '.ا.', 'بالم..ه', 'تلي', 'ال.راري', '.ي.', 'ابن', 'ثاير'), 'proposal skeleton']
run(*T)
import copy
base = list(T[0])
alts = {0: ['.ت.', '...'], 1: ['.ر..', '....'], 2: ['...'], 3: ['بالم...', 'بال....'], 4: ['تل.', '.ل.', '...'], 5: ['ال.رار.', 'ال.....'], 6: ['...', '....', '.....'], 8: ['.اير']}
for i, al in alts.items():
    for a in al:
        w = base[:]; w[i] = a; run(w, 'word %d as %s' % (i + 1, a))
