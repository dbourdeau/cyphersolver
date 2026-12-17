# Corpus d'espagnol 1880-1930 (Project Gutenberg, domaine public) : en-tetes retires, hachages, comptes. Python pur. Usage : python3 -I build_corpus_es1900.py [books_folder]; writes corpus-es1900-letters.txt and MANIFEST.json in the current folder
import os,re,hashlib,unicodedata,json
import sys
B=sys.argv[1] if len(sys.argv)>1 else 'gutenberg-books/'  # folder holding pg<id>/pg<id>.txt for each id in the manifest (https://www.gutenberg.org/cache/epub/<id>/pg<id>.txt)
if not B.endswith('/'): B+='/'
ids=[d[2:] for d in sorted(os.listdir(B)) if d.startswith('pg')]
man=[];corpus=[]
for i in ids:
    p=B+'pg'+i+'/pg'+i+'.txt'; raw=open(p,'rb').read(); t=raw.decode('utf-8',errors='ignore')
    a=t.find('*** START OF'); b=t.find('*** END OF')
    if a>=0: a=t.find('\n',a)
    body=t[a:b] if a>=0 and b>a else t
    body=unicodedata.normalize('NFD',body.lower()).replace('ñ','n'); body=re.sub(r'[^a-z]','',''.join(c for c in body if unicodedata.category(c)!='Mn' or c=='̃'))
    m=re.search(r'Title: (.*)',t); au=re.search(r'Author: (.*)',t)
    man.append({'id':i,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'letters':len(body),'title':(m.group(1).strip() if m else '')[:70],'author':(au.group(1).strip() if au else '')[:40]})
    corpus.append(body)
open('corpus-es1900-letters.txt','w').write('\n'.join(corpus))
json.dump(man,open('MANIFEST.json','w'),ensure_ascii=False,indent=1)
print(sum(x['letters'] for x in man),'lettres,',len(man),'livres')
for x in man: print(x['id'],x['letters'],x['author'][:28],'|',x['title'][:40])
