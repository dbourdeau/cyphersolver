"""Builds candidates.json (merge.py schema) from the three lanes. Run: python -X utf8 build_candidates.py"""
import json
NOTE = "Unsolved Hebrew: left for George Lasry, do not solve here (Daniel Bourdeau, 31 Dec 2026)."
SRC = "sweep_2027-01-02_hebrew_wide"
rows = json.load(open('ktiv/candidates.json', encoding='utf8'))
for r in rows:
    r['region'] = 'Other'
    if not r.get('year'): r['year'] = 1850 if 'Feldman' in r['shelfmark'] else 1200  # placeholders, as for other undated leaves; the date field says so
    r['period'] = '1560-1589' if r.get('year') == 1581 else '1801-1900' if 'Feldman' in r['shelfmark'] else 'unknown'
ARC = 'https://digitalisate-he.arcinsys.de/hstad/d_4/76--6/hstad_d_4_nr_76--6_%s.jpg'
LANG = "Lang, Zotov and Piorko, HistoCrypt 2024, describe 'a page that seems to be a pigpen cipher for/using Hebrew characters' in this file, without a reading. targets/butzbach1641 covers the number cipher only. Two web searches: no reading. Not asked: Brice Dudout, who holds all the views. Not checked: DECODE, Tomokiyo, Lasry."
def row(**k):
    d = dict(language='Hebrew', region='Other', period='1901-1950', cls='A', importance=2, solvability=4, difficulty=2,
             seen='image', source=SRC, needs_archive_scan='no', access_note=NOTE)
    d.update(k); return d
bz = dict(year=1641, date='file dated 1641, not dated on the leaf', correspondents='papers of Landgrave Philipp of Hessen-Butzbach',
          place='Butzbach', region='Germany', period='1611-1650', prior_art=LANG)
L = lambda *a: [{'label': x, 'href': y} for x, y in a]
SURV = ('Survey (PDF)', 'https://sarahalang.com/assets/pdf/publ/slang2024-histocrypt.pdf')
rows += [
 row(**bz, title='Slip in Hebrew square letters with a nine-box key grid', shelfmark='Hessisches Staatsarchiv Darmstadt, D 4 Nr. 76/6, film frame 0409 (image 005), left page, upper slip',
     folio_note='about seven lines, upside down; some pointed, two in pairs of letters; grid of Hebrew letters in threes beside them',
     status='No reading found. No clear text seen on the slip; which lines are cipher and which are clear or key is not settled.',
     why='The clearest enciphered Hebrew in the papers of a prince who collected ciphers.', score_note='The key grid is on the slip.',
     verify='Transcribe the lines; ask Brice Dudout whether they have been read.', links=L(('Image', ARC % '005'), SURV)),
 row(**bz, title='Pointed Hebrew sheet with a nine-box key grid', shelfmark='Hessisches Staatsarchiv Darmstadt, D 4 Nr. 76/6, film frames 0411-0412 (images 007-008), right page, lower sheet',
     folio_note='several pointed lines, upside down, a nine-box grid and two short words', status='No reading found. Which lines are clear and which cipher is not settled.',
     why='Looks like the same system as frame 0409.', score_note='The key grid is on the sheet; some lines may be clear Hebrew.', verify='Compare line by line with frame 0409.', links=L(('Image', ARC % '008'), SURV)),
 row(**bz, title='Five short lines in pointed Hebrew letters that stand for Latin letters', shelfmark='Hessisches Staatsarchiv Darmstadt, D 4 Nr. 76/6, film frame 0415 (image 011), left page, middle',
     folio_note='about five short lines and a grid of Hebrew letters with points against Latin letters', status='No reading found. The key grid is on the leaf.', why='A second Hebrew-letter system in the same papers.',
     score_note='Key on the leaf, short text. The two Bible verses lower on the same leaf are solved there and are not counted.', verify='Transcribe; the language is not known (Latin or German likely).', links=L(('Image', ARC % '011'), SURV)),
 row(**bz, title='Two lines of dotted pigpen made to look like pointed Hebrew', shelfmark='Hessisches Staatsarchiv Darmstadt, D 4 Nr. 76/6, film frame 0414 (image 010), left page',
     folio_note='two lines, 17 signs, under a nine-box key grid of the Latin alphabet', status='No reading found. The key grid is on the leaf.', why='Looks Hebrew but the key is Latin; listed so that it is not mistaken for Hebrew again.',
     score_note='Very short, key on the leaf.', verify='Read it with the grid.', links=L(('Image', ARC % '010'), SURV), importance=1),
]
for r in rows:
    if 'D 4 Nr. 76/6' in r['shelfmark']: r['language'] = {'0409':'Hebrew','0411':'Hebrew','0415':'unknown','0414':'German or Latin'}[next(k for k in ('0409','0411','0415','0414') if k in r['shelfmark'])]
