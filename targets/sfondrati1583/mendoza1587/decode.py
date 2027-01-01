"""Applies the keys of the general cipher Cg.12 in this target (../olivares1585/key.tsv, then known_codes.tsv here and the two lists of
../genova1416_161, key-published-codes.tsv and key-after-measure.tsv) to signs_5.txt and signs_7.txt, sign by sign, nothing corrected.
Usage: python decode.py [--check]   writes decryption_5.txt and decryption_7.txt (--check: compares only). ? = no value; <..> = in clear.
The signs are in the notation of ../dudout/mendoza1587_1419_5/copies/SIGNS.md; its ! (a dot above) is : in key.tsv. The decoder is that of ../olivares1585/decode.py."""
import importlib.util,re,sys
from pathlib import Path
H=Path(__file__).resolve().parent
_s=importlib.util.spec_from_file_location('olivares1585_decode',H.parent/'olivares1585/decode.py');O=importlib.util.module_from_spec(_s);_s.loader.exec_module(O)
CODES=dict(l.split('\t')[:2] for l in (H/'known_codes.tsv').read_text(encoding='utf-8').splitlines() if l and l[0]!='#')
for f in ('key-published-codes.tsv','key-after-measure.tsv'):
    for l in (H.parent/'genova1416_161'/f).read_text(encoding='utf-8').splitlines()[1:]:
        if l and l[0]!='#': CODES.setdefault(*l.split('\t')[:2])
def value(t):
    t=t.replace('!',':').replace('?','')
    b=t.rstrip("^,':;")
    for k in (b,b.lower()):
        if k in CODES: return CODES[k]+('s' if '^' in t[len(b):] else '')
    m=re.fullmatch(r'(.+\+)\.(.*)',t)          # two vowel marks: 14+. = tio
    return O.dec(m[1])[0]+'o'+O.dec('8'+m[2])[0][1:] if m else O.dec(t)[0] or '-'
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8');same=True
    for n in '57':
        o=[f'# EST,LEG,1419,{n}: output of the key over signs_{n}.txt, sign by sign, nothing corrected. <..> = in clear; ? = no value; - = cancelled.'];N=q=0
        for l in (H/f'signs_{n}.txt').read_text(encoding='utf-8').splitlines():
            if '\t' not in l or l[0]=='#': continue
            a,b=l.split('\t',1);r=[t if t[0]=='<' else value(t) for t in re.findall(r'<[^>]*>|\S+',b)]
            o.append(a+'\t'+' '.join(r));N+=sum(x[0]!='<' for x in r);q+=r.count('?')
        f=H/f'decryption_{n}.txt';t='\n'.join(o)+'\n'
        if '--check' in sys.argv: same&=f.read_text(encoding='utf-8')==t
        else: f.write_text(t,encoding='utf-8',newline='\n')
        print(f'1419,{n}: {N} signs, {q} without a value')
    if '--check' in sys.argv: print('same' if same else 'FILES DIFFER');sys.exit(not same)
