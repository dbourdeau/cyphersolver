# Bonnac to Saint-Contest, 1753: numerical code (Nationaal Archief, Fagel inv. 5177 and 5178)

Status: in progress. Key partial (about half of a repertoire of about 1 200 numbers); five dispatches (N° 59 to 63) carry a period
decipherment and are aligned with it; five more ciphered passages are **decoded in part**, none of them read by the
rule fixed in advance (95 %). **Three of these five, N° 43, 45 and 65, are already known in clear**: their period clear
letters were found on 23 December 2026 in the same register (next section). For N° 42 and 1 December none was found. The v1 table passed a
pre-registered test on two dispatches held out from its construction. Next step: a person checking the transcriptions
against the images, and a search for the period decipherments of N° 42 and 1 December in the other Fagel registers and
in the French foreign-affairs archives.

**No claim of priority is made.** The code was read at the time by the Dutch black chamber: the clear texts of
N° 59 to 63 used here are its product. What this folder adds is a partial table rebuilt by alignment, its test on
held-out dispatches, and the partial decoding of five passages. Everything here was made by AI agents on 8 December
2026 and **nothing was checked by a person**.

## Added 23 December 2026: three of the five passages are known in clear

This folder said that no period clear had been found for the five passages. That was true only of the views opened then. The register « Lettres de Mons. B. » runs from view 3 to about view 29 of inv. 5178, and we had opened only views 16-21 of it. The rest holds the clear letters of three passages:

| passage | clear letter, inv. 5178 | register's number | file |
|---|---|---|---|
| N° 43, 28 August | view 15, left to right | 12 | `cleartext_n43.txt` |
| N° 45, 4 September | view 15 right, 16 left | 13 | `cleartext_n45.txt` |
| N° 65, 25 December | view 23, left to right | 65 | `cleartext_n65.txt` |

**First test of table v2 on text it was not built on.** `key.tsv` and the cipher transcriptions are unchanged. N° 65 was named as the held-out piece on its number alone, before any neighbouring view was opened; rule and script were hashed before the letters were copied (local hashes, no third-party timestamp). Same measure and bars as test 1 (coverage 0.60, score 0.88, gap 0.08).

| passage | coverage | score | 99th percentile of 1 000 permuted tables | same decode against the other two letters | by the bars |
|---|---|---|---|---|---|
| N° 65 (main) | 0.860 | **0.942** | 0.562 | 0.623, 0.554 | passed |
| N° 45 | 0.892 | **0.939** | 0.459 | 0.547, 0.464 | passed |
| N° 43 | 0.833 | 0.952 | 0.846 | 0.904, 0.899 | passed, but proves little |

- N° 43 has only 66 groups, and the wrong letters score almost as high. Its pairing rests on reading the two side by side: the passage follows the letter word for word, from « l'avant dernier Article » to « substitués ».
- The score counts letters found in order. It is not a share of words read, and no passage reaches the 95 % rule by the table alone.
- Seen before the rule was written: the margins of views 9-15 and 22-29 (numbers, dates, cut line beginnings) and small sheets of views 1-15 and 22-47, too small to read. The published decodes existed; the operating agent had not opened the reading or translation files.
- The second copies of the clear letters give the same scores (0.944 for N° 65).

**New values.** The letters of N° 43 and 45 give a clear word for 21 codes that had no sure value: `key_additions_2026-12-23.tsv`. They are proposed, not tested: none of them stands in the passage of N° 65. They are not in `key.tsv`. No value was drawn from N° 65. The readings and translations of December were not changed.

**The readings against the letters, word for word (24 December 2026).** Rule hashed before the clear texts were opened. Of 416 words given without a mark, 20 are wrong (4.8 %, 95 % interval 3.1-7.3); of 39 marked `[?]`, 6 (15.4 %, 7.2-29.7). By letter, unmarked: N° 43 1 of 36, N° 45 7 of 221, N° 65 12 of 159. Main causes: values of the key (12 of the 20), then places where the cipher itself departs from the clear (6); for the marked words, words forced by the context (4 of 6). Three letters of one folder, clear and comparison by AI agents, nobody repeated it: not a general error rate. Table, list and limits: `comparison_2026-12-24/`.

Two groups were miscopied, as the images show: N° 45, view 122 left, end of line 2, 837 and not 83 (« zèle »); N° 65, view 332 right, line 2, 591 and not 691 (« vend »). Both were looked at again on 24 December 2026 and corrected in `transcription_n45.txt` and `transcription_n65.txt`; the two decryption files were made again with `decode_key.py`:

