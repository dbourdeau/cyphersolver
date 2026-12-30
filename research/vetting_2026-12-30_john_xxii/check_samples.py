"""Apply the keys printed by Meister (1906) to the sample lines he prints beside them, and compare.

Shows only that the printed keys and samples agree. Transcribed from the page images of
archive.org/details/diegeheimschrift00meis, pp. 15, 17, 18, 20. '9' stands for the sign Meister prints for m on p. 18.
"""
NEXT = dict(zip('bfkpx' + 'aeiu', 'aeiou' + 'bfkx'))                            # no. 7, Rigaldi; p is also written for itself
HKLMN = dict(zip('hklmn', 'aeiou'))                                            # no. 8, consonants keep their own value too
REV = {**dict(zip('uoyea', 'aeiou')), **dict(zip('zxtsrqpn9lkhgfdcb', 'bcdfghklmnpqrstxz'))}   # no. 1
SECOND = dict(zip('cglqy', 'aeiou'))                                           # no. 4: second consonant after the vowel


def ambiguous(cipher, plain, key):
    """True when every sign is either its own value or the vowel the key gives (abbreviation strokes left out)."""
    return len(cipher) == len(plain) and all(p in (c, key.get(c)) for c, p in zip(cipher, plain))


def sub(text, key):
    return ''.join(key.get(c, c) for c in text)


c7 = 'sbnctksskmf pbtfr npxb sxnt df xrb prpxknckb dxcbtbnb qxf sxa sfcrftp hbafbntxr'
p7 = 'sanctissime pater nova sunt de vra provincia ducatana que sub secreto habeantur'
norm = lambda s: s.replace('v', 'u')
bad = [(c, p) for c, p in zip(c7.split(), norm(p7).split())
       if len(c) != len(p) or not all(y == NEXT.get(x, x) or (x == y == 'p') for x, y in zip(c, p))]
print('no. 7 ', c7, '->', p7, '|', 'agrees' if not bad else 'DIFFERS %s' % bad)

pairs8 = [('dmmlnk', 'domine'), ('hndlnl', 'audivi'), ('kt', 'et'), ('tlmnl', 'timui')]  # two words with strokes left out
for c, p in pairs8:
    print('no. 8 ', c, '->', p, '|', 'agrees' if ambiguous(c, norm(p), HKLMN) else 'DIFFERS')

c1 = 'zoudyffy9o kudog ore goc fyxynyo ago ledysyxe fulxdydudy'
p1 = 'beatissime pater ego rex sicilie ure notifico sanctitati'
print('no. 1 ', sub(c1, REV), '|', 'agrees' if sub(c1, REV) == p1 else 'DIFFERS')

# Meister prints no solution for no. 4. The clear text here is our own, by the rule in the letter; the last word (gc) is left out.
c4 = 'lncrlstq scntlsslmq pctrl gt dqmlnq syq'
p4 = 'incristo santissimo patri et domino suo'
print('no. 4 ', c4, '->', p4, '|',
      'fits the rule' if all(ambiguous(c, p, SECOND) for c, p in zip(c4.split(), p4.split())) else 'DIFFERS')
