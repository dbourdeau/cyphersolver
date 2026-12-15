# Ciphered "Pronota" on a mustering place, Hesse-Darmstadt 1644 (Johann Christoph Cobe's mission) - Catalogue #1635

Status: read (11 Dec 2026). The text is now known in full from a contemporary clear copy found by Craig Vander Galien (CraigVG) in HStAD E 8 A Nr. 212/2: a fair copy (images 3, 4, 9) and a corrected draft (images 5-8). Outcome method: read from existing decipherment (the clear copy), with the letter key recovered from the ciphertext alone beforehand by the contributor (v1.0.0, issue #1792) recorded as an independent result. Measured on the collation: 300 of 304 cipher words and code slots give sense (98.7%); the four exceptions are the three ß slots (no word in the clear copy) and gewe‹s›en, where the cipher has a different word from both clear copies. Key: the letter key is complete; 18 of 19 code types have their referent or word from the clear copy, ß's function is unknown. Filed 11 Dec 2026 (v1.0.0), updated the same day from v1.1.0.

## Source and images

- Hessisches Staatsarchiv Darmstadt (HStAD), D 4 Nr. 115/5 (file on the mission of Rat Johann Christoph Cobe, 1644), [archive description](https://arcinsys.hessen.de/arcinsys/showArchivalDescriptionDetails.action?archivalDescriptionId=2973724), [Archivportal-D](https://www.archivportal-d.de/item/WVRK5EHBZDE5O4PICU4UIXFKKVDZGQWU).
- The cipher: [image 12](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_012.jpg) (right leaf, line A) and [image 13](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_013.jpg) (left leaf, line B; right leaf, line C). 63 lines. Undated and unsigned; written in 1644, since it calls 1643 the past year. Headed in clear "Pronota vor den jenigen ...".
- The clear copies: HStAD E 8 A Nr. 212/2. Fair copy in the order [image 3](https://digitalisate-he.arcinsys.de/hstad/e_8_a/212--2/e_8_a%23212%c2%a72~0003.jpg), [image 4](https://digitalisate-he.arcinsys.de/hstad/e_8_a/212--2/e_8_a%23212%c2%a72~0004.jpg), [image 9](https://digitalisate-he.arcinsys.de/hstad/e_8_a/212--2/e_8_a%23212%c2%a72~0009.jpg); corrected draft on images [5](https://digitalisate-he.arcinsys.de/hstad/e_8_a/212--2/e_8_a%23212%c2%a72~0005.jpg)-[8](https://digitalisate-he.arcinsys.de/hstad/e_8_a/212--2/e_8_a%23212%c2%a72~0008.jpg). All image URLs with SHA-256 digests in `witnesses/sources.tsv`; the digests of images 3-7 and 9 match the files fetched here on 11 Dec 2026.
- Clear papers of 115/5 used for context: the [credential of 26 June 1644](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_011.jpg) (image 11) and the [side memorial of 27 June 1644](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_018.jpg) (image 18).
- Outside key evidence: D 4 Nr. 113/9 fol. 2 and fol. 5, letters of November 1643 with a contemporary interlinear decipherment ([image 2](https://digitalisate-he.arcinsys.de/hstad/d_4/113--9/hstad_d_4_nr_113--9_002.jpg), [image 3](https://digitalisate-he.arcinsys.de/hstad/d_4/113--9/hstad_d_4_nr_113--9_003.jpg)); a note on fol. 5 calls the alphabet, as the contributor reads it, "obristl. Willichs Alphabeth". Already noted in catalogue 568. E 8 A Nr. 212/2 image 33 (Gießen, 8 April 1644) carries glosses over signs of the same letter alphabet (contributor, `witnesses/gloss_033.tsv`; not checked here).
- Images belong to the archive and are linked, not copied. Working crops go in `img/` (git-ignored).

## Timeline (contamination)

- 10 Dec 2026, 18:23 UTC: the contributor's v1.0.0 commit (CraigVG/cobe-1644-pronota-cipher 25eea53), the ciphertext-only edition: letter key, 223 of 231 words in letter signs, codes valued from context. Zenodo DOI 10.5281/zenodo.25074616; release 23:58 UTC.
- 11 Dec 2026, 00:00 UTC: issue #1792 opened with the v1.0.0 result. 00:40 UTC: our review of v1.0.0 posted.
- 11 Dec 2026, 01:40 UTC: the contributor reports the clear copy in E 8 A Nr. 212/2, found by an archive search with Google Gemini "after the ciphertext-only edition was published" (his words); v1.1.0 released the same minute (commit c70e5eb, 01:36 UTC) with transcriptions of both copies and the collation.
- So the letter key and the v1.0.0 reading were fixed and public (git, Zenodo, the issue) before the clear copy was reported. The clear copy settles the codes and the text; it was not used for the key.

## The system

A German letter cipher of signs (figures, letters, planetary and drawn marks: 55 sign classes in `key.tsv`), with homophones, many nulls (19 null signs, 399 of 1,715 signs, 23%), dotted variants read as the plain sign, and a small nomenclator of 19 code types (numbers 43-105 and capitals, 73 slots) for persons, places, conjunctions and an honorific. A few clear words stand inside the cipher. 1,788 cipher tokens (1,715 signs and 73 code slots, measured on `ciphertext.txt`).

## How the key was recovered (Craig Vander Galien, issue #1792)

From `contributor_vandergalien/KEY_METHOD.md` (CraigVG/cobe-1644-pronota-cipher, tag v1.0.0, commit 25eea53; v1.1.0 copy in the folder):

- The transcription was fixed before any decoding (three signs changed later on the image, marked in the `first_reading` column; without them the internal count is 220).
- A program assigned a letter or nothing to each sign class from page A (image 12) alone, scored with a 17th-century German n-gram model (Grimmelshausen, Guericke; Project Gutenberg 53054, 55171, 59081). No crib, no codes, no clear words, no spaces used. The page-A key spells 66 of 130 words on pages B and C, which the fit never saw (a later run of the same program 106 of 130); on B/C its letters score -2.46 per letter against -4.55 for the best of 2,000 random deals of the same values.
- Extended over the whole text with no value set by hand (116 of 130), then reading for sense changed seven values (lambda = tt, qlong = ae, venus1 = x; merc1, qbar, loopbar, 5bar as nulls) and settled spelling. Final key: 127 of 130.
- The interlinear decipherment of 1643 in D 4 113/9 was opened, by the contributor's own record, only after the final key was fixed, and used as a test, not to build the key. The one value taken from it (F = v, a sign of fol. 5 only) is not in this text and is reported apart.
- Earlier phrases from an OpenAI Codex partial reading (60 words right) were known before this work; not used in the fit.
- Method of the key: key recovered from ciphertext-only. Method of the text as it now stands: read from existing decipherment (the clear copy); see `profile.json` `outcome.parts`.

## The clear copies (v1.1.0)

- Transcribed by a second reader (OpenAI Codex, by the contributor's account) before consulting the edition's word list or code table; the first pass is frozen with SHA-256 digests (`witnesses/fair.tsv`, `witnesses/draft.tsv`, `witnesses/freeze.sha256`, committed with v1.1.0, so the digests show later edits, not order), and 16 later rereadings are listed in `witnesses/corrections.tsv`; six letter-slot credits depend on a rereading. The reviewed text is `witnesses/transcription.txt`.
- `witnesses/collation.tsv` aligns every one of the 304 cipher slots (231 words in letter signs, 73 code slots) with its fair-copy wording and line.
- `WITNESSES.md`: the contributor's account (agreement, code signs, nulls, which wording the cipher followed, archival checks of companion files).
- `witnesses/.gitattributes` keeps `fair.tsv`, `draft.tsv` and `freeze.sha256` byte for byte (LF), so the recorded digests hold on Windows checkouts.

## Our checks of v1.1.0 (11 Dec 2026)

- **Fair copy against the images.** Images 3, 4 and 9 of E 8 A Nr. 212/2 fetched from the Arcinsys digitisation server (964 x 1581 px; SHA-256 equal to `witnesses/sources.tsv`), cropped and enlarged, and read against `witnesses/transcription.txt` line by line: 37 of the 73 fair-copy lines, about 290 words (image 3 lines 1 and 3-13, about 92 words; image 4 lines 1-5, 13-16 and 21-25, about 116; image 9 lines 1-5 and 19-24, about 82). No disagreement found. At this resolution some details cannot be decided either way: the final -e of *Nachdeme* (003.4), the ending of *Generalissimi* (009.4), the ending of *Johannsen[?]* (003.2), and *das[?]* at the worn edge of 004.16; *in widrigen* (004.14) and *freundlichen* (009.5) look as transcribed.
- **The points where the collation turns.** *gestanden* is plain in fair copy 004.22 and in draft 007.4; *Wofern aber* in fair copy 004.24 and *Dafern aber* in draft 007.6 (the cipher's clear words have *Dafern*); *Niderheßische* at 004.1 fits the short form after *Nider* (the contributor's correction from *Nidersächsische*).
- **The cipher at gewe‹s›en (B22).** Image 13 of D 4 115/5 cropped at the pixel positions of `transcription.tsv`: the word's seven signs f 2 orb 2 merc2 2 hook are as transcribed. Seven signs cannot spell *gestanden*: the encipherer wrote another word (*gewesen* if merc2 is s), so this is a variant between the cipher and both clear copies, not a misreading.
- **Counts reproduced** from the committed files with our own script on `words.tsv` and `witnesses/collation.tsv`: internal count 217 of 223 word forms match the fair copy (185 same spelling, 32 spelling, numeral or word-division variants), 211 without the six reread credits; conservative count 172 of 176 (148 + 24), 166 without rereads; all 231 letter-sign words 219 (186 + 33), 8 grammatical forms differ (5 in the internal count, 3 in the conservative), 1 different word (B22 gewe‹s›en / *gestanden*), 1 withheld (A18 *geleitlich*, doubtful in the clear copy), and the 2 other supplied-letter words (welch‹en›, nachthei‹l›) confirmed. Code slots: the 11 code types proposed in v1.0.0 (62, 63, 88, 83, 79, 43, 102, A, H, J, E) are supported at the level proposed in all 56 of their occurrences; the 17 occurrences of the 8 open types now have clear wording except ß (3 slots, no word).
- The contributor's `code/replay.py` with `code/collation.py` (stdlib, read before running) run here with `python -I` on the folder: every v1.0.0 check passes, and the clear-copy check (frozen digests, the fair-copy quotation in all 304 slots, the accuracy counts, the null table, the four gloss samples of image 33) passes: "217/223, 172/176; 304 collated slots".

## Counts

| Count | Value | Source |
|---|---:|---|
| Cipher words and code slots giving sense, codes resolved from the clear copy | 300 of 304 (98.7%) | `witnesses/collation.tsv`; holes: ß x3, gewe‹s›en |
| Ciphertext-only reading (v1.0.0), internal count, codes as holes | 223 of 304 (73.4%) | `words.tsv`, `count.json` |
| Ciphertext-only reading, conservative count, codes as holes | 176 of 304 (57.9%) | `words.tsv`, `count.json` |
| Letter-sign words confirmed by the fair copy as word forms | 217 of 223 internal; 172 of 176 conservative; 219 of 231 all | `witnesses/accuracy.json`, reproduced |

- The v1.0.0 review counts stand: `key.tsv` applied to each word's signs spells 228 of 231 words exactly; the other three are the declared supplied-letter words. Small difference: 133 words with no null inside by our count, 132 in `count.json` (asked of the contributor, not yet answered).
- The eight grammatical-ending differences are counted as read: the word is right and the ending may be a variant between the copies (the cipher follows the draft at B13 *im* and C01 *freundlichem*).

## Earlier checks (review of v1.0.0, 11 Dec 2026)

- About 88 signs compared on images 12 and 13 (lines A03, A04, B10, C11), cropped from the pixel positions in `transcription.tsv`: no differences.
- `lm.best_language` on the 231 decrypted words: de-1640s -1.591 per character, de-1500s -1.65, de-modern -1.90.
- The contemporary interlinear decipherment of D 4 113/9 fol. 2 and fol. 5 agrees with the final key in 227 of 243 signs with period spelling folded (216 literal); random deals of the same values best 78 in 2,000 here.
- Prior art: no DECODE record (known.py on 115/5, Cobe, Braubach); two web searches found no edition; the contributor's PRIOR_ART.md lists 53 Google Books queries, Theatrum Europaeum V and the cipher literature. No earlier reading of 115/5 is known; the clear copy of E 8 A 212/2 was not linked to the cipher in any finding aid we know of.

## Transcription doubts

The contributor lists 30 doubtful signs with image coordinates in `contributor_vandergalien/TRANSCRIPTION_DOUBTS.md` (hook/hook2, venus2/merc2, 4/+, overwritten 2s, B25.2 [63] or [62] under a blot, C13.15 3 or r) and marks three signs changed after decoding in `transcription.tsv` (`first_reading`).
- C11.10 (image 13, line C11) - read: + (plain cross); checked: image, decode, transcription (clear copy *nachtheil*); nachthei‹l› keeps a supplied letter, the l is not in the signs
- B22.13-19 (image 13, gewe‹s›en) - read: f 2 orb 2 merc2 2 hook; checked: image, decode, transcription (clear copies *gestanden*); the signs are as transcribed, a different word from the clear copies
- B25.2 (image 13, [63] or [62] under a blot) - read: [63]; checked: image, decode, transcription; enlarged at the contributor's coordinates, the second digit is a blotted stroke shaped like this writer's 3, and the fair copy has Georg's title at that place (*Sr. herrn Landgraf Georgens Fr. Gn.*), so 63
- lines A03, A04, B10, C11 (about 88 signs) - read: as transcribed; checked: image, decode; no differences
- the other 26 listed doubts (A07.18, A08.4, A10.15, A11.8, A11.16, A11.34, A13.18, A18.17, A20.18, A23.18-20, A24.2, B04.1, B04.35, B11.26, B12.14, B15.32, B16.8, B16.37, B16.38, B20.7, B20.23, C01.22, C10.23, C13.15) - read: as transcribed; checked: image, decode, transcription; each viewed enlarged on images 12-13 at the contributor's coordinates (contact sheet, 11 Dec 2026): the overwritten 2s, the b at A11.16, the hash over a struck sign at A18.17 and the dotted r at A11.34 look as transcribed; hook/hook2, venus2/merc2 and 4/+ are fine distinctions this enlargement does not settle; every word they sit in is confirmed by the fair copy or differs only as the collation records (`witnesses/collation.tsv`), and C13.15 is the 3 of *13. Decembris*, which both clear copies give

## Catalogue correction

The archive title and catalogue 1635 say Cobe was sent to Duke Friedrich III of Holstein-Gottorp. The credential of 26 June 1644 (image 11, checked in review) addresses "Friederichen, erwehlten zu Erz- und Bischoffen der Stiffter Bremen und Verden, Coadjutorn zu Halberstatt, Erben zu Norwegen, Herzogen zu Schleswig, Holstein ...": Friedrich, archbishop-elect of Bremen and bishop of Verden, the son of Christian IV (King Frederick III of Denmark from 1648). The clear copy confirms it: code 83 is "deß herrn Ertzbischoffs zu Bremen Fr. Gn. alß Generalissimi" and code 100 "den ErtzStifft Bremen". Catalogue 1635 is closed with the write-up (edit returned to the integrator); the corrected addressee goes in the DECODE proposal (`decode_updates/queue.json`).

## What it says

Landgrave Johann of Hesse-Braubach has asked his brother Georg II of Hesse-Darmstadt for a mustering place in Georg's Lower County of Katzenelnbogen for three or at most four weeks, outside fortified places and towns, the recruits paying cash. Georg makes conditions: he must know first whether the Crown of France will take part against the Crown of Denmark, and the Lower Hessians must not take the matter up but permit the recruiting; otherwise he would draw a great enemy on himself and Johann's troops would not be safe in the Lower County. If the obstacles were removed he would consent, counting on the Archbishop of Bremen (as Generalissimus) and the King of Denmark to protect his interests, and refers to the king's written declaration dated Friderichsburgk, 13 December 1643. The text records a request and conditions, not recruiting that took place.

## Remaining gaps

- ß, 3 slots (A05, A11, A18) - blocker: no-key-material; the clear copy has no word at any of them (a null or separator; at A05 it could share the preceding title), and no key sheet is known
- the codebook's own wording of 101 (3 slots) and of the titles behind 62, 63, 83, 88, 102 - blocker: no-key-material; the clear copy gives each occurrence's sense and wording, not the codebook's fixed expansion, and no key sheet is known
- gewe‹s›en (B22) - blocker: no-key-material; the signs are clear but give a different word from both clear copies, and whether merc2 is s here only a key sheet could show
- nulls p (conflicting evidence), l, pshort - blocker: no-key-material; pshort sits inside *den*, which the fair copy spells the same; l and p sit inside *hochgedacht* and *bruder*, whose stems the fair copy confirms though its endings differ (`WITNESSES.md`, Nulls), so the text is not affected

## Escalation

- [x] siblings: D 4 113/9 fol. 2 and 5 (same alphabet, glossed) compared sign by sign by the contributor; E 8 A 212/2 image 33 (glossed, same alphabet, by the contributor's sample); Todenwarth 22 Nov 1643 (todenwarth1643b) compared on its published labels
- [x] clear-pages: E 8 A 212/2 images 3, 4, 9 (fair copy) and 5-8 (draft) are the clear text of this memorandum; the credential (image 11) and side memorial (image 18) of 115/5 read for context
- [n/a] known-keys: the clear copy gives the text and every code's sense, so a key sheet would add only the codebook's fixed wording and ß; D 4 206/6 and 127/2 were tried and are not the key; D 4 141/2 (only its image 5 seen, in the catalogue vetting of 3 Nov 2026, and judged unlike) and the rest of 239/1 were not compared
- [x] print: Google Books (53 queries), Theatrum Europaeum V (OCR), DECODE, Tomokiyo, Lasry, HistoCrypt searched by the contributor, nothing; the clear copy is unpublished
- [x] key-rebuild: the letter key recovered from the cipher by the contributor; the code values now come from the clear copy
- [x] retry: every code slot and every letter-sign word compared with the fair copy (`witnesses/collation.tsv`)

## Credits

- Craig Vander Galien (CraigVG, ORCID 0009-0002-7714-2210), issue #1792: transcription, key recovery, reading and translation (v1.0.0), then the discovery of the clear copies, their transcription and the collation (v1.1.0), with Anthropic Claude (transcription, key fit, drafting, coordination), OpenAI Codex (earlier partial reading; second transcription of 21 lines, gloss alignment, checks; transcription and collation of the clear copies) and Google Gemini (archive search that located the clear copies). Repository CraigVG/cobe-1644-pronota-cipher, tags v1.0.0 (commit 25eea53) and v1.1.0 (commit c70e5eb); Zenodo DOI 10.5281/zenodo.25074616 (v1.0.0), all versions 10.5281/zenodo.25074615. Text files CC BY 4.0, code MIT (`contributor_vandergalien/LICENSE`).
- The 17th-century chancery that wrote the fair copy and draft of E 8 A 212/2, and the decipherers of D 4 113/9, for the interlinear clear text used as outside evidence.
- Catalogue 568 had noted the 113/9 decipherments; Brice Dudout worked on Georg II's other keys and transcribed the Todenwarth letters (cited, not used for this key).

## Files

- `transcription.txt`, `transcription.tsv`: the contributor's transcription, line by line and sign by sign with pixel positions on the archive JPEGs (A = image 12 right; B = image 13 left; C = image 13 right).
- `ciphertext.txt`: cipher tokens only (signs and codes), derived here from `transcription.tsv` for measuring.
- `key.tsv` (letter key with grade and evidence), `codes.tsv` (v1.1.0: each code's clear-copy meaning beside the v1.0.0 proposal, kept in the `blind_` columns).
- `decryption.txt`: the mechanical key output, unverified nulls left visible.
- `words.tsv`, `count.json`, `word_plan.txt`: word division and the v1.0.0 counts. `count.json` is rebuilt and checked by `code/replay.py`, so it is left as the contributor's; the clear-copy counts are in `witnesses/accuracy.json`, rebuilt and checked by `code/collation.py`.
- `reading_de.md`, `translation_en.md`: the contributor's reading and translation before the clear copy (v1.1.0 headers), holes bracketed, supplied letters in ‹ ›.
- `reading_resolved_de.md`, `translation_resolved_en.md`: the same with each code sign resolved from the fair copy at that place, generated here by `code/mk_resolved.py` (run `python code/mk_resolved.py targets/cobe1644` from the repository root) from the two files above and `witnesses/collation.tsv`.
- `WITNESSES.md`, `witnesses/`: the contributor's v1.1.0 account and files for the two clear copies (see "The clear copies").
- `gloss_113_9.tsv`: alignment of the 1643 glosses of D 4 113/9; `comparison_22nov1643.tsv`, `comparison_22nov1643_decoded.tsv`: the Todenwarth labels with this key.
- `code/replay.py`, `code/collation.py`, `tests/page_A_key.json`, `tests/automatic_key.json`: the contributor's standard-library checks (MIT). The fit (`code/fit/`, needs a C++ compiler and Gutenberg texts) is not copied: see the tags.
- `contributor_vandergalien/`: KEY_METHOD.md, TRANSCRIPTION_DOUBTS.md, PRIOR_ART.md, README.md, SOURCES_AND_RIGHTS.md, LICENSE, CITATION.cff as published at v1.1.0 (TRANSCRIPTION_DOUBTS.md and LICENSE unchanged since v1.0.0).
