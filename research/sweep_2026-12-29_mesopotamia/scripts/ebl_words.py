"""eBL Zenodo dump (record 10018951): editors' words for cipher or unread writing in notes, descriptions, publication, atf comments."""
import json,re,sys,collections
d=json.load(open(sys.argv[1],encoding='utf8'))
pat=re.compile(r"crypt|cipher|cypher|secret|numerical writ|number.?syllab|gibberish|nonsens|unintellig|undeciph|unidentified script|unknown script|pseudo.?(script|inscr|cun)|mirror|revers(ed|e) writ|playful|enigma|unusual (type|writ|orth|sign)|rebus|gematri|numerolog",re.I)
print('fragments',len(d)); c=collections.Counter()
for f in d:
    parts={'desc':f.get('description') or '','notes':(f.get('notes') or {}).get('text',''),'intro':(f.get('introduction') or {}).get('text',''),'pub':f.get('publication') or '',
      'atf':'\n'.join(l for l in (f.get('atf') or '').split('\n') if l.startswith('#'))}
    for k,s in parts.items():
        for m in pat.finditer(s):
            c[m.group(0).lower()]+=1
            print(f['_id'],k,'|',s[max(0,m.start()-90):m.end()+110].replace('\n',' ')); break
print(c)
