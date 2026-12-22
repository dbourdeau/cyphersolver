"""python3 build.py : writes key.tsv and the two decryption files from the transcriptions (final key = frozen key + six code words set after the test)."""
import sys,pathlib
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H/'verification'/'frozen')); sys.dont_write_bytecode=True
from key import KEY,code,toks,num
from collections import Counter
LATE={27:'et',110:'che',116:'con',201:'ministro',216:'re',218:'republica'}
NOTE={110:"the decipherer writes 'perche' every time; the sense wants 'che' nearly everywhere",116:'blotted in the decipherment ("qu"); from the sense',216:"the decipherer writes 'i x' over a blot, then 'Re'",
 184:"the decipherer writes 'Emperatriz Leonora'",197:"left out by the decipherer in D/0041 l. 1, 'mantoana' (197 70) in l. 29",228:'V.E.',229:'V.Exc.',230:'S.r (S.ra after la)'}
K={**KEY,**LATE}
ds={}
for d in ('D0040','D0043'):
    L=toks(H/f'transcription_{d}.txt'); ds[d]=Counter(num(t) for l in L for t in l if num(t) is not None and not t.endswith('x'))
    with open(H/f'decryption_{d}.txt','w') as f:
        f.write('# unedited output of key.tsv, one line per cipher line; [C] = the capital C of the original\n')
        for l in L: f.write(' '.join('' if t.endswith('x') else '/' if t=='/' else K.get(num(t),'[%s]'%t) if num(t) is not None else '[%s]'%t for t in l).replace('  ',' ')+'\n')
with open(H/'key.tsv','w') as f:
    f.write('number\tvalue\tin_D0040\tin_D0043\tstatus\tnote\n')
    for n in sorted(K):
        a,b=ds['D0040'][n],ds['D0043'][n]
        s='set after the test, from D/0043-0045' if n in LATE else 'from D/0040-0041, before the test' if a else 'row pattern, seen in D/0043' if b else 'row pattern only, not seen'
        f.write(f'{n}\t{K[n]}\t{a}\t{b}\t{s}\t{NOTE.get(n,"-")}\n')
    f.write(f'C\tS.A.S. (title of the Duke)\t1\t{sum(l.count("C") for l in toks(H/"transcription_D0043.txt"))}\tfrom both pairs\twritten as a capital letter, not a number\n')
