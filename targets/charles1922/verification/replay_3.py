"""Replay of criterion 3 (written after the measure). usage: python replay_3.py [word list]
Compares the two copies, rebuilds the merged copy, checks it against ../transcription.txt; with the word list whose
SHA-256 is in FREEZE-3.txt (entrees/lexique_es_mesure.txt), repeats the measure."""
import sys, hashlib, pathlib, importlib.util
H = pathlib.Path(__file__).resolve().parent
rd = lambda f: [l.rstrip('\n').split('\t') for l in open(H / f, encoding='utf-8') if l.strip() and l[0] != '#']
A, B, M = rd('copy_A_3.tsv'), rd('copy_B_3.tsv'), rd('transcription_3.tsv')
assert [a[:2] for a in A] == [b[:2] for b in B] == [m[:2] for m in M]
n = same = 0
for a, b, m in zip(A, B, M):
    x, y = a[2].split(), b[2].split(); assert len(x) == len(y)
    n += len(x); same += sum(p == q for p, q in zip(x, y))
    assert [p if p == q and '?' not in p else '??' for p, q in zip(x, y)] == m[2].split()
print(f'copies: {len(A)} runs, {same} of {n} numbers agree; merged copy rebuilt')
T = {(r[0], r[1]): r[2] for r in rd('../transcription.txt')}
assert all(T[f'DCXXI.3.{m[0]}.1', f'p1.{int(m[1]):02d}'] == m[2].replace('??', '_').replace(' ', '-') for m in M)
print('merged copy = ../transcription.txt')
if len(sys.argv) > 1:
    h = hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest()
    print('word list as frozen:', h in (H / 'FREEZE-3.txt').read_text(encoding='utf-8'))
    s = importlib.util.spec_from_file_location('score_3', H / 'score_3.py'); S = importlib.util.module_from_spec(s); s.loader.exec_module(S)
    k = S.cle(H / '../key.tsv'); L = S.lexique(sys.argv[1], 4); X = max(map(len, L))
    r = [m[2].split() for m in M if m[0] in ('311', '315')]
    print('3.311.1 + 3.315.1: score %.4f, best of 200 shuffled keys %.4f' % (S.score(k, r, L, X), max(S.temoins(k, r, L, X))))
