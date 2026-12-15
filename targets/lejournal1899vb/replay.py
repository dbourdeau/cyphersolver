"""Replay Le Journal, catalogue 10580. Only printed numbers enter the key."""
import csv
import re
from pathlib import Path
HERE=Path(__file__).resolve().parent
DIVIDED=False
POLYPHONY={}
SOURCES={'key':'key.tsv','transcription':'transcription.txt','reading':'reading.md'}
LABEL='1899-11-25'
def read(name):
    return (HERE/name).read_text(encoding='utf-8')
def table(name):
    return {r['number']:r['letter'] for r in csv.DictReader(read(name).splitlines(),delimiter='\t')}
def pairs():
    key=table('key.tsv')
    return [(x,key[x]) for x in re.findall(r'[0-9]+',read('transcription.txt'))]
def mechanical():
    key=table('key.tsv')
    words=[]
    for unit in re.findall(r'[0-9]+|[^\W\d_]+',read('transcription.txt')):
        if unit.isdigit(): words.append([(unit,key[unit])])
        else: words.append([(None,unit)])
    return [(LABEL,words)]
def reading():
    return {LABEL:' '.join(s[2:] for s in read('reading.md').splitlines() if s.startswith('> '))}
def decode():
    key=table('key.tsv')
    return re.sub(r'[0-9]+',lambda m:key[m.group()].upper(),read('transcription.txt'))
def measures():
    words=' '.join(re.findall(r'\*\*([^*]+)\*\*',reading()[LABEL])).split()
    holes=[w for w in words if '[' in w]
    return words,holes
def files():
    return {'decryption.txt':decode(),
            'validation.tsv':'# model: fr-modern\n# source: transcription.txt, key.tsv, every number in print order\n'+
            ''.join(c+'\t'+v+'\n' for c,v in pairs()),
            'numbers.txt':' '.join(c for c,v in pairs())+'\n'}
if __name__=='__main__':
    for name,expected in files().items():
        assert read(name)==expected,name
    words,holes=measures()
    print(len(words)-len(holes),'of',len(words),'cipher words without a supply. Holes:',holes)
    f=table('first.tsv')
    print('First key on last three runs:', ''.join(f[c] for c,_ in pairs()[-12:]))
    print('First key on 18 November: Ré'+''.join(f[c] for c in ('1','14','8','16')))
