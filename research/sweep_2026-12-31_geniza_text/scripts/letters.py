"""letters.py : pick the untranscribed Cambridge letters most likely to hold a cipher (India trade, Coptic numerals, Ibn Ezra, secrecy) and fetch their images"""
import csv,re,sys,os,json
sys.path.insert(0,'/tmp/claude-0/s/285542918479/scratchpad/tool'); from pf import get
csv.field_size_limit(10**9); D='/tmp/claude-0/s/285542918479/scratchpad/'
r=list(csv.DictReader(open(D+'data/documents.csv',encoding='utf-8-sig')))
P=re.compile(r'Coptic|Greek|India|Aden|Yemen|Ibn Ezra|secret message|secret letter|[Cc]onfidential|Do not tell|do not tell|burn after|unidentified (script|signs|letters)|Ḥalfon b\. Net|Halfon b\. Net|Madmun|Maḍmūn|Ben Yiju|Yijū|Qūṣ|ʿAydhāb|Goitein.s (attention|index)|cipher|symbol')
q=[x for x in r if x['type']=='Letter' and x['has_transcription']=='N' and 'cudl' in x['iiif_urls'] and P.search(x['description']+' '+x['tags'])]
print(len(q),flush=True)
if len(sys.argv)>1:
    os.makedirs(D+'letters',exist_ok=True); ok=0
    for x in q:
        for u in re.findall(r'cudl\.lib\.cam\.ac\.uk/iiif/([\w-]+)',x['iiif_urls'])[:2]:
            for s in (1,2):
                o=f"{D}letters/{int(x['pgpid']):05d}_{u}_{s}.jpg"
                if get(f'https://images.lib.cam.ac.uk/iiif/{u}-000-{s:05d}.jp2/full/760,/0/default.jpg',o): ok+=1
    print('images',ok,flush=True)
