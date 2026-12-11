# Ciphered "Pronota" on a mustering place, Hesse-Darmstadt 1644 (Johann Christoph Cobe's mission) - Catalogue #1635

Status: in progress (filed 11 Dec 2026 from issue #1792 by CraigVG, Craig Vander Galien). The letter key was recovered from the cipher and the reading is sound, but on the strict count (every code sign a hole) it stands at 223 of 304 words, 73%: under the 80% of the "read in part, open avenues" tier, and the code gaps are still workable (D 4 Nr. 141/2, the rest of D 4 Nr. 239/1, the Arcinsys finding aid in Chrome). Not written up until those are tried; see "Remaining gaps" and "Escalation".

## Source and images

- Hessisches Staatsarchiv Darmstadt (HStAD), D 4 Nr. 115/5 (file on the mission of Rat Johann Christoph Cobe, 1644), [archive description](https://arcinsys.hessen.de/arcinsys/showArchivalDescriptionDetails.action?archivalDescriptionId=2973724), [Archivportal-D](https://www.archivportal-d.de/item/WVRK5EHBZDE5O4PICU4UIXFKKVDZGQWU).
- The cipher: [image 12](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_012.jpg) (right leaf, line A) and [image 13](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_013.jpg) (left leaf, line B; right leaf, line C). 63 lines. Undated and unsigned; written in 1644, since it calls 1643 the past year. Headed in clear "Pronota vor den jenigen ...".
- Clear papers of the same file used for context: the [credential of 26 June 1644](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_011.jpg) (image 11) and the [side memorial of 27 June 1644](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_018.jpg) (image 18).
- Outside key evidence: D 4 Nr. 113/9 fol. 2 and fol. 5, letters of November 1643 with a contemporary interlinear decipherment ([image 2](https://digitalisate-he.arcinsys.de/hstad/d_4/113--9/hstad_d_4_nr_113--9_002.jpg), [image 3](https://digitalisate-he.arcinsys.de/hstad/d_4/113--9/hstad_d_4_nr_113--9_003.jpg)); a note on fol. 5 calls the alphabet, as the contributor reads it, "obristl. Willichs Alphabeth". Already noted in catalogue 568.
- Images belong to the archive and are linked, not copied. Working crops go in `img/` (git-ignored).

## The system

A German letter cipher of signs (figures, letters, planetary and drawn marks: 55 sign classes in `key.tsv`), with homophones, many nulls (19 null signs, 399 of 1,715 signs, 23%), dotted variants read as the plain sign, and a small nomenclator of 19 code types (numbers 43-105 and capitals, 73 slots) for persons, places, conjunctions and an honorific. A few clear words stand inside the cipher. 1,788 cipher tokens (1,715 signs and 73 code slots, measured on `ciphertext.txt`).

## How the key was recovered (Craig Vander Galien, issue #1792)

From `contributor_vandergalien/KEY_METHOD.md` (tag v1.0.0 of CraigVG/cobe-1644-pronota-cipher, commit 25eea53):

- The transcription was fixed before any decoding (three signs changed later on the image, marked in the `first_reading` column; without them the internal count is 220).
- A program assigned a letter or nothing to each sign class from page A (image 12) alone, scored with a 17th-century German n-gram model (Grimmelshausen, Guericke; Project Gutenberg 53054, 55171, 59081). No crib, no codes, no clear words, no spaces used. The page-A key spells 66 of 130 words on pages B and C, which the fit never saw (a later run of the same program 106 of 130); on B/C its letters score -2.46 per letter against -4.55 for the best of 2,000 random deals of the same values.
- Extended over the whole text with no value set by hand (116 of 130), then reading for sense changed seven values (lambda = tt, qlong = ae, venus1 = x; merc1, qbar, loopbar, 5bar as nulls) and settled spelling. Final key: 127 of 130.
- The interlinear decipherment of 1643 in D 4 113/9 was opened, by the contributor's own record, only after the final key was fixed, and used as a test, not to build the key. The one value taken from it (F = v, a sign of fol. 5 only) is not in this text and is reported apart.
- Earlier phrases from an OpenAI Codex partial reading (60 words right) were known before this work; not used in the fit.
- Method: key recovered from ciphertext-only (the 1643 gloss is outside evidence for the key, not its source).

## Outside evidence for the key

- The contemporary interlinear decipherment of D 4 113/9 fol. 2 and fol. 5 agrees with the final key in 227 of 243 signs with period spelling folded (216 literal); the page-A key alone gives 207. Random deals of the same values: mean 13.5, best 78 in 2,000 (replay here); the contributor reports best 91 in 20,000. Disagreements: r glossed e three times, p for ff twice on fol. 5, qlong = a on fol. 2, four single cases. The same alphabet, not proof of an identical key. Caveats the contributor discloses: the gloss signs were read with the gloss in view, and no outside time-stamp shows the key was fixed before 113/9 was opened.
- The Todenwarth letter of 22 November 1643 (targets/todenwarth1643b, catalogue 2031) probably uses the same alphabet, on the published sign labels only (images not available here); the letter of 15 November does not. Untested proposal, recorded in `comparison_22nov1643*.tsv`.

## Counts (reproduced 11 Dec 2026)

| Count | Words in letter signs | With the code signs as holes |
|---|---:|---:|
| Internal (key values and nulls the text supports) | 223 of 231 (96.5%) | 223 of 304 (73.4%) |
| Conservative (only nulls shown by the 1643 gloss: hash, tri, o, venus2, +) | 176 of 231 (76.2%) | 176 of 304 (57.9%) |

- `code/replay.py` run here with `python -I` on the copied files: every check passes (word plan, all counts, gloss test, held-out words, derived files match).
- An independent recount in review (own script on `words.tsv` and `transcription.tsv`) gives the same four figures; a conservative column re-derived with an explicit rule has zero differences from the contributor's.
- `key.tsv` applied to each word's signs spells 228 of 231 words exactly; the other three are the declared supplied-letter words welch‹en›, gewe‹s›en, nachthei‹l›.
- Small difference: 133 words with no null inside by the review count, 132 in `count.json` and `replay.py` (asked of the contributor).
- The strict count for the project (README Conventions, "Only sure words count as read": a code valued from context is a hole, supplied letters are holes) is 223 of 304.

## Our checks (review of 11 Dec 2026)

- About 88 signs compared on images 12 and 13 (lines A03, A04, B10, C11), cropped from the pixel positions in `transcription.tsv`: no differences. The 9/g and 4/+ distinctions look right where seen; C11.10 is a plain cross, so nachthei‹l› keeps its supplied letter.
- `lm.best_language` on the 231 decrypted words: de-1640s -1.591 per character (re-run 11 Dec 2026; -1.580 in review), de-1500s -1.65, de-modern -1.90; the same letters shuffled score far lower.
- Read by eye: `reading_de.md` is coherent 1640s chancery German, and the cipher words knit into the clear words around them. `translation_en.md` matches it.
- Prior art: no DECODE record (known.py on 115/5, Cobe, Braubach); two web searches found no edition; the contributor's PRIOR_ART.md lists 53 Google Books queries, Theatrum Europaeum V and the cipher literature. No earlier reading of 115/5 is known.

## Transcription doubts

The contributor lists 30 doubtful signs with image coordinates in `contributor_vandergalien/TRANSCRIPTION_DOUBTS.md` (hook/hook2, venus2/merc2, 4/+, overwritten 2s, B25.2 [63] or [62] under a blot, C13.15 3 or r) and marks three signs changed after decoding in `transcription.tsv` (`first_reading`). Checked here so far:
- C11.10 (image 13, line C11) - read: + (plain cross); checked: image, decode; so nachthei‹l› keeps a supplied letter, as the contributor has it
- lines A03, A04, B10, C11 (about 88 signs, among them A04 "2." at 6x) - read: as transcribed; checked: image, decode; no differences
- the other listed doubts - not yet checked on the image here

## Catalogue correction

The archive title and catalogue 1635 say Cobe was sent to Duke Friedrich III of Holstein-Gottorp. The credential of 26 June 1644 (image 11, checked in review) addresses "Friederichen, erwehlten zu Erz- und Bischoffen der Stiffter Bremen und Verden, Coadjutorn zu Halberstatt, Erben zu Norwegen, Herzogen zu Schleswig, Holstein ...": Friedrich, archbishop-elect of Bremen and bishop of Verden, the son of Christian IV (King Frederick III of Denmark from 1648). The purpose, from the clear papers: Johann of Hesse-Braubach's appointment as lieutenant general of the archbishop's troops, with a regiment of 2,000 foot. The edit is proposed in the integration notes, not made here.

## What it says (with the probable code values)

Landgrave Johann of Hesse-Braubach [62] has asked his brother Georg II of Hesse-Darmstadt [63] for a mustering place on Georg's land for three or at most four weeks, outside fortified places and towns, the recruits paying cash. Georg makes conditions: he must know first whether France [79] will act against the King of Denmark [88], and the Hessian opposing party [43], probably Kassel, must stay out; otherwise he would draw a great enemy on himself and Johann's troops would not be safe. If the obstacles were removed he would consent, counting on the archbishop [83] and the King of Denmark to protect his interests, and refers to a written declaration dated Friderichsburgk, 13 December 1643. The text records a request and conditions, not recruiting that took place.

## Remaining gaps

- 19 code types, 73 slots (8 types open, 11 with a probable value from context, counted as holes) - blocker: no-key-material; no key sheet found so far (D 4 Nr. 206/6 and 127/2 are not the key)
- the same codes - blocker: workable; D 4 Nr. 141/2, the key that catalogue 568 names for Georg II's letters, not checked
- the same codes - blocker: workable; D 4 Nr. 239/1 ("Auflösungen") seen only to image 8
- the same codes and the four disputed nulls - blocker: workable; the Arcinsys finding aid not searched for a "Willich" alphabet because a script hit a bot check (project rule: continue in Chrome)
- nulls without outside support: dblbar, g, i, merc2 (47 words between the two counts) - blocker: no-key-material; the Todenwarth 22 Nov 1643 images are not public, and only a key sheet from the rows above would settle them
- p (conflicting evidence), l, pshort (3 words) - blocker: no-key-material; as above
- supplied letters in welch‹en›, gewe‹s›en, nachthei‹l› - blocker: illegible; not on the page: the scribe left the letters out (checked for nachthei‹l› on the image)

## Escalation

- [x] siblings: D 4 113/9 fol. 2 and 5 (same alphabet, glossed) compared sign by sign by the contributor; Todenwarth 22 Nov 1643 (todenwarth1643b) compared on its published labels; other letters of Johann of Hesse-Braubach or Georg II in this alphabet not yet searched
- [x] clear-pages: the credential (image 11), instruction and side memorial (image 18) of 115/5 read for context; none restates the cipher (the memorial asks the France/Hessen question but gives no conditions)
- [ ] known-keys: D 4 206/6 (images 61-62, 1658 alphabet: 3 of 12 shared signs agree) and 127/2 (image 10, number table) are not the key; D 4 141/2 not checked; D 4 239/1 only images 1-8
- [ ] print: Google Books (53 queries), Theatrum Europaeum V (OCR), DECODE, Tomokiyo, Lasry, HistoCrypt searched, nothing; Rommel's history of Hesse and Christian IV's printed letters not checked; Arcinsys finding aid not searched (bot check; use Chrome)
- [x] key-rebuild: the letter key recovered from the cipher by the contributor (page-A fit, whole-text extension, seven values by sense); codes valued from context only
- [ ] retry: codes and disputed nulls to be retried once a key sheet or a sibling is found

## Credits

- Craig Vander Galien (CraigVG, ORCID 0009-0002-7714-2210), issue #1792: transcription, key recovery, reading and translation, with Anthropic Claude (transcription, key fit, drafting) and OpenAI Codex (earlier partial reading; second transcription of 21 lines, gloss alignment, checks). Repository CraigVG/cobe-1644-pronota-cipher, tag v1.0.0 (commit 25eea53); Zenodo DOI given in the issue as 10.5281/zenodo.25074616 (the README at v1.0.0 still says "pending"). Text files CC BY 4.0, code MIT (`contributor_vandergalien/LICENSE`).
- The 17th-century decipherers of D 4 113/9, for the interlinear clear text used as outside evidence.
- Catalogue 568 had noted the 113/9 decipherments; Brice Dudout worked on Georg II's other keys and transcribed the Todenwarth letters (cited, not used for this key).

## Files

- `transcription.txt`, `transcription.tsv`: the contributor's transcription, line by line and sign by sign with pixel positions on the archive JPEGs (A = image 12 right; B = image 13 left; C = image 13 right).
- `ciphertext.txt`: cipher tokens only (signs and codes), derived here from `transcription.tsv` for measuring.
- `key.tsv` (letter key with grade and evidence), `codes.tsv` (codes, probable and open).
- `decryption.txt`: the mechanical key output, unverified nulls left visible.
- `words.tsv`, `count.json`, `word_plan.txt`: word division and both counts.
- `reading_de.md`, `translation_en.md`: German reading and English translation, holes bracketed, supplied letters in ‹ ›.
- `gloss_113_9.tsv`: alignment of the 1643 glosses of D 4 113/9; `comparison_22nov1643.tsv`, `comparison_22nov1643_decoded.tsv`: the Todenwarth labels with this key.
- `code/replay.py`, `tests/page_A_key.json`, `tests/automatic_key.json`: the contributor's standard-library check (MIT). The fit (`code/fit/`, needs a C++ compiler and Gutenberg texts) is not copied: see the tag.
- `contributor_vandergalien/`: KEY_METHOD.md, TRANSCRIPTION_DOUBTS.md, PRIOR_ART.md, README.md, SOURCES_AND_RIGHTS.md, LICENSE, CITATION.cff as published at v1.0.0.
