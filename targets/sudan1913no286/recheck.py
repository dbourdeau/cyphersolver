"""Reproduce earlier and later readings at the same boundaries by group."""
from pathlib import Path
import runpy, csv
here=Path(__file__).resolve().parent
legacy=runpy.run_path(str(here.parent/'sudan1913/verification/key_test.py'))
replay=runpy.run_path(str(here/'replay.py'))
s=dict(replay['transcripts']())['286-a']
base=legacy['pairs'][3][0]
def load(filename):
    with (here/'evidence'/filename).open(encoding='utf-8') as f:
        return ''.join(x['reading'].lower() for x in csv.DictReader(f,delimiter='\t'))
assert s==load('ADJUDICATED_GLYPHS.tsv')
cold=load('COLD_GLYPHS.tsv')
assert base[36]=='g' and s[37]==cold[37]=='q'
assert len(base)==49 and len(cold)==len(s)==50
for title,trial in [('original',base),('q only',base[:36]+'q'+base[37:]),('cold',cold),('collated',s)]:
    print(title,len(trial))
    x,y=trial[-24:],'vernmentlandatbagtirstop'
    k=legacy['fit_reciprocal'](x,y)
    print(legacy['paired'](k))
    print(legacy['decode'](k,x),sum(k.get(a)==b for a,b in zip(x,y)),len(y))
    print(legacy['calibration'](k,[(trial[1:17],'hewnsonhasjustin')]))
    k.update({'z':'c','c':'z'})
    print(legacy['decode'](k,trial))
    if trial!=base:assert k==replay['keys']()['286']
    if trial==s:assert legacy['decode'](k,trial)==(here/'decryptions/286.txt').read_text(encoding='utf-8').strip()
