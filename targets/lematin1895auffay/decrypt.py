"""Le Matin, 19 Aug 1895, 'B. B.' notice: Caesar shift. Each plaintext letter is written 15 places on
(a->p, e->t, j->y, ...), so deciphering moves each cipher letter 15 back (= 11 on).
Run: python decrypt.py  (writes decryption.txt and validation.tsv; prints the sibling check)."""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
SHIFT = 15

def dec(w):
    return ''.join(chr((ord(c.lower()) - 97 - SHIFT) % 26 + 97) if 'a' <= c.lower() <= 'z' else c for w_ in [w] for c in w_)

words = (HERE / 'cipher_words.txt').read_text(encoding='utf-8').split()
out = [f'{w}\t{dec(w)}' for w in words]
(HERE / 'decryption.txt').write_text(
    '# cipher word -> shift -15 (key: plain a = cipher p)\n' + '\n'.join(out) + '\n', encoding='utf-8')
reading = {'epgixg': 'partir', 'Pjuupn': 'Auffay', 'yjhfjpj': "jusqu'au", 'yt': 'je', 'ipxbt': "t'aime"}
rows = []
for w in words:
    for c, p in zip(w.lower(), dec(w)):
        rows.append(f'{c}\t{p}')
(HERE / 'validation.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('\n'.join(out))
# Sibling check: the same shift on the recurring groups of the B. B. series (Feb-Aug 1895)
sib = ['idjydjgh', 'ipxbt', 'ipsbt', 'trgxkto', 'rdchxvct', 'epgito', 'pdgat', 'htcixbtci', 'Kdepgtci', 'Pidx', 'bpkxt',
       'hpbtsx', 'trgxi', 'tbqgpiilitg', 'stepgi', 'atiige', 'Ktcto', 'sxbpcrut', 'bxcjxi', 'upx', 'ydjgh', 'vtcixaat',
       'etgbxhhxdc', 'Epgsde', 'udj', 'uprwt']
print('siblings:', ' '.join(f'{s}={dec(s)}' for s in sib))
