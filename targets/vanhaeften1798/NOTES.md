# R. van Haeften (Vienna) to the Batavian foreign ministry, 1797-1798: numerical code with five mark-selected tables (Nationaal Archief, 2.01.08 inv. 241)

Status: in progress (table v4: 907 sure values of about 5 000 possible cells). **Update of 23 December 2026: the eleven pages first given here as « without a clear copy » each have one, beside them in the volume.** They are the ends or middles of dispatches already in this folder or next to it. The text of every page is therefore known in clear, and nothing is read here. What the update adds is a larger table, which passed a pre-registered test on a held-out dispatch (not fully blind: a few words of its earlier partial decoding had been seen). See « The missing pairs ». Next step: a person checking the transcriptions against the images, and a comparison with Van Haeften's code of 1775-76 (Van der Meer; DECODE R2132, R2134).

**No claim of priority is made, and nothing is read.** The dispatches N° 23, 26 and 29 to 34 have their chancery clear copy in the same volume: that is where the table comes from. What this folder adds is a partial table rebuilt by alignment, its record of four pre-registered tests (one passed), and the partial decoding of eleven further pages. Everything here was made by AI agents on 8 December 2026 (Claude Fable 5.2 and sub-agents, then Claude Sonnet 5.5) and **nothing was checked by a person**, except 15 contested signs of the eleven pages, answered blind by one person on plate 0812 (see « Blind review plate 0812 »).

## The missing pairs, and table v4 (23 December 2026)

Made by Claude Opus 5.6 agents; not checked by a person. Files: `validation/src/pairs-2312/`. **Where this section and the older text below differ, this section is right**; the text below is the record of 8 December and speaks of table v3.

**The pairs.** Table v3 was aligned with the clear copies; the last column is the share of its sure values that fall in place, against the best of 200 tables with permuted values.

| dispatch | cipher, in order | clear copy | groups | v3 in place | best control |
|---|---|---|---|---|---|
| 12 Nov 1796 | v0482 right, v0483 left, **v0484** | v0483 right | 333 | 0.948 | 0.312 |
| 23 Nov 1796 | **v0497**, v0498 left | v0498 right | 152 | 0.926 | 0.324 |
| N° 22, 27 Dec 1797 | v0018 right, v0019 left, **v0021** | v0019 right, v0020 left | 295 | 0.952 | 0.328 |
| N° 23, 3 Jan 1798 | v0034 right, v0035 left, **v0041, v0042, v0039** | v0035 right, v0038 left | 529 | 0.953 (new pages) | 0.327 |
| N° 26, 24 Jan 1798 | v0084 right, v0085 left, v0089 right, v0090 left, v0087 right, v0088 left | v0085 right, v0086 | 711 | 0.982 (new pages) | 0.349 |
| N° 27, 3 Feb 1798 | v0090 right, v0091 left, **v0093** | v0091 right, v0092 left | 296 | 0.957 | 0.307 |
| N° 228, 16 May 1798 | **v0277, v0278** | v0276 right (« Ontcijfferde Periodes ») | 251 | 0.944 | 0.326 |
| N° 31, 6 Jun 1798 | v0307 right, v0308 left, **v0310, v0311** | v0308 right, v0309 left | 552 | 0.965 (new pages) | 0.336 |

In bold, the eleven pages. The pages with a higher number seen beside some of them (N° 179, 190, 229, 282) belong to other letters. The clear copies date the two November dispatches 1796, not 1798: the code was in use from November 1796 to August 1798 at least. They concern a request about what had befallen the secretary Perne.

**Table v4.** A fixed program (`hae.py`) aligned the twelve dispatches other than N° 228 with their clear copies and extended v3 by one rule, with no value changed by hand: a value is sure if it is met at least twice and in two thirds of the occurrences or more, or once between two sure neighbours with no letter over. Result: 907 sure values (467 in v3), 460 probable; four sure values of v3 were demoted (`875`, `968"`, `492`, `946`). Tried beforehand on the known pairs with 150 sure values hidden, the rule gave back 118 of them as sure, 111 with the same value (0.94).

**Test, held-out dispatch N° 228.** Protocol, script and bars were hashed before any transcription (`PREREG-VH-6.md`, `GEL-1-PREREG.sha256`; local hashes, no timestamp authority). The clear copy was made by two agents who reported only line counts, and was opened by the script after table v4 was hashed. One run:

| | v3 | v4 | bar |
|---|---|---|---|
| groups with a sure value, of 251 | 0.574 | **0.733** | 0.55 |
| runs of 5+ letters found in the clear copy, one edit per five letters | 0.914 (35 runs) | **0.882** (34 runs) | 0.80 |
| 99th percentile of 200 permuted tables | 0.298 | 0.191 | |
| gap | +0.616 | **+0.692** | 0.40 |
| runs found letter for letter | 0.686 | 0.618 | none |
| new values only: occurrences in place | | **41 of 41** (38 codes; controls 0.122) | 0.60 |

**Passed.** This is the fifth test of the folder, on a second dispatch. Coverage rises by 16 points; the rate of runs is slightly lower than with v3.

**v0089 right read again at 5 000 pixels (24 December 2026).** This page of N° 26 had been copied once, by the operating agent, from a 1 000-pixel image. Two agents, each alone, without key, clear text or earlier copy, copied it from the 5 000-pixel scan (`copie-c3/v0089R-5000px.txt`). Both have the same 134 groups as the first copy, figures and marks; the doubt on `960"` (now L18 of `transcription_n26c.txt`) is lifted. No group changes, and the program that builds table v4 ignores the doubt mark, so the table (SHA-256 `12bc7d84…`) and every figure here stay the same; it was run again to check. The two readers are of the same model as the first copyist; no person has checked.

**The eleven pages.** 933 of 1 213 groups carry a sure value (0.769), against 630 (0.519). Nine of these pages are in the material v4 was built on, so for them the share measures the fit. On the two held-out pages it is 184 of 250 (0.736), against 144. Per page: v0021 71/83, v0039 55/75, v0041 95/117, v0042 95/117, v0093 71/91, v0277 129/167, v0278 55/83, v0484 73/105, v0310 138/170, v0311 79/99, v0497 72/106. Table v5 (`TABLE-v5.tsv`, 936 sure values) adds N° 228 by the same rule; what it adds is untested, and it is not `key.tsv`.

**Departures.** (1) The protocol listed v0090 left under N° 27; aligned alone, it is N° 26. v0085 left, not listed, and v0089 right, first left out because only a 1 000-pixel image was at hand, were then added (`ECART-1.md`). (2) Table v4 was computed before the 200 controls of the pairing test had finished for some of the pieces; they all passed. (3) v0085 and v0089 were transcribed by the operating agent, who had seen part of the key. (4) The partial decodings of 8 December for v0277-v0278 were known, and a few of their words had been seen by the operating agent; the clear copy had not. (5) `v5.py` stopped on an error in its last line, after printing its results. (6) `depot/key.tsv` in `GEL-1-PREREG.sha256` is the key before this update.

