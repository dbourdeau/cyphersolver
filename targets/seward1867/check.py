"""Decode Seward's No. 1 cable to Yeaman (12 Jan [1867]) with the State Department code sheet (WE028, the = 1385) and
compare it with the plain text printed in 1898 (Senate Report 816, 55th Congress, 2d session, p. 4).

Table: targets/morris1813/beling/key/codebook_M97_13_transcription.csv, column `reading`, unchanged.
Rule: "Cross" doubles the last letter of the group before it (the remark "+ under the last figure doubles the last
letter" that Weber prints for the related codes WE023-WE026; a "+" cannot be telegraphed, so it is spelled out).
Control: 1,000 tables made by permuting the table's readings among its numbers (seed 1867); a table "fits" when its
decode, with runs of a doubled letter collapsed, equals the printed text collapsed in the same way.

  python targets/seward1867/check.py
"""
import csv, pathlib, random, re

HERE = pathlib.Path(__file__).resolve().parent
TABLE = HERE.parent / 'morris1813/beling/key/codebook_M97_13_transcription.csv'
PRINTED = 'Tell Raaslof haste important'


def load_ct():
    return (HERE / 'ciphertext.txt').read_text(encoding='utf-8').split()


def load_key():
    with open(TABLE, newline='', encoding='utf-8') as f:
        return {int(r['code_number']): r['reading'] for r in csv.DictReader(f)}


def decode(tokens, key):
    out, parts = '', []
    for t in tokens:
        if t == 'Cross':
            parts.append('(%s)' % out[-1])
            out += out[-1]
        else:
            v = key.get(int(t), '?')
            parts.append(v)
            out += v
    return out.lower(), parts


def collapse(s):
    return re.sub(r'(.)\1+', r'\1', re.sub('[^a-z]', '', s.lower()))


def main():
    ct, key = load_ct(), load_key()
    text, parts = decode(ct, key)
    print('numbers:', len([t for t in ct if t != 'Cross']), ' crosses:', ct.count('Cross'))
    print('values: ', ' | '.join(parts))
    print('decryption:', text)
    print('printed 1898:', PRINTED)
    target = collapse(PRINTED)
    print('decode = print (doubled letters collapsed):', collapse(text) == target)
    codes = sorted(key)
    vals = [key[c] for c in codes]
    rng = random.Random(1867)
    hits = 0
    for _ in range(1000):
        rng.shuffle(vals)
        hits += collapse(decode(ct, dict(zip(codes, vals)))[0]) == target
    print('shuffled tables giving the printed text: %d of 1000' % hits)


if __name__ == '__main__':
    main()
