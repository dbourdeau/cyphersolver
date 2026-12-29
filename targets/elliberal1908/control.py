"""Control: try all 120 ways to give the vowels a e i o u to the figures 1 to 5, with the figure words of all notices.
Counts how many different figure words are Spanish words (lang/lexicons/es.json.gz). Run from the repository root."""
import csv,gzip,itertools,json,pathlib,re,unicodedata
H=pathlib.Path(__file__).resolve().parent;R=H.parents[1]
def norm(w): return ''.join(c for c in unicodedata.normalize('NFD',w.lower().replace('ñ','\0')) if not unicodedata.combining(c)).replace('\0','ñ')
LEX={norm(w) for w in json.load(gzip.open(R/'lang/lexicons/es.json.gz'))}
W=set()
for p in H.glob('transcription_*.txt'):
    t=re.sub(r'(?m)^#.*\n','',p.read_text(encoding='utf8')); t=re.sub(r'<<.*?>>|\{[^}]*\}',' ',re.sub(r'~?-\n','',t),flags=re.S)
    W|={norm(w) for w in re.findall(r'\w+',t) if re.search('[1-5]',w) and re.search('[a-zñ]',w) and len(w)>=4 and not re.search('[06-9]',w)}
res=sorted(((sum(w.translate(str.maketrans('12345',''.join(v))) in LEX for w in W),''.join(v)) for v in itertools.permutations('aeiou')),reverse=True)
print(len(W),'different figure words of 4 signs or more; hits for the vowels of 1 2 3 4 5:')
for r in res[:4]: print(r[1],r[0])
assert res[0][1]=='uoiea'
