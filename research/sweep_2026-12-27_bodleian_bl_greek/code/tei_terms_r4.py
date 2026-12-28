"""Round 4: wider term search over the Bodleian medieval-mss TEI (Greek and mixed collections), plus scribe/owner names.
usage: python3 tei_terms_r4.py <mmss checkout> <out.json>"""
import sys,re,json,glob,os
import xml.etree.ElementTree as ET
T='{http://www.tei-c.org/ns/1.0}'
TERM=re.compile(r'cryptogra|crypto|cryptic|cipher|cypher|secret|\bcode\b|alphabet|turned (letters|upside)|upside[- ]down|reversed (letters|script|writing)|inverted (letters|script)|mirror|numerals? (for|instead of) letters|numerical|Geheimschrift|κρυπτ|monocondyl|monokondyl|unread|undeciphered|indecipherable|illegible|unintelligible|scribble|probatio|pen[- ]trial|strange (signs|characters|letters)|signs|symbols|magical (signs|characters)|charakter|enigmatic|riddle',re.I)
root,out=sys.argv[1:3]; rows=[]
for f in sorted(glob.glob(os.path.join(root,'collections','*','*.xml'))):
    try: t=ET.parse(f).getroot()
    except Exception: continue
    txt=re.sub(r'\s+',' ',' '.join(t.itertext()))
    sm=t.find(f'.//{T}msDesc/{T}msIdentifier/{T}idno'); shelf=sm.text.strip() if sm is not None and sm.text else os.path.basename(f)
    objs=sorted(set(re.findall(r'digital\.bodleian\.ox\.ac\.uk/(?:objects|inquire/p)/([0-9a-f-]{36})',ET.tostring(t,encoding='unicode'))))
    hits=[txt[max(0,m.start()-200):m.end()+160] for m in TERM.finditer(txt)]
    people=[]
    for p in t.iter(f'{T}persName'):
        role=p.get('role') or ''
        if re.search(r'scr|fmo|own|ann|cor',role):
            people.append((role,re.sub(r'\s+',' ',''.join(p.itertext())).strip(),p.get('key') or ''))
    rows.append(dict(file=f.split('collections/')[1],shelf=shelf,objects=objs,hits=hits,people=sorted(set(people))))
json.dump(rows,open(out,'w'),ensure_ascii=False,indent=0)
print(len(rows),'records',sum(1 for r in rows if r['hits']),'with hits',sum(1 for r in rows if r['people']),'with people')
