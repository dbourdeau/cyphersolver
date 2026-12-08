# R. van Haeften (Vienna) to the Batavian foreign ministry, 1797-1798: numerical code with five mark-selected tables (Nationaal Archief, 2.01.08 inv. 241)

Status: in progress (key partial: 467 sure values of about 5 000 possible cells; the table passed one pre-registered test on a held-out dispatch, after three tests that did not; eleven pages with no clear copy are **decoded in part**, none of them read by the 95 % rule). Next step: a person checking the transcriptions against the images, the search for the chancery clear copies of the eleven pages elsewhere in the volume (v0498 faces v0497), and a look at Van der Meer's study of Van Haeften's code of 1775-76.

**No claim of priority is made, and nothing is read.** The dispatches N° 23, 26 and 29 to 34 have their chancery clear copy in the same volume: that is where the table comes from. What this folder adds is a partial table rebuilt by alignment, its record of four pre-registered tests (one passed), and the partial decoding of eleven further pages. Everything here was made by AI agents on 8 December 2026 (Claude Fable 5.2 and sub-agents, then Claude Sonnet 5.5) and **nothing was checked by a person**.

## Maintainer review (8 Dec 2026, round 24)

- The 19 RFC 3161 tokens were re-read (status granted, times as stated; chain not verified); test 4 was replayed with the frozen script and files and gives the stamped figures (coverage 0.4128, runs 22/24, control q99 0.3462); the counts of `key.tsv` and the eleven-page share (626 of 1 213 groups) were re-measured with `decode_key.py`. inv. 241 is not in the local DECODE list (`research/nationaal_archief/decode_dutch.json`).
- Accepted as filed: `outcome.class` « not read », method « key recovered based on adjacent plaintext » (as for `bourdeaux1799` and `bourdeaux1808`), `first_break` false, credit `new cipher` (no solution claimed), no `outcome.validation` (own kit, fourth test, bars changed in between).
- Changed: `fraction_read` re-based on the eleven pages without a clear copy (0.516, groups with a sure value), as in the review of `bonnac1753`; the contributor's 0.617 counted the dispatches the table was fitted on.
- Status stays « in progress »: Van der Meer, De Leeuw 2000, DECODE R2132-R2134, the rest of inv. 241 and the clear copy on v0498 are untried, not blocked from outside.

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

The ninth piece, `n26b`, is the cipher of views v0087-v0088, which a screening of the volume had labelled « N° 27 ». It is the continuation of the cipher of N° 26: its groups align one for one with lines 51 to 69 of the clear copy of N° 26 (see « The pre-registered tests »). The clear copy of the real N° 27 (Radstadt, Regensburg; views v0091-v0092) is in `validation/src/clairs-n27/`; its cipher was not found.

Eleven pages for which no clear copy was opened (`transcription_v....txt`, `decryption_v....txt`, `reading_v....md`, `translation_v....md`):

| page | groups | groups with a sure value (v3) | share | reader's estimate: sure / probable / unread, % |
|---|---|---|---|---|
| v0021 | 83 | 45 | 0.542 | 30 / 10 / 60 |
| v0039 | 75 | 38 | 0.507 | 20 / 15 / 65 |
| v0041 | 117 | 55 | 0.470 | 25 / 10 / 65 |
| v0042 | 117 | 56 | 0.479 | 25 / 10 / 65 |
| v0093 | 91 | 51 | 0.560 | 40 / 10 / 50 |
| v0277 | 167 | 99 | 0.593 | 45 / 15 / 40 |
| v0278 | 83 | 45 | 0.542 | 25 / 10 / 65 |
| v0484 | 105 | 48 | 0.457 | 35 / 10 / 55 |
| v0310 | 170 | 86 | 0.506 | 40 / 10 / 50 |
| v0311 | 99 | 56 | 0.566 | 50 / 10 / 40 |
| v0497 | 106 | 47 | 0.443 | 30 / 10 / 60 |

