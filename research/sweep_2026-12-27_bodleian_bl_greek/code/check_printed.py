"""Check the two cryptograms read in print against our copies from the page images (Bodleian, Digital Bodleian IIIF).
usage: python3 check_printed.py
Barocci 20 f. 155r (red): each letter written as two numerals adding up to its value (Wilson's reading: τέλος τοῦ Ἀλεξάνδρου).
Barocci 20 f. 155r (black): the ΑΘΒΗ exchange (units, tens and hundreds each reversed; ε, ν, φ unchanged) (Wilson: Νεῖλος ἱερομόναχος ὁ Κυπρέως).
Barocci 33 f. 418v (red): a digit d with no dot is the d-th unit letter, one dot the d-th ten, two dots the d-th hundred (reading printed by Ruelle 1913: Νικολάου ... τοῦ Λακίου)."""
VAL = {}
for i, c in enumerate('αβγδεϛζηθ'): VAL[c] = i + 1
for i, c in enumerate('ικλμνξοπϙ'): VAL[c] = 10 * (i + 1)
for i, c in enumerate('ρστυφχψωϡ'): VAL[c] = 100 * (i + 1)
LET = {v: k for k, v in VAL.items()}

# Barocci 20, red, as copied from the image: groups of numerals, one group per letter ('α' plain once).
RED = 'ρν.ρν γβ ιε.ιε λε.λε ρρ | ρν.ρν λε.λε σσ | α ιε.ιε γβ λλ α κε.κε ββ νν λε.λε σσ'
def red(s):
    out = []
    for w in s.split():
        if w == '|': out.append(' '); continue
        out.append(LET[sum(VAL[c] for c in w.replace('.', ''))])
    return ''.join(out)

# Barocci 20, black, as copied: letters under the blot or in faint traces are left out; ϟ = the koppa-shaped sign (Wilson prints ϛ).
ATHBH = {}
for grp in ('αβγδεϛζηθ', 'ικλμνξοπϙ', 'ρστυφχψωϡ'):
    for i, c in enumerate(grp): ATHBH[c] = grp[8 - i]
BLACK = [('νεϟολω', 'νειλοσ'), ('ϟεϡξνλω', 'ιερμνοσ'), ('λ', 'ο'), ('πχκϡεσω', 'κυπρεωσ')]
def athbh(s): return ''.join(ATHBH.get('ϙ' if c == 'ϟ' else c, c) for c in s)

# Barocci 33, as copied: digit and number of dots.
G1 = [(5, 1), (1, 1), (2, 1), (7, 1), (3, 1), (1, 0), (7, 1), (4, 2)]
G2 = [(3, 2), (7, 1), (4, 2), (3, 1), (1, 0), (2, 1), (1, 1), (7, 1), (4, 2)]
def digits(g): return ''.join(LET[d * 10 ** k] for d, k in g)

if __name__ == '__main__':
    r = red(RED)
    print('Barocci 20 red  :', r, '| 18 letters' if r.replace(' ', '') == 'τελοστουαλεξανδρου' else '| MISMATCH')
    ok = all(athbh(a) == b for a, b in BLACK)
    print('Barocci 20 black:', ' '.join(athbh(a) for a, b in BLACK), '| visible signs agree with Wilson' if ok else '| MISMATCH',
          '(ἱερομόναχος: ι ε ρ [ο] μ [ο] ν [α χ] ο σ; bracketed letters not seen on the image: the first ο is printed by Wilson, the second is under the blot, α χ are faint traces)')
    a, b = digits(G1), digits(G2)
    print('Barocci 33      :', a, '...', b, '| 17 signs' if (a, b) == ('νικολαου', 'τουλακιου') else '| MISMATCH')
