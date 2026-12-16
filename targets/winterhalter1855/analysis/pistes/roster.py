"""Editorial comparison only. This file is never imported by the key search."""
import re
from itertools import permutations
import numpy as np
from alphabet import trial
# Square brackets mark raw positions excluded from the conservative sense count.
# Spaces and apostrophes in these lines are editorial. Case and all letters are literal.
sections=[
"A PRINCESS D'ESSELING",
"B COU[M]TESSE DE P[G]ERRE",
"C C[Z]O[NU]TESSE DE M[S]NES[S]IA",
"D BARONE DE MA[T]ARET",
"E [S]HE EMPRESS[SSSSYS]",
"F [Z]OUNTESS DE MONT[A]BELL[P]",
"G DUCHESS DE BAS[S]SNO[K]",
"H MARQUISE LAS MARI[A]MAS",
"I MADAME DE LA TOUR MAU[RA]OURG[H]",
]
who=["Princesse d’Essling","Baronne de Pierres","Vicomtesse de Lezay-Marnésia [?]",
     "Baronne de Malaret","L’impératrice Eugénie","Comtesse de Montebello",
     "Duchesse de Bassano","Marquise de Las Marismas","Marquise de La Tour-Maubourg"]
reference=['ESSLING','PIERRES','MARNESIA','MALARET','EMPRESS','MONTEBELLO','BASSANO','LASMARISMAS','LATOURMAUBOURG']
notes=[
"« Princess d’Esseling » se lit sans modifier une lettre. La graphie Esseling figure aussi sur la planche nominative de la BnF.",
"Le titre ressemble à « comtesse ». Le portrait de cour donne la baronne de Pierres. G n’est pas I et il manque le S final du nom.",
"Le rapprochement le plus fragile. MSNESSIA évoque Marnésia. Lezay ne figure pas dans la ligne. L’identification dépend aussi de la liste connue.",
"BARONE et MATARET se lisent tels quels. Passer à « baronne » et « Malaret » demande un N supplémentaire et un L à la place du premier T du nom.",
"EMPRESS se lit en entier. Le début donne SHE et la fin contient quatre S supplémentaires puis YS. Le prénom Eugénie vient du portrait.",
"On lit ZOUNTESS et MONTABELLP. La forme attendue « Countess de Montebello » demanderait trois changements de lettres.",
"DUCHESS est exact. BASSSNOK reste altéré par rapport à Bassano. Le K terminal est incertain.",
"MARQUISE LAS est exact. Le mot suivant donne MARIAMAS au lieu de MARISMAS. Le relevé préféré conserve bien R et Q.",
"« Madame de La Tour » se lit sans correction. La fin donne MAURAOURGH. Le titre de marquise vient du portrait.",
]
def marks(s):
    doubtful=False
    for ch in s:
        if ch in '[]':doubtful=ch=='['
        elif 'A'<=ch<='Z':yield ch,doubtful
def dist(text,word):
    # Minimum Levenshtein distance from word to a contiguous slice of text.
    a=[0]*(1+len(text))
    for j,c in enumerate(word,1):
        b=[j]
        for k,t in enumerate(text):
            b.append(min(b[-1]+1,a[k+1]+1,a[k]+(t!=c)))
        a=b
    return min(a)
def compare(lines):
    assert [re.sub('[^A-Z]','',s) for s in sections]==lines
    cost=np.array([[dist(s[1:],w)for w in reference]for s in lines])
    p=np.array(list(permutations(range(9))),dtype=np.int16)
    total=cost[np.arange(9),p].sum(1)
    return dict(words=reference,matrix=cost.tolist(),proposed_cost=int(total[0]),best=int(total.min()),
        as_good=int((total<=total[0]).sum()),unique_best=bool((total==total.min()).sum()==1),
        best_order=p[total.argmin()].tolist(),mean=float(total.mean()),orders=len(p))
if __name__=='__main__':print(compare(trial()['lines']))
