"""Genre-level screen of Fihrist TEI (UK Islamicate MSS). Usage: python fihrist_genre.py <fihrist_dir>"""
import sys, re, glob, json, unicodedata
from xml.etree import ElementTree as ET
root = sys.argv[1]
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[ʿʾ’‘`'ʻʼ]", '', s)
STRONG = ['alphabet','secret','cipher','cryptic','code ','coded','encod','encrypt','enigma','mamma','mumma','taamiya','tamiya','taʿmiya','tarjama al-hur','rumuz','rumūz','asrar al-hur','ilm al-hur','ilm al-huruf','wahshiyya','wahshiya','shawq al-mustaham','durayhim','dunaynir','adlan','kindi','qalqashandi','aqlam','qalam al','hall al-rum','hall al-mutarjam','mutarjam','hidden script','unknown script','strange script','talisman','jafr','symbols','magic square','abjad','geheim']
AR = ['تعمية','المعمى','معمى','رموز','أقلام','اقلام','الحروف','حروف','مترجم','ترجمة الحروف','وحشية','شوق المستهام','الدريهم','طلسم','أسرار الحروف','خط سري','قلم ']
rows=[]
for p in glob.glob(root+'/**/*.xml', recursive=True):
    try: t=ET.parse(p).getroot()
    except Exception: continue
    txt=' '.join(t.itertext())
    n=norm(txt); hits=[k for k in STRONG if norm(k) in n]+[k for k in AR if k in txt]
    if not hits: continue
    title=''
    for e in t.iter():
        if e.tag.endswith('}title') and e.text: title=e.text.strip(); break
    rows.append((len(set(hits)),p.replace(chr(92),'/').split('/')[-1],title,sorted(set(hits)),len(txt)))
rows.sort(key=lambda r:-r[0])
json.dump(rows,open('fihrist_hits.json','w',encoding='utf-8'),ensure_ascii=False)
print(len(rows),'files with any hit')
for r in rows[:60]: print(r[0],r[1],r[2][:60],r[3][:6])
