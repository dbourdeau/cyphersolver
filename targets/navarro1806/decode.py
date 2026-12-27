"""Decode transcription.txt with key.tsv, sign by sign, nothing edited.

  python targets/navarro1806/decode.py            writes decryption.txt
  python targets/navarro1806/decode.py --check    exits 1 if decryption.txt is not this output"""
import pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent


def key():
    rows = [l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
    return {r[0]: r[1] for r in rows[1:]}


def lines():
    """(label, [sign, ...]) as transcribed, with the ? of doubtful signs"""
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            label, t = l.split(': ', 1)
            yield label, t.split()


def output():
    k = key()
    out = ['# Output of decode.py: key.tsv applied to transcription.txt, one value for each sign, nothing edited. "." = stop sign or point on the line. No word division in the cipher.']
    return '\n'.join(out + [label + ': ' + ''.join('.' if s == '.' else k[s.rstrip('?')] for s in t) for label, t in lines()]) + '\n'


if __name__ == '__main__':
    f = HERE / 'decryption.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == output(); print('decryption.txt', 'is' if ok else 'is NOT', 'the output of the key'); sys.exit(not ok)
    f.write_text(output(), encoding='utf-8'); print(output())
