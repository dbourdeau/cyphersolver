"""decode_signs2.py SIGNS_TXT : raw decode of a shape-label transcription (20 Dec 2026, Part B records), to stdout.

decode_signs.py's table unchanged, plus the labels the R9633-R9651 transcriptions of 20 Dec 2026 added, each given the
value of the reference sign it is a variant of, or left unvalued (printed <label>):
  cf = 3f (a)     iT, T = the ⊥ of decode_lot3.py (r)     z3 = Z without cross-stroke, Z's (a|s|c)     Qc = Q (s)
  Pcap = P (f|s)  X (looped x without subscript o) = X (h)
  unvalued: p, p=, b=, b-, bt, y=, Ko, /  (not in Tomokiyo's table as transcribed; kept as holes)
A lower-case group starting with b that is not in the key is tried as v (the curled v and a closed-bowl b look alike at
the start of a group) and printed with a trailing ° so the substitution is visible. Nothing else is edited."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import decode_signs as D
SIGN = dict(D.SIGN); SIGN.update({'cf':'a', 'iT':'r', 'T':'r', 'z3':'(a|s|c)', 'Qc':'s', 'Pcap':'(f|s)'})
NULLS = D.NULLS
def main():
    K = D.load_key(os.path.join(D.HERE, '..', 'key_codes.tsv')); unk = {}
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
            if re.fullmatch(r'b[aeiou][a-z]?', t0) and ('v' + t0[1:]) in K: out.append(' ' + K['v' + t0[1:]] + '° '); continue
            out.append(' <' + t0 + '> '); unk[t0] = unk.get(t0, 0) + 1
        print(ref, re.sub(' +', ' ', ''.join(out)).strip())
    print('# unknown groups:', ' '.join('%s×%d' % kv for kv in sorted(unk.items(), key=lambda kv: -kv[1])))
if __name__ == '__main__': main()