The reader's estimates are subjective and were not measured. Headings given by the screening and not checked: v0021 « N° 179, Vienna 27 Dec 1797 », v0039-v0042 « 3 Jan 1798 », v0093 « N° 190, 3 Feb 1798 », v0277-v0278 « N° 229, 16 May 1798 », v0484 « N° 282 », v0497 « Weenen den 23 November 179? ». These numbers do not belong to the numbering of the dispatches N° 23-34 of the same minister, and **sender, recipient and series of these pages are not established**: the code matches (coverage 0.44 to 0.59), which is all that is known. v0310 is not tied to N° 31 and may begin another piece; v0311 and v0497 are in the same hand and layout.

Five other pages, by other senders, were decoded in the same way as a control and are **not** entered as documents: v0155-v0157 (Bourdeaux, Berlin, 20 Mar 1798) and v0520-v0521 (Blaauw, Paris, 4 Mar 1798). Coverage 0.025 to 0.065 (v0156: no group decoded): another code, nothing read. Their transcriptions and decodings are in `validation/src/chiffre-sans-clair/LOT-D/` and `validation/src/decodage-sans-clair/`.

The images are those of the Nationaal Archief, used for private study. No image and no crop is in this folder.

## The system

As described by the agent that built the table (`validation/src/table/NOTES-TABLE.md`, `validation/src/table-v2/NOTES-TABLE-v2.md`, `validation/src/table-v2/STRUCTURE.md`):

- a numerical code of numbers up to about 1 000, written in groups separated by dots; a **mark above the number** (none, bar `-`, two strokes `"`, ring `°`, cross `+`) selects one of five tables; the same number with another mark is another code (`214"` and `214-` are different), so a code in `key.tsv` is a number with its mark; the ring is not in the list of marks given to the transcribers: both transcription agents noted it independently, and it is kept as `°`;
- within a table the numbers rise by columns that follow the alphabet, each column covering the same slice of the alphabet (hence many homophones for short words), interleaved with ranges of short words, syllables and letters in no order; this is the table agent's description of what it saw in N° 29-34, a hypothesis and not a tested law;
- whole words, names and titles in one group (« Zaaken » = `77+ 108+`, « gouvernement », « zending »), syllables and letters for the rest; « de » is often not enciphered at all; no word division;
- padding (null) groups at the head and end of a dispatch; `259-` opens the text in four dispatches (29, 31, 34, 26);
- the table has 964 codes seen: 467 sure, 416 probable, 41 null, 40 without a value (`key.tsv`). With about 5 000 possible cells and 3 277 groups of learning and test material, a low coverage on a new dispatch was to be expected.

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

`decryption_<piece>.txt` are the unedited output of `key.tsv` (`decode_key.py`), sure values only, `·` for a group without a sure value. For the 11 pages they are byte for byte the frozen decodings of `validation/src/decodage-sans-clair/`. For the dispatches the table was built on, a high share of valued groups measures the fit and is not a test.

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

## What is not claimed

