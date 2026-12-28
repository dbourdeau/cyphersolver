# Malta, Inquisition archive in vHMML, sweep (28 Dec 2026)

Run for William L. L. Williams V (willwilliams111) by Claude (Anthropic, Claude Opus 5.5), in the contributor's own
Chrome (Claude in Chrome). Status: first pass done. AIM Mem. 24 paged in full after the contributor signed in to vHMML.

## Why this archive

`COVERAGE.md` lists Malta under "Never swept". The sweep of 14 Nov 2026 (`sweep_2026-11-14_malta_balkans_romania`)
was stopped by vHMML's Turnstile ("Turnstile validation failed"). The sweep of 24 Nov 2026
(`sweep_2026-11-24_arabic_treatises`) saw AIM Mem. 24 ("Volume includes cipher") as a side hit and left it outside its
scope. No open issue names Malta or vHMML (GitHub issue search, 28 Dec 2026).

## Routes

| Route | Result from this network, 28 Dec 2026 |
|---|---|
| vHMML Reading Room in the contributor's Chrome (`www.vhmml.org/readingRoom/`), typed searches | Works. The Cloudflare widget passed by itself; nothing was clicked or solved. |
| The Reading Room's JSON search (`/readingRoom/search?...`) called from a script in the page | **403** at the first call. Stopped there, as the sweep rules ask; all searches below were typed into the page, one at a time. |
| Record pages (`/readingRoom/view/<id>`) | Work; description level only. |
| Images of the Archivum Inquisitionis Melitensis (AIM) | Open after sign-in (the contributor registered and signed in, 28 Dec 2026). Frames load from the IIIF server `/image/READING_ROOM/Malta%20Series%20I/Malta%20Series%20I%20<n>/Malta%20Series%20I,%20<n>_<frame>.jpg/<region>/<size>/0/default.jpg`; contact sheets were built in the page from those URLs (one request per thumbnail, a few seconds per sheet). |

## Search terms (keyword field, all collections) and hit counts

| Term | Hits | Relevant |
|---|---|---|
| cifra | 3 | 0 (composer Antonio Cifra; Nikolaus Cifra, cataloguer) |
| cifrato | 0 | |
| cifre | 2 | 0 (Ottoman *cifr* = jafr, divination) |
| in cifra | 3 | 0 (same as cifra, plus a Rostock text) |
| chiffre | 0 | |
| cipher | 1 | 1: AIM Mem. 24 |
| ciphers | 1 | same |
| includes cipher | 1 | same |
| cryptography | 4 | Nuremberg LKAN Fen. V 853 4° (15th c., magic texts "including astrology and cryptography"; microfilm, on site only); ÖNB Phil. gr. 231 and 211 and Lviv Ркк-650 (already noted in `sweep_2026-11-24_arabic_treatises`) |
| cryptogram | 0 | |
| secret writing | 13 | ÖNB Cod. N.F. 303 (already a lead, read in print) and N.F. 412 (noted 24 Nov); the others are titles on secrets, not ciphers, or Ethiopian *asmat* prayers |
| Archivum Inquisitionis Melitensis Corrispondenza | 104 | the AIM volumes (Corr. and Mem. series), all behind sign-in |

## Finds

1. **AIM Mem. 24** (Mdina, Cathedral Archives; HMML Malta Series I 2036; vHMML 219814): memoranda of Inquisitor
   Anton Felice Zondadari, 1777-1785; first leaf: "Registro di lettere e fogli della Segreteria di Stato sopra varie
   materie" (1776 General Chapter; German affairs after the arrest of Abbé Boyer, secretary of Bailiff Hompesch; the
   Italian Langue's priories; the new Anglo-Bavarian Langue; protests of bailiffs; the Langue of Provence).
   All 424 image frames paged as contact sheets (186 px per opening), suspect frames opened at up to 2,000 px.
   The cipher is on frames 193-194 (pp. 191-192): digit strings in struck-through drafts, **with the plain words
   written over them**. Read at the time, so **not a lead**; recorded in `key_leads.json` as a key source.
   `candidates.json` is therefore empty.

Not made rows: Nuremberg Fen. V 853 4° (a magic book that discusses cryptography; no ciphertext attested, images on
site only); the ÖNB and Lviv items, already recorded by the 24 Nov sweep.

## AIM Corrispondenza: map and first volume (28 Dec 2026)

Dates read from the record pages (one request every 2 s): Corr. 1-35 Holy Office, 1588-1792 (Corr. 34 = 1777-1785);
36-39 Propaganda and others (38 = 1777-1785); 40-43 Fabbrica di S. Pietro; **44-83 Secretaria Status, from Corr. 54 one
volume a year: 54 = 1767 ... 64 = 1777 ... 72 = 1785 ... 83 = 1796**; 84-85 other congregations; 86-91 registers; 92-93
Secretaria Status; 94-104 letters from Malta to Rome. Record ids run 219171 + volume number (219235 = Corr. 64).

Images load through each record's manifest (`/image/manifest/<record id>?objectType=READING_ROOM`; file names vary by
volume, e.g. `Malta Series I_1980_001.jpg`), after the volume's viewer has been opened once.

- **Corr. 64** (Secretaria Status, 1777; Malta Series I 1980; 187 frames): paged as contact sheets at 186 px per
  opening. No cipher sheet seen. Limit: digit groups set inside a letter are not visible at that size; a full check
  needs every page at about 600 px (about 190 views per volume).