| piece | place | before | now | value | on the image |
|---|---|---|---|---|---|
| N° 45 | view 122 left, line 2, last group | 83 (*avoit*) | 837 | *ze* | 83 is plain; of the third figure only the long tail shows, at the fold: a 7, by its shape and by the clear « zèle » |
| N° 65 | view 332 right, line 2, 7th group | 691 (no value) | 591 | *vent* | plain, same shape as the 591 of the next line |

Count: N° 45 still 338 of 370 groups with a sure value (0.9135); N° 65 235 of 265 (0.8868), before 234 (0.8830). The tests, readings, translations and word counts above and below were made on the old copies and are unchanged; so are the frozen files in `validation/src/`. The clear letters were known when the two groups were corrected, so this is no new test. With the corrected files the script of 23 December gives 0.942 for N° 65 (coverage 0.864) and 0.944 for N° 45 (0.892). The look at the images was by an AI agent, not a person.

The 21 new values stay untested: we have no other ciphered dispatch of Bonnac with a clear text, apart from those the table was built on. Codes 374, 375 and 564 also stand in N° 42 or 1 December, where the words fit the sense.

**N° 42 and 1 December.** Neighbouring views opened: 88, 89, 91, 92, 120, 125, 126, 290, 291, 294, 295, 330, 331, 334, 335 of inv. 5178; blank or letters of other writers. In the register itself the margins go from 14 August (n° 11) to 28 August (n° 12) and from 29 November (N° 63) to 14 December (N° 64): no letter of 24 August or 1 December. Not opened for this purpose: views 48-87, 93-119, 127-289, 296-329, 336-338, and inv. 5177 outside views 52-65.

## Documents

Dutch interception copies of letters of Bonnac (« B. » in the registers), French ambassador at The Hague, to Saint-Contest.
Nationaal Archief, The Hague, 1.10.29 (Fagel family archive). The view numbers are those of the scans.

Inv. 5177, cipher copies (headings « B. à St C. »), bound in reverse order:

| piece | date (heading) | views | groups | file |
|---|---|---|---|---|
| N° 59 | 14 November 1753 | 61 right to 65 right | 1 826 | `transcription_n59.txt` |
| N° 60 | 15 November 1753 | 60 right, 61 left | 405 | `transcription_n60.txt` |
| N° 61 | 20 November 1753 | 58 right, 59 left and right | 809 (265 + 544) | `transcription_n61.txt` |
| annex sheet of N° 61 | (pencil note: « accompagnait N°. 61. de B. ») | 56 right (57 = second shot) | 170 | `transcription_n61_annex.txt` |
| N° 62 | 23 November 1753 | 54 right, 55 left | 496 | `transcription_n62.txt` |
| N° 63 | 29 November 1753 | 52 right, 53 left | 221 | `transcription_n63.txt` |

Inv. 5178, register of period clear texts (« Lettres de Mons. B. »):

