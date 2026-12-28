"""Index Bodleian medieval-mss TEI (Greek collections): shelfmark, language, date, Digital Bodleian object, cipher-term hits.
usage: python3 tei_index.py <mmss checkout> <out.json>"""
import sys,re,json,glob,os
import xml.etree.ElementTree as ET
NS={'t':'http://www.tei-c.org/ns/1.0'}
TERM=re.compile(r'cryptogra|cipher|cypher|secret (writing|script|alphabet)|κρυπτ|unintelligible|monocondyl|in code\b|code letters|numerical cryptogr|alphabet',re.I)
root,out=sys.argv[1:3]; rows=[]
for f in sorted(glob.glob(os.path.join(root,'collections','*','*.xml'))):
    try: t=ET.parse(f).getroot()
    except Exception as e: continue
    txt=' '.join(t.itertext()); txt=re.sub(r'\s+',' ',txt)
    sm=t.find('.//t:msDesc/t:msIdentifier/t:idno',NS)
    shelf=sm.text.strip() if sm is not None and sm.text else os.path.basename(f)
    langs=set(x.get('mainLang') or '' for x in t.iter('{http://www.tei-c.org/ns/1.0}textLang'))
    greek=any(l.startswith('grc') or l.startswith('el') or l.startswith('gre') for l in langs)
    dates=[ (d.get('notBefore') or d.get('when') or d.get('from') or '', d.get('notAfter') or d.get('to') or '') for d in t.iter('{http://www.tei-c.org/ns/1.0}origDate')]
    objs=sorted(set(re.findall(r'digital\.bodleian\.ox\.ac\.uk/(?:objects|inquire/p)/([0-9a-f-]{36})',ET.tostring(t,encoding='unicode'))))
    hits=[]
    for m in TERM.finditer(txt):
        hits.append(txt[max(0,m.start()-160):m.end()+120])
    rows.append(dict(file=f.split('collections/')[1],shelf=shelf,greek=greek,langs=sorted(langs),dates=dates[:3],objects=objs,hits=hits))
json.dump(rows,open(out,'w'),ensure_ascii=False,indent=0)
print(len(rows),'records',sum(r['greek'] for r in rows),'greek',sum(1 for r in rows if r['greek'] and r['objects']),'greek digitised',sum(1 for r in rows if r['hits']),'with term hits')
