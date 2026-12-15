"""Rerun Craig Vander Galien's held-out test of key/key_v2.tsv on the 1762 pair (../check_1762.py, unchanged) with the
settled transcriptions of this folder (cipher_1762_settled.tsv, decipherment_1762_settled.tsv) in place of his.
The method, the key and the classes are his; only the two input files differ (settlement.tsv). Writes, in this folder,
heldout_settled.tsv and heldout_settled_summary.tsv; --check compares instead of writing.
Usage: python3 targets/sartine1775/evidence/choiseul1762/second_reading/rerun_settled.py [--check]"""
import sys
from pathlib import Path
HERE2 = Path(__file__).resolve().parent
src = (HERE2.parent / 'check_1762.py').read_text(encoding='utf-8')
swaps = [("read_tsv(HERE / 'cipher_1762.tsv')", "read_tsv(HERE2 / 'cipher_1762_settled.tsv')"),
         ("read_tsv(HERE / 'decipherment_1762.tsv')", "read_tsv(HERE2 / 'decipherment_1762_settled.tsv')"),
         ("CHECK = '--check' in sys.argv[1:]", "CHECK = False"),
         ("for name, text in outputs.items():", "for name, text in []:")]
for a, b in swaps:
    assert src.count(a) == 1, a
    src = src.replace(a, b)
g = {'__name__': 'rerun', '__file__': str(HERE2.parent / 'check_1762.py'), 'HERE2': HERE2}
try:
    exec(compile(src, 'check_1762.py (settled inputs)', 'exec'), g)
except SystemExit:
    pass
want = {'heldout_settled.tsv': g['outputs']['heldout_key_v2.tsv'],
        'heldout_settled_summary.tsv': g['outputs']['heldout_summary.tsv']}
bad = 0
for name, text in want.items():
    p = HERE2 / name
    if '--check' in sys.argv[1:]:
        same = p.exists() and p.read_text(encoding='utf-8').replace('\r', '') == text
        print(name, 'reproduced' if same else 'DIFFERS'); bad += not same
    else:
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
sys.exit(1 if bad else 0)