- views 16 to 21: the clear texts of N° 59 to 63 (`cleartext_n59.txt` ... `cleartext_n63.txt`). The clear of N° 61
  includes an enclosure, « Memoire pour Monsieur le Controlleur General »; the annex sheet of inv. 5177 is the cipher
  of that enclosure (`cleartext_n61_annex.txt` is the same text set apart). The cipher of N° 63 covers only the
  second half of its clear text (from « La nouvelle de l'accommodement »).
- letters copied in clear with a passage left in cipher (for the clear letters of N° 43, 45 and 65, see the section above):

| passage | heading as read | views | groups | file |
|---|---|---|---|---|
| N° 43 | « N°. 43. / Dat: 28. Aout / 1753 » | 90 right | 66 | `transcription_n43.txt` |
| N° 43, second copy, another hand | « du 24 Aout 1753 / N 43 » (28 not excluded) | 122 right | 66 | `transcription_n43_copy2.txt` |
| N° 45 | « dat. 4 Sept. 1753. / N. 45. » | 121 right, 122 left | 370 | `transcription_n45.txt` |
| N° 42 | « le 24 Aout 1753. / N°. 42. » | 123 right, 124 left | 176 | `transcription_n42.txt` |
| 1 December (no number seen) | « Dat: 1. Decembre / 1753. », « Le Ch: de B: à St. Contest. » | 293 left (heading on 292 right) | 21 | `transcription_dec01.txt` |
| N° 65 | « N°. 65. / Dat: 25. Decembre / 1753 » | 332 right, 333 left | 265 | `transcription_n65.txt` |

The two copies of the passage of N° 43 were transcribed separately and agree group for group. The list of pieces
drawn up before the transcription gave 22 August for N° 42; the transcriber reads 24.

Only these views were opened on 8 December 2026 (more on 23 December, see above). The other Fagel registers were not examined.

The images are those of the Nationaal Archief, used for private study. No image and no crop is in this folder.

## The system

As described by the agent that built the table (`validation/src/table/NOTES-TABLE.md`,
`validation/src/table-v2/NOTES-TABLE-v2.md`):

- a numerical code, groups from 1 to 1200 separated by dots (commas in one hand), in no alphabetical order: the
  numbers stand for whole words and phrases, syllables, single letters and full stops;
- homophones: for instance « que » on 15, 54, 674; « de » on 133, 337, 718, 974; « à » on 31, 151, 325, 654; about 85
  values of the v1 table sit on two to seven codes;
- five codes for the full stop (50, 68, 198, 1070, 1084);
- no null inside the text was established, but padding groups stand at the head and at the end of the dispatches; 589
  is taken as a begin mark and 1037, probably, as an end mark. The "null" status in `key.tsv` records this
  convention; it is not a proof that the group has no sense;
- one code serves several endings (143 = é / er / r; 851 = roi / roit).

Of the 577 codes valued in the v1 table, about 313 are words or phrases, 208 syllables, 51 letters and 5 full stops.

Compared with the key of `targets/affry1757` (d'Affry at The Hague, 1757-58, a numerical nomenclator of about 1 200
groups): of the codes that have a value in both, 351 are common to the v1 sure values and 0 carry the same value
(395 and 0 with the v2 sure values). Same family of code, another table.

## Prior work, and what was not consulted

- The code was broken at the time by the Dutch black chamber. `targets/affry1757` cites De Leeuw, *Cryptology and
  statecraft in the Dutch Republic* (thesis, University of Amsterdam, 2000), for Pierre Lyonet having broken "two
  more French ones, belonging to Bonnac and D'Affry". **De Leeuw was not consulted directly here**; the statement is
  taken from that target's notes. The clear texts of inv. 5178 are period decipherments; the attribution of these
  particular sheets to Lyonet is not established in this folder.
- This repository was searched on 8 December 2026: no target for Bonnac, nothing for "Fagel 5178".
- **Not consulted**: De Leeuw's thesis and articles; the Correspondance politique, Hollande, at the Archives des
  Affaires étrangères, where the deciphered originals of these dispatches probably are; any edition of Bonnac's
  correspondence; any other literature on the Dutch black chamber. A table of this code, and the clear text of the
  five passages, may exist in any of these or in other Fagel registers.

## How the table was obtained

1. Cipher transcription. The cipher pages of inv. 5177 were transcribed by two AI agents (views 52-58, 1 152 groups,
   20 marked doubtful; views 59-65, 2 775 groups, 60 marked doubtful), in two passes each, before any clear text was
   opened. Frozen and timestamped at 06:32:13 GMT.
2. Period clear texts. The clear texts of N° 59, 60 and 62 were transcribed by one agent; those of N° 61 and 63 by
   another, and frozen (07:19:35 GMT) without being opened by the operating agent.
3. Table v1. A separate agent aligned the cipher of N° 59, 60 and 62 (2 727 groups) with their clear texts. It had
   neither the cipher nor the clear of N° 61 and 63. Result: 595 codes seen (183 of them once); 537 sure, 40
   probable, 16 null, 2 without a value.
4. Test of v1 on N° 63 and N° 61 (next section).
5. Table v2. After the test, N° 61, N° 63 and the annex sheet were opened and aligned in the same way: 689 codes
   seen; 603 sure (the 537 of v1, 60 new, 6 promoted from probable: 248, 267, 444, 487, 1061, 1088), 56 probable, 26
   null (10 new, seen only in the end padding of N° 61), 4 without a value (597, 701, 862, 1065). No sure value of v1
   was changed. Frozen at 08:40:01 GMT. `key.tsv` is this table, translated column for column.

Status rule used by the table agent: "sure" = at least two occurrences whose value is found in the period clear at
the expected place, **or** one occurrence wholly found between two neighbours that are themselves sure. The second
clause is an extension made by the agent; 37 of the 60 sure values added in v2 rest on one framed occurrence.

`decryption_n59.txt` ... `decryption_n63.txt` and `decryption_n61_annex.txt` are the unedited output of `key.tsv` on
the transcriptions (sure values only; a group without a sure value is shown as `[n]`, a null as `ø`). For the
dispatches the table was fitted on, a high share of valued groups measures the fit and is not a test:

| piece | groups | with a sure value, v2 | with a sure value, v1 |
|---|---|---|---|
| N° 59 (training) | 1 826 | 0.9693 | 0.9644 |
| N° 60 (training) | 405 | 0.9704 | 0.9704 |
| N° 62 (training) | 496 | 0.9577 | 0.9556 |
| N° 63 (held out from v1, used for v2) | 221 | 0.9502 | 0.8100 |
| N° 61 (held out from v1, used for v2) | 809 | 0.9333 | 0.8566 |
| annex of N° 61 (used for v2) | 170 | 0.9412 | 0.8706 |

(These shares count the full-stop codes as valued; the coverage of the test below does not, hence 0.8100 here against
0.7828 there for N° 63 under v1.)

## The pre-registered tests

All times are GMT, 8 December 2026, from RFC 3161 tokens of DigiCert kept in `validation/src/` (`.tsq` requests,
`.tsr` replies, `.sha256` manifests). In this folder the tokens were re-read with `openssl ts -reply`: status
granted, and the hash each one carries is that of the stamped file. The certificate chain was not verified.

### Test 1: table v1 on two held-out dispatches (`validation/src/validation/PREREG-BONNAC-1753.md`)

| step | time |
|---|---|
| cipher transcription frozen | 06:32:13 |
| pre-registration | 07:16:28 |
| held-out clear texts (N° 61, N° 63) frozen | 07:19:35 |
| table v1, script and test files frozen | 07:41:08 |
| result | 07:41:11 |

Measure (script `mesure_bonnac.py`): the cipher of the dispatch is decoded with the sure values only; decoded string
D and period clear C are reduced to the letters a-z (lower case, no accents, j = i, v = u); score = length of the
longest common subsequence of D and C, divided by the length of D; coverage = groups with a sure, non-empty value /
groups (the five full-stop codes carry no letter and are not counted: 532 codes). Controls: the same measure with
1 000 tables whose values are permuted at random among the codes (seed 1753); the 99th percentile of the controls is
reported. Bars fixed in advance: coverage at least 0.60, score at least 0.88, score above the 99th percentile of the
controls by at least 0.08 (a gap under 0.03 would have been a failure). One run per dispatch.

| dispatch | groups | letters D / C | coverage | score | controls: mean, 99th pct, max | gap | verdict by the bars |
|---|---|---|---|---|---|---|---|
| N° 63 (main) | 221 | 483 / 904 | 0.7828 | 0.9296 | 0.4905, 0.5266, 0.5391 | +0.4030 | table validated |
| N° 61 (secondary) | 809 | 2 098 / 3 047 | 0.8381 | 0.9547 | 0.4630, 0.4857, 0.4938 | +0.4690 | table validated |

Control on a training dispatch (N° 60, no evidential value): 0.9654.

Replayed in this folder with the frozen script and files: the same figures.

What the test shows: the v1 values, built on three dispatches, decode two other dispatches into strings that follow
their period clear texts far better than permuted tables do. It tests the table as a whole on the groups it covers;
it does not check any single value, and about one group in five of N° 63 had no sure value.

### Test 2: passages without a known period clear at the time (`validation/src/validation/PREREG-BONNAC-2.md`)

| step | time |
|---|---|
| pre-registration | 08:33:27 |
| table v2 frozen | 08:40:01 |
| blind transcriptions of the passages frozen | 08:43:00 |
| second transcription of the passages of N° 45 and N° 42 (5000 px) frozen | 08:54:04 |

Procedure: each passage transcribed blind (no table, no clear), frozen; decoded once with the frozen table, sure
values only, nothing corrected; the decoded string given to an independent model reader (Claude Opus 5.5) who saw
only the strings, neither the images nor the table, and marked each word as read as it stands, restored, or unread.
Rule fixed in advance: a passage is "read" only if at least 95 % of its groups have a value and the reading is
continuous over at least 300 characters. There is no period clear to compare with, so this is not a score against a
reference.

| passage | groups | sure value, v1 | sure value, v2 | reader: unmarked / marked / unread | result |
|---|---|---|---|---|---|
| N° 43, 28 Aug (and its second copy) | 66 | 0.7879 | 0.8333 | 36 / 6 / 3 | decoded in part |
| N° 45, 4 Sept, 2000 px | 371 | 0.8733 | 0.9003 | 209 / 34 / 21 | decoded in part |
| N° 45, 4 Sept, 5000 px | 370 | 0.8892 | 0.9135 | 218 / 21 / 17 | decoded in part |
| N° 42, 24 Aug, 2000 px | 176 | 0.8580 | 0.8693 | 86 / 14 / 12 | decoded in part |
| N° 42, 24 Aug, 5000 px | 176 | 0.8693 | 0.8807 | 89 / 10 / 10 | decoded in part |
| 1 Dec | 21 | 0.8095 | 0.8571 | 11 / 2 / 1 | decoded in part (too short) |
| N° 65, 25 Dec | 265 | 0.8642 | 0.8830 | 159 / 12 / 27 | decoded in part (fragments) |

No passage reaches 95 %: none is "read" by the rule. All give continuous French for stretches, which agrees with
the table applying to them; that is an observation, not a measured test.

`transcription_`, `decryption_`, `reading_` and `translation_` files are given for the five passages (for N° 45 and
N° 42, from the 5000 px transcription; the 2000 px versions stay in `validation/src/sans-clair/` and
`validation/src/lecteur/`). The reading files carry the reader's text with its marks and add nothing to it. Over the
five reading files, 513 items of 622 are unmarked (0.82).

Values the readers proposed for codes without a sure value, **not entered in the table**: 740 ence, 807 mer, 375
ble, 458 conduite, 374 arrêt, 705 nom, 564 garde or dispositions (the two readers differ), 667 ceux, 954 st, 859
possible, 931 lo.

### Declared departures from the pre-registered procedure

1. Scoring algorithm changed before the freeze. The longest-common-subsequence routine written at the outset was too
   slow for 1 000 controls; it was replaced by an exact bit-parallel one after the script had been written, but
   before the script was frozen and before the held-out clear texts were opened. The two were checked equal on 300
   random pairs. The script had been run once on N° 60, a training dispatch.
2. Wrong forecast of the controls. The pre-registration expected the controls to stand at about 0.6 to 0.75; they
   stand at about 0.45 to 0.53. The bars were not changed.
3. The clear of N° 61 is longer than its cipher. It includes the enclosure, whose cipher (the annex sheet, 170
   groups) is outside the test. The compared clear is therefore longer than the cipher measured, for the table and
   for the controls alike.
4. N° 63 is covered at 0.78 only: about one group in five had no sure value (codes not met in training). The cipher
   of N° 63 answers only the second half of its clear text (seen when N° 63 was opened for v2), so here too the
   compared clear is longer than the cipher.
5. The "sure" status was extended by the table agent to whole words seen once between two sure neighbours.
6. Nine slips of digits were corrected from the context by the table agent in its own working decodings of the
   training dispatches; the transcription files were not modified, and the measure uses the cipher as frozen. Six
   places of the training dispatches stayed unexplained. In some places the period clear departs from the cipher.
7. What the transcribers of the clear texts saw. Both opened overview thumbnails of the register. The agent of the
   training clears saw, without transcribing them, the beginnings of some lines of N° 61; the agent of the held-out
   clears saw five lines of N° 62. The end of N° 62 was transcribed from a crop of the left half of view 21.
8. Second transcription of the passages of N° 45 and N° 42, **outside the second pre-registration**. It was decided
   after the decoding of the 2000 px transcription, because the transcriber had marked 110 groups doubtful between 0
   and 8 in that hand. 5000 px images, a fresh blind agent, one decoding, a fresh reader. Both versions are kept. The
   choice of the 5000 px version for the files at the root of this folder was made after both results were known.
9. In that second transcription the two passes are of unequal value (magnification 1.5 and 2), with arbitration at
   magnification 4 on 52 crops and a check of about 60 groups read with a 0; not every 0 and 8 was looked at at
   magnification 4. In one group (view 122, line 9) the arbitration read 987 where both passes had 907.
10. Three manifests have no timestamp token of their own: `GEL-CLAIRS-APPR.sha256` (training clears),
    `GEL-LECTURE-SANS-CLAIR.sha256` and `GEL-LECTURE-HD.sha256` (the readers' files).
11. The tests were run with the contributor's own kit, not with `tools/holdout`, and no freeze was posted to the
    registry issue before the runs: by the repository's rule they are a notice, timestamped by a third party, not a
    registered held-out test.
12. Two French working-note files listed in the manifests are withheld from this folder because they name private working folders: `sans-clair/NOTES-SANS-CLAIR.md` (in `GEL-SANS-CLAIR.sha256`) and `clairs/NOTES-CLAIRS-APPR.md` (in `GEL-CLAIRS-APPR.sha256`). `shasum -c` reports them as missing; every other listed file verifies. Their content (page locations, counts, doubtful groups) is summarised in this file. In `NOTES-A.md`, which is in no manifest, one private folder path was replaced by "(private working folder)".

## What is not claimed

- No priority. The code was read in 1753; the five dispatches N° 59 to 63 are not readings made here: their clear
  texts are period decipherments, transcribed here.
- The table is not complete (about half of the repertoire). v2 was tested only on 23 December 2026, on N° 65, 45 and 43
  (above); the test does not check any single value.
- No passage is read by the table alone. N° 43, 45 and 65 are known from their period clear letters; those of N° 42 and
  1 December may exist elsewhere (other Fagel registers, Archives des Affaires étrangères).
- No identification of persons or affairs is made beyond what the texts themselves say.
- Nothing was checked by a person: transcriptions of cipher and clear, alignment, table, decodings, readings and
  translations are AI work (Claude Fable 5.2 and its agents; independent readers Claude Opus 5.5).

## Limits

- v1 values contradicted or strained by N° 61, N° 63 or the annex. They are **not corrected**: `key.tsv` keeps the
  values of the frozen tables, and carries a note on each of these codes. The French working summary counts "10 v1
  values contradicted" without naming them; the table agent's note lists the following 15 codes, all given here:

| code | value in the table | what N° 61, N° 63 or the annex show |
|---|---|---|
| 35 | princes | faces « Puissances » in « Vos Hautes Puissances » (N° 61): « puissances » very likely |
| 5 | heureux | faces « heures » in « Onze heures » (N° 61) |
| 90 | mauvais | faces « particulier » in « Conseil particulier » (N° 61); 2 = particulier in v1; the cipher may differ from the clear, or 90 is misread |
| 500 | quatre | faces « deux » in « ces deux Cours » (N° 63) |
| 173 | londres | stands where the clear has « croire » (N° 61); probably 113 (croi) misread, treated as a slip of digits |
| 968 | posé | value seems to be « po » (Mirepoix, supposé) |
| 927 | u | value seems to be « ur / vr » (gouverneur, ouvrir) |
| 828 | ami | value seems to be « am » (amas, entamer) |
| 340 | ce | once faces « jusqu' » (N° 63); everywhere else « ce » |
| 838 | null | inside the text at the end of « Mirepoix » (N° 61): probably « x » |
| 574 | null | inside the text where the clear has « formelle » (N° 61) |
| 554, 687 | venir, vé | « par·554·687 » = parvenue: a variant only |
| 767 | mois | « chez moi »: variant moi / mois |
| 247 | peu | « je ne 247 pas croire » = puis |

- Padding and marks. The reading of 589 as a begin mark, of 1037 as an end mark, and of 18 and 227 as signs that
  cancel a stretch ciphered by mistake (in N° 62) are hypotheses of the table agent.
- 701 is one place-name group that stands at the three places where the clear of N° 63 has « ---- »; 1065 is a number
  at a « ---- » of N° 61. Their values are unknown: the period clear leaves them blank.
- The `evidence` column of `key.tsv` comes from an automatic alignment; for a few short codes the word quoted is a
  neighbour of the one meant.
- The period clear texts are themselves transcriptions by an AI agent of an eighteenth-century hand, with words
  marked `[?...]`; an error there passes into the table.
- The enclosure of N° 61 names « Le Marquis de Bonnac »; the heading of the letter of 1 December has « Le Ch: de
  B: »; N° 62 speaks of « le Chevalier de Bonnac » in the third person. The folder does not settle the relation
  between these; the writer is called "Bonnac" here, as the registers' « B. » allows; the French working files say "chevalier de Bonnac".
- The readings of the passages lean on a partial key: 0.83 to 0.91 of the groups have a sure value, and the words
  marked `[?...]` are the reader's restorations from the context, not decoded values.
- The reading reviews in `profile.json` are preliminary ones by the model that assembled the folder (grade B, not
  independent) and are to be replaced by the maintainer's.

## Transcription doubts

Rewritten in the checker's format in the maintainer review of 8 Dec 2026; content as the contributor gave it. "image"
means the AI transcribers' look at the scans (two passes, magnification as stated); no person has checked any of these.

- marked groups (inv. 5177, views 52-58: 20 of 1 152; views 59-65: 60 of 2 775; three truncated at the edge of view 55 left) - read: the first reading, alternatives in the `#` lines of the transcription files; checked: image, decode, transcription (two passes each, and the period clear for these dispatches). Not settled by a person.
- digit slips (training dispatches, nine places, listed in `validation/src/table/NOTES-TABLE.md`) - read: as transcribed in the files; checked: image, decode, transcription (period clear); the table agent's corrections are not applied to the transcription files, six other places stay unexplained.
- 1195 (second copy of N° 43, hand C, view 122) - read: 1195 (looks like 1295); checked: image, decode, transcription (first copy on view 90 agrees group for group).
- 0 / 8 (N° 45 and N° 42, hand B; 76 and 34 groups marked at 2000 px, 11 and 5 at 5000 px) - read: the 5000 px transcription; checked: image, decode, transcription (the 2000 px transcription kept beside it). Not every 0 and 8 seen at magnification 4.
- 188 / 100, 780 / 788, 613 overwritten (N° 45, view 121 l. 8, 12, 15) - read: as in `transcription_n45.txt`; checked: image, decode, transcription. Unresolved.
- 161 / 164, 871, a cancelled sign, 979 / 974, `34?`, `?98` / 98, 688 / 608 (N° 45, view 122 l. 7-14, several in the gutter) - read: as in `transcription_n45.txt`; checked: image, decode, transcription. Unresolved.
- 987 / 907 (view 122 l. 9) - read: 987 (arbitration at magnification 4, against 907 in both passes); checked: image, decode, transcription.
- 551 / 591, 74 / 14 (N° 42, view 123 l. 10); 1029 overwritten, 50 / 58 (view 124 l. 5) - read: as in `transcription_n42.txt`; checked: image, decode, transcription. Unresolved; line ends of views 122 left and 124 left run into the gutter.
- 385 and 97 crossed by a stroke (N° 65, view 333 l. 3 and l. 7) - read: as written, cancellation not applied; checked: image, decode. Unresolved.
- 5 marked groups (N° 65, hand A) - read: as in `transcription_n65.txt`; checked: image, decode. Hand A otherwise read with confidence at 2000 px (N° 43 on view 90 and 1 December: no group marked).
- dates in the headings (N° 43: 28 August on view 90, « 24 » on view 122, 28 not excluded; N° 42: 24 August; N° 60: a looped 1 like a 5) - read: 28 Aug, 24 Aug, 15 Nov; checked: image, decode (not applicable: clear text), transcription. Clear text, not cipher.

## Remaining gaps

- About half of the repertoire (codes never met in these pieces) - blocker: no-key-material; more ciphered letters of Bonnac with a period clear are needed.
- 56 probable codes and 4 without a value in `key.tsv` (597, 701, 862, 1065) - blocker: open-codes; one occurrence each or a blank in the period clear.
- N° 42 and 1 December - blocker: open-codes; 12 and 14 % of their groups have no sure value and no clear letter was found. N° 43, 45 and 65 are known in clear since 23 December 2026.
- The 21 values of `key_additions_2026-12-23.tsv`, and the codes of N° 65 that its clear letter would give - blocker: workable; to be tested on another dispatch, then entered.
- The other clear letters of the register (views 3-14, 22-29) whose cipher copies, if any, may be in inv. 5177 - blocker: not-attempted.
- N° 45 and N° 42, the 0 / 8 groups of hand B and the groups in the gutter - blocker: illegible; a check of every 0 and 8 at high magnification, by a person, has not been made.
- The other views of inv. 5177 and 5178 and the other Fagel registers - blocker: not-attempted.
- De Leeuw, the Correspondance politique Hollande (Archives des Affaires étrangères) and editions of Bonnac's correspondence - blocker: not-attempted; the Paris originals may need physical access, the literature does not.
- Validation of the v2 additions one by one - blocker: not-attempted; the test of 23 December 2026 passed for v2 as a whole.

## Escalation

- [ ] siblings: the views listed and, on 23 December 2026, the neighbours and the rest of the register « Lettres de Mons. B. » (clear letters of N° 43, 45, 65 found); the rest of inv. 5177 and 5178 and the other Fagel registers (where those of N° 42 and 1 December may be) are not.
- [x] clear-pages: the register « Lettres de Mons. B. » (inv. 5178 views 16-21) is the period decipherment of N° 59-63 and was used to build the table.
- [x] known-keys: the key of `targets/affry1757` compared (351 common codes, 0 equal values): another table.
- [ ] print: De Leeuw (2000) and his articles, editions of Bonnac's correspondence, the Correspondance politique Hollande (AAE) not consulted.
- [x] key-rebuild: table v1 from N° 59, 60, 62; v2 after N° 61, 63 and the annex; the readers' proposals for eleven codes not entered.
- [ ] retry: re-decode the five passages after the 15 strained v1 values are reviewed and the readers' proposals are met a second time; test v2 on a dispatch with a period clear not used for it.

## Maintainer review of PR #1494 (round 23, 8 Dec 2026)

- Cherry-picked with its author kept. The nine RFC 3161 tokens were re-read with `openssl ts -reply`: each imprint
  matches the file it stamps, and the times are those of the tables above (06:32:13 to 08:54:04 GMT); the certificate
  chain was not verified. The order cipher frozen, pre-registration, held-out clears frozen, table and script frozen,
  result holds on the tokens. These are the contributor's own kit, not `tools/holdout`, and no freeze was posted to the
  registry issue: a timestamped notice, not a registered held-out test (`tools/holdout/check.py` has nothing for this
  target).
- **Test 1 passed by its bars** (N° 63 0.9296, N° 61 0.9547, against 99th percentiles of 0.53 and 0.49) for table v1
  on the groups it covers. Table v2 is untested. **Test 2: no passage reaches the rule** (95 % of groups valued), so
  the five passages are decoded in part, as the contributor says; the reading files are 513 of 622 items unmarked.
- `fraction_read` is re-based on the reading files (0.825, words) instead of the share of groups with a sure value
  (0.946, most of it the training fit). The six dispatches with a period clear are "decoded, not read" and are not
  counted.
- Method kept as "key recovered based on adjacent plaintext": the period decipherments are in the neighbouring
  register of the same archive series.
- Status set to in progress: the period clears of the five passages may be in registers not yet opened, and the
  literature is unconsulted; neither is blocked from outside.
- Credit: "new cipher with solution" recorded as "new cipher" (with the transcription credit): the dispatches are
  period decipherments and no passage is read.

## Possible next steps

- Check the transcriptions against the images (a person), beginning with hand B.
- Look for the period decipherments of N° 42 and 1 December.
- Have a second person repeat the comparison of N° 43, 45 and 65 and check the two miscopied groups.
- Enter the readers' proposals as "probable" only after they are met a second time.
- Review the 15 codes of the table above against all their occurrences.

## Files

- `key.tsv`: table v2 (code, value, status, occurrences, evidence, origin, note). `decode_key.py key.tsv
  transcription_X.txt` gives `decryption_X.txt` without its header line.
- `transcription_<piece>.txt`, `decryption_<piece>.txt` for n59, n60, n61, n61_annex, n62, n63, n43, n43_copy2, n45,
  n42, dec01, n65. The remarks of the transcribers are translated; the groups are those of the frozen files, but for the two corrected on 24 December 2026 (837 in n45, 591 in n65).
- `cleartext_<piece>.txt` for n43, n45, n59, n60, n61, n61_annex, n62, n63, n65: the period clear texts as transcribed (spelling of
  the copy, line for line).
- `comparison_2026-12-24/`: the readings of N° 43, 45 and 65 against the clear letters, word for word.
- `reading_<piece>.md`, `translation_<piece>.md` for n43, n45, n42, dec01, n65.
- `validation/src/`: the working files, **in French, unchanged byte for byte**, laid out as they were so that the
  paths written in the `.sha256` manifests resolve (run `shasum -a 256 -c` from `validation/src/` for the manifests
  that list paths from the root, and from `validation/src/validation/` for those of the two pre-registrations and of
  the result):
  - `CHIFFRE-A-v0052-v0058.txt`, `CHIFFRE-B-v0059-v0065.txt`, `NOTES-A.md`, `NOTES-B.md`, `GEL-CHIFFRE-1753.*`: the
    frozen cipher transcription; `chiffre-par-depeche/`: the same groups cut by dispatch;
  - `clairs/`: the period clear texts (training; `clairs/ECART/` held out) and the transcribers' notes;
  - `table/` (v1) and `table-v2/`: tables, working decodings, notes of the table agent;
  - `validation/`: the two pre-registrations, `mesure_bonnac.py`, `decode_brut.py`, `RESULTAT-BONNAC-1753.txt`,
    manifests, timestamp requests and replies;
  - `sans-clair/`, `sans-clair-hd/`: blind transcriptions of the passages (2000 px, 5000 px);
    `sans-clair-decode/`: their decodings under v1 and v2; `lecteur/`, `lecteur-hd/`: the strings given to the
    readers and their readings.
  To replay the scores, from `validation/src/`:
  `python3 validation/mesure_bonnac.py table/TABLE-BONNAC.tsv chiffre-par-depeche/CHIFFRE-N63.txt clairs/ECART/CLAIR-N63.txt`
  (and the same with N61).
  These French files carry working paths of the machine they were made on, the contributor's given name and the
  names of working threads; they are left as they are because they are the frozen record.
