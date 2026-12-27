"""Controls for the ciphertext-only solver (homo3.c): 6 planted texts, 3 shuffles of no. 1, the real no. 1, at the
letter-frequency weights LAM 0.5 and 1. Each run: 20 restarts x 5,000,000 moves, seed 1. Writes results.tsv.
    cd solver && python3 buildlm.py && python3 buildcond.py && cc -O2 -o homo3 homo3.c -lm && python3 run_controls.py
Needs es4i.bin (buildcond.py) and es_uni.txt in this folder; inputs in runs/ (prep.py made them)."""
import subprocess, os
R, IT, SEED = '20', '5000000', '1'
def run(f, lam):
    out = subprocess.run(['./homo3', 'es4i.bin', f, R, IT, SEED], env=dict(os.environ, LAM=str(lam)),
                         capture_output=True, text=True).stdout.splitlines()
    best = float(out[0].split()[1]); text = out[2][5:].replace(' | ', '')
    return best, text
rows = ['input\tLAM\tbest_score_per_4gram\tletters_right\tletters\n']
for lam in (0.5, 1):
    for k in range(1, 7):
        b, t = run(f'runs/plant{k}.txt', lam); p = open(f'runs/plant{k}.plain').read().strip()
        ok = sum(a == c for a, c in zip(t, p)); rows.append(f'plant{k}\t{lam}\t{b:.3f}\t{ok}\t{len(p)}\n')
    for k in range(1, 4):
        b, t = run(f'runs/shuf{k}.txt', lam); rows.append(f'shuffle{k}\t{lam}\t{b:.3f}\t\t\n')
    b, t = run('runs/no1.txt', lam); rows.append(f'no1\t{lam}\t{b:.3f}\t\t\n')
    open(f'no1_LAM{lam}.out', 'w').write(f'{b:.4f}\n{t}\n')
open('results.tsv', 'w').write(''.join(rows)); print(''.join(rows))
