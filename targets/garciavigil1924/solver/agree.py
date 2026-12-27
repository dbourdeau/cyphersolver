"""How far the solver's unaided output on no. 1 (no1_LAM*.out, from run_controls.py) agrees with the final key.
    python3 solver/agree.py        (from the target folder; any working directory works)
runs/no1.txt was made by prep.py from the blind reading (first shape of each doubtful figure, lost number dropped)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE)
sys.path.insert(0, TOP); sys.path.insert(0, HERE)
from parse import parse, runs
import decode
seq = [x for r in runs(parse(os.path.join(TOP, 'transcription_blind.txt'), ['p15', 'p16'])) for x in r if x != '??']
for lam in ('0.5', '1'):
    t = open(os.path.join(HERE, f'no1_LAM{lam}.out')).read().split('\n')[1]
    pairs = [(decode.KEY[v], c) for v, c in zip(seq, t) if v in decode.KEY]
    print(f'LAM {lam}: solver letter = key.tsv letter for {sum(a == b for a, b in pairs)} of {len(pairs)} numbers')