- No priority and no break: the code was read in 1798.
- No page is read. The dispatches carry their clear copy, transcribed here as `cleartext_`, and are recorded as « decoded, not read » with it as `contemporary`; the eleven pages are decoded in part.
- The table is partial and only v3 as a whole passed a test; no single value is checked; probable values are unchecked.
- Sender, recipient and series of the eleven pages are not established.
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
- Transcriptions of the cipher of the eleven pages were not re-read by a second agent; 4/7, 2/7 and 0/8 distinctions are the transcribers' own.
- The model of each sub-agent is not recorded in the working files; the statement « Fable 5.2 and sub-agents, then Sonnet 5.5 » is the operator's.
- **Files changed or kept as they were.** `validation/src/` holds the working files, in French, unchanged byte for byte, laid out so that the paths of the manifests resolve, **with three exceptions**: line 3 of each of `table/NOTES-TABLE.md`, `table-v2/NOTES-TABLE-v2.md` and `table-v3/NOTES-TABLE-v3.md` named a private scratch folder, and that path was replaced by « [private scratch folder, path withheld] ». These three files therefore no longer match their hashes in `GEL-TABLE-VH.sha256`, `GEL-TABLE-VH-v2.sha256` and `GEL-V3-N23.sha256` (sha256 as stamped, then as given here: `table/NOTES-TABLE.md` b9f937ae081628d424f7593202bb2fce50360c6675b610d446aeca48bf0badd0, then 914422a930b75169aaac62145a18eee7b9dc0253af19d2e1dc89992540063e95; `table-v2/NOTES-TABLE-v2.md` 5fd5ad036a30834f49bb1c93c2e493cf2790ece131721d4b0cf8d632268e473b, then bd5c4d3574592b4e15ea62c04e3b9ea761f8736f0286d290297ff10c84d297e5; `table-v3/NOTES-TABLE-v3.md` 0461ee58ce723a6c31bbf246b894bf06f7ca18b251171a751579ef0019ce0043, then fc1f08b593600ab72a01863db4a8e1c198c8090c2ffe6df3bbf9692df270f409); every other file of these manifests verifies. The pre-registrations PREREG-VH-4 and PREREG-VH-5-DECODAGE name the contributor by his given name; they are stamped and are left unchanged. The summary file of the working folder (`BILAN.md`, in French) and a folder of image-segmentation scripts that name a private path are not included.

## Transcription doubts

- Groups with a 4 / 7 shape, 0 / 8 and 1 / 7 ambiguity - read: as in the transcription files, doubtful ones marked `?`; checked: enlarged crops by the transcriber (no image kept), no second reading by a person; the notes of each transcription (`NOTES-*.md` in `validation/src/`) list them (v0021 g9 `470-?` or 710; v0093 L01 g11 `373-?`; v0278 L07 g1 `748?°`; v0277 L08 g1 `678`; v0042 L02 g11 `334"?`).
- N° 26 continuation, six groups with a 7 of high hook confusable with a 4 (378, 776, 76, 782, 737, 747) - read: as the second reading; checked: second blind transcription, three disagreements arbitrated on the image alone.
- v0311 L07, three groups struck out by a heavy stroke of ink (265? 195-? 210?) - read: kept in the file with their doubtful marks and counted by the decoder (they are not excluded); checked: image only, by the transcriber, who notes the digits and marks as unsure.
- Mark of the leaf N° 23 on v0035 (no heading) - read: attached to N° 23; checked: position, hand, agreement with the clear copy.
- No doubt of the transcribers was checked by a person.

## Remaining gaps

- Most of the repertoire: about 5 000 possible cells, 964 seen, 467 sure - blocker: no-key-material; more ciphered dispatches with a clear copy are needed, and 416 codes are probable only.
- The eleven pages without a clear copy - blocker: open-codes; 0.44 to 0.59 of their groups have a sure value, none is read.
- Cipher transcriptions of the eleven pages - blocker: illegible; no second transcriber, no check by a person; 4/7 and 0/8 distinctions are the transcribers' own.
- Sender, recipient and series of the eleven pages - blocker: not-attempted; the numbers N° 179, 190, 229, 282 are not those of N° 23-34.
- Van der Meer (code of Van Haeften 1775-76), De Leeuw 2000, DECODE R2132-R2134 - blocker: not-attempted; a table or a description of the code may be there.
- The rest of inv. 241 and the other envoys (Berlin, Paris use another code) - blocker: not-attempted.

## Escalation

