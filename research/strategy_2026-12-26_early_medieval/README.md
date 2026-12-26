# Early medieval cipher: plan for several sessions at once (26 Dec 2026)

Written by Claude Code (Opus 5.6) for dbourdeau. Aim: the oldest unread ciphertext, 7th to 11th century, outside the BnF and Einsiedeln.
This is a plan. Nothing here has been swept beyond the test pages named below.

## What earlier sweeps say about where to look

| Sweep | Looked at | New unread rows |
|---|---|---|
| Einsiedeln, 26 Dec | outer leaves of 79 books, 22 books paged in full | 2 rows, neither found by full paging |
| BnF Latin, 5th-9th c. | Bischoff's BnF items, end leaves of 12 books | 3 rows, all from Bischoff |
| BnF Latin, 10th-13th c. | end leaves of 50 books | 2 rows, both from the catalogue |
| BnF Greek | printed lists, 4,428 notices, end leaves of 258 books | 5 texts deciphered, 1 row open; two of the five texts were in no catalogue |

So: **start from what scholars marked unread, then notices, then end leaves. Page a whole book only for a stated reason.** Greek books pay as well as Latin ones.

## Ranking

| # | Session | Why this place | Route tested 26 Dec 2026 | Wave |
|---|---|---|---|---|
| 1 | **Known unread pages** | eight pages Bischoff left unread or doubtful that the project does not hold. Certain ciphertext, 8th to 11th c. | mixed, see below | 1 |
| 2 | **Vatican** (Reg. lat., Pal. lat., Vat. gr.) | early Frankish and Lorsch books, many thinly described; Greek end leaves, the vein that paid at the BnF | open to scripts | 1 |
| 3 | **Munich, BSB** | the largest group in Bischoff: Freising, Tegernsee, St. Emmeram | images open; shelfmark search needs Chrome | 1 |
| 4 | **St. Gallen**, then Bern | home of a rune-cipher treatise; best digitised. Closely studied, so fewer surprises | open to scripts | 2 |
| 5 | **Karlsruhe** (Reichenau) | old, digitised, never swept here | open to scripts | 2 |
| 6 | **Early Spanish charters** | cipher signatures from the 9th c. on; two known systems, so a match can be read | PARES limits heavy use (429) | 2, pilot |
| 7 | **Cairo Geniza, papyri** | thousands of 9th-11th c. pieces, already searched by description | images only, slow | 3, only if wave 1 or 2 pays |

## Wave 1

### 1. Known unread pages (`research/sweep_2026-12-26_bischoff_unread/`)

Eight items: Leiden VLQ 63 f. 3r; Cologne Dom 43 f. 56v; Cod. Sang. 270 p. 52; Reg. lat. 314 f. 117r-v; Pal. lat. 216 f. 70v;
the Deusdedit numerals; Wolfenbüttel Weiss. 14 f. 40v; Clm 14763 ff. 211v-212r.

- Two were opened as a test. Cod. Sang. 270 p. 52: under the rune treatise and some Greek, one line in another ink beginning *sacitasetdileatio...*;
  it looks like a disguised *sanitas et dilectio...* (a guess, not a reading). Reg. lat. 314 f. 117r: a full page, dark and rubbed, legible in most lines at 1,300 px.
