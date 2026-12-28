"""Adapter for docs/_replay.py: key.tsv applied to transcripts/no07_v4.txt, against reading_it.txt, run by run.
Word division is not marked in the cipher. Nulls (4, 1, HEART) read as nothing. 5 = bb and 7 = z are the key's
doubled/simple consonants; the one b written with 5 in 'nbascadore' is declared as polyphony. Clear words in ( ) are left out."""
import os,re,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import importlib.util
_s=importlib.util.spec_from_file_location('decode7',os.path.join(HERE,'decode.py')); D=importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED=False
POLYPHONY={'5':['b']}
SOURCES={'key':'key.tsv','transcription':'transcripts/no07_v4.txt','reading':'reading_it.txt'}
def mechanical():
    K=D.key(); return [(lab,[[(s,K.get(s)) for s in r]]) for lab,r in D.runs()]
def reading():
    out={}
    for l in open(os.path.join(HERE,'reading_it.txt'),encoding='utf-8'):
        m=re.match(r'(L\d\d\.\d) (.*)',l)
        if m: out[m.group(1)]=re.sub(r'\([^)]*\)',' ',m.group(2))
    return out
