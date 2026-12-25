"""decode_signs.py SIGNS_TXT : raw decode of a shape-label transcription (20 Dec 2026), printed to stdout.

The sign table is dudout/scripts/decode_lot3.py's (unchanged values, look-alike alternatives kept as (x|y)) plus four
signs of Tomokiyo's alphabet table that are also in ../alpha.py or R9653_cipher.txt: e9 = c, E = e (crossed curl),
xm = m (Tomokiyo's "✗"), 3f = a. Code groups from ../key_codes.tsv (notes stripped). Struck passages {struck: ...},
clear words (=word), nulls and '?' doubt marks are dropped or kept as in decode_lot3.py. Nothing is edited."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SIGN = {'n':'a','Z':'(a|s|c)','b':'b','z':'c','4':'e','y':'e','3':'(d|e)','oo':'d','P':'(f|s)','L':'g','X':'h','x':'h',
        'mo':'h','ai':'i','9':'l','B':'(m|r)','&':'n','t4':'n','#':'o','ao':'p','tt':'(p|n)','g':'(r|y)','Q':'s','q':'(s|t)',
        'Yo':'(s|t)','Lo':'t','m':'v','o':'x','xo':'s','A':'z','OO':'g','U':'(u|v)','⊥':'r','3f':'a','gp':'y',
        'e9':'c','E':'e','xm':'m'}
NULLS = {'ll', '#t', '#o'}
def load_key(p):
    K = {}
    for line in open(p, encoding='utf-8').read().splitlines()[1:]:
        if '\t' not in line: continue
        c, v = line.split('\t', 1)
        K[c.rstrip('?')] = re.sub(r'\s*\[.*$', '', v).strip()
    return K
def main():
    K = load_key(os.path.join(HERE, '..', 'key_codes.tsv')); unk = {}
    for line in open(sys.argv[1], encoding='utf-8'):
        if line.startswith('##'): print(line.strip()); continue
        if line.startswith('#') or not line.strip(): continue
        line = re.sub(r'\{struck:[^}]*\}', ' ', line)
        f = line.split(); ref, toks = f[0], f[1:]; out = []
        for t in toks:
            t0 = t.rstrip('?')
            if t0 in NULLS: continue
            if t0.startswith('='): out.append(' «' + t0[1:] + '» '); continue
            if t0.startswith('['): out.append(' … '); continue
            if t0 in SIGN: out.append(SIGN[t0]); continue
            if t0 in K: out.append(' ' + K[t0] + ' '); continue
            out.append(' <' + t0 + '> '); unk[t0] = unk.get(t0, 0) + 1
        print(ref, re.sub(' +', ' ', ''.join(out)).strip())
    print('# unknown groups:', ' '.join('%s×%d' % kv for kv in sorted(unk.items(), key=lambda kv: -kv[1])))
if __name__ == '__main__': main()
