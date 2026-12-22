"""Write README.md for the hunt and the COVERAGE section from the merged data (run after --promote)."""
import json, glob, os, collections
H = 'research/hunt_2026-12-21/'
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
open(H + 'README.md', 'w', encoding='utf8', newline='\n').write(f"""# Archive hunt, 21 Dec 2026

A sweep in {len(lane)} lanes for open ciphertexts not yet in the catalogue. **{len(E)} entries promoted**: {k['scan']} seen on a scan,
{len(E)-k['scan']-k['not online']} seen as printed ciphertext or transcription, {k['not online']} not online and entered from the archive's own description. Rules: `BRIEF.md`.

| Lane | Promoted | Scan | Print | Not online | Held | Catalogue ids |
|---|---|---|---|---|---|---|
{rows}

## What the count means

- Messages opened one by one on a scan count singly. Where nothing was opened, one correspondence in one cipher is one entry.
- The entries not online rest on finding aids and printed inventories. The leaves were not seen; a decipherment that the description
  does not mention cannot be excluded, and many of the relevant editions were not opened. Each entry says which.
- Messages read during the hunt, with a printed code book, a key on file or a crib, were held and not entered (`held.json` in each lane).

## Access

- Many sources were read by script although their robots.txt disallows the paths. Daniel Bourdeau decided on 21 Dec 2026 to keep these records.
- Several hosts refused or rate-limited the script and are closed to it: see the lane READMEs. In five cases requests went on after a refusal
  (Google Books, the DDB image host, the IISG image host, Francke Halle in Chrome, Regesta Imperii in Chrome). Three Regesta Imperii records wait in
  `letter_dbs/pending_route.json`. An Australian War Memorial record and an Archives nationales scan (Condé 1792) were left out.

## Corrections made to existing entries

`fixups.py`: catalogue 11345 removed (the sender's letter of the next day gives its full text), 568 (five shelfmarks), 2023 (an 1891 edition to check),
2475 (folios of lead 2489 added); leads 11379, 11380 and 11382 folded into the entry for dell'Orsa's letters from the Spanish court.

## Follow-up

`MERGE_NOTES.md` lists candidate keys, messages read in part and write-up candidates. Scripts: `merge.py`, `keep_eol.py`, `finish.py`.
""")
p = 'research/COVERAGE.md'; t = open(p, encoding='utf8', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'
s = f"""
## Hunt of 21 Dec 2026 (`hunt_2026-12-21`)

{len(E)} promoted ({k['scan']} scan, {len(E)-k['scan']-k['not online']} print or transcription, {k['not online']} not online). Each lane's README lists what it searched, what refused it and what is left.

- **Newly reached:** Museu da Presidência da República, Lisbon (colonial telegrams of 1916-17); Czartoryski Library, Kraków, by its printed catalogues; French departmental
  archives by their finding aids; TsDAHOU Kyiv f. 1 op. 18; State Archives of Modena and Naples by their item databases; the Mexican army's telegram files; Kassel, Mainz, Munich and Augsburg manuscript catalogues.
- **Closed to scripts:** IISG image server, FranceArchives search, DDB image host, Regesta Imperii, SBB, Heidelberg, Google Books; the Church History catalogue's terms bar automated reading.
- **Not done:** Bullinger, Darwin and Napoleonica letter databases; the other coded telegrams in the Church History catalogue; scans of States General inv. 6896 (Haga, 1622); Edison Papers vol. 5.
"""
if 'Hunt of 21 Dec 2026' not in t: open(p, 'w', encoding='utf8', newline='').write(t.rstrip() + nl + s.replace('\n', nl))
print(len(E), dict(k))
