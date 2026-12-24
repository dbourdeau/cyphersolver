# nap5.py v1.0 (NAP-CMP-25 method v1.0): BLIND_N5 (R8102) against our frozen S2_03b first transcription. Reuses nap4.py (N4 parsing rules) and nap.py v1.1; changes only the input file and the record table.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nap, nap4
from nap4 import *  # noqa
N5 = nap.W + '/BLIND_CMP/BLIND_N5/blind_figures_v1.0.txt'
N4 = N5  # the decode script reads nap.N4 for the written order of [a|b] options
nap4.N4 = N5
REC = {'R8102': ('A', 'A1.0', nap._r('S2_03b', 'T1_transcription/raw/R8102.txt'), nap._r('S2_03b', 'D1_decode/decode_v1.0.py'), nap._r('S2_03b', 'T1_transcription/S2_03b transcription v1.0 23Dec2026.txt'), 'held-out')}
ORDER = sorted(REC)
nap.REC.update(REC)
WHOLE = set()
def load_blind():
    return nap.parse_blind_file(N5, 'N3')
def units_for(rec, ours_pages, blind_pages):
    return nap.units_for(rec, ours_pages, blind_pages)
