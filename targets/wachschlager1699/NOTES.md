# Wachschlager to Charles XII, Warsaw, 27 February 1699 (Riksarkivet R0003743, image 077)

Status: read in part. A 48-group cipher passage in a German letter of the Swedish resident in Warsaw, decoded with
Dörffler's numeric table (TABLE-C06) unchanged: 16 words, 12 sure, 1 probable, 2 restored, 1 unresolved (15/16 by
sense, 12/16 sure), about 90 letters. **The single pre-registered key test failed** (S = 0.739 against 0.85; best of
200 controls 0.487). The passage is too short to carry a reading on its own; it is filed as a second, independent text
in Dörffler's code.

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.
Key: Dörffler's table, rebuilt from Simon Dörffler's letters of 1686-89 and their contemporary decryptions
(`research/dudout_dorffler1773`, PR #567; table by Brice Dudout and Daniel Bourdeau), with Mike German's additions
(PR #742; their transcription and test of 19/100-103), frozen as TABLE-C06 (PR #761).

## Source and images
Riksarkivet, **SE/RA/2115/I/22/109** (R0003743), Diplomatica Polonica, letters to the King, 1699 (448 images).
Letter of Georg Wachschlager to Charles XII: images 074 (right page) to 078; "praes. d. 14 Martij 1699"; signed
"Warschau d. 27 Febr. 1699 ... Georg Wachschlager". The only cipher passage is on **image 077, right page**: 4 lines,
48 groups, no interlinear gloss. IIIF: `https://lbiiif.riksarkivet.se/arkis!R0003743_00077/full/max/0/default.jpg`.
**No image or derivative is in this repository.**

The volume was swept: images 070-085 at full resolution and all 448 images at 640 px, one by one. No other cipher
passage was seen (at 640 px a single short line of figures could be missed).

## The system
Dörffler's numeric nomenclator (see `research/dudout_dorffler1773/README.md`): 14-65 two a-z sets, 66-145
consonant-vowel syllables, 146-231 common words (215 und, 196 nicht), 255 and up names and titles (316 KAYSER,
294 ENVOYE). Groups are separated by dots. Group 3, below the table's range, occurs twice, once inside "su-3-spect":
taken as a null. Wachschlager's letter of 1700 (R0003744, images 083-085) says he uses the cipher of the resident
Storren; our sweep of 30 Nov 2026 recognised the same table on it, against its partial contemporary gloss (215 = und
among others). That letter has not been measured or read here.

## Measure and reading
Everything is in `dudout/` (see `dudout/README.md`): two blind transcription passes, the frozen transcription, the
pre-registration (SHA-256 `56efce21...216b`, RFC 3161 stamp of freetsa.org, 2026-12-01 22:56:21 GMT, before any
decoding), lexicon, scripts, the result and the reading.

| | value |
|---|---|
| held-out portion | lines 2-4, 40 groups (line 1 not measured) |
| metric | lexical cover of the decode by a frozen period-German word list (no gloss exists) |
| S | 0.7391 |
| 200 permuted controls | max 0.4865, mean 0.3339 |
| rule | S >= 0.85 and >= max + 0.30 |
| verdict | **FAIL** |
| expected PASS rate with the right table (calibration on 19/100-103) | about 18 % |

The test was underpowered: it does not refute the table, and it does not confirm it.

Reading (`dudout/reading_27feb1699.md`):

> und [?derer] Confidence [...] mit dem Hofe nicht wenig suspect und de[m] Kayser[lichen] Envoyé gefährlich ist.

"... and whose dealings with the Court are highly suspect and dangerous to the Imperial envoy." It continues the clear
sentence before it: in Berlin they expect Sweden not to insist on the Senate Council's demand that Elbing be restored
unconditionally before any mediation, because Brandenburg has secret news from people who negotiate in Warsaw under
cover of other business. Context (not checked against a reference history): Brandenburg occupied Elbing in late 1698;
the affair was settled in 1700.

## Transcription doubts
- 112 (L2, group 6) - read: 112 (ne); checked: image, decode, transcription, original key; pass A 112, pass B 12; two strokes of 1
  then a Z-shaped 2, as in 117 on L3. Group 10 before it is a null in the original key, so the unresolved place is the
  single group 112: "ne" makes no word after "Confidence"; read as 12 it would be a null (original key: nulls 1-13), and
  the hole would close, but the arbitration of the two blind passes kept 112.
- 82 (L2, group 13) - read: 82 (fe); checked: image, decode, transcription; first figure overwritten (8 over 3 or the
  reverse); 32 = r gives "hor", 82 gives "Hofe"; both passes noted the doubt.
- 44 (L3, group 12) - read: 44 (e); checked: image, decode, transcription; first 4 retouched or blotted; 14 = a would
  give "da"; "de[m]" kept with a restored letter.
- 113 (L3, group 2) - read: 113 (ni); checked: image, decode, transcription; pass B hesitated with 13; two clear
  strokes on the image; "we-ni-g".
- 33 (L4, group 11) - read: 33 (s); checked: image, decode, transcription; pass A noted 23 as possible; "i-s-t".

## Remaining gaps
- Image 077: the group 112 (ne; 10 before it is a null) after "Confidence" does not make a word - blocker: too-short; 48 groups, no gloss, no second copy in the volume.
- The probable "derer" and the restored de[m] and Kayser[lichen]: the cipher gives d-e-r-e-r (taken by sense), d-e and the name code KAYSER only; the supplied letters are not in the cipher - blocker: too-short; no gloss and no second occurrence in 48 groups.
- The pre-registered key test failed and the passage cannot be tested again - blocker: too-short; a fresh test needs a longer portion in the same code, such as Wachschlager 1700 (R0003744, images 083-085, about 600 groups, partly glossed), pre-registered before it is read further.

## Escalation
- [x] siblings: images 070-085 of R0003743 opened at full resolution and all 448 images at 640 px; Wachschlager 1700 (R0003744) identified as the same code.
- [x] clear-pages: no decipherment of this passage on the neighbouring images (letters of 20 Feb, 6 and 21 Mar 1699 are in clear); R0003744's glosses belong to other letters.
- [x] known-keys: Dörffler's TABLE-C06 applied unchanged. Compared on 3 Dec 2026 with Mike German's transcription of the original key ("Clavis Positiva et Resolutiva mit Resident Dörfler", Riksarkivet, Chifferklaver vol. 3, III:20; `research/dudout_dorffler1773/original_key/key_original.json`): the same value for all 45 groups of the passage that it values (36 distinct); 3 (twice) and 10 are nulls ("Mutae ... a No. 1 usque ad 13"), where TABLE-C06 gave 10 = e and had no value for 3. The unresolved place is the single group 112.
- [x] print: no edition of Wachschlager's dispatches known to us; DECODE basic search (0 records), Rosson's cipher-readings and a web search found nothing. WAINUT not checked.
- [n/a] key-rebuild: the table is deliberately left unchanged; it was built on Dörffler's glossed letters and is not refitted to a 48-group passage.
- [n/a] retry: the held-out portion is spent; a new version of the table needs a fresh, longer portion (Wachschlager 1700).

## Prior work checked (1 Dec 2026)
This repository (main c2af19c5): "R0003743", "2115/I/22/109", "2115/I/22", "Wachschlager", "Wachslager": nothing in
`unsolved.htm`, `catalogue.json`, `research/leads.json` or `targets/*/NOTES.md`; present only in the November 2026 sweep
lists (`rik_vols.json`, `rik_units.json`; `sweep_2026-11_riksarkivet_volumes/README.md` lists 22/108-110 as "Not
reached"). Open pull requests (24): no hit in file lists or diffs. DECODE basic search: 0 records for Wachschlager,
R0003743, 2115/I/22, Storren, Dörffler (no record, so no Status to copy: weak evidence only).
