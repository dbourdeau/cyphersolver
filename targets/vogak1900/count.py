"""Count the code groups in transcription.txt: groups, distinct groups, letters, and the letters c, q, w."""
import re,pathlib,collections
D=pathlib.Path(__file__).resolve().parent
G=[]
for l in (D/'transcription.txt').read_text(encoding='utf8').splitlines():
    if l.startswith('#') or not l.strip(): continue
    l=re.sub(r'\[[^\]]*\]','',l); l=re.sub(r'\((\w) or \w\)',r'\1',l)
    G+=l.split()[2:]
C=collections.Counter(''.join(G))
print(len(G),'groups;',len(set(G)),'distinct;',sum(C.values()),'letters; c q w:',C['c'],C['q'],C['w'])
print('most frequent:',collections.Counter(G).most_common(5))