- [ ] siblings: only the views listed were opened; the rest of inv. 241 (where the clear copies of the eleven pages may be, v0498 facing v0497 first) and the other volumes of 2.01.08 are not.
- [x] clear-pages: the chancery clear copies of N° 23, 26 and 29-34 in the volume were transcribed and used to build and test the table.
- [x] known-keys: the Berlin 1796-1800 table of `bourdeaux1799` applied to N° 34 (5 of 374 groups as they stand, 24 ignoring the marks): another code. The code of 1776 (DECODE R2132-R2134) not compared.
- [ ] print: Van der Meer on Van Haeften's code of 1775-76 and De Leeuw (2000) not consulted.
- [x] key-rebuild: table v1 from N° 29-33, v2 with N° 34, v3 with N° 26 and its continuation; one pre-registered test passed on N° 23.
- [ ] retry: re-decode the eleven pages once their clear copies or more dispatches with a clear copy extend the table; test v3 again through `tools/holdout` with a posted freeze.

## Possible next steps

- Check the transcriptions against the images (a person), beginning with the eleven pages and the cipher of the continuation of N° 26.
- Open v0498 (clear copy facing v0497) and look for the clear copies of the other ten pages in the volume; if found, they are new held-out pieces for v3.
- Read Van der Meer's study and DECODE R2132-R2134; compare the structure (marks, five tables) with the code of 1776.
- Re-run the test of v3 on a second dispatch with the bars fixed once and for all, through `tools/holdout` with a freeze posted to the registry issue.

## Files

- `key.tsv`: table v3 (code with its mark, value, status, occurrences, evidence), translated column for column from the frozen `validation/src/table-v3/TABLE-VH-v3.tsv`. `decode_key.py key.tsv transcription_X.txt` gives `decryption_X.txt` without its header lines.
- `transcription_<piece>.txt`, `decryption_<piece>.txt` for n23, n26, n26b, n29 to n34 and the eleven pages; `cleartext_<piece>.txt` for n23, n26, n29 to n34: the chancery clear copies as transcribed (spelling of the copy, line for line); `reading_<page>.md`, `translation_<page>.md` for the eleven pages. The remarks of the transcribers, after #, are in French as written; the headers are in English.
- `validation/src/`: the working files, **in French, unchanged except as said above**, laid out as they were (`chiffre/`, `chiffre-ecart/`, `clairs/`, `table/` v1, `table-v2/`, `table-v3/`, `chiffre-n23/`, `chiffre-n26/`, `chiffre-n27/`, `chiffre-n27-relecture/`, `clairs-n23/`, `clairs-n26/`, `clairs-n27/`, `chiffre-sans-clair/` (lots A to D), `decodage-sans-clair/`, `lecture-sans-clair/`, and `validation/` with the pre-registrations PREREG-VH-1798, -2, -3, -4, -5-DECODAGE, the scripts `mesure_vh.py`, `mesure_vh2.py`, `mesure_vh3.py`, `decode_v3.py`, the results `RESULTAT-VH-*.txt`, `COUVERTURE-SANS-CLAIR.txt`, `POSTHOC-N26.txt`, and the manifests, timestamp requests and replies). The scripts read their files by relative paths: run them from `validation/src/validation/` for the measures, e.g.
  `python3 mesure_vh3.py ../table-v3/TABLE-VH-v3.tsv ../chiffre-n23/CHIFFRE-N23.txt ../clairs-n23/CLAIR-N23.txt` (test 4), `python3 mesure_vh.py ../table/TABLE-VH.tsv ../chiffre-ecart/CHIFFRE-N34.txt ../clairs/ECART/CLAIR-N34.txt` (test 1), `python3 mesure_vh2.py ../table-v2/TABLE-VH-v2.tsv ../chiffre-n26/CHIFFRE-N26.txt ../clairs-n26/CLAIR-N26-complet.txt` (test 2), `python3 mesure_vh3.py ../table-v2/TABLE-VH-v2.tsv ../chiffre-n27/CHIFFRE-N27.txt ../clairs-n27/CLAIR-N27-complet.txt` (test 3). `decode_v3.py` is meant to be run from `validation/src/` (it reads `table-v3/...` and `chiffre-sans-clair/LOT-*/`).
