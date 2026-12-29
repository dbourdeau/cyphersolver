"""Check the keys of issue #4904 against the transcription in this folder, part by part (the project's own check, 29 Dec 2026).

Uses the decoder of ../houtrouw/decode.py (undo B, then A). Usage: python check.py   (reads only; writes nothing)
"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent / 'houtrouw'))
from decode import undo  # noqa: E402

if __name__ == '__main__':
    k = {m[1]: [int(x) for x in m[2].split()]
         for m in re.finditer(r'^([AB]) \(\d+\): ([\d ]+)$', (HERE / 'keys.txt').read_text(encoding='utf-8'), re.M)}
    print('permutations', all(sorted(v) == list(range(1, len(v) + 1)) for v in k.values()), {s: len(v) for s, v in k.items()})
    parts = []
    for line in (HERE / '1940-05-03_transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('# part'):
            parts.append('')
        elif line.strip() and not line.startswith('#'):
            parts[-1] += line.replace(' ', '')
    dec = [l for l in (HERE / '1940-05-03_decryption.txt').read_text(encoding='utf-8').splitlines() if re.fullmatch('[A-Z]+', l)]
    n = bad = 0
    for i, ct in enumerate(parts):
        out, given, wanted = undo(undo(ct, k['B']), k['A']), dec[2 * i], dec[2 * i + 1]
        diff = [j + 1 for j, (a, b) in enumerate(zip(out, wanted)) if a != b]
        n, bad = n + len(out), bad + len(diff)
        print(f'part {i + 1}: {len(out)} letters, same as given {out == given}, differing from the word at {diff}')
    print(f'{n} letters, {bad} that do not make their words')