To run the scripts from `validation/src/pairs-2312/` : `ln -s .. anciens; ln -s ../../.. depot`, then `python3 testH.py` (needs numpy). `NOV14` and `NOV24` in the file names are the dispatches of 12 and 23 November 1796.

**Searches of 23 December 2026.** DECODE (public search): « Haeften » gives R2132 (1772) and R2134 (1776), both from Stockholm; nothing on inv. 241. This repository: no other folder, pull request or issue on these pieces; `research/nationaal_archief/` and the Dutch sweep of 11 November name Van Haeften only for 1772-1776 and for the family archive.

## The same code at Vienna in 1808-1809 (25 December 2026)

Issue #3908 (Team CIARA) lists 122 values of the code used by the Dutch legation at Vienna in 1808-1809 (Van Hogendorp, inv. 249 and 250),
rebuilt from other letters and other decipherments. **It is Van Haeften's code, still in use ten years later**: the dated letters now run from November 1796 to April 1809.
Made by a Claude Opus agent; not checked by a person. Files: `vienna1808/`.

**Test.** The rules were hashed on our machine before the run (no third-party time stamp), after a first scan had shown only that 56 values were equal in all.
The marks were matched on one half of the 122 values and tested on the other half: 26 of 44 shared codes have the same value; the best of 10,000 shuffles has 3. The bars were 10 equal values and half of the shared codes.

| mark in the issue | mark here | shared codes | equal values |
|---|---|---:|---:|
| v | none | 25 | 19 |
| cross | bar `-` | 22 | 15 |
| ring | two strokes `"` | 15 | 13 |
| double cross | cross `+` | 12 | 7 |
| two dots | ring `°` | 14 | 3 |
| all | | 88 | 57 |

