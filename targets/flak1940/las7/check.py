"""Check the two keys of issues #1152 and #1153 against the transcriptions in this folder (the project's own check, 2 Dec 2026).

Uses the decoder of ../houtrouw/decode.py (undo B, then A). Prints, per message, the key lengths, that each key is a permutation,
the number of letters, and the places where the key's output differs from the text in line 2 of <day>_decryption.txt.
Usage: python check.py   (reads only; writes nothing)
"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent / 'houtrouw'))
from decode import undo  # noqa: E402


def keys():
    out, day = {}, None
    for line in (HERE / 'keys.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'(\d{4}-\d\d-\d\d\w*)\s', line)
        if m:
            day = m.group(1)
            out[day] = {}
        m = re.match(r'([AB]) \(\d+\): ([\d ]+)', line)
        if m:
            out[day][m.group(1)] = [int(x) for x in m.group(2).split()]
    return out


if __name__ == '__main__':
    for day, k in keys().items():
        ct = ''.join(l.replace(' ', '') for l in (HERE / f'{day}_transcription.txt').read_text(encoding='utf-8').splitlines()
                     if l.strip() and not l.startswith('#'))
        perm = all(sorted(k[s]) == list(range(1, len(k[s]) + 1)) for s in 'AB')
        dec = undo(undo(ct, k['B']), k['A'])
        lines = [l for l in (HERE / f'{day}_decryption.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
        given, wanted = lines[1], lines[2]
        diff = [i + 1 for i, (a, b) in enumerate(zip(dec, wanted)) if a != b]
        print(f'{day}  A {len(k["A"])}  B {len(k["B"])}  permutations {perm}  letters {len(dec)}  '
              f'same as line 1 {dec == given}  differing from the word at {diff}')
