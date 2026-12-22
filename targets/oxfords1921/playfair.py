"""Playfair decryption (I=J) with the square for each message: key.txt (HALCYON) for O1 and O2, key_O4.txt (PAKSTER) for O4,
key_W2.txt (YAPOCK) for W2. Used by replay.py and to rebuild decryption.txt: python3 playfair.py prints the digraph
decryption of each message in transcription.txt. A '?' in the transcription is a letter lost in the copy (see its header):
a pair that contains one has no value."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = {'O1': 'key.txt', 'O2': 'key.txt', 'O4': 'key_O4.txt', 'W2': 'key_W2.txt'}
def square(lab='O1'):
    rows = [l.split() for l in open(os.path.join(HERE, KEYS[lab]), encoding='utf-8') if l.strip() and not l.startswith('#')]
    return ''.join(''.join(r) for r in rows)
def pair(sq, a, b):
    if '?' in (a, b): return None
    a, b = a.replace('J', 'I'), b.replace('J', 'I')
    (ra, ca), (rb, cb) = divmod(sq.index(a), 5), divmod(sq.index(b), 5)
    if ra == rb: return sq[ra*5 + (ca-1) % 5] + sq[rb*5 + (cb-1) % 5]
    if ca == cb: return sq[((ra-1) % 5)*5 + ca] + sq[((rb-1) % 5)*5 + cb]
    return sq[ra*5 + cb] + sq[rb*5 + ca]
def messages():
    out = []
    for l in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        lab, g = l.rstrip('\n').split('\t'); out.append((lab, g.replace(' ', '')))
    return out
def digraphs(ct, lab='O1'):
    sq = square(lab); units = []
    for i in range(0, len(ct), 2):
        u = ct[i:i+2]
        v = pair(sq, u[0], u[1]) if len(u) == 2 else None
        units.append((u, v.lower() if v else None))
    return units
if __name__ == '__main__':
    for lab, ct in messages():
        print(lab, ' '.join(f'{u}={v}' if v else f'{u}=?' for u, v in digraphs(ct, lab)))
