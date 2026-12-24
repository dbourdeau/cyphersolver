"""Decode group1445_runs.tsv with the keys of felicista_keys.py (run from a folder holding quad.npy)."""
import os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import felicista_keys as F
from itertools import groupby
L=[l.rstrip('\n').split('\t') for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'group1445_runs.tsv'),encoding='utf8') if l[0]!='#']
for (k,s),g in groupby(L,lambda r:(r[0],r[1])):
    d=F.KEYS[k]; print(s,'['+k+']',' / '.join(' '.join(''.join(d.get(str(int(x)) if x.isdigit() else x,'·') for x in w.split('-')) for w in r[2].split()) for r in g))
print('DCXXI.5.501.1, 6.565.2, 7.656.1, 4.385.2 [Escudero, letters]',F.esc('MI7WKI RSTSFOUI FSKTIK VWFFOIE BSFWUFC7 MI8I ESMW QCWFKOUOI TS NWMWHW UFORDIVWM LOFWKTW MSBWKTWFES EC QSKDS HMW7W OKCFFSDW / HIFROFOI FCVOI / LOQCSM / UWFWBSI PSFFSFI WFSMMWKI QCSBWFW'))