- For each: see the leaf at 1,500 px or more, search the literature since 1954 (1981 reprint, CLA, the library's catalogue, Derolez), then write a row or say why not.
- Done when each of the eight has a row or a stated reason, and any reading attempts are written down.

### 2. Vatican (`research/sweep_2026-12-26_vatican_early/`)

- Shortlist: Reg. lat. and Pal. lat. before 1100 (Wilmart for Reg. lat. 1-500, CLA I, Bischoff *Katalog*, Lorsch and Fleury books); then Vat. gr., Pal. gr. and Reg. gr. before 1100,
  scribes' notes first. Search the printed catalogues for *cryptographia*, *notae*, *litterae secretae*, *κρυπτ-*.
- Leave Reg. lat. 314, Pal. lat. 216 and the Deusdedit MS to session 1. Borg. copt. and Arabic are outside this session.

### 3. Munich (`research/sweep_2026-12-26_munich_early/`)

- Shortlist: Bischoff, *Schreibschulen* I-II, BStK Online (glossed books, "Geheimschrift"), Halm's catalogue. Freising (Clm 6201-6800), Tegernsee (18000-19900),
  St. Emmeram (14000-15000), Benediktbeuern (4501-4663).
- Clm 6411 is already catalogue 3905. Look at it only for siblings, and leave Clm 14763 to session 1.

## Wave 2, after wave 1 reports

- **St. Gallen, then Bern** (one session, because both are on the e-codices server). Seeds: Cod. Sang. 176, 186, 270 and Bischoff's St. Gallen item with the missing number (p. 21); Bern 207 and 85. e-codices manifests carry the date of origin, so the list can be built by script.
- **Karlsruhe**: list from OAI-PMH set `blbhs` (2,850 records, mixed dates); Holder's catalogue for Aug. perg.; Karlsr. 340 p. 110 as the known example.
- **Spanish charters**: a pilot of 200 images from dated originals before 1100. First collect the two known alphabets (Millares Carlo; Bischoff 126 and 132). A signature that these alphabets read, and that no edition reads, is a result.

Drop or reorder wave 2 on what wave 1 finds: if end leaves of 150 books give nothing in both libraries, run only the seeded parts of wave 2.

## Method, the same in every session

1. Read `research/SWEEP.md`, this file and [`bischoff_index.md`](bischoff_index.md). Run `known.py` on every shelfmark before keeping it.
2. **Shortlist** with a reason per book: named in a notice, glossed, school book, computus, medicine, alphabet collection, scribe's note.
3. **Seeds first**, then **outer leaves** (first and last five images, flyleaves, boards) of at most **150 books**.
4. **Whole book** only with a reason, at most **10 books**. Contact sheets find sign alphabets and dotted vowels, but not letter-for-letter ciphers: say so in the notes.
5. Anything odd: crop at 1,500 px or more. Look for a gloss above it. Rule out Tironian notes, neumes, runes with a key, pen trials, offsets, quire marks and real Greek or Hebrew.
6. Try the simple systems before calling a line unread: next consonant, dots, Greek letters, reversal, numerals, next letter.
7. Write `README.md`, `candidates.json` (`[]` is a result) and the list of books seen, with leaf ranges.

**Stop** when the limits above are reached, or at the first 403 or 429 from a host. Report, do not widen the scope.

## Routes

| Host | Route |
|---|---|
| Vatican | manifest `https://digi.vatlib.it/iiif/MSS_Reg.lat.314/manifest.json`; image from the canvas's `service.@id` + `/full/1300,/0/default.jpg` (about 2 s each). Not every book is there: Pal. lat. 57, 216, 485 and 1449 gave 404 |
| Heidelberg (Pal. lat.) | manifest refused to scripts (403): use Chrome |
| Munich | manifest `https://api.digitale-sammlungen.de/iiif/presentation/v2/<bsbid>/manifest`, image `.../iiif/image/v2/<bsbid>_00003/full/1500,/0/default.jpg`. The search page and its API now show a bot check to scripts: find the `bsb` number in Chrome |
| e-codices | manifest `https://www.e-codices.unifr.ch/metadata/iiif/csg-0270/manifest.json`; list `https://www.e-codices.unifr.ch/en/list/csg` |
| Karlsruhe | `https://digital.blb-karlsruhe.de/oai?verb=ListIdentifiers&metadataPrefix=oai_dc&set=blbhs` |
| Cologne Dom, Leiden | bot check or no answer to scripts: Chrome |
| Wolfenbüttel | `http://diglib.hab.de/mss/14-weiss/start.htm` answers |

One request every 2 to 3 seconds per host, and **one session per host**. The one overlap is Vatican and Munich, where session 1 takes a few leaves only.
If a CAPTCHA appears, the user clears it.

Scripts to copy, not import: `allpages.py`, `flyleaves.py`, `crops.py`, `scan_bstk.py` in `research/sweep_2026-12-26_einsiedeln/`; `contact_sheet.py`, `first_last_leaves.py` in `research/sweep_2026-12-25_bnf_latin_early/`.
`allpages.py` skips leaves whose label does not begin with a number, so run `flyleaves.py` as well.

## Who writes what

- Each session has its own worktree and branch and writes **only in its own folder**. It commits there. It does not push, open a pull request, or touch `leads.json`, `catalogue.json`, `COVERAGE.md`, `research/README.md` or `docs/`.
- One coordinating session (the one that wrote this plan) brings the branches together, one at a time: `merge.py --write`, `COVERAGE.md`, `_index.py`, `_check_catalogue.py`. That avoids two sessions taking the same lead number, which happened with 12331.
- Vetting comes after merging, by `research/VET.md`. No session promotes its own finds.

## What counts as success

Wave 1 is worth following up if it gives at least one new ciphertext from before 1100 that is seen at full size, not glossed, and not read in print.
Session 1 should give several rows. Sessions 2 and 3 may well give none, and a clean negative with its list of books is still a result.
