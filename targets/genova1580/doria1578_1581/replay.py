"""Replay for docs/_replay.py: the keys used by decode.py over the two transcriptions, against reading_238.md and reading_77.md."""
import importlib.util
from pathlib import Path
HERE=Path(__file__).resolve().parent
_s=importlib.util.spec_from_file_location('decode_'+HERE.name,HERE/'decode.py');dec=importlib.util.module_from_spec(_s);_s.loader.exec_module(dec)
DIVIDED=False;POLYPHONY={}
SOURCES={'key':'../idiaquez1577/doria1577/key.tsv, ../mendoza1581/key.tsv, ../mendoza1581/key-additions.tsv, ../mendoza1582/key-additions.tsv, key_additions.tsv',
 'transcription':'transcription_238.txt, transcription_77.txt','reading':'reading_238.md, reading_77.md'}
num=lambda t:t.translate(str.maketrans('0123456789','abcdefghkl'))
def _v(g):
    v=dec.dec(g);return None if '<' in v else num(dec.norm(v)) or ''
def mechanical():
    out=[]
    for n in ('238','77'):
        row=[(g,_v(g)) for x in dec.words(HERE/f'transcription_{n}.txt') for g in x[2].split('·') if g]
        out.append((n,[[(g,v) for g,v in row if v!='']]))
    return out
def reading():
    return {n:' '.join(f'[{num(dec.norm(t))}w]' if h else num(dec.norm(t)) for t,h in dec.read(n)) for n in ('238','77')}
