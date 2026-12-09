"""Planted control for prog.py: put real German under the slip's cipher positions, enciphered with the archivist's
Oxenstierna-Rutgersius table (R4328), keeping the slip's layout of clear words and breaks."""
import re,sys,random
import pathlib
REPO=str(pathlib.Path(__file__).resolve().parents[3])   # the repository root
sys.path.insert(0, REPO)
from lang import lm
key={}
def row(letters,start,step):
    for i,c in enumerate(letters): key.setdefault(c,[]).append(start+i*step)
row('abcdef',3,3);row('abcdef',21,3);row('ghiklm',5,3);row('ghiklm',23,3);row('nopqrs',7,3);row('nopqr',25,3);key['s'].append(39)
row('tuwxyz',41,2);row('abcdef',40,6);row('abcdef',76,6);row('ghiklm',42,6);row('ghiklm',78,6);row('nopqrs',44,6);row('nopqrs',80,6);row('tuwxyz',53,2);row('tuwxyz',65,2)
plain=lm.norm("""und haben dieselben etliche schiffe mit volck und munition nach der insel geschickt welche daselbst
eine schantz aufwerfen und den hafen besetzen sollen damit der feind keinen zugang mehr haben moge es wird auch gesagt
dass der konig selbsten in kurtzem dahin kommen werde""",'early',spaces=False)
rnd=random.Random(7); toks=re.findall(r'\[[^\]]*\]|\||\d+',open('slip.stream',encoding='utf8').read()); i=0; out=[]
for t in toks:
    if t.isdigit(): out.append(str(rnd.choice(key[plain[i]]))); i+=1
    else: out.append(t)
open('plant.stream','w',encoding='utf8').write(' '.join(out)); print(i,'letters planted:',plain[:i])
