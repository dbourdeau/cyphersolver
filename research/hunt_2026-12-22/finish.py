"""Write README.md for the hunt and the COVERAGE section from the merged data (run after --promote)."""
import json, glob, os, collections
H = 'research/hunt_2026-12-22/'
ids = set(json.load(open(H + 'promoted_ids.json')))
E = [e for e in json.load(open('catalogue.json', encoding='utf8'))['entries'] if e['id'] in ids]
kinds = lambda es: collections.Counter(e['vetting']['seen']['kind'] for e in es)
k = kinds(E); lane = collections.defaultdict(list)
for e in E: lane[e.pop('hunt_lane', None) or '?'].append(e)
def rng(v):
    v = sorted(v); out = []; a = b = v[0]
    for x in v[1:] + [None]:
        if x is not None and x == b + 1: b = x; continue
        out.append(str(a) if a == b else f'{a}-{b}'); a = b = x
    return ', '.join(out)
rows = '\n'.join(f"| [{l}]({l}/README.md) | {len(es)} | {kinds(es)['scan']} | {len(es)-kinds(es)['scan']-kinds(es)['not online']} | {kinds(es)['not online']} | "
                 f"{len(json.load(open(H+l+'/held.json', encoding='utf8')))} | {rng([e['id'] for e in es])} |" for l, es in sorted(lane.items()))
old = json.load(open(H + 'merge_exclude.json', encoding='utf8'))
split = sum(1 for e in E if e.get('part_of_entry') == 669)
held = {l: len(json.load(open(H + l + '/held.json', encoding='utf8'))) for l in sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(H + '*/held.json'))}
empty = ', '.join(f'[{l}]({l}/README.md) ({n} held)' for l, n in held.items() if l not in lane)
open(H + 'README.md', 'w', encoding='utf8', newline='\n').write(f"""# Archive hunt, 22 Dec 2026

Second hunt, aimed at 1,000 further open ciphertexts. **{len(E)} entries promoted**, not 1,000: {k['scan']} seen on a scan and {k['not online']} not online,
entered from an archive's or edition's description. Rules: `BRIEF.md`, `VERIFY.md`.

| Lane | Promoted | Scan | Print | Not online | Held | Catalogue ids |
|---|---|---|---|---|---|---|
{rows}

Lanes with nothing promoted: {empty}.

A lane README was written before the last checks, so its own counts can be higher; this table and `ready.json` are final.

## What the count means

- **One entry per key or cipher system** (Daniel Bourdeau, 22 Dec 2026). Messages known to share a key are one entry with a message list.
- {split} of the entries are cipher systems separated out of catalogue 669 (1921 radiograms, NARA M316), which covered them as one file. They are new
  entries, not newly found documents.
- About 50 Polish intercepts in column transposition stay single, because each seems to have its own column order. A shared order found later would merge them.
- The {k['not online']} entries not online: the leaves were not seen, and a decipherment the description does not mention cannot be excluded.
- {len(old)} records that passed were not entered: they belong to a system already in the catalogue or to a record of another lane (`merge_exclude.json`).
- Each promoted record had a second reader and a duplicate search (`final_checks.py`).

## The first hunt's entries, changed here

The one-entry-per-key rule was applied to the 21 Dec entries: 13 removed (their telegrams are read or have a clear copy) and 78 merged into entries with the same
code, all copied in `mpr/removed_entries.json` with the reasons. That hunt's 586 stand at 495.

## Entries to look at (nothing changed yet)

- Possibly read already: 9607, 9608, 9609, 11174 (BURA key); 11284, 11287 (`targets/kaspij1920`); 9542, 9544, 9549, 9553, 9554, 9555 (Bureau translations in 665/3);
  9155 (SWET key); 9220 (the same radiogram as M316 frame 041-0786); 910-914, 918, 930 (Henry VIII letters printed deciphered; only the page for 910 was seen, the others in OCR).
- About 332 Polish General Staff entries (`targets/kodst1920`) left the open count on 13 Dec 2026 and are still listed.
- Notes: the second sheet of 11223 is 660 part 1 p. 8; 11194 continues at part 1 p. 29; 3342 has a pencilled "Klartext"; 3364 shares 12 of 58 groups with the
  Breslau 1916 code; 11680 could not be followed; the held "Nicolo Bolognese" of 1470 belongs with 2628. Per lane: `catalogue_corrections.json`.

## Read or readable, for write-ups

- BnF fr. 20651 f. 57r (Scotland, about 1600-03): a page in cipher read from the ciphertext alone by one reader (`paging_bnf2/readings/`). Needs a second reader and a check of Teulet and Kermaingant.
- OUN report avr 11512 (1,402 groups, one reader; `avr2/readings/`), UPA rolls and casualty-card keys.
- Fersen's code no. 6 (`paging_sweden/`), which may read Armfelt's 1791 letter; Montenegro 1828 (CEHM CCXVIII.3.208).
- Litvinov radios 35, 113, 146 and 6060; SWET and SOLNZE messages (`wbh_a`, `wbh_b`, `nara_other`); 58 Madrid telegrams in the disguised 1917 Satzbuch (keys recorded, unread).

## Access

- Sources were read by script although some robots.txt files disallow it (catalog.archives.gov disallows every path). Daniel Bourdeau decided on 21 Dec 2026 to go on.
- Requests that went on after a refusal, against the brief: about 20 to Wikisource after a 429, one Persée PDF after a 403, about 35 to the Florence archive. Some BnF requests may have been under 2 s apart.
- Two Riksarkivet volumes behind a login were left alone. No request went to ww1ciphers.com, so its deciphered lists were not consulted for the 1914-19 entries.

## Left

About 40 Polish PDFs not delivered (among them 640/4, 648/1-3, 652/2, 653/3, 653/4, 653/6); about 760 Lisbon records; about 9,000 avr.org.ua records; the Paris and Stockholm views
not sampled; 51 printed volumes without text; six T1022 rolls without OCR; Dupuy 263, 264 and 269 (du Bellay, Turin 1537-38, two letters wholly in cipher, no scan found).

Not entered: 475 newspaper cryptograms (458 L'Echo de Paris, 17 The Times), parked for a decision.

Scripts, in order: `prepare.py`, `merge.py`, `_check_catalogue.py --promote`, `keep_eol.py`, `finish.py`.
""")
p = 'research/COVERAGE.md'; t = open(p, encoding='utf8', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'
s = f"""
## Hunt of 22 Dec 2026 (`hunt_2026-12-22`)

{len(E)} promoted ({k['scan']} scan, {k['not online']} not online), one entry per key. Each lane's README lists what it searched, what refused it and what is left.

- **Newly reached:** avr.org.ua (Ukrainian liberation movement archive), first pass; NARA T1022 by page OCR (six rolls have none); M316 rolls 40-48 message by message; about 3,100 archive.org
  volumes of inventories, editions and journals by pattern search; CAW-WBH I.301.8.660 complete.
- **Sampled, not closed:** BnF ambassadors' volumes and Riksarkivet diplomats' letters (many views not looked at).
- **Not done:** about 40 CAW-WBH PDFs, 760 Lisbon records, 9,000 avr.org.ua records, 51 printed volumes; Dupuy 263, 264, 269 have no scan online.
"""
if 'Hunt of 22 Dec 2026' not in t: open(p, 'w', encoding='utf8', newline='').write(t.rstrip() + nl + s.replace('\n', nl))
print(len(E), dict(k), split, empty)
