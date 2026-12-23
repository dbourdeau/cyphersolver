"""German 4-gram model from the German passages of Groen van Prinsterer I (DBNL text on disk)."""
import re, unicodedata, pickle, collections
import sys, os
# usage: python3 lm_de.py <plain text of Groen van Prinsterer, Archives, 1st series I (DBNL)>  -> german_corpus.txt beside this script
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(sys.argv[1], encoding='utf8').read()
DE = set('und das die der den zu ist nit nicht wir ich ihr sich auch mit von uns so wie dan haben werden sein wol'.split())
keep = []
for para in t.split('\n'):
    w = re.findall(r"[a-zA-ZäöüÄÖÜß]+", para.lower())
    if len(w) >= 8 and sum(x in DE for x in w) / len(w) > 0.15: keep.append(para)
s = ' '.join(keep)
s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c)).replace('ß', 'ss')
s = re.sub('[^a-z]', '', s)
c4 = collections.Counter(s[i:i+4] for i in range(len(s) - 3))
print(len(s), 'letters of German')
open(os.path.join(HERE, 'german_corpus.txt'), 'w').write(s)