def survey(sm, title, year, date, folio, place, who, per, ver, extra=()):
    return row(title=title, shelfmark=sm, year=year, date=date, correspondents=who, place=place, region='Germany', period=per, cls='B', seen='catalogue',
      needs_archive_scan='yes' if '75/9' in sm else 'no', language='unknown', folio_note=folio, solvability=3, difficulty=3,
      status='Listed in the 2024 survey without a reading. Not seen by us.', why='Cryptology authors who saw it call it Hebrew-letter cipher.', score_note='Not seen; it may be plain Hebrew.', verify=ver,
      prior_art='Lang, Zotov and Piorko, HistoCrypt 2024: no reading. Web search: none. Not checked: DECODE, Tomokiyo, Lasry.', links=L(SURV, *extra))
rows += [
 survey('Hessisches Staatsarchiv Darmstadt, D 4 Nr. 75/9', "'Hebrew-looking ciphertext' among the dedications to Landgrave Philipp of Hessen-Butzbach", 1611, '1611-1630, 1637, 1641', 'one page, and something like a cipher poem on another',
   'Butzbach', 'various senders to Landgrave Philipp', '1611-1650', 'Needs a photograph: the archive shows no digital copy.', [('Arcinsys', 'https://arcinsys.hessen.de/arcinsys/detailAction?detailid=v3816367')]),
 survey('Gotha, Forschungsbibliothek, Chart. A 1014', 'Two lines in Hebrew characters used as a code, alchemical papers of Friedrich I of Saxe-Gotha', 1727, '1727 in the survey', 'two lines in 169 leaves', 'Gotha',
   'papers of Friedrich I of Saxe-Gotha-Altenburg', '1701-1800', 'The Jena image server shows a security check that a person must pass.'),
]
K = 'https://www.infocenters.co.il/jabo/jabo_multimedia/%s.pdf'
JP = "known.py and git grep: none. Two extended web searches on the Delek and Gilgil ciphers: no reading of these pages. Not checked: DECODE, Tomokiyo, Lasry, the memoir literature."
def jab(item, sig, path, year, date, title, folio, status, who, place, **k):
    return row(title=title, shelfmark=f'Jabotinsky Institute, {sig} (item {item})', year=year, date=date, correspondents=who, place=place, folio_note=folio, status=status,
      prior_art=JP, **{'region':'Other', 'links':L(('PDF (open by hand, the host bars robots)', K % path)), 'why':'Underground cipher of the Mandate years, in files open online.', 'score_note':'Word breaks kept; other lists in the same archive carry their clear text.', 'verify':'Transcribe and test against the key that file 109844, p. 68 gives.', **k})
rows += json.load(open('modern/rows_extra.json', encoding='utf8')) if __import__('os').path.exists('modern/rows_extra.json') else []
import builtins; builtins.jab = jab
if __import__('os').path.exists('modern/jab_rows.py'): rows += eval(open('modern/jab_rows.py', encoding='utf8').read())
PA = " DECODE: no record in our local copy of its catalogue (research/catalogue_harvest/decode, autumn 2026; live site not searched). Tomokiyo: nothing under 'Hebrew' on the blog or the article index. Lasry: not in research/hebrew_for_lasry_2026-12-31; not asked."
import re
for r in rows:
    r['prior_art'] = re.sub(r"DECODE, Tomokiyo, Lasry(, )?", "", r['prior_art'])
    r['prior_art'] = re.sub(r"Not checked: ?\.?\s*$", "", r['prior_art'].replace('  ',' ')).strip() + PA
for r in rows: r['prior_art'] = r['prior_art'].replace('papers, .', 'papers.')
json.dump(rows, open('candidates.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(rows), 'rows')
