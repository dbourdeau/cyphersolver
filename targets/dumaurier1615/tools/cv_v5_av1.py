"""CV v5 : cv_v4 (règle mesure_v2 inchangée, 200 témoins, pages d'ENTRAÎNEMENT 409-425 seulement, jamais 430-431) avec les transcriptions v5
(cle/v5/chiffre/). usage : python3 tools/cv_v5.py [v4|v5]  (v4 = témoin : même code sur cle/v2/chiffre)"""
import sys, os, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import mesure_v2_av1 as _M2, sys as _s
_s.modules['mesure_v2'] = _M2  # AVENANT validation/AVENANT-1-0912.md : règle 6 corrigée
import align_v4 as A4, cv_v4
which = sys.argv[1] if len(sys.argv) > 1 else 'v5'
if which == 'v5':
    _f = A4.files
    A4.files = lambda: (sorted(glob.glob(ROOT + '/cle/v5/chiffre/*.tsv')), _f()[1])
    assert all(p not in str(A4.files()) for p in ('v430', 'v431'))
cv_v4.run('v4')
