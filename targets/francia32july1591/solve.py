"""Replay discovery and matched controls from this directory. No input images."""
from collections import Counter, defaultdict
from math import log
from pathlib import Path
import random
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from lang import lm


def source(record):
    path = next((HERE.parent / 'sega1590/francia32/transcription').glob(f'R{record}_*.txt'))
    for line in path.read_text().splitlines():
        if line.startswith('C'):
            label, raw = line.split(' ', 1)
            yield label, re.findall(r'\[[^]]+\]|.', raw)


def first(sign):
    return '?' if sign == '[unresolved span]' else sign.lstrip('[')[0]


def segment(s, weights):
    # Best path through single signs and pairs. No letter values used.
    dp = [(0, None)]
    for i in range(1, len(s) + 1):
        dp.append(max((dp[i-k][0] + weights.get(s[i-k:i], -7 if k == 1 else -9), k)
                      for k in (1, 2) if i >= k))
    out = []
    i = len(s)
    while i:
        k = dp[i][1]
        out.append(s[i-k:i])
        i -= k
    return out[::-1]


def fit(s):
    pairs = Counter(s[i:i+2] for i in range(len(s)-1))
    weights = {x: log(n/1100) for x, n in pairs.items() if 'q' not in x}
    weights['q'] = -2.7
    for _ in range(8):
        tokens = segment(s, weights)
        weights = {x: log((n+.2)/len(tokens)) for x, n in Counter(tokens).items()
                   if len(x) > 1 or n > 4}
    return tokens


def search(tokens, work, cutoff=4, seed=5, drop=True):
    seq = [x for x in tokens if x != 'q' or not drop]
    keys = [x for x, n in Counter(seq).most_common() if n >= cutoff]
    ids = {x: i for i, x in enumerate(keys)}
    payload = f'{len(seq)} {len(keys)}\n' + ' '.join(str(ids.get(x, -1)) for x in seq)
    result = subprocess.check_output([work/'search', str(seed), '10'], cwd=work,
                                     input=payload, text=True).splitlines()[-1]
    _score, letters, text = result.split()
    return dict(zip(keys, letters)), text


def control(work):
    # Use a different dispatch as plaintext. The solver never sees this table.
    path = HERE.parent/'morosini1588/texts/R18_reading.md'
    prose = path.read_text().split('## Reading\n')[1].split('\n##')[0]
    plain = lm.norm(re.sub(r'\[.*?\]', '', prose), 'early', False)
    enc = defaultdict(list)
    for entry in (HERE/'key.tsv').read_text().splitlines()[1:]:
        pair, value, grade, _ = entry.split('\t')
        if len(pair) == 2 and pair.isdigit() and value != '?':
            enc[value].append(pair)
    rng = random.Random(881)
    units = []
    while plain and len(units) < 1117:
        match = next((plain[:n] for n in (3, 2, 1) if plain[:n] in enc), None)
        if match is None:
            raise ValueError(plain[:20])
        units.append((rng.choice(enc[match]), match))
        plain = plain[len(match):]
    assert len(units) == 1117
    for sample, count, null in [(units[:1050], 74, 'q'), (units[1050:], 9, '9')]:
        positions = set(rng.sample(range(len(sample)), count))
        s, truth = '', {}
        for j, (code, value) in enumerate(sample):
            if j in positions:
                s += null
            truth[len(s)] = (code, value)
            s += code
        assert len(s) == (2174 if null == 'q' else 143)
        if null == 'q':
            tokens = fit(s)
            auto, _ = search(tokens, work)
        else:
            # R5618 is a transfer, with the nine marked signs treated as boundaries.
            tokens = [code for j, (p, _) in enumerate(sample)
                      for code in (['9', p] if j in positions else [p])]
        pos = right = aligned = 0
        for t in tokens:
            if pos in truth and truth[pos][0] == t:
                aligned += 1
                right += auto.get(t) == truth[pos][1]
            pos += len(t)
        print('Control', len(s), 'signs:', aligned, 'aligned,', right, 'correct of', len(sample))


def main():
    m = lm.load('it-cinquecento', order=4, spaces=False)
    assert m.alpha == 'abcdefghiklmnopqrstuwxyz'
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        subprocess.run(['g++', '-O3', '-std=c++17', HERE/'search.cpp', '-o', work/'search'], check=True)
        m.lp.tofile(work/'model.bin')
        control(work)
        s = ''.join(first(x) for _, row in source(5620) for x in row)
        print("Model:", m.meta["chars"], "characters")
        for seed, cutoff in enumerate([6, 6, 10, 10, 4, 4]):
            key, result = search(fit(s), work, cutoff, seed, bool(seed % 2))
            print(seed, cutoff, 'skip q' if seed % 2 else 'retain q', result[:90])
        print('Seed 5:', ' '.join(k+'='+v for k, v in key.items()))
        print(result)


if __name__ == '__main__':
    main()
