"""Test a one-letter-per-sign model. Run from the repository with NumPy and Numba."""
import argparse
import csv
from collections import Counter
from pathlib import Path
import random
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'targets' / 'sp53'))
from lang import lm
from fasthomo import prepare, full_score, local_score
from numba import njit

# A separate sample of Spanish for the positive control, composed for this experiment.
SAMPLE = """
Por las cartas que llegaron en la nao que vino de Castilla supe que
los oficiales de vuestra magestad tienen mandamiento de dar cuenta de
las cosas de la tierra. El contador me dixo que partio del puerto el
lunes por la manana con los dos mensajeros que le dieron en el camino.
Desde que llegue a esta ciudad he procurado saber la verdad de lo que
me escriuieron sobre los dichos vecinos y los bastimentos que faltan.
Hize llamar a tres personas que se hallaron presentes para que ante
el escriuano dixesen como auia pasado el caso y en que dia salieron
los hombres para la villa. En el primer nauio que partiere para esos
reynos embiare la relacion de todo ello con los testimonios firmados
de los testigos que aqui se tomaron. Y porque se despacha agora este
correo con breuedad dire solamente que todos los vecinos estan buenos
y esperan con mucho deseo la respuesta de vuestra magestad.
"""

def control(plain, size):
    rng = random.Random(1527)
    freq = Counter(plain)
    alloc = dict.fromkeys(freq, 1)
    while sum(alloc.values()) < size:
        alloc[max(freq, key=lambda c: freq[c] / alloc[c])] += 1
    result = [''] * len(plain)
    for char, count in alloc.items():
        positions = [i for i, c in enumerate(plain) if c == char]
        rng.shuffle(positions)
        # Use each homophone at least once; choose freely at subsequent occurrences.
        for j, pos in enumerate(positions):
            h = j if j < count else rng.randrange(count)
            result[pos] = f'{char}/{h}'
    return result

def read_tokens(path):
    with path.open() as f:
        return [s.lstrip('?') for row in csv.DictReader(f, delimiter='\t')
                for s in row['signs'].split()]

@njit(cache=True)
def anneal(seq, table, penalty, initial, steps, seed, positions, starts, counts):
    # Use sp53's incremental window scoring. Also charge for distorting the
    # overall letter frequencies, since multiple signs may merge onto one letter.
    np.random.seed(seed)
    key = initial.copy()
    text = key[seq]
    totals = np.bincount(text, minlength=table.shape[0])
    current = full_score(text, table)
    for letter, count in enumerate(totals):
        current -= penalty[letter, count]
    best = current
    best_key = key.copy()
    for step in range(steps):
        symbol = np.random.randint(len(key))
        old = key[symbol]
        new = np.random.randint(table.shape[0])
        if new == old:
            continue
        count = counts[symbol]
        places = positions[starts[symbol]:starts[symbol]+count]
        before = local_score(text, table, places, count)
        text[places] = new
        delta = local_score(text, table, places, count) - before
        delta += penalty[old, totals[old]] - penalty[old, totals[old]-count]
        delta += penalty[new, totals[new]] - penalty[new, totals[new]+count]
        temp = 8.0 * (0.12/8.0)**(step/steps)
        if delta >= 0 or np.random.random() < np.exp(delta/temp):
            current += delta
            key[symbol] = new
            totals[old] -= count
            totals[new] += count
            if current > best:
                best = current
                best_key = key.copy()
        else:
            text[places] = old
    return best, best_key

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['real','control','shuffle'])
    parser.add_argument('--runs', type=int, default=12)
    parser.add_argument('--steps', type=int, default=280000)
    source = parser.add_mutually_exclusive_group()
    source.add_argument('--reviewed-shapes', action='store_true')
    source.add_argument('--transcription', type=Path, default=HERE / 'transcription.tsv',
                        help='fit the supplied original-format sign transcription')
    parser.add_argument('--all-runs', action='store_true',
                        help='print every restart so individual word readings can be compared')
    parser.add_argument('--corpus', type=Path,
                        help='train the spelling and letter-frequency models on a UTF-8 text file')
    parser.add_argument('--omit-r09-blot', action='store_true',
                        help='test the hypothesis that the overwritten sign at r.9.2 was cancelled')
    args = parser.parse_args()
    tokens = read_tokens(args.transcription)
    if args.reviewed_shapes:
        from replay import decode
        tokens = [s for row in decode() for s in row[3].split()]
    if args.omit_r09_blot:
        assert tokens.count('blotR09') == 1
        tokens.remove('blotR09')
    if args.corpus:
        training = lm.norm(args.corpus.read_text(encoding='utf-8'), 'early', False)
        if len(training) < 5:
            parser.error('--corpus needs at least five letters after normalization')
        alpha = lm.alphabet('early', False)
        model = lm.DenseLM.build(training, 5, alpha)
        letters = lm.DenseLM.build(training, 1, alpha)
    else:
        model = lm.load('es-golden-age-nospace', order=5)
        letters = lm.load('es-golden-age-nospace', order=1)
    plain = lm.norm(SAMPLE, 'early', False)[:len(tokens)]
    assert len(plain) == len(tokens)
    if args.mode == 'control':
        tokens = control(plain, len(set(tokens)))
    if args.mode == 'shuffle':
        random.Random(1527).shuffle(tokens)
    # Numeric identifiers in first-occurrence order keep symbol order reproducible.
    ids = {s:i for i,s in enumerate(dict.fromkeys(tokens))}
    syms, seq, positions, starts, counts = prepare([ids[s] for s in tokens])
    table = model.lp.reshape((model.A,)*5)
    freq = np.exp(letters.lp)
    mass = np.arange(1, len(tokens)+1)
    penalty = np.zeros((model.A, len(tokens)+1))
    penalty[:,1:] = 4*mass*np.log(mass/(freq[:,None]*len(tokens)))
    best = float('-inf')
    for trial in range(args.runs):
        rng = np.random.default_rng(trial)
        initial = rng.integers(0, model.A, size=len(syms), dtype=np.int64)
        score, mapping = anneal(seq, table, penalty, initial, args.steps, trial,
                                positions, starts, counts)
        if args.all_runs or score > best:
            best = max(best, score)
            text = ''.join(model.alpha[mapping[c]] for c in seq)
            accuracy = (sum(a==b for a,b in zip(text,plain))/len(plain)
                        if args.mode == 'control' else None)
            print(trial, round(score/(len(seq)-4),4), accuracy, text, flush=True)

if __name__ == '__main__':
    main()
