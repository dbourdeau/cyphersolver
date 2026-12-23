"""Playfair decryption with the square in key.txt (I=J). Used by replay.py and to rebuild decryption.txt:
python3 playfair.py prints the digraph decryption of each message in transcription.txt."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
def square():
    rows = [l.split() for l in open(os.path.join(HERE, 'key.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
    return ''.join(''.join(r) for r in rows)
def pair(sq, a, b):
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
def digraphs(ct):
    sq = square(); units = []
    for i in range(0, len(ct), 2):
        u = ct[i:i+2]; units.append((u, pair(sq, u[0], u[1]).lower() if len(u) == 2 else None))
    return units
if __name__ == '__main__':
    for lab, ct in messages():
        print(lab, ' '.join(f'{u}={v}' if v else f'{u}=?' for u, v in digraphs(ct)))