Left (see also below): Corr. 65-72 (1778-1785) and the Malta-to-Rome drafts (Corr. 94-104), which are the likelier place for a cipher
like the one in Mem. 24; full-size paging, or a search of the printed calendars (Vella 1973) for "cifra" first.
- **Corr. 94-104 dated** (Malta to Rome): 94 1698-1732, 95 1732-1756, 96 1756-1785 (to the Holy Office), 97 1703-1706,
  98 1706-1723, 99 1723-1742, 100 1742-1776, **101 1777-1791 (to the Secretaria Status; Lante, Zondadari, Gallarati
  Scotti)**, 102 1791-1798, 103 1706-1757, 104 1634-1698.
- **Corr. 101** (Malta Series I 1957; vHMML 219272; 339 frames): opens "Registro delle lettere di Monsig. Antonio Lante
  Inquisitore in Malta all'Emo Sig. Cardinale Pallavicini Segretario di Stato", January 1777: a fair-copy letter book
  in clear Italian, dense, dated in the margin. Frames 1-30 screened at 372 px per opening, one opening read at
  1,500 px: no cipher seen. A register copies a cipher passage at most as a short run of digits or a marginal
  "in cifra", which a contact sheet cannot show; a real check needs each opening at full size (about 340 views).
  Stopped there.

## Duplicates

known.py: "AIM Mem" (only the 24 Nov side note), "Inquisitionis Melitensis", "Zondadari", "Fen. V 853": no entries.
DECODE (`decode_search.py`): "Malta", "Melitensis", "Zondadari": 0 records; "Inquisitor": Venetian Inquisitori di Stato only; "Casanate", "Malta Inquisition": 0.
known.py "Casanate": only the Ms. 1309 Zacchia-Ludovisi lead, not the 1658-1663 dispatches.

## Literature and other catalogues (28 Dec 2026)

- Bonnici 1991, "Il fondo 'Malta' della Segreteria di Stato nell'Archivio Segreto Vaticano" (Melita Historica 10/4): the Inquisitors' official letters to the Secretariat of State sit in AAV, Segr. Stato, Malta. That is the Rome side of AIM Corr. 44-93 and the place where deciphered dispatches would be filed. AAV images are not online.
- Tagliaferri, on the "avvisi" in the Inquisitor's letters to the Secretary of State (1683-1721): a news source, with no cipher named.
- Biblioteca Casanatense, editorial "Secret writing: encrypted dispatches from the Roman Curia to Girolamo Casanate (1658-1663)" (Casanate was Inquisitor of Malta 1658-1663). The page gives no shelfmark. Checks run:
  - the Casanatense ContentDM catalogues collection (`cataloghi`, page full text): cifra 1 (not cipher), cifre 29 (all foliation or sums), decifrat* 1 (a decoded author monogram), cifrato/cifrata/cifrate/cifrati/zifra/deciferat* 0, Malta 8 (none about cipher); printed vol. 4 (Ceresi) read in full, 137 pages: nothing;
  - Manus Online: "Casanate Malta" 0, "Casanate lettere" 0, "inquisitore di Malta" 2 (BiASA Ruffo 13 and BNC Vitt.Em. 838, both handover instructions for a new Inquisitor; no cipher), "lettere in cifra" 1 (APUG 690rec, already in the repo), "dispacci cifra" 0;
  - known.py: no lead names the Casanate dispatches.
  So the volume exists but has no findable shelfmark. It is listed below for someone who can ask the library.
- Vella 1973 and Ciappara (PhD 1998) are not online in full; not read.

Requests: vHMML under 300 (record pages, manifests, image tiles, typed searches; not counted one by one); Casanatense ContentDM 197; Manus 8 (the 8th was reset by the server, so Manus was stopped there); HathiTrust 0.

## What is left

- **Casanatense, cipher dispatches to Girolamo Casanate 1658-1663**: ask the library for the shelfmark (the editorial shows the volume). The Curia's own cipher of the 1650s-60s is well known, so a deciphered or keyed set would be a key source; a bare set would be a lead.
- Corr. 101 frames 31-339 at full size, looking for "cifra" in the margins and digit runs; Corr. 96 (to the Holy Office, 1756-1785) likewise.
- Transcribe the glossed digits of AIM Mem. 24 frames 193-194 to rebuild the key; other ciphered passages may sit in the drafts at 186 px and were not all checked at full size (frames 64-67, 103-121, 157, 164-170, 377 are dense or struck through).
- Page the other **AIM Corr.** volumes and the other Mem. volumes. Their descriptions never say "cipher", so only paging finds it.
- The Order's own archive (AOM, National Library of Malta) is not in vHMML's Reading Room under these terms: search the vHMML Legacy Catalog, and try `nlmalta.gov.mt` again from this network.

## Files

| File | What it is |
|---|---|
| `candidates.json` | `[]`: no open lead. |
| `key_leads.json` | AIM Mem. 24 frames 193-194, a glossed numeric cipher (key source). |
| `manus_q.py` | The Manus Online counts above (plain HTTP, 1.2 s apart). |
| `casanatense_cdm.js` | The Casanatense ContentDM counts above, run in the browser console. |

vHMML searches were typed into the page and the volumes paged in the viewer, signed in; no image is kept here.
