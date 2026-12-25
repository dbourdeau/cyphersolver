# nap4.py v1.0 (NAP-CMP-24 addendum v1.2): BLIND_N4 against the S2_01 held-out transcription. Reuses nap.py v1.1; changes only what the addendum names.
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nap
from nap import *  # noqa
N4 = nap.W + '/BLIND_CMP/BLIND_N4/blind_figures_v1.0.txt'
S01H = nap.W + '/S2_01/T2_heldout_transcription/S2_01 held-out transcription v1.0 22Dec2026.txt'
REC = {r: ('A', 'A1.0', None, nap.W + '/S2_01/D1_decode/decode_v1.0.py', S01H, 'held-out') for r in ['R8130', 'R8137', 'R8140']}
ORDER = sorted(REC)
nap.REC.update(REC)
# r-sign = N3's a-sign; [d|dd] = one figure (first option kept)
FIG = re.compile(r'\[([0-9ar])\|([0-9ar]{1,2})\]|x\[\?\]|([0-9ar])\[\?\]|([0-9ar])')
nap.FIG = FIG
_cost, _cls = nap.cost, nap.classify
def cost(o, b):
    if b['opts'] is None and b['sym'] == 'r': return 0.0 if False else (0.5 if o['sym'] in ('2', 'x') else 1.0)
    return _cost(o, b)
def classify(o, b):
    if o is not None and b is not None and b['opts'] is None and b['sym'] == 'r':
        return 'UNREAD' if o['sym'] == 'x' else ('A_SIGN' if o['sym'] == '2' else 'DIFFER')
    return _cls(o, b)
nap.cost = cost; nap.classify = classify
def load_blind():
    return nap.parse_blind_file(N4, 'N3')
WHOLE = {'R8140'}  # ours: one header naming P1 and P2, no page split (addendum s.4)
def units_for(rec, ours_pages, blind_pages):
    if rec in WHOLE:
        return [('whole', nap.flat_ours(ours_pages), nap.flat_blind(blind_pages))], 'whole record (ours one stream naming P1,P2; blind %s)' % ','.join(p for p, _ in blind_pages), []
    return nap.units_for(rec, ours_pages, blind_pages)