- **Of the 31 values that differ**, 19 are the same word spelled or cut in another way (*wordt* / *word*, *zig* / *zich*, *vrede* / *vreede*, *hoog* / *hoo*). Twelve do not fit together (`vienna1808/shared_codes.tsv`). Team CIARA then read every place of the 31 again with the values of v4 around it (PR #4303, `vienna1808/vanhaeften-differences.tsv`): 6 are the same word, in 12 v4 fits, in 8 the value of the issue fits better, 2 stand under a misread mark and 3 are open. Neither key is changed.
- **Two dots is the weak row.** Its match rests on one value in the first half. The issue's only tilde value, 887 *eene*, is `887°` here, so tilde and two dots may be one mark. This was seen after the test.
- **Three values of the issue, each seen once, may carry the wrong mark** (also seen after the test): cross 22 *meer* is `22"` here, two dots 88 *maar* is `88"`, two dots 640 *voor* is `640`. The images were not opened then; for 88 see below.
- **Columns of 76 numbers.** The issue found that equal words stand multiples of 76 apart (5 of 9 pairs). In table v4 it is 36 of 248 pairs; the best of any length from 60 to 90 in 2,000 shuffled tables is 14.

**What it changes here.** 52 sure values of table v4 are found again by an alignment made apart. Five probable values are also confirmed (`96-` *doch*, `102"` *men*, `240` *stel*, `560-` *jaar*, `628` *vijf*); made sure, they would
cover one more group of the eleven pages (934 of 1,213, still 0.769). `key.tsv` stays table v4, as tested. The issue has 33 values for codes with no entry here; they are in `vienna1808/key-stage1.tsv` (CC BY 4.0, PR #4100) and are not merged into `key.tsv`.

**What it gives the other letters.** Table v4 has 834 sure and 442 probable values for codes the issue does not have. Since 26 December 2026 the numbers are published, and it is measured (next paragraph).

**The letters themselves (PR #4100, Team CIARA, 25 December 2026; measured at review, 26 December).** `vienna1808/` now holds the cipher, the ministry's decipherment and a translation of
five letters of Van Hogendorp: N° 13, 48, 55 and 62 (inv. 249) and N° 27 (inv. 250). Table v4, built only on letters of 1796-1798, was applied unchanged (`vienna1808/coverage_v4.py`). Every letter has its decipherment, so nothing is newly read.

| letter | groups with a sure value of v4 | letters placed in order in the decipherment | best of 100 shuffled orders |
|---|---:|---:|---:|
| N° 13, 16 Apr 1808 | 197 of 359 (0.549) | 515 of 639 | 193 |
| N° 48, 10 Sep 1808 | 88 of 155 (0.568) | 241 of 269 | 101 |
| N° 55, 15 Oct 1808 | 119 of 195 (0.610) | 344 of 406 | 123 |
| N° 62, 26 Nov 1808 | 443 of 739 (0.599) | 1,100 of 1,306 | 377 |
| N° 27, 1 Apr 1809 | 158 of 228 (0.693) | 420 of 502 | 151 |

This confirms that the code is the same. The measure was not registered beforehand. Of the three marks doubted above, one is settled: on scan 239R of inv. 249, N° 55 L09.4 (*maar*) stands as 88 with a ring, which is `88"` here.

To run it: `python issue_key.py issue3908.md > issue3908_key.tsv`, then `python compare_vienna.py ../key.tsv issue3908_key.tsv` (the first lines of `issue_key.py` say how to get the text of the issue).

## The same code in Van Spaen's dispatches of 1804 (26 December 2026)

G. C. van Spaen's Dutch dispatches from Vienna in 1804 (inv. 245) use this code. On the one page seen beside its clear copy (N° 8, 18 February 1804), 77 of 82 sure values of table v5 fall in place; the best of 200 permuted tables has 25.
A second test, on three pages without clear copy at hand, did not pass. Those pages are decoded, not read. `key.tsv` is unchanged. See `spaen1804/NOTES.md`.

With larger images, N° 8, 32, 40 and 54 were then compared with their clear copies: 1,049 of 1,134 sure values of v5 fall in place (at most 0.25 for permuted tables). The 57 values proposed from the first page passed a test on the other pages, 25 of 33 occurrences in place. The dispatches stay decoded, not read: their text is the clear copy of the time. See `spaen1804/full/NOTES.md`.

The last four cipher pages complete these dispatches (2,395 groups). The 199 sure values added from the earlier pages passed a test on them: 44 of 51 occurrences in place, at most 6 for permuted values. See `spaen1804/complete/NOTES.md`.

## One table for 1796-1809, Dutch and French (26 December 2026)

The French dispatches of Van Spaen of 1806-1807 (`../spaen1807/`, Andrew Beling) use this code too: 20 of the 34 codes shared with table v5 have the same value, against at most 3 in 1,000 shuffles.
`merged/merged_key.tsv` joins all the published tables, those of Andrew Beling and of Team CIARA included: 1,728 sure values, each with its sources, and 56 codes left open where the sources differ.
On four letters kept out of it, the groups with a sure value rise from 0.362 (v5) to 0.701, and 364 of 407 occurrences of the added values are in place. The letters stay decoded, not read. `key.tsv` is unchanged. See `merged/NOTES.md`.

Three more letters of Van Hogendorp (inv. 250, N° 10, 17 and 19 of 1809, located by Team CIARA) were then transcribed with their clear copies. The table, frozen before, gives a sure value to 1,792 of their 2,299 groups (0.779, against 0.508 with v5), and 594 of 649 occurrences of the added values are in place. With these letters, `merged/merged_key_v2.tsv` has 1,968 sure values. The three letters are decoded, not read. See `merged/inv250/NOTES.md`.

## Maintainer review (8 Dec 2026, round 24)

- The 19 RFC 3161 tokens were re-read (status granted, times as stated; chain not verified); test 4 was replayed with the frozen script and files and gives the stamped figures (coverage 0.4128, runs 22/24, control q99 0.3462); the counts of `key.tsv` and the eleven-page share (626 of 1 213 groups) were re-measured with `decode_key.py`. inv. 241 is not in the local DECODE list (`research/nationaal_archief/decode_dutch.json`).
- Accepted as filed: `outcome.class` « not read », method « key recovered based on adjacent plaintext » (as for `bourdeaux1799` and `bourdeaux1808`), `first_break` false, credit `new cipher` (no solution claimed), no `outcome.validation` (own kit, fourth test, bars changed in between).
- Changed: `fraction_read` re-based on the eleven pages without a clear copy (0.516, groups with a sure value), as in the review of `bonnac1753`; the contributor's 0.617 counted the dispatches the table was fitted on.
- Status stays « in progress »: Van der Meer, De Leeuw 2000, DECODE R2132-R2134, the rest of inv. 241 and the clear copy on v0498 are untried, not blocked from outside.

## Maintainer review (9 Dec 2026, round 27: PR #1541, plate 0812)

- Re-checked in this folder: the two RFC 3161 tokens of the plate (`openssl ts -reply`: status granted, 8 Dec 2026 14:59:35 and 15:00:17 GMT; the hashes they carry are those of `REGLE-SELECTION.sha256` and `ENGAGEMENT-CLE.sha256`; chain not verified); `REGLE-SELECTION.md` matches its stamped hash; `DEPOUILLEMENT-0812.sha256` verifies; `REPONSES-BRICE-0812.txt` has the stated sha256; `CLE-PRIVEE.json` has the stated edited hash d6d0ead3… (not the stamped b48f93dc…, as declared).
- The 18 answers were scored again against `CLE-PRIVEE.json`: controls K1-K3 correct; M7, M8, D4 confirm the frozen transcription; the other 12 targets give the shapes listed in the table above. The seven corrected transcription files differ from the frozen `validation/src/chiffre-sans-clair/` files in exactly those 13 places (12 signs and the `?` of v0093 L01 g11) and nowhere else.
- `decode_key.py` re-run on all twenty transcriptions: the seven decryptions touched reproduce byte for byte below their headers; the eleven pages give 630 of 1 213 groups with a sure value (0.519), the twenty files 2 027 of 3 277 (`tokens_open` 1 250), as stated.
- **Not checked here: the signs themselves.** The Nationaal Archief image service is not reachable from this session, and the plate page, its crop specification and the Fable 5.2 re-transcription that proposed the 12 corrections are withheld. The corrections rest on one blind answer by the contributor, which passed its three controls.
- Accepted: the corrections, the recount (0.516 → 0.519, share of groups with a sure value, not of text read), class « not read », status « in progress ». No `sign_check` record: the plate checks a transcription, not a reading, and the checker is the contributor. Asked of the contributor: the Fable 5.2 re-transcription of the eleven pages (all 23 disagreements, not only the 15 put on the plate), since it is the second transcription the plate arbitrated.

## Documents

Dispatches of R. van Haeften, minister of the Batavian Republic at Vienna (« Weenen »), to the secretary of foreign affairs, Maarten van der Goes (« Burger Secretaris! »). Nationaal Archief, The Hague, 2.01.08 (Ministerie van Buitenlandse Zaken, 1796-1810), inv. 241. The view numbers (« v0223 ») are those of the scans. In each case the chancery clear copy of the dispatch (Dutch) is on a neighbouring page of the cipher; the clear copy is not a reading made here.

| piece | date | views | groups | role | file |
|---|---|---|---|---|---|
| n23 | 3 Jan 1798 | v0034 right, v0035 left (clear v0035 right, v0038) | 218 | held out from v3: test 4 | `transcription_n23.txt` |
| n26 | 24 Jan 1798 | v0084 right (clear v0085 right, v0086) | 110 | test 2 (v2); then in v3 | `transcription_n26.txt` |
| n26b | Jan 1798 (continuation of N° 26) | v0087 right, v0088 left | 200 | test 3 (v2) by mistake; then in v3 | `transcription_n26b.txt` |
| n29 | 28 Apr 1798 | v0223 right, v0224 left (clear v0224 right) | 212 | learning: v1, v2, v3 | `transcription_n29.txt` |
| n30 | 12 May 1798 | v0259 right, v0260 left (clear v0260-v0261) | 229 | learning: v1, v2, v3 | `transcription_n30.txt` |
| n31 | 6 Jun 1798 | v0307 right, v0308 left (clear v0308-v0309) | 283 | learning: v1, v2, v3 | `transcription_n31.txt` |
| n32 | 13 Jun 1798 | v0315 right, v0316 left (clear v0316 right) | 268 | learning: v1, v2, v3 | `transcription_n32.txt` |
| n33 | 8 Aug 1798 | v0374 right, v0375 left (clear v0375 right) | 314 | learning: v1, v2, v3 | `transcription_n33.txt` |
| n34 | 25 Aug 1798 | v0388 right, v0389 left (clear v0389 right) | 277 | test 1 (v1); then in v2, v3 | `transcription_n34.txt` |

The ninth piece, `n26b`, is the cipher of views v0087-v0088, which a screening of the volume had labelled « N° 27 ». It is the continuation of the cipher of N° 26: its groups align one for one with lines 51 to 69 of the clear copy of N° 26 (see « The pre-registered tests »). The clear copy of the real N° 27 (Radstadt, Regensburg; views v0091-v0092) is in `validation/src/clairs-n27/`; its cipher was found on 23 December 2026 (v0090 right, v0091 left, v0093).

Eleven pages for which no clear copy had been opened on 8 December (paired since, see « The missing pairs »; `transcription_v....txt`, `decryption_v....txt`, `reading_v....md`, `translation_v....md`):

| page | groups | groups with a sure value (v3) | share | reader's estimate: sure / probable / unread, % |
|---|---|---|---|---|
| v0021 | 83 | 45 | 0.542 | 30 / 10 / 60 |
| v0039 | 75 | 38 | 0.507 | 20 / 15 / 65 |
| v0041 | 117 | 56 | 0.479 | 25 / 10 / 65 |
| v0042 | 117 | 56 | 0.479 | 25 / 10 / 65 |
| v0093 | 91 | 52 | 0.571 | 40 / 10 / 50 |
| v0277 | 167 | 99 | 0.593 | 45 / 15 / 40 |
| v0278 | 83 | 45 | 0.542 | 25 / 10 / 65 |
| v0484 | 105 | 48 | 0.457 | 35 / 10 / 55 |
| v0310 | 170 | 87 | 0.512 | 40 / 10 / 50 |
| v0311 | 99 | 56 | 0.566 | 50 / 10 / 40 |
| v0497 | 106 | 48 | 0.453 | 30 / 10 / 60 |

Groups with a sure value are counted on the transcriptions as corrected after plate 0812 (before: v0041 55, v0093 51, v0310 86, v0497 47; the other pages are unchanged); the reader's estimates were made on the decoding before the plate. The reader's estimates are subjective and were not measured. Headings given by the screening and not checked: v0021 « N° 179, Vienna 27 Dec 1797 », v0039-v0042 « 3 Jan 1798 », v0093 « N° 190, 3 Feb 1798 », v0277-v0278 « N° 229, 16 May 1798 », v0484 « N° 282 », v0497 « Weenen den 23 November 179? ». These numbers do not belong to the numbering of the dispatches N° 23-34 of the same minister, and **sender, recipient and series of these pages are not established**: the code matches (coverage 0.44 to 0.59), which is all that is known. v0310 is not tied to N° 31 and may begin another piece; v0311 and v0497 are in the same hand and layout.

Five other pages, by other senders, were decoded in the same way as a control and are **not** entered as documents: v0155-v0157 (Bourdeaux, Berlin, 20 Mar 1798) and v0520-v0521 (Blaauw, Paris, 4 Mar 1798). Coverage 0.025 to 0.065 (v0156: no group decoded): another code, nothing read. Their transcriptions and decodings are in `validation/src/chiffre-sans-clair/LOT-D/` and `validation/src/decodage-sans-clair/`.

The images are those of the Nationaal Archief, used for private study. No image and no crop is in this folder.

## The system

As described by the agent that built the table (`validation/src/table/NOTES-TABLE.md`, `validation/src/table-v2/NOTES-TABLE-v2.md`, `validation/src/table-v2/STRUCTURE.md`):

- a numerical code of numbers up to about 1 000, written in groups separated by dots; a **mark above the number** (none, bar `-`, two strokes `"`, ring `°`, cross `+`) selects one of five tables; the same number with another mark is another code (`214"` and `214-` are different), so a code in `key.tsv` is a number with its mark; the ring is not in the list of marks given to the transcribers: both transcription agents noted it independently, and it is kept as `°`;
- within a table the numbers rise by columns that follow the alphabet, each column covering the same slice of the alphabet (hence many homophones for short words), interleaved with ranges of short words, syllables and letters in no order; this is the table agent's description of what it saw in N° 29-34, a hypothesis and not a tested law;
- whole words, names and titles in one group (« Zaaken » = `77+ 108+`, « gouvernement », « zending »), syllables and letters for the rest; « de » is often not enciphered at all; no word division;
- padding (null) groups at the head and end of a dispatch; `259-` opens the text in four dispatches (29, 31, 34, 26);
- table v3 had 964 codes seen: 467 sure, 416 probable, 41 null, 40 without a value (`validation/src/table-v3/TABLE-VH-v3.tsv`); table v4, now `key.tsv`, has 1 419: 907 sure, 460 probable, 41 null, 11 without a value. With about 5 000 possible cells and 3 277 groups of learning and test material, a low coverage on a new dispatch was to be expected.

## Prior work, and what was not consulted

- The code was read at the time: the chancery clear copies of the dispatches are in the volume.
- This repository was searched on 8 December 2026 at `origin/main` 4c8f018a (file search of the catalogue, of the archive requests and of the sweeps; code search for « Haeften », « Haefften », « 2.01.08 », « 20108 », « inv. 241 », « Weenen », « Thugut »; pull requests and issues searched for « Haeften », « Vienna 1798 », « 2.01.08 241 » and « inv. 241 »). **No target, issue, pull request, catalogue line or lead concerns Van Haeften, Vienna 1798 or 2.01.08 inv. 241.** Van Haeften is named only in three places:
  - the catalogue entry of the Marteville letters of 1752, which cites **Van der Meer's paper on Van Haeften's coded letters of 1775-76** as a hit that is « another envoy »: this paper was **not consulted**;
  - `targets/dedem1788/NOTES.md` and its re-read log, which cite DECODE **R2132-R2134 (Van Haeften and Wasmuht, 1776)**, a solved record, and DECODE's remark that one codebook of four-digit groups served Kroll, Wasmuht, Schenck and Van Haeften (1776-85): **not consulted, not compared** with this code of 1798 (numbers up to about 1 000 with marks);
  - `targets/roell1809/turk_inv.txt`, an inventory of the papers of the Dutch legation in Turkey (an entry « Van Haeften, R. (1778-1784) » and letters to him as ambassador at Vienna), and `research/nationaal_archief/decode_dutch.json` (Staten-Generaal, 1.01.02, inv. 7235, letters of R. van Haeften to the greffier, 1772 and 1776), neither of which bears on this volume.
- Other targets of the same ministry's volumes, by the same contributor, exist: `targets/bourdeaux1799` (Berlin code, Oct 1796 to 1800), `targets/dedem1799`, `targets/bourdeaux1808`. The Berlin 1796-1800 table of the working notes, applied to N° 34 here, matched 5 of 374 groups as they stand (24 ignoring the marks): not this code. It is the only comparison made.
- **Not consulted**: Van der Meer on Van Haeften's code of 1775-76 (University of Amsterdam, staff pages); De Leeuw, *Cryptology and statecraft in the Dutch Republic* (thesis, University of Amsterdam, 2000), cited elsewhere in this repository for the Dutch black chamber; DECODE R2132-R2134; the rest of inv. 241 and the other volumes of 2.01.08. A table of this code, a description of its structure, or the clear copy of the eleven pages may be in any of these.

## How the table was obtained

1. Pre-registration PREREG-VH-1798 (10:57:55 GMT): the pieces, the split (learning N° 29-33, held out N° 34), the bars; the session had seen none of the pages, only a screening that gave their location, number and date.
2. Transcriptions (separate agents, ciphers blind, no table, no clear), frozen and timestamped: clear copy of N° 34 (11:00:10, hashed without being opened by the operating agent), cipher of N° 34 (11:01:23), clear copies of N° 29-33 (11:05:04), cipher of N° 29-33 (11:07:43).
3. Table v1: a separate agent aligned the cipher of N° 29-33 with their clear copies (it had nothing of N° 34): 763 codes seen (367 sure, 319 probable, 31 null, 46 unknown). Frozen 11:34:17.
4. Test 1 on N° 34 (below). Table v2 = v1 + N° 34, 859 codes (439 sure), frozen 11:58:06.
5. Tests 2 and 3 (below). Table v3 = v2 + N° 26 + the continuation of N° 26: 964 codes (467 sure, 416 probable, 41 null, 40 unknown). 105 new codes; 43 lines of v2 changed or reviewed (13 promoted to sure, 1 sure demoted, 4 values corrected; `validation/src/table-v3/CHANGEMENTS-v2-v3.tsv`). The cipher of the continuation of N° 26 had been transcribed twice, blind (two agents), and three disagreements (272, 328-, 970°) were arbitrated on the image alone by a third agent, in favour of the second reading; the original file is intact.
6. Test 4 on N° 23 (below).

Status rule used by the table agent: « sure » = a new code is sure only if its value is forced (a single word possible) between two sure neighbours that rest on at least two occurrences, or if it is repeated in different contexts; any arbitrary word division stays « probable ». Some promotions rest on one another (134° « andere » → 20 « reden » → 919 « wilde »: the only chain; to be redone if 134° is disputed).

`decryption_<piece>.txt` are the unedited output of `key.tsv` (`decode_key.py`), sure values only, `·` for a group without a sure value. For the 11 pages they are byte for byte the frozen decodings of `validation/src/decodage-sans-clair/`, except `decryption_v0041.txt`, `decryption_v0093.txt`, `decryption_v0310.txt` and `decryption_v0497.txt`, regenerated from the transcriptions corrected after plate 0812 (one header line added; see « Blind review plate 0812 »). For the dispatches the table was built on, a high share of valued groups measures the fit and is not a test.

## The pre-registered tests

All times are GMT, 8 December 2026, from RFC 3161 tokens of DigiCert kept in `validation/src/validation/` (`.tsq` requests, `.tsr` replies, `.sha256` manifests). In this folder the 19 tokens were re-read with `openssl ts -reply`: status granted, and the hash each one carries is that of its manifest or stamped file. The certificate chain was not verified. The manifests list their files with paths relative either to `validation/src/` or to `validation/src/validation/`; each verifies from one of the two (`shasum -a 256 -c`), except for three files that name a private path (see « Declared departures »).

| test | pre-registration | files frozen | result | table | piece held out |
|---|---|---|---|---|---|
| 1 | 10:57:55 | 11:00:10 to 11:07:43; table v1 11:34:17 | 11:34:18 | v1 | N° 34 |
| 2 | 11:58:29 (table v2 11:58:06) | 12:00:51 | 12:00:51 | v2 | N° 26 |
| 3 | 12:03:39 | 12:06:55 | 12:07:14 | v2 | « N° 27 » (= N° 26 continuation) |
| 4 | 13:57:26 | 14:17:51 (table v3, cipher and clear of N° 23) | 14:18:25 | v3 | N° 23 |
| 5 (decoding, no verdict) | 14:18:53 | 14:30:03 | none | v3 | eleven pages |

Replayed in this folder with the frozen scripts and files, from `validation/src/validation/`: the same figures for tests 1 to 4 (for test 3 with the original `CHIFFRE-N27.txt` that the test used; with the re-read file `CHIFFRE-N27-v2.txt`, the coverage is 0.4850 instead of 0.4800).

| test | groups | coverage | score or rate of runs | controls: 99th percentile | gap | bars fixed in advance | verdict by the bars |
|---|---|---|---|---|---|---|---|
| 1, N° 34, table v1 | 374 (see below) | 0.3583 | LCS score 0.9478 | 0.6255 (1 000 tables) | +0.3223 | coverage 0.50, score 0.85, gap 0.08 | INDETERMINATE (coverage missed) |
| 2, N° 26, table v2 | 110 | 0.3909 | LCS score 1.0000 | 1.0000 (1 000 tables) | 0.0000 | coverage 0.40, score 0.85, gap 0.08 | FAILED by the rule, **but not discriminating** |
| 3, « N° 27 », table v2 | 200 | 0.4800 | runs of 5+ letters found 7 of 23 = 0.3043 | 0.2500 (200 tables) | +0.0543 | coverage 0.40, rate 0.50, gap 0.25 (failure under 0.10) | FAILED, **wrong pairing** |
| 4, N° 23, table v3 | 218 | 0.4128 (90 groups) | runs of 5+ letters found 22 of 24 = 0.9167 | 0.3462 (200 tables; mean 0.1955) | +0.5705 | same as test 3 | **TABLE VALIDATED** |

What each shows, in plain words:

- **Test 1.** The table built on five dispatches decodes the sixth into letters that follow its clear copy far better than permuted tables do (0.9478 against 0.6255), but it covers only 0.358 of its groups, below the bar. Indeterminate. The script counted the words of the transcriber's end-of-line comments as groups (374 instead of 277, declared in PREREG-VH-2 before test 2); on the right count the coverage is 131 of 277 = 0.473, still under 0.50. This recount was made after the fact and is not a test; the frozen result is not changed.
- **Test 2.** A fragment of 119 decoded letters is almost always a subsequence of a 2 546-letter clear copy, whatever the table: even the permuted tables score 0.968 on average. The score cannot discriminate; the test says neither that the table is good nor that it is bad. The result was stamped in the same second (12:00:51) as the freeze of the files; the tokens do not show the order within that second, and the bars and the script had been stamped earlier (11:58:29). Post hoc, without a verdict, the decoded runs of this piece read as Dutch (« door welke », « in naam », « buiten », « en het besluit ») and 6 of the 9 runs of 5+ letters are found as they stand in the clear copy (`validation/src/validation/POSTHOC-N26.txt`).
- **Test 3.** A new measure (runs of five letters or more, found in the clear copy within one edit per five letters, 200 permuted tables) was written after test 2 for a cipher long against its clear. It failed (0.3043 against a q99 of 0.2500), but the cipher compared was that of views v0087-v0088, which the screening had labelled N° 27 and which is **the continuation of N° 26**: it was matched with the clear copy of another letter (Radstadt). The mismatch was found afterwards by the table agent building v3, which saw the groups align one for one with lines 51-69 of the clear of N° 26 (« Burger Blaauw », « Baron van Thugut », « gecyfferde brief van den 3de Jan »); post hoc, with the right pairing, v2 confirms 92 of its 97 sure values that appear there. The frozen verdict (FAILED) stands: it was a failure of the test, not a measurement of the table, and is kept as such.
- **Test 4.** The same measure as test 3, on a dispatch that entered neither v2 nor v3: 22 of 24 runs of five letters or more are found in the clear copy, against 0.3462 for the 99th percentile of the permuted tables. Coverage 0.4128, that is **three thousandths above the bar of 0.40**. This is the only passed test and it is **the fourth**: the bars and the measure were changed after tests 1 to 3 (coverage 0.50 → 0.40 after test 1; a new measure after test 2), no allowance was made for the number of tests, and the measure is lenient (one edit per five letters; 200 controls, so that the « 99th percentile » is the 198th of 200 sorted values). The leaf of N° 23 on v0035 (left) has no heading: its attachment to N° 23 is deduced from position and hand, and the agreement with the clear copy confirms it afterwards.

What the validated test shows: v3's sure values decode a held-out dispatch, on the 41 % of its groups they cover, into runs of letters that are in its clear copy. It tests the table as a whole on the groups it covers; it does not check any single value, and 59 % of the groups of N° 23 had no sure value. **Table v3 is the frozen table. Of the 99 distinct sure values of v2 that reappear in N° 26 and its continuation, 94 were confirmed (2 strained, 1 contradicted, 2 not seen in clear); the 16 sure values v3 adds and the 13 it promotes are untested**, and so are all probable values.

### Eleven pages without a clear copy (test 5, decoding without a verdict)

Rule fixed in advance (PREREG-VH-5-DECODAGE): a page is « decoded in part » only if the share of groups with a sure value is at least 0.40, otherwise « not read: other code or transcription to redo », with no reading; « read » only above 95 %, not expected. Procedure: one Sonnet agent per lot transcribes the cipher blind (frozen 14:30:03), one decoding by script, an independent Sonnet reader sees only the decoded strings. The eleven pages of lots A to C reach 0.44 to 0.59 and are decoded in part; the five pages of lot D (other senders) reach 0.03 to 0.07 and are not.

The reader proposes Dutch for stretches of each page, with holes (`reading_<page>.md`; English word-for-word glosses in `translation_<page>.md`). By its own estimate, 20 to 50 % of each page is readable with confidence and 40 to 65 % is not; no page is read. The clearest, in the reader's words: v0311 (« zijn systema van neutraliteit », « gouvernement van Frankrijk », « pruissische »), v0277 (« in het geval dat koning [van] pruissen niet »), v0484 (« [...] deze gelegenheid te kennen dat de keizer niet [...] »). The common thread of the lot is Prussia, neutrality, the emperor, France, the republic. **Any identification of an event** (the reader itself named some, flagged « hist. ») **is history and not text, and is left out of the reading files.** Doubtful places listed by the reader: « hu g ut » (v0093), « waren hof » and « ven » (v0310), a line duplicated by the transcriber (v0041 L05).

In terms of the schema these pages are `decoded, not read`: holes in most sentences. If the maintainer prefers `read in part`, a person's `reading_review` would be needed; none is entered here.

## Blind review plate 0812 (8 Dec 2026)

After this folder was filed, a Claude Fable 5.2 agent re-transcribed the cipher of the eleven pages from the images (8 Dec 2026; its files are not included) and listed 23 places where its reading differs from the frozen transcriptions or where it doubts a sign. The contested signs were then put to **one person** (the contributor) on a blind plate. The files are in `validation/src/planche-0812/`, in French as written (see « Files of the plate » below for what was withheld).

**Selection rule, written and timestamped before the plate was built** (`REGLE-SELECTION.md`, manifest `REGLE-SELECTION.sha256`, RFC 3161 token of DigiCert `REGLE-SELECTION.sha256.digicert.tsr`, request `.tsq`; re-read with `openssl ts -reply`: status granted, **8 Dec 2026 14:59:35 GMT**, the hash it carries is that of the manifest; chain not verified). A target is one sign (a digit, or the mark above a number) on which our transcription and Fable's differ, or on which both agree but Fable flags it doubtful and its reading changes the decoded value. Result: **15 targets**, 7 digits (4 or 7) and 8 marks; 10 of them change the decoding, 5 do not. The rule also fixed in advance what each answer does (below), that « other / none » and « ? » leave the sign doubtful, the treatment of failed controls, and **one plate only** on these positions.

**Presentation.** One sign per question, boxed, with its line (neighbours visible) and the group enlarged; no value, word or hypothesis on the page. The options are shapes (2 or 3), each shown by two examples cut from the same view, from groups with a sure value that both transcriptions read alike; plus « other / none » and « ? ». Order of the questions and of the options drawn at random (the seed is in the key); our transcription spread over the option places; the controls never first and never consecutive.

**Commitment to the key.** The answer key (which option number is which shape, which option is our transcription, and the expected answers of the controls) and the page as served were hashed after the build and **before any answer**: `ENGAGEMENT-CLE.sha256`, token `ENGAGEMENT-CLE.sha256.digicert.tsr`, status granted, **8 Dec 2026 15:00:17 GMT**.

**Answers.** `REPONSES-BRICE-0812.txt`, the answers as pasted, received on the evening of 8 Dec 2026 (sha256 bcbf820effb748624e27ac53ab178aa2b854a923bc26ba20a217210ee9a307a3; not timestamped). The key was opened after the answers, and its hash checked against the commitment first. Tally: `DEPOUILLEMENT-0812.md` and `TRANSCRIPTION-CORRIGEE-0812/CORRECTIONS-0812.tsv` (manifest `DEPOUILLEMENT-0812.sha256`, not timestamped; it verifies).

**Hidden controls: 3 of 3.** K1 (v0311 L07 g2, second digit of `573`, expected 7), K2 (v0277 L04 g1, first digit of `424`, expected 4), K3 (v0277 L02 g9, mark of `830-`, expected bar): groups with a sure value in a decoded passage, read alike by both transcriptions. All three answered as expected, so by the rule every answer is used.

**15 targets: 3 confirm our transcription, 12 go to Fable's form, none « other », none « ? ».**

Confirmed: v0093 L03 g3 `961"` (two strokes); v0021 L02 g9 `979` (no mark: Fable's « pale ring possible », `979°` = {ende}, is not taken); v0093 L01 g11 `373-` (second digit 7: « aan », sure; the `?` is removed).

Corrected (the transcription files carry the change in a header line; the frozen files in `validation/src/chiffre-sans-clair/` are unchanged):

| target | page, line, group | sign | before → after | effect on the decoding (`key.tsv` v3) |
|---|---|---|---|---|
| M5 | v0497 L06 g6 | mark | `358` → `358-` | « geworden » (sure); `358` is not in the table |
| M6 | v0497 L07 g5 | mark | `960` → `960°` | none (neither in the table) |
| D5 | v0021 L01 g9 | 1st digit | `470-?` → `770-?` | none (neither in the table); the group stays doubtful |
| M3 | v0310 L01 g11 | mark | `230` → `230-` | « om » (sure); `230` is not in the table |
| M2 | v0310 L01 g7 | mark | `835` → `835-` | « zijn » (sure) replaces « waren » (sure): no gain |
| D7 | v0278 L07 g13 | 3rd digit | `834-` → `837-` | none (neither in the table) |
| M1 | v0310 L01 g5 | mark | `812` → `812"` | {pre}, probable: no sure value either way |
| D1 | v0041 L05 g10 | 3rd digit | `684°` → `687°` | « deel » (sure), after « voor » (sure): « voor deel »; whether it is one word (« voordeel ») is not checked |
| D3 | v0093 L06 g1 | 1st digit | `438"` → `738"` | « is » (sure); `438"` is not in the table |
| D2 | v0042 L02 g11 | 3rd digit | `334"?` → `337"` | {opzigt} replaces {op een}, both probable: no sure value either way |
| D6 | v0278 L07 g1 | 2nd digit | `748?°` → `778°` | none (neither in the table) |
| M4 | v0310 L06 g4 | mark | `600` → `600-` | none (neither in the table) |

By the rule fixed in advance, a word becomes sure only if the code the answer gives has a sure value in v3 and the rest of the word is already sure; **no value of `key.tsv` is changed and no measure is redone** (the tests above stand as stamped). Four groups gain a sure value (geworden, om, is, deel), one sure value is replaced (zijn for waren), two probable ones stay probable ({pre}, {opzigt}).

**Files changed.** `transcription_v0021.txt`, `_v0041`, `_v0042`, `_v0093`, `_v0278`, `_v0310`, `_v0497` (the signs above; a header line lists them); `decryption_v0041.txt`, `_v0093`, `_v0310`, `_v0497` regenerated with `decode_key.py` (the other three pages decode as before); a closing note in `reading_v0041.md`, `_v0093`, `_v0310`, `_v0497` (the reader's text above it is unchanged: it was made on the decoding before the plate). `key.tsv` and everything in `validation/src/` outside `planche-0812/` are unchanged.

**`fraction_read`.** `decode_key.py` over the eleven corrected transcriptions: **630 of 1 213 groups** with a sure value of `key.tsv`, **0.519** (was 626, 0.516): one more on each of v0041, v0093, v0310 and v0497. Over the twenty transcription files: 2 027 of 3 277 (`tokens_open` 1 250, was 1 254). This is still a share of groups given a value, not of text read: no page is read, and nothing comes near the 95 % rule.

**Files of the plate.** `REGLE-SELECTION.sha256` also lists the private specification of the plate (positions of the crops and of the examples) and the three scripts that segmented the images and built the plate; `ENGAGEMENT-CLE.sha256` also lists the page as served. These are **not included**: the page carries crops of the Nationaal Archief images, and the specification and scripts name private paths. Their lines fail `shasum -a 256 -c`; the other lines verify. `CLE-PRIVEE.json` (« private » meaning withheld from the person until the answers) named the absolute private path of the page (field `html`) and the image file of each question (field `image`): these were replaced by the file name of the page and by « v0497 (Nationaal Archief image, not included) » and the like; nothing else was changed. It therefore no longer matches its hash in `ENGAGEMENT-CLE.sha256`: b48f93dc6e6035da8dbcefed21c5dcb95fd9d7f07f818a4af135329c9a49a763 as committed and stamped, d6d0ead38d911d68e9acf89748d90fc20d22364e7d7f60266aebbe3a35dde0d8 as given here. No image and no crop is in this folder.

**Limits.** One person, and that person is the contributor, not an independent reader. 15 signs only, chosen because they were contested: the other signs of the eleven pages are not checked by a person, and that the frozen transcription was wrong on 12 of the 15 suggests it holds more errors elsewhere. The person judged shapes only, not the Dutch, the word division or the pages. One plate only on these positions (rule 5 of the plate). No page is read: `outcome.class` stays « not read » and no `reading_review` is entered (a check of 15 signs is not a review of a reading).

## What is not claimed

- No priority and no break: the code was read in 1798.
- No page is read. The dispatches carry their clear copy, transcribed here as `cleartext_`, and are recorded as « decoded, not read » with it as `contemporary`; the eleven pages are decoded in part.
- The table is partial. v3 and v4 each passed one test as a whole (N° 23; N° 228, not fully blind); no single value is checked by a person; probable values are unchecked.
- The eleven pages are parts of dispatches of Van Haeften whose clear copy is in the volume (« The missing pairs »); that was not known on 8 December.
- `outcome.validation` is not filled and « statistical test » is not listed under verification: the held-out tests are the contributor's own measure, not `docs/_validate.py`.
- Berlin (v0155-v0157) and Paris (v0520-v0521): another code; nothing read.

## Declared departures and limits

- Four tests, bars and measure changed in between, one passed (the fourth); see above. The tests were run with the contributor's own kit, not with `tools/holdout`, and no freeze was posted to the registry issue before the runs.
- The result of test 2 and the freeze of its files carry the same second.
- Test 1's script counted comment words as groups (374 instead of 277); declared in PREREG-VH-2; the frozen result is not changed.
- Test 3 paired a cipher with the clear of another letter; the cipher was labelled by a screening; found afterwards.
- The notes of the cipher transcriber of N° 34 announce 277 groups and the script counted 374: the 97 extra are words of end-of-line comments (cause given in PREREG-VH-2; the working summary, not included, had first put it down to a counting slip in the notes). The notes of N° 26 announce 109 groups, the frozen file holds 110. The files are unchanged.
- The measure of tests 3 and 4 was set up before opening the piece of test 3, by trying it on N° 26 (already measured) and on N° 34 (in sample): rates 0.89 over 9 runs with a control q99 of 0.54, and 0.95 over 22 runs with 0.17 (PREREG-VH-3). The bars were not set on these values beyond that remark.
- The clear copies of N° 26 (v0086) and of the real N° 27 (v0092) were fetched by hand on 8 December from the archive's public image service, one request each, answer 200; the exact time is not recorded in the working files; the clear copies were not opened by the operating agent before the measure they served.
- One agent saw by inadvertence the left page of v0091 (cipher of another letter) when transcribing the clear copy of N° 27; it was not used.
- The reader of the eleven pages saw only decoded strings but nonetheless named historical episodes; these are not reproduced in the reading files.
- Transcriptions of the cipher of the eleven pages were not re-read by a second agent before filing; 4/7, 2/7 and 0/8 distinctions are the transcribers' own. After filing, a Claude Fable 5.2 agent re-transcribed them from the images, and 15 contested signs were put to one person on a blind plate (« Blind review plate 0812 »); every other sign is as the transcribers left it.
- The model of each sub-agent is not recorded in the working files; the statement « Fable 5.2 and sub-agents, then Sonnet 5.5 » is the operator's.
- **Files changed or kept as they were.** `validation/src/` holds the working files, in French, unchanged byte for byte, laid out so that the paths of the manifests resolve, **with three exceptions**: line 3 of each of `table/NOTES-TABLE.md`, `table-v2/NOTES-TABLE-v2.md` and `table-v3/NOTES-TABLE-v3.md` named a private scratch folder, and that path was replaced by « [private scratch folder, path withheld] ». These three files therefore no longer match their hashes in `GEL-TABLE-VH.sha256`, `GEL-TABLE-VH-v2.sha256` and `GEL-V3-N23.sha256` (sha256 as stamped, then as given here: `table/NOTES-TABLE.md` b9f937ae081628d424f7593202bb2fce50360c6675b610d446aeca48bf0badd0, then 914422a930b75169aaac62145a18eee7b9dc0253af19d2e1dc89992540063e95; `table-v2/NOTES-TABLE-v2.md` 5fd5ad036a30834f49bb1c93c2e493cf2790ece131721d4b0cf8d632268e473b, then bd5c4d3574592b4e15ea62c04e3b9ea761f8736f0286d290297ff10c84d297e5; `table-v3/NOTES-TABLE-v3.md` 0461ee58ce723a6c31bbf246b894bf06f7ca18b251171a751579ef0019ce0043, then fc1f08b593600ab72a01863db4a8e1c198c8090c2ffe6df3bbf9692df270f409); every other file of these manifests verifies. The pre-registrations PREREG-VH-4 and PREREG-VH-5-DECODAGE name the contributor by his given name; they are stamped and are left unchanged. The summary file of the working folder (`BILAN.md`, in French) and a folder of image-segmentation scripts that name a private path are not included.

## Transcription doubts

- Groups with a 4 / 7 shape, 0 / 8 and 1 / 7 ambiguity - read: as in the transcription files, doubtful ones marked `?`; checked: enlarged crops by the transcriber (no image kept), no second reading by a person; the notes of each transcription (`NOTES-*.md` in `validation/src/`) list them (v0021 g9 `470-?` or 710; v0093 L01 g11 `373-?`; v0278 L07 g1 `748?°`; v0277 L08 g1 `678`; v0042 L02 g11 `334"?`). Plate 0812 settled four of them by one person's blind answer: v0021 L01 g9 first digit 7 (`770-?`, the group stays doubtful), v0093 L01 g11 `373-` (confirmed), v0278 L07 g1 `778°`, v0042 L02 g11 `337"`; v0277 L08 g1 was not a target.
- N° 26 continuation, six groups with a 7 of high hook confusable with a 4 (378, 776, 76, 782, 737, 747) - read: as the second reading; checked: second blind transcription, three disagreements arbitrated on the image alone.
- v0311 L07, three groups struck out by a heavy stroke of ink (265? 195-? 210?) - read: kept in the file with their doubtful marks and counted by the decoder (they are not excluded); checked: image only, by the transcriber, who notes the digits and marks as unsure.
- Mark of the leaf N° 23 on v0035 (no heading) - read: attached to N° 23; checked: position, hand, agreement with the clear copy.
- v0277 L09 g8 - read: `159`, no mark; checked: on the image in the maintainer review of PR #3401 (AI agent, 23 Dec 2026), a bar is visible, so `159-` = « den » (sure): « voor han den », as in the clear copy (« voor handen »). The transcription file is not changed here because its hash is in two manifests; with the correction the eleven pages would give 934 of 1 213 groups.
- 15 contested signs of the eleven pages (7 digits, 8 marks) checked blind by one person on plate 0812: 3 confirmed, 12 corrected (see « Blind review plate 0812 »). No other doubt of the transcribers was checked by a person.

## Remaining gaps

- Most of the repertoire: about 5 000 possible cells, 1 419 seen, 907 sure - blocker: no-key-material; every ciphered page of the volume known to be in this code is now used or held out.
- The values of table v4 one by one - blocker: not-attempted; no person checked them.
- Cipher transcriptions - blocker: illegible; one pass for the pages added on 23 December, 4/7 and 0/8 distinctions are the transcribers' own.
- Van der Meer (code of Van Haeften 1775-76), De Leeuw 2000, comparison with DECODE R2132 and R2134 - blocker: not-attempted.
- The other envoys in this volume (Berlin, Paris use another code) - blocker: not-attempted.

## Possible next steps

- Check the transcriptions against the images (a person), beginning with the eleven pages (beyond the 15 signs of plate 0812: 12 of those 15 were wrong in the frozen transcription, so more errors are likely) and the cipher of the continuation of N° 26.
- Read Van der Meer's study and DECODE R2132-R2134; compare the structure (marks, five tables) with the code of 1776.
- Re-run the test of v3 on a second dispatch with the bars fixed once and for all, through `tools/holdout` with a freeze posted to the registry issue.

## Files

- `key.tsv`: table v4 (code with its mark, value, status, occurrences, evidence); v3 is `validation/src/table-v3/TABLE-VH-v3.tsv`. `decode_key.py key.tsv transcription_X.txt` gives `decryption_X.txt` without its header lines.
- `transcription_<piece>.txt`, `decryption_<piece>.txt` for n23, n26, n26b, n29 to n34 and the eleven pages; `cleartext_<piece>.txt` for n23, n26, n29 to n34: the chancery clear copies as transcribed (spelling of the copy, line for line); `reading_<page>.md`, `translation_<page>.md` for the eleven pages. The remarks of the transcribers, after #, are in French as written; the headers are in English.
- `validation/src/`: the working files, **in French, unchanged except as said above**, laid out as they were (`chiffre/`, `chiffre-ecart/`, `clairs/`, `table/` v1, `table-v2/`, `table-v3/`, `chiffre-n23/`, `chiffre-n26/`, `chiffre-n27/`, `chiffre-n27-relecture/`, `clairs-n23/`, `clairs-n26/`, `clairs-n27/`, `chiffre-sans-clair/` (lots A to D), `decodage-sans-clair/`, `lecture-sans-clair/`, `planche-0812/` (blind review plate 0812: rule, key commitment, answers, key, tally and corrections; see that section), and `validation/` with the pre-registrations PREREG-VH-1798, -2, -3, -4, -5-DECODAGE, the scripts `mesure_vh.py`, `mesure_vh2.py`, `mesure_vh3.py`, `decode_v3.py`, the results `RESULTAT-VH-*.txt`, `COUVERTURE-SANS-CLAIR.txt`, `POSTHOC-N26.txt`, and the manifests, timestamp requests and replies). The scripts read their files by relative paths: run them from `validation/src/validation/` for the measures, e.g.
  `python3 mesure_vh3.py ../table-v3/TABLE-VH-v3.tsv ../chiffre-n23/CHIFFRE-N23.txt ../clairs-n23/CLAIR-N23.txt` (test 4), `python3 mesure_vh.py ../table/TABLE-VH.tsv ../chiffre-ecart/CHIFFRE-N34.txt ../clairs/ECART/CLAIR-N34.txt` (test 1), `python3 mesure_vh2.py ../table-v2/TABLE-VH-v2.tsv ../chiffre-n26/CHIFFRE-N26.txt ../clairs-n26/CLAIR-N26-complet.txt` (test 2), `python3 mesure_vh3.py ../table-v2/TABLE-VH-v2.tsv ../chiffre-n27/CHIFFRE-N27.txt ../clairs-n27/CLAIR-N27-complet.txt` (test 3). `decode_v3.py` is meant to be run from `validation/src/` (it reads `table-v3/...` and `chiffre-sans-clair/LOT-*/`).
