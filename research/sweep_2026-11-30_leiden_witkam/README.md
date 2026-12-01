# Leiden Oriental manuscripts: Witkam's Inventory (vols 1–25) sweep (30 Nov 2026)

Run with the `/sweep` skill (lead harness, `research/harness/`), with the argument "more early Arab ciphertext", by
Daniel Bourdeau with Claude Opus 5.5 (planner and checks), Claude Haiku (triage, prior art) and Claude Sonnet (rank,
leaf, vet). In all: 15 agents and about 1.3M subagent tokens. There were 27 downloads from web.archive.org and no
requests to Leiden beyond the leaf agents' blocked attempts and one Chrome check.

**Why this source.** The earlier Arabic sweeps (`sweep_2026-11_arabic`, `-15_arabic`, `-16_arabic_2`,
`-24_arabic_treatises`, the Geniza, YEK, Süleymaniye and Qalamos sweeps) grepped De Slane, Ahlwardt, Flügel, Aumer,
Vollers, Mehren and others. Leiden was left out: its digital collections are behind an F5 block, and Witkam's
Inventory vanished with the islamicmanuscripts.info domain (`sweep_2026-11-16_arabic_2/part_C.md`). **All 25
volumes, Or. 1 to Or. 25000, are still on the Wayback Machine.**

## Route

- `http://web.archive.org/cdx/search/cdx?url=islamicmanuscripts.info/inventories/leiden/*&filter=mimetype:application/pdf`
  lists 29 PDFs: the 25 inventory volumes (`or01000.pdf` … `or25000.pdf`, with later updates for several), plus the
  Kong Koan inventory and Struyk's two catalogues. Each was fetched as `https://web.archive.org/web/<ts>id_/<original>`,
  using the latest capture.
- The Internet Archive was intermittently offline, or answered 504, on 30 Nov 2026. It answered **429 after six PDFs
  at 3 s spacing**; the rest came 20 s apart.
- New adapter `research/harness/adapters/pdf_catalogue.py` (any PDF catalogue). It extracts text with PyMuPDF and
  splits it into one entry per shelfmark: "Or. 1001" in vols 1–9, "Or. 10.537" from vol. 10 on (the first run cut the
  latter to "Or. 10"; fixed).
- **Leiden's digital collections (`digitalcollections.universiteitleiden.nl`) block this machine's IP** with "Access
  blocked … by our protection system", in curl and in the user's own Chrome alike. It is not a check a person can
  clear. No page image of any row could be seen.

## Terms (regular expressions over the inventory text)

`cipher` 18, `decipher` 17, `muʿammā` (with the ʿayn sign; the first version without it matched "Muhammad" 5,822
times) 9, `secret (script|writing|alphabet|characters|letters)` 7, `cryptogra` 4, `cypher` 3, `in code` 3, and 0 for
undeciphered, unknown script, enigmatic script, coded letter, numerals as letters, and hidden writing.

## Funnel

| Stage | Out |
|---|---|
| harvest | 35 matching catalogue entries, out of about 25,000 |
| triage (Haiku, with a source note) | keep 21, drop 14 (all read by hand: "difficult to decipher" a name or date, dating by fractions, muʿammā riddles, a watermark "cipher", the hadith name Muʾammal) |
| dedup | 0 known |
| rank (Sonnet) | A 4, B 0, C 17. A first ranking gave Or. 944 only a B, because `funnel.py compact()` cut every description to 400 characters and hid the matched passage. Fixed to 1,500 and re-ranked. |
| stages 4–7 | 4 → all unvetted (Leiden blocked) |

## Finds (all unvetted; images not seen)

- **Or. 944**, an Arabic collective volume (texts of Ibn al-ʿArabī; Witkam vol. 1 p. 402; c. 1606 or later): "Section
  in secret script (ff. 44b–45a)", in *ʿAnqāʾ mughrib*. **The best early-Arabic lead of the run.** The same work's
  secret-alphabet passage is already lead **ÖNB Cod. N.F. 303** (`research/leads.json`; passage not yet located in
  images 5–72). The prior-art agent also names Berlin Ms. or. oct. 3266 (captioned "special coded letters") as a
  third witness. These are copies of one passage, so the copies can be compared, and the passage may be printed in
  editions of *ʿAnqāʾ mughrib* (Elmore 1999): not checked.
- **Or. 6529**, Javanese dluang compilation, 32 ff., Arabic (pegon) script: ff. 5b–10a "written in a secret script,
  or a magical script (not deciphered)", "several pages cryptograms". Not early, but described as unread.
- **Or. 6511**, *Sandi Pawukon* (Surakarta, c. 1900), wuku divination "in cryptograms": Javanese characters modified
  with dots and dashes. Pigeaud, *Literature of Java* II p. 386, not opened.
- **Or. 11.528**, medical collective volume: ff. 9a–b, alchemical notes "partly in secret script, with explanation",
  probably read on the leaf.
- Key and alphabet material (tier C): **Or. 1645** (table of the Maghribi alphabet with 25 cryptographic alphabets
  and their names, with Humbert's French translation), Or. 14.482 (notes on secret alphabets, *al-qalam
  al-mushajjar*), Or. 23.333 f. 141r (notes on cryptography, *al-qalam al-hindī*), and Or. 6320 (a Buru secret
  alphabet).

## What is left

- **Leiden images, from another network**: Or. 944 ff. 44b–45a first, then Or. 6529, 6511 and 11.528, and their
  neighbours.
- **ʿAnqāʾ mughrib**: compare Or. 944, ÖNB N.F. 303 and Berlin or. oct. 3266, and look for the passage in Elmore's
  1999 translation and the Arabic editions. If the passage is printed with its reading, all three are read.
- Pigeaud, *Literature of Java* II, for Or. 6511 and 6529.
- The other archived PDFs (Kong Koan Batavia inventory, Struyk's Ethiopic and photo catalogues) were not grepped.
