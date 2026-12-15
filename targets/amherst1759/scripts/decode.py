"""Decoder for the Prideaux-Amherst 1759 letter cipher, rule inferred from passage 1 only
(Prideaux to Amherst 8 June 1759, LAC C-12845 image 409, glossed in the margin).
Alphabet of 25 signs: a-z without j and v, plus '&' (j->i, v->u in plaintext).
Plaintext index n = 5g + c (g = n // 5, c = n % 5). Cipher index = (5c + g + 1 + (i + phase) mod 5) mod 25,
where i counts cipher letters from the start of the passage. Usage: decode.py FILE [phase]"""
import sys
A = "abcdefghiklmnopqrstuwxyz&"
def enc_idx(n, i):
    g, c = divmod(n, 5)
    return (5 * c + g + 1 + i % 5) % 25
DEC = {}
for i in range(5):
    for n in range(25):
        DEC[(i, A[enc_idx(n, i)])] = A[n]
def decode(signs, phase=0):
    return ''.join(DEC.get(((k + phase) % 5, s), '?') for k, s in enumerate(signs))
def read(path):
    t = []
    for line in open(path):
        if line.startswith('#'): continue
        t += [s for s in line.split() if s in A or s == '?']
    return t
if __name__ == '__main__':
    signs = read(sys.argv[1]); ph = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    print(decode(signs, ph))
