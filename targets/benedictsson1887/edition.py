"""Run python3 edition.py path/to/svediakorp-informal-diaries-txt.zip from the linked Swedish Diachronic Corpus."""
from pathlib import Path
from zipfile import ZipFile
import unicodedata as u,re,hashlib,csv
import sys
folder=Path(__file__).resolve().parent
def letters(s):
 return re.sub('[^a-z]','',u.normalize('NFKD',s.casefold().replace('ø','o').replace('æ','a').replace('ä','a').replace('aa','a')))
with ZipFile(sys.argv[1]) as z:
 f=next(s for s in z.namelist() if 'StoraBokenIII' in s)
 data=z.read(f);s=data.decode();t=letters(s)
 print(f,hashlib.sha256(data).hexdigest(),len(t))
 print('Name checks')
 for w in ['Nansen','Peter Nansen','Brock','Wessely','Vessely','Wesseli','Burgtheat','Burgteat','Karlsbad','Carlsbad','Bryllup','Politiken','Annnekskirken','Annekskirken','Annekskirke','Anneksskirke']:
  print(w,t.count(letters(w)))

 for k in ['U','L']:
  rows=[r['reading'] for r in csv.DictReader((folder/'reading.tsv').open(encoding='utf8'),delimiter='\t') if r['line'][0]==k]
  parts=[letters(x) for x in ' '.join(rows).split('[…]')]
  hits=[p[i:i+16] for p in parts for i in range(max(0,len(p)-15)) if p[i:i+16] in t]
  print(k, '16-letter window hits',len(hits),'of',sum(max(0,len(p)-15) for p in parts),hits[:10])
