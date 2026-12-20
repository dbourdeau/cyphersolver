"""Mechanical decryption of the philip1556 panel: key_G.tsv applied sign by sign to transcription.txt, nothing corrected.
Usage (from the target folder): python3 scripts/decrypt.py key_G.tsv transcription.txt > decryption.txt
Each sign is replaced by the key's value. A null is written <null>; a sign with no value is written <sign>.
A value followed by ~ is a sign whose transcribed label the reading also takes with another value (key_G.tsv,
panel_alternatives); the decryption still prints the key's value only. Multi-word code values are joined with _."""
import sys

def load_key(path):
    key = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or line.startswith('sign\t') or not line.strip():
            continue
        f = line.rstrip('\n').split('\t')
        key[f[0]] = (f[1], f[2] if len(f) > 2 else '')
    return key

def decrypt_line(key, signs):
    out = []
    for g in signs:
        if g not in key:
            raise SystemExit('sign not in key: ' + g)
        v, alt = key[g]
        if v == 'NULL':
            out.append('<null>')
        elif v == '?':
            out.append('<' + g + '>')
        else:
            out.append(v.replace(' ', '_') + ('~' if alt else ''))
    return out

if __name__ == '__main__':
    key = load_key(sys.argv[1])
    print('# philip1556: unedited output of key_G.tsv applied to transcription.txt by scripts/decrypt.py (one line per manuscript line).')
    print('# <null> null; <sign> no value in the key; v~ the key value of a label the reading also takes with another value.')
    for l in open(sys.argv[2], encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        f = l.split()
        print(f[0], ' '.join(decrypt_line(key, f[1:])))
