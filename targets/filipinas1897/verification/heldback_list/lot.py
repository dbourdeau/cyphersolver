"""Lot of the telegrams held back as test of the finished key. Seed = SHA-256 of FOR_SECOND_COPY.tsv (not chosen by me).
Drawn from the telegrams that did not serve to build the tables frozen in freeze5 (T1b, T2b, civil disk).
Out of the draw: everything in freeze5/READINGS_extended.txt (it built T1b/T2b) ; f8780_im289 (its first page did) ; f9361_im738 (gave two T1 values) ;
f6208_im188, f8662_im962, f8662_im964 (other systems, every number built the key)."""
import hashlib,random
seed=hashlib.sha256(open('FOR_SECOND_COPY.tsv','rb').read()).hexdigest()
army='f8780_im260 f8780_im269 f8780_im273 f8780_im278 f8780_im297 f9354_im266 f9354_im278 f9354_im288 f9354_im289 f9354_im294 f9354_im295 f9361_im665 f9361_im689 f9361_im691 f9361_im696 f9361_im704 f9361_im707 f9361_im717 f9361_im720 f9361_im731 f9361_im735 f9361_im764 f6208_im176 f6208_im179 f6208_im180'.split()
civil='f9361_im664 f9361_im687 f9361_im692 f6208_im177 f6208_im182 f8780_im034 f8662_im916 f8662_im926 f8662_im927 f8662_im929 f8662_im932 f8662_im936 f8662_im940 f8662_im947'.split()
r=random.Random(seed)
a=sorted(r.sample(army,11)); c=sorted(r.sample(civil,4))
print('seed',seed); print('army, 11 of',len(army),':',' '.join(a)); print('civil, 4 of',len(civil),':',' '.join(c))
