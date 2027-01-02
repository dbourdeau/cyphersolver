"""Replay for docs/_replay.py: hinojosa1615/key.tsv over the transcription of the letter of 1615, against hinojosa1615/reading.md.
Not replayed here: the letters of 1610, whose text is the decipherment of the time (score.py compares the key with it)."""
import importlib.util,re
from pathlib import Path
HERE=Path(__file__).resolve().parent/'hinojosa1615'
_s=importlib.util.spec_from_file_location('decode_hinojosa1615',HERE/'decode.py');dec=importlib.util.module_from_spec(_s);_s.loader.exec_module(dec)
DIVIDED=True;POLYPHONY={}
SOURCES={'key':'hinojosa1615/key.tsv (key.tsv and key_added_after_test.tsv, with 22 = c and the values of 1615)',
 'transcription':'hinojosa1615/transcription.txt','reading':'hinojosa1615/reading.md'}
NUM={'2':'dos','15':'quinze'}
def mechanical():
    W=[]
    for _,s in dec.words():
        W.append([(t,x if t is None else None if x is None or dec.CUT in x or x=='\u00b7' else NUM.get(x,x)) for t,x,_ in s if x!=''])
    return [('hinojosa1615',W)]
def reading():
    t=(HERE/'reading.md').read_text(encoding='utf-8').split('(issue #6015).')[1]
    t=t.replace('{Some lines in clear, then the postscript:}','')
    return {'hinojosa1615':re.sub(r'[{}]','',t)}
