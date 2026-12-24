"""Write README.md for the hunt of 23 Dec 2026 and the COVERAGE section from the merged data (run after --promote)."""
import json, glob, os, collections
H = 'research/hunt_2026-12-23/'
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
att = sum(len(json.load(open(f, encoding='utf8'))) for f in glob.glob(H + '*/attach.json'))
held = {l: len(json.load(open(H + l + '/held.json', encoding='utf8'))) for l in sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(H + '*/held.json'))}
empty = ', '.join(f'[{l}]({l}/README.md) ({n} held)' for l, n in held.items() if l not in lane)
open(H + 'README.md', 'w', encoding='utf8', newline='\n').write(f"""# Archive hunt, 23 Dec 2026

Third hunt, aimed at 1,000 further open ciphertexts by paging whole volumes in the archives that had given good targets before.
**{len(E)} entries promoted**, not 1,000: {k['scan']} seen on a scan and {k['not online']} not online, entered from an archive's or edition's description.
Rules: `BRIEF.md`, `VERIFY.md`.

| Lane | Promoted | Scan | Print | Not online | Held | Catalogue ids |
|---|---|---|---|---|---|---|
{rows}

Lanes with nothing promoted: {empty}.

A lane README was written before the last checks, so its own counts can be higher; this table and `ready.json` are final.

## What the count means

- **One entry per key or cipher system** (Daniel Bourdeau, 22 Dec 2026). {att} further pieces belong to a system already in the catalogue; they are noted on
  those entries, or in the lane's `attach.json` where the target has left the catalogue.
- The {k['not online']} entries not online: the leaves were not seen, and a decipherment the description does not mention cannot be excluded.
- Each promoted record had a second reader and a duplicate search (`final_checks.py`).
- ww1ciphers.com was not opened, so its deciphered lists were not consulted for the 1914-22 entries. The Steinwachs telegrams (`paaa`) may be deciphered there.

## Existing entries that can now be read (outcomes not changed yet)

- Mexico: 10744, 11472, 11474, 11478, 11500, 1465 (two items) and 11496; the key of 11481 is confirmed. See `cehm4`, `mexico`, `mexico3`.
- Mexico, by one reader only (`mexico4`, `mexico5`): 1445 is several systems, and the pages seen read with six keys; 10823 and 10824 read in good part and 10820
  in part with a rebuilt Camacho key; for 11450 one more value (75 = z) is proposed on one word.
- Polish intercepts: 9582 by the Bureau's own Russian text (`wbh_z1`); 8533, 9547, 9549, 9564, 9580 (`wbh_y1/cribs.json`); 6961; and by printed or typed Polish
  translations 6955, 6964, 6979, 6986, 6993, 6999, 7000, 7001 (`wbh_y2/cribs.json`).
- 169: a second copy of the alchemical text gives cover names (`penn`). 1468: most of the Bravo syllabary telegrams have clear texts (`cehm4`).

## Read or explained here, not entered

All first readings by one reader unless the lane says otherwise; none has been checked for a page yet.

- Heemskerck to Fagel, Madrid, 24 June 1683: key recovered from the cipher, 66% of the longer words read (`nordic`). Heemskerck 1681: 98 of 101 letters (`nordic2`).
- Penn Codex 545, letters of the nuncio in Florence, 1691 and 1695: key recovered from the cipher (`penn2/codex545_reading.md`).
- Felix Diaz papers: in the numbered alphabets A is the day of the month (`mexico5`).
- Czartoryski 5508, French letters of about 1788-89, with the key of the same volume (`southeast`).
- LJS 448 f. 175v, a sign alphabet without a text; a possible key to 11970, not proved (`penn4`).
- College of Physicians of Philadelphia 10a 215, ff. 40v-41v: invented signs, refused by the second reader because nothing shows a cipher (`penn4/verified.json`).

## Possible merges of existing entries (not made)

4082 and 4083 are one book; 4090 and 7368 very probably one (`paaa3`); 4121, 4122 and 4084, with 4085 and 4086, appear to be one (`paaa`, `paaa2`).

## Access

- Sources were read by script although some robots.txt files disallow it (Daniel Bourdeau's decision, 21 Dec 2026). El Colegio de México is closed unless it gives permission:
  its terms bar AI use, and some pages had been read before that was seen.
- The Library of Congress refused the first pass; its data service was then used and gave 503 errors. The one later retry (24 Dec, 05:17) ended at its first error, a broken connection, after 11 requests and five New York Herald front pages; no cipher seen (`us_papers2/README.md`).
- Small breaches of the brief (overlapping requests, a request after a refusal) are listed in the lane READMEs.

Not entered: 475 newspaper cryptograms (458 L'Echo de Paris, 17 The Times), parked for a decision.

Scripts, in order: `prepare.py`, `merge.py`, `_check_catalogue.py --promote`, `docs/_repositories.py --write`, `keep_eol.py`, `finish.py`, `final_checks.py`.
""")
p = 'research/COVERAGE.md'; t = open(p, encoding='utf8', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'
s = f"""
## Hunt of 23 Dec 2026 (`hunt_2026-12-23`)

{len(E)} promoted ({k['scan']} scan, {k['not online']} not online), one entry per key. Each lane's README lists what it searched, what refused it and what is left.

- **Paged:** the Polish General Staff intercept files (CAW-WBH I.301.8, every PDF that could be found); German Foreign Office cipher volumes (`paaa`, `paaa2`); Penn Codex and LJS manuscripts
  (`penn`, `penn2`, `penn3`, `penn4`); Mexican army, Escobedo and Felix Diaz papers (`mexico` to `mexico5`); Fagel papers at the Nationaal Archief and
  Riksarkivet volumes (`nordic`, `nordic2`); Romanian archives online, Risorgimento museum, Czartoryski volumes (`southeast`).
- **Sampled, not closed:** CEHM-Carso cards that do not mention cipher (about 1% of the XXI cards opened hide one; confirmation letters from consuls and agents are the best vein, `cehm5`);
  the 413 consul and agent cards gave none (`mexico5`). Nationaal Archief 2.01.08 inv. 301, 315, 326 and 358 were viewed at every fourth scan.
- **Left, listed in the lane READMEs:** 20 Penn volumes (`penn4`); about 17 Fagel numbers and most of 2.01.08 (`nordic2`); DCXXI boxes 11-17 (`mexico5`).
- **Not done:** US newspapers (Library of Congress refusals); the Italian state archives (closed to scripts).
"""
if 'Hunt of 23 Dec 2026 (`' not in t: open(p, 'w', encoding='utf8', newline='').write(t.rstrip() + nl + s.replace('\n', nl))
print(len(E), dict(k), att, empty)
