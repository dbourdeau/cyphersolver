# pinckney1793 — Jefferson's Code No. 16 (Thomas Pinckney's London code, Weber's "663" code), 1793-1813

One code, fifteen documents. The first seven: Thomas Pinckney to Jefferson, London, 28 Aug 1793 (part of catalogue no. 484, Founders Online
sweep, `research/founders_emlo/`); Pinckney from Spain and Paris, 1795 (two files); William Eaton at Tunis, 25 May 1801;
Hammuda Bey to Jefferson, 8 Sep 1802, in Eaton's coded copy with Eaton's postscript; Eaton, 22 Oct 1802; Tobias Lear,
[Jan] 1813. The 1793 passage was worked on 26-27 Oct 2026 inside `targets/legation1788/`; the six later letters, the
537-group key and its tests were contributed by Andrew Beling (PR #399, merged 11 Nov 2026; [`beling/`](beling/README.md)).
Split out of `legation1788` on 11 Nov 2026 (see "Split", below): Short's Code No. 10 and Carmichael's Code No. 13 are
different codes, with their own page, `targets/legation1788/`.
Since 14 Nov 2026 the folder also holds Tobias Lear's coded passages to Madison of 8 Nov and 31 Dec 1807, read in part with
key v5, unaltered (this target's Code No. 16 key as revised by Andrew Beling in the round of 11 Nov 2026, already in the
repository: `beling/round_2026-11-11/code16_key_v5.tsv`) ("Lear's passages of 8 November and 31 December 1807", below; [`beling/round_2026-11-14_lear1807/`](beling/round_2026-11-14_lear1807/README.md)).
Since 22 Dec 2026 it also holds four short coded passages by Lear of 9 March, 26 May and 12 August 1808 and 12 March 1809, and values and
corrections drawn from them ("Lear's passages of 1808-09", below). Since 26 Dec 2026 also William Loughton Smith, Lisbon, 18 June 1799 (issue #4038, warrofua), and William Eaton, Tunis, 2 September 1800 (issue #4141, warrofua): fifteen
documents in all. On 26 Dec 2026 79 further values were added (issues #4235 and #4038, `local_values_1800.tsv`, below): 447 is *twelve*.

## What it is

Jefferson's Code No. 16 is a two-part numerical code (words, syllables, letters; about 1,600 elements by Weber's word
list), numbers in no alphabetical order. Pinckney used Code No. 15 to 27 Apr 1793 and Code No. 16 from 20 Jun 1793
(Founders note on Pinckney's letter of 20 Jun 1793). It is the code Weber (1979, p. 155) calls the "663" code (663 =
the) and lists as not located.

| Document (profile id) | Where | Groups | Words from |
|---|---|---|---|
| Pinckney → TJ, London, 28 Aug 1793 (`pinckney_17930828`) | NARA RG 59, Despatches from US Ministers to Great Britain, M30 roll 2 frame 0140 | 58 | the PTJ editors' partial decipherment (vol. 26); no decoding of the time |
| Pinckney, coded parts of 21 Jul and 11 Aug 1795 re-enciphered in "Cypher 2d" (enclosed 27 Aug), and of 1 Oct 1795 (`pinckney_179508`) | NARA M31 roll 7 frames 0018-0021 | 295 | George Taylor Jr.'s interlinear |
| Pinckney, San Lorenzo 28 Oct 1795 with notes on the treaty, Paris 18 Dec 1795 (`pinckney_179510`) | M31 roll 7 frames 0020, 0111, 0134-0135, 0177 | 224 | a clerk's interlinear and margin |
| Eaton to the Secretary of State, Tunis, 25 May 1801 (`eaton_18010525`) | NARA T303 roll 2 frames 0048-0049 | 196 | Jacob Wagner's interlinear |
| Hammuda Bey to Jefferson, 8 Sep 1802, Eaton's coded copy, with Eaton's postscript, enclosed 9 Oct 1802 (`eaton_18021009`) | T303 roll 2 frames 0299-0303 | 468 + 94 | 1802 printed translation (body); Madison Papers editors (postscript) |
| Eaton to Madison, 22 Oct 1802 (`eaton_18021022`) | T303 roll 2 frame 0320 | 92 | interlinear on the page; repeats the postscript |
| Lear to Madison, [Jan] 1813 (`lear_181301`) | LoC James Monroe Papers reel 5, images 981-982 | 354 | John Graham's interlinear |
| Lear to Madison, Algiers, 8 Nov 1807 (`lear_18071108`) | NARA M23 roll 9 frame 0182; roll 10 frame 0072 | 28 | none known; read here with key v5 (14 Nov 2026) |
| Lear to Madison, Algiers, 31 Dec 1807 (`lear_18071231`) | M23 roll 9 frames 0187-0199; roll 10 frames 0075-0082 | 253 | the postscript only: pencil on its repeat, M23 roll 10 frame 0008; the rest read here with key v5 |
| Lear to Madison, Algiers, 9 Mar 1808 (`lear_18080309`) | M23 roll 10 frames 0087 and 0014 | 114 | a clerk's slip on frame 0014; printed in clear on Founders Online |
| Lear to Madison, Algiers, 26 May 1808 (`lear_18080526`) | M23 roll 10 frames 0044 and 0098 | 39 | pencil at the foot of frame 0044 |
| Lear to Madison, Algiers, 12 Aug 1808 (`lear_18080812`) | M23 roll 10 frame 0126 | 34 | the clear text on Founders Online |
| Lear to the Secretary of State, Algiers, 12 Mar 1809 (`lear_18090312`) | M23 roll 10 frame 0165 | 36 | pencil over the numbers |
| Smith to Pickering, Lisbon, 18 June 1799 (`smith_17990618`) | NARA M43 roll 4 frames 0182-0184 | 83 | none on the page; read with key v5 and a clerk's words in two other letters of Smith |
| Eaton to Marshall, Tunis, 2 Sep 1800 (`eaton_18000902`) | T303 roll 1 frames 0316-0317 | 17 | none on the page; read with key v5 and two local values; "Danes" in print 1813 |

## How the cipher works

Each number stands for a word, a syllable or a letter; the numbers follow no order, so the code needs its list. The writer spells what the
list lacks from pieces. From Lear's letter of 12 March 1809 (M23 roll 10 frame 0165), with the clerk's pencil over the numbers:

    663   1099 728 824 1544   829     663   735 1186
    the   so - l - die - rs   govern  the   reg - ency        "the soldiers govern the regency"

Marks under or after a group: + a plural or other ending, ++ or # a past ending, a small caret (it looks like a 3) doubles the last letter.
The letters i and j, and u and v, are one letter each in the list: 640 = iu serves pre-iu-di-ces and suc-ces-iv-e-ly.

## What was happening

Thomas Pinckney was the United States minister in London (1793-94) and envoy to Spain (1795); William Eaton was consul at Tunis; Tobias Lear was
consul general at Algiers. For the letters of 1807 see the history in the section on Lear's passages of 1807. Of 1808-09, from Lear's own clear text:

- On 8 March 1808 the Dey agreed to release 106 slaves claimed by the French consul, "French, Genoise & Corsicans" taken within the past year; they
  were to leave for Marseilles two days later (letter of 9 March, M23 roll 10 frames 0012-0013). In code Lear adds what it cost, fifty thousand
  dollars in presents, and his fear that the Algerines would now turn on some other nation.
- On 16 March the Dey demanded sixteen thousand dollars for eight of his subjects "said to have been destroyed on board the American Schooner Mary Ann", and on 24 March
  threatened Lear with prison in chains (Lear to Madison, 28 March 1808, frame 0087).
- Triplet, in the passage of 26 May, is probably Dr. Triplett, a physician then staying at Algiers, whom Lear names on 12 August (Founders Online 99-01-02-3409).
- "The Emperor" is Napoleon by context; the passage does not name him.
- The letter of 12 March 1809 tells in clear how a Dey was strangled and a new one, Hadge Alli, proclaimed the same morning; "it is uncertain how long
  we may continue in this state", and then in code that the soldiers govern the regency (frame 0165).

## Sources and files

- `transcription/pinckney_m30.tsv`, `pinckney_m30_frames.md`: every code group on M30 roll 2 frames 0101-0330 (15 coded
  frames, ~2,660 rows), with the interlinear decodings of 20 Jun, 25 Sep, 27 Nov, 17 Dec 1793, 28 Jan and Feb 1794 and
  the "Explication of the Cyphers" (0179) aligned to 25 Nov 1793.
- `reading_pinckney_17930828.tsv`: the 28 Aug 1793 passage group by group, graded against the attested values.
- `key.tsv` (`make_key.py`): the 262 Code No. 16 values decoded at the time in Pinckney's letters of 1793-94.
- `beling/`: Andrew Beling's bundle (witness transcriptions of the six later letters, `key/code16_key_v4.tsv`, the tests
  with a frozen key, the comparison with `key.tsv`, decodes of Pinckney's undecoded frames).
- `ct/<id>.txt`, `texts/<id>_decryption.txt`: built by `make_code16_texts.py` from the bundle's witness files for the six
  later letters; `texts/<id>_reading.txt` written by hand from them. Lear's `ct/` files of 1808-09 and his `texts/*_decryption.txt` of 1807-09 are built by
  `beling/round_2026-12-22_lear1808/decode_enlarged.py`. The three files of `pinckney_17930828` were made by
  `../legation1788/make_profile.py` in October and edited by hand on 11 Nov.
- `dl_m30.py`: downloads M30 roll 2 frames from the NARA catalog media server (images git-ignored).
- `WORKLOG.md`: the Code No. 16 lines of the log of 26-27 Oct 2026, copied from `../legation1788/WORKLOG.md`.

## Findings

### Pinckney, 28 Aug 1793 (Code No. 16)

The coded passage is on M30 roll 2 frame 0140 (right page; TJ's pencil "copy so far only" above it), 58 groups in five
lines; the leading digits of lines 2-5 are lost in the binding gutter. Values from Pinckney's decoded letters on the
same roll confirm the editors' frame word by word: 753 = i (reg-i-ments), 1490 1517 = to be, 709 = with, 323+ =
general-s, 856 = and, 800 = s, 513 525 = under him, 1228 ... 1181 = des-tin-ation, 885 = is, 323 675 175 = general-ly
thought, 1226 = for. On 27 Oct 2026, of 58 groups, 30 carried a value attested in another Pinckney letter (H), 23
rested on the editors' reading (E), 4 were the editors' bracketed conjectures (C) and 1 was open. Since 11 Nov 2026
(the other letters of the code, below): H 39, E 17, C 0, O 2 (447 and ?55).

- **The open group is 447, not 497.** The image shows two matching open 4s (same form as the 4 of 1465 on the page).
  447 occurs nowhere else in the 15 coded Pinckney frames. Context: "447 regiments are to embark in a short [time] on a
  [secret] expedition"; a number or "several" is expected, but the code's number words seen elsewhere are 1244 = 6,
  531 = 8, 383 or 6?4 = nine, 1491 = six (approximate); none is 447.
- 234 [time?] and 501 [secret?] also occur only here among Pinckney's letters on M30 roll 2 (for the other letters of the code, see the next point).
- The 15 Aug 1793 letter (frames 0135-0136, ~1,020 groups, no interlinear) has an en clair State Department copy
  (Bankson's Tr, printed in PTJ 26), so it is not open; it does not contain 447, 234 or 501.
- **Other letters in the same code (contributed by Andrew Beling, Nov 2026; [`beling/`](beling/README.md)).** Code No. 16
  is the code Weber (1979, p. 155) calls the "663" code; it was also used by Pinckney from Madrid and Paris in 1795, by
  William Eaton at Tunis in 1801-02 and by Tobias Lear in 1813. Read in those letters: 234 = time (Lear 1813, twice;
  Tunis 1802), 501 = secret (Lear 1813), "Sir" = 1328 1374 (si-r), so Charles is 672 alone; 668 = at (Eaton 1801,
  Pinckney 1795, Tunis), which does not spell [Dunda]s; 675 = ly; 1010 = tin (des-tin-ation). 447 is in none of them.
  The grades in `reading_pinckney_17930828.tsv` follow that (H 39, E 17, C 0, O 2: 447 and ?55). The bundle also has a
  537-group key, the held-out tests and a decode of Pinckney's undecoded frames on M30 roll 2 (decoded, not read).

## Reading of 28 Aug 1793

`reading_pinckney_17930828.tsv` (one row per code group). Grades: H = value attested by a decoding in another letter of
the same code; E = the PTJ editors' reading, not attested elsewhere; C = conjecture (editors' brackets or context only);
O = open.

| Date of the count | Groups | H | E | C | O |
|---|---|---|---|---|---|
| 27 Oct 2026 (Pinckney's letters of 1793-94 only) | 58 | 30 | 23 | 4 | 1 (447) |
| 11 Nov 2026 (with the six later letters, PR #399) | 58 | 39 | 17 | 0 | 2 (447, ?55) |
| 26 Dec 2026 (with `local_values_smith1799.tsv` and `local_values_1800.tsv`) | 58 | 48 | 9 | 0 | 1 (?55) |

57 of 58 groups (98.3%) carry a reading since 26 Dec 2026; 56 (96.6%) before (recounted from the file on 11 Nov 2026 after the split). Until the split these
58 groups were counted with Short's and Carmichael's in `../legation1788/reading.tsv` (737 groups).

## The six later letters in Code No. 16 (PR #399, Andrew Beling, 11 Nov 2026)

Contributed by Andrew Beling, with AI agents; everything is in [`beling/`](beling/README.md). Code No. 16 is the code
Weber (1979, p. 155) calls the "663" code and lists as not located. The same code is used in six further letters, all
with a decipherment of the time on the page except Eaton's copy of the Bey's letter, which has a printed translation:

| Document (profile id) | Where | Groups | Words from | State |
|---|---|---|---|---|
| Pinckney, coded parts of 21 Jul and 11 Aug 1795 re-enciphered in "Cypher 2d" (enclosed 27 Aug), and of 1 Oct 1795 (`pinckney_179508`) | NARA M31 roll 7 frames 0018-0021 | 295 | George Taylor Jr.'s interlinear | read (phrases; read_share 0.963) |
| Pinckney, San Lorenzo 28 Oct 1795 with notes on the treaty, Paris 18 Dec 1795 (`pinckney_179510`) | M31 roll 7 frames 0020, 0111, 0134-0135, 0177 | 224 | a clerk's interlinear and margin | read in part (0.941; gutter, fragments) |
| Eaton to the Secretary of State, Tunis, 25 May 1801 (`eaton_18010525`) | NARA T303 roll 2 frames 0048-0049 | 196 | Jacob Wagner's interlinear | read (0.980) |
| Hammuda Bey to Jefferson, 8 Sep 1802, Eaton's coded copy, with Eaton's postscript, enclosed 9 Oct 1802 (`eaton_18021009`) | T303 roll 2 frames 0299-0303 | 468 + 94 | 1802 printed translation (body); Madison Papers editors (postscript) | read (0.959) |
| Eaton to Madison, 22 Oct 1802 (`eaton_18021022`) | T303 roll 2 frame 0320 | 92 | interlinear on the page; repeats the postscript | read in part (0.921; blots) |
| Lear to Madison, [Jan] 1813 (`lear_181301`) | LoC James Monroe Papers reel 5, images 981-982 | 354 | John Graham's interlinear | read (0.992) |

- Transcriptions and decryptions: `ct/<id>.txt`, `texts/<id>_decryption.txt` (built by `make_code16_texts.py` from the
  bundle's witness files), readings `texts/<id>_reading.txt` (written by hand from them in the integration check).
- Key: `beling/key/code16_key_v4.tsv`, 537 groups: D 158 (one group under one word), S2 81 and S1 111 (the only element
  of Weber's 1,600-element word list that fits), A 125 (aligned from the bare Pinckney frames to the printed editions),
  B 62 (taken from `key.tsv`). `key.tsv` (this folder's 262 values) stays as it is; the comparison is in `beling/comparison/` (D agree 64, differ 0;
  20 unmarked whole-word entries of `key.tsv` are syllables in the other letters, e.g. 541 an, 982 ar, 1453 sa, 523 ful;
  13 differ outright). Those 33 entries of `key.tsv` are not corrected here: none of them changes the 28 Aug 1793 reading.
- Tests with a key frozen beforehand (311 groups): Pinckney 1795 0.886 (93 of 105), pass; Eaton 1801 0.80 (48 of 60),
  below the 0.85 bar; Eaton 22 Oct 1802 0.898 (44 of 49) on a passage that repeats the 9 Oct postscript, so not new text.
- Prior work, as the contributor found it: the Madison Papers editors read Eaton's 1802 postscript and Lear's letter
  with an unprinted key from the Lear family papers; the Jefferson Papers editors used an unpublished partial
  reconstruction. Nobody was found to have said that Pinckney's London code and the Eaton/Lear code are one code.
- Pinckney's frames on M30 roll 2 without a decoding of the time (0106-0107, 0135-0136, foot of 0148, 0178, 0196 ll. 5-10,
  0305, 0317; 1,982 groups) are decoded with the key in `beling/decodes/`: 81.0% of groups covered, 62.1% without the A
  and B values. Decoded, not read; the editions print most of them. Not listed in `outcome.texts`.

## Measure (recounted 11 Nov 2026, after the split)

Groups, counted in the `ct/` files: 58 (28 Aug 1793), 295, 224, 196, 562 (468 + 94), 92, 354; the six later letters make
1,723, or 1,713 with the first coded line of 1 Oct 1795 (ten groups, in both Pinckney 1795 files) counted once; 1,771 with
the 1793 passage. `python docs/_check_profile.py --measure <file> --drop-first` gives 295, 224 and 196 for the three files
it can count; Lear's file has 355 tokens because the catchword 478 at the foot of image 981 is written again at the head
of 982; the Bey's letter (groups joined by dashes) and Eaton's 22 Oct passage (two transcriptions) were counted by
splitting the lines on spaces, dashes and stops.

Words, counted in the reading files with `research/reading_audit/v10_relabel.py` `share()` (holes = bracketed doubtful or
supplied words and marked gaps):

| Reading file | Words read | Holes | Share |
|---|---|---|---|
| `pinckney_17930828` | 38 | 1 | 0.974 (by groups, 56 of 58: 0.966, the figure used) |
| `pinckney_179508` | 224 | 9 | 0.961 |
| `pinckney_179510` | 185 | 12 | 0.939 |
| `eaton_18010525` | 244 | 5 | 0.980 |
| `eaton_18021009` | 378 | 16 | 0.959 |
| `eaton_18021022` | 67 | 6 | 0.918 |
| `lear_181301` | 248 | 2 | 0.992 |
| **All seven** | **1,384** | **51** | **0.964** |

The profile carried 0.963, 0.941 and 0.921 for `pinckney_179508`, `pinckney_179510` and `eaton_18021022` before the split;
the files as they stand give 0.961, 0.939 and 0.918, and the profile now has those. The two under 0.95 are "read in part".

## Outcome

(Written on 11 Nov 2026 for the first seven documents. With Lear's passages of 1807 and 1808-09, thirteen documents: 1,750 of 1,823 words, 0.960, on 22 Dec 2026. The four of
1808-09 were deciphered at the time or are in print; key v5 alone gives 172 of their 223 groups.)

Method: read from existing decipherment. Six of the seven documents carry a decipherment of the time (or, for the Bey's
letter, a translation printed in 1802), and the 1793 passage was printed deciphered in part by the PTJ editors (vol. 26,
1995); the work was transcription, rebuilding values of the code from those decipherments and checking the editors'
reading of 1793 against them. No text shown was first obtained with the rebuilt key, so the method is not "key recovered
based on adjacent plaintext", although the key was rebuilt that way: the one text the key alone produces, the decode of
Pinckney's undecoded London frames, is decoded, not read, and is not counted. Extent: complete by the read bar (0.964 of
the words of the seven readings, measured; every document covered; what is open is blocked from outside: binding,
blots, one group that occurs once). Profile class: already solved, as the combined entry was. Key: partial (537 of about
1,600 groups; no key sheet is public). Grades in profile.json, for the 1793 passage only: H 39, M = E 17. Provenance:
mixed (the project's October work on the 1793 passage, then PR #399). Prior solutions: the PTJ editors (1793 passage);
the clerks' interlinears; the Madison Papers editors for Eaton's postscript and Lear's letter (per the contributor's
notes). What this adds: 447 for the editors' 497; 39 of the 58 groups of 1793 confirmed from decodings of the time and
[Dunda]s shown not to be what the groups spell; the identification of Pinckney's London code with the code of Eaton and
Lear; transcriptions of the six later letters and of Pinckney's 15 coded frames on M30 roll 2; a graded key of 537
groups with tests on a key frozen beforehand.

## Integration check (11 Nov 2026, made in `targets/legation1788/` before the split)

- Scripts in `beling/tests`, `comparison`, `corrections`, `decodes` read first (they read the bundle and `../`, write only
  inside the bundle, no network), then run. `rescore_frozen_key.py`: 0.879 (94 of 107, shuffled best 0.065) and 0.797
  (51 of 64, shuffled best 0.125), as the README says; verdicts as recorded (pass; below the bar). The original scoring
  runs (0.886, 0.80) were not kept as scripts, so those two exact figures are the contributor's record.
- The Eaton 22 Oct 1802 score (0.898) could not be re-run: the edition text is not in the bundle and Founders Online
  answered with a bot check. An interlinear on the page gives the same words; 21 of 28 single-group words equal `key.tsv`.
- Held out: `tests/frozen_key_v1.tsv` has 311 groups and the sha256 stated in the preregistration (e88b2c7f...). The
  preregistration and the key arrive in one commit, so the order of events rests on the contributor's timestamps.
- Key count: `code16_key_v4.tsv` has 537 rows (D 158, S1 111, S2 81, A 125, B 62), sha256 e18775d8... as stated.
- One key, one entry: checked apart from the contributor's key. Single-group interlinear words of each new letter
  against `key.tsv` (values from Pinckney's 1793-94 letters only): Lear 61 of 70 equal, Tunis 177 of 178, Eaton 1801 29 of
  36, Pinckney 1795 66 of 70 and 42 of 44, Eaton 22 Oct 21 of 28; the best of 200 shuffled keys gives 2 to 20. The misses
  are syllables (541 an) and inflections. All six are Code No. 16 and belong with Pinckney's 1793 letter.
  The folder (then `targets/legation1788/`) still held three codes (10, 13, 16), as it did before; splitting Code No. 16
  into its own entry was left to the maintainer, and was done the same day ("Split", below).
- Corrections to the 28 Aug 1793 reading checked in the witness files: 234 time (Lear 981-L4, 982-L2; Tunis body), 501
  secret (Lear 981-L25), 923 are (Eaton 1801 L10; Pinckney 1795 0019L-L01), Sir = 1328-1374 (Tunis, twice) and Mr = 1018-1374 (twice), 668 at (Eaton 1801 three times, Pinckney 1795, Tunis), 1010 tin (distinguishable,
  distinction, distinguished), 675 ly (generally, particularly, successively ...). 447 and 672 are in no witness.
  `proposed_changes.patch` applied; `make_reading.py` gives H 39, E 17, C 0, O 2.
- Corrected here: `beling/corrections/pinckney_17930828_points.tsv` was stale in two cells (1374 and 1258 showed "-"
  from before the key correction of 11 Nov); regenerated, and its line in `SHA256SUMS.txt` updated. The README's last
  paragraph says the comparison and decodes "were not regenerated"; sections 5 and 6 say they were, and re-running
  them reproduces the committed files, so they were.
- Readings: the six texts were read as sentences. In Eaton 1801 four interlinear words were doubtfully transcribed;
  the reading marks them: 855 [?is] (transcribed "professd"; 855 is "is" in cru-is-ing; corrected 22 Dec 2026: 855 = who, see "Lear's passages of 1808-09"), 828 1506 1559 [?Barbary],
  1506 886 658 [?Bashaw] (transcribed "Barbary", blotted on the image; Bashaw three times in the Bey's letter),
  586 918 134 [?going] (transcribed "& my gains"). The printed editions were not opened in this check.
- `make_profile.py` (in `../legation1788/`) was not re-run (it would drop hand edits); `profile.json` was edited directly.

Claims review by a second reader (11 Nov 2026): the first coded line of Pinckney's 1 October 1795 letter (frame
0020, ten groups) is in both `ct/pinckney_179508.txt` and `ct/pinckney_179510.txt`, so the 295 and 224 group counts
overlap by ten (509 distinct, and about 1,710 rather than 1,720 in all); the two transcriptions differ on its first
group (1521 against 1321), not settled. The Escalation line's "31 of 58" is 30, as everywhere else.

## Split (11 Nov 2026)

Until 11 Nov 2026 these documents were part of `targets/legation1788/`, which held three codes (Short's No. 10,
Carmichael's No. 13, Pinckney's No. 16). The repository's rule is one key, one entry, so Code No. 16 was moved here at
the maintainer's request. Short's and Carmichael's letters stay in `legation1788`: a different code each, with its own
page (`docs/legation1788.html`).

- Moved here with `git mv`: `beling/`, `reading_pinckney_17930828.tsv`, `make_code16_texts.py`, `dl_m30.py`,
  `transcription/pinckney_m30.tsv` and `pinckney_m30_frames.md`, and the `ct/` and `texts/` files of the seven documents.
- Divided: `key.tsv` (the 262 Code No. 16 rows are here; the 171 Code No. 10 rows stayed) and `make_key.py` (this
  folder's half reproduces `key.tsv` byte for byte).
- In `beling/`: the four scripts that say where to run them now say `targets/pinckney1793/beling`; they find `../key.tsv`,
  `../reading_pinckney_17930828.tsv` and `../transcription/pinckney_m30.tsv` here. Re-run after the move: the comparison
  gives the same table (its header line names the new path), the decode of the undecoded frames and the coverage table
  are unchanged, `rescore_frozen_key.py` prints 0.879 and 0.797 as before, and `corrections/pinckney_17930828_points.py`
  stops as it is meant to once the patch is applied (row 1.5 is already H). `README.md` has a note on the move and
  `SHA256SUMS.txt` has the six changed hashes. `CHECKS.txt`, `proposed_changes.patch` and the file names with
  `legation1788` in them are unchanged.
- Pointers fixed elsewhere: `targets/king1797/` (the Weber list is `../pinckney1793/beling/key/weber_1600_family_vocab.txt`),
  `targets/poinsett1813/shift_test.py` (reads both halves of the old `key.tsv`).
- Site: `docs/pinckney1793.html` (new), `docs/legation1788.html` cut down to Short and Carmichael; the images
  `legation1788_lead.jpg` and `legation1788_eaton1801.jpg` became `pinckney1793_lead.jpg` and `pinckney1793_eaton1801.jpg`;
  the key-web node `k-legation-code16` now links to this target.
- Catalogue no. 484 named Short, Carmichael and Pinckney 1793 together and was removed on 27 Oct 2026; it stays listed
  under `legation1788`, and this target's ledger rows refer to it.

## Claims review of the new page (11 Nov 2026)

No separate reviewer agent was available in the session that made the split, so `docs/pinckney1793.html` was re-read line
by line against this file, `profile.json`, the reading files and the bundle, with the checklist of
`.claude/skills/writeup/claims-review.md`. Fixed: the hero said all seven documents carry decipherments of the time (the
1793 passage has none); "No key sheet has been found" became "has been printed" (a key exists in the Lear family papers,
unprinted); the hands of two interlinears are not named in the sources, so they are no longer called State Department
clerks; "one group undeciphered" reworded. Not checkable here: the images, and the printed editions (not opened).

## Follow-up from the contributor (11 Nov 2026, after PR #399)

Andrew Beling, with AI agents. Everything is in `beling/round_2026-11-11/`.
- Pinckney's coded letter of 28 Jan 1794 (M30 roll 2 frame 0196, Explication on 0195) and his postscript of 26 Feb 1794
  (frame 0208) are transcribed blind and aligned with the clerk's interlinear.
- Key v5 has 549 groups. It adds 1160 = comma and 12 other values, changes 1366, 631 and 598, and drops 640. Four of
  these correct values in v4 by the contributor's account (the open conflicts are in the integration check below). The readings in `texts/` still rest on v4, and none of these values occurs in the
  28 Aug 1793 passage.
- **Test on frame 0178** (Pinckney, 25 Nov 1793), written down first: the frozen key v1, without the 35 values Bourdeau
  read partly from 0178, scored against the ASP text (1:328). Result **0.724**, shuffled best 0.264: below the 0.85
  bar. **The test failed.** Afterwards it was found that ASP leaves out the Explication's last paragraph, about a third of the coded text.
  Post hoc, against the clerk's full Explication on 0179, the score is 0.948, but that is not the declared test.
- Group 447 does not occur in 0178, 0196 or 0208.

### Integration check of the follow-up (12 Nov 2026, pull request #413)

The follow-up was verified independently before integration; this records the result and what was corrected here.
- **Reproduced:** key v5 has 549 rows and its sha256 matches; v4 to v5 is 13 added, 3 changed, 640 dropped, 5 raised
  from B to D; `beling/SHA256SUMS.txt` checked 94 of 94 before the two notes below were added; the test key K1 rebuilds
  byte for byte from `key.tsv` and `beling/tests/frozen_key_v1.tsv`; the two transcriptions of 0178 agree on 290 of the
  299 certain groups (0.970); the declared score 0.724 (126 of 174; shuffled mean 0.155, best 0.264), the post hoc 0.948
  (165 of 174; shuffled best 0.287) and the K0, K2 and K5 runs are all as in the result files.
- **The declared test on frame 0178 failed, and is published as failed.** Declared in `PREREGISTRATION_0178.md`: key =
  frozen v1 less the 35 values read here partly from 0178; truth = the letter of 25 Nov 1793 as printed in ASP Foreign
  Relations 1:327-28; pass at 0.85 or more and 0.30 over the best shuffle. Score 0.724. The margin over the best shuffle
  (0.46) is met; the bar is not. The declaration's fallback ("print does not cover 0178") was not invoked, rightly,
  since ASP does print the "posts" and "nine years" matter. That the declaration was written before the texts were
  opened is the contributor's record (its timestamps; everything arrived in one commit).
- **The cause, found after the run.** The clerk's Explication on frame 0179 ends with a paragraph ("In case I should be
  directed by you to withdraw from hence ... frigate ... consuls ... british in america") that the committed ASP OCR
  extract does not have; the verifier saw it on frame 0179. Of the 48 groups unmatched against ASP, 39 match once that
  paragraph is present. Against the full Explication the same key scores 0.948. That figure is **post hoc**: the truth
  text was changed after the result was known, so it is not a passed test. The ASP print itself was not opened, only the
  committed OCR extract.
- **What it means for the key.** The failed test does not show that any key value is wrong, and no value was changed on
  the strength of it. It also does not count as a passed test of the key. What makes the key credible is separate: the
  1795 test that passed (0.886), the clerk-attested values (grade D), and the shuffled controls here (best 0.264 and
  0.287 against 0.724 and 0.948).
- **v4 and v5.** v4 (537 groups: D 158, S1 111, S2 81, A 125, B 62) is still the key behind `texts/`. v5 has 549 (D 163,
  S1 110, S2 80, A 140, B 56). The texts show the clerks' words, not key values, so no sentence of a reading changes.
  None of 598, 640, 1366, 631 or 1160 occurs in the 28 Aug 1793 passage.
- **Open conflicts between the key files** (none resolved here; 640, 598 and 1064 settled on 22 Dec 2026, see "Lear's passages of 1808-09"):
  - **631.** `key.tsv` has 631 = "6th" (frame 0196). v4's "th" (B, taken from the October table) was a wrong import; v5's
    "sixth" agrees with `key.tsv`. Settled.
  - **640, three ways.** `key.tsv` has 640 = "in" (frames 0180 and 0183, with "justi" once); v4 has "es" (S2); v5 enters
    no value, because three words want "iv", which is not on Weber's element list. v5's own rows for 941 = pre and
    1501 = di put 640 at "ju" in "prejudices" (941 640 1501 1369+ on M31 frame 0111). No value fits all of these.
  - **598.** The clerk wrote "fourth" over 598 on M31 roll 7 frame 0111 ("the twenty fourth of October", 663 1493 598
    1518 237). v5 replaces it with "es" (grade A: ac-qui-es-ce on 0019L, ti-es and Regenci-es in the Tunis letters),
    calling the middle digit on 0111 doubtful (598 or 508). The frame was fetched on integration: the middle digit has
    the descender of this hand's 9, as in the 1493 beside it, and the group reads 598 with "fourth" over it. So the
    clerk's "fourth" stays the primary value for that group and for the reading of 0111; "es" is the alternative, with
    three words behind it. One number carrying both is not explained (a slip by the encoder on 0111, or misread digits
    in the words that want "es", which were not re-checked on the images).
  - **1160 = comma.** The frozen v5 row gives n = 16 ("lear tick x14; m30-0196 x2"); `key_v5_changes.tsv` says twelve
    strokes of 15 occurrences and that n should be 14. The count is unsettled; the value is not in doubt on that account.
  - Listed by the contributor as unresolved: 1162 = va against "fluctuation"; 1368 "stead" against "avoided"; 1064 u or
    ou; and the pairs 1501/1496 (di), 1435/1438 (ent), 380/38, 1524/1521.
  - Post hoc, the uncorrected key K0 (with the 35 values read here from 0178) scores lower than K1 (0.898 against
    0.948): about 14 of the values in `key.tsv` read from 0178 do not match in order. Whether that is the scorer's
    strictness or wrong values in `key.tsv` was not looked into.
- **Stale paths.** `PREREGISTRATION_0178.md` and `scripts/make_test_keys_0178.py` named `targets/legation1788/...`, the
  layout before the split. A bracketed integration note with the present path was added to each (the declared text is
  otherwise untouched) and their two lines in `beling/SHA256SUMS.txt` were updated; the hashes before the notes were
  ...0a7cd7c3 and ...5222c2e8. The round's scripts point to the contributor's own `output/` folders and do not run
  from the repository; the scorer they import is `beling/key/scripts/eaton_heldout_score_2026_11_10.py`.
- **Not checked:** the transcriptions of frames 0196 and 0208 against the images (no sample taken), the 1794 and 1795
  alignments, and the ASP print.
- Group 447 is absent from 0178, 0196 and 0208 (searched in the three transcription folders).
- Class and method are unchanged (already solved; read from existing decipherment; key partial).

## Lear's passages of 8 November and 31 December 1807 (Andrew Beling, 14 Nov 2026)

Contributed by Andrew Beling, with AI agents; everything is in
[`beling/round_2026-11-14_lear1807/`](beling/round_2026-11-14_lear1807/README.md) (transcriptions, decode, local values,
control, the 9 March 1808 passage). Key v5 is used as it stands and is not changed.

- **Documents.** Tobias Lear, consul general at Algiers, to Madison, 8 Nov 1807 (one passage, P1, 28 groups) and 31 Dec 1807
  (five passages and a postscript, P2-P7, 253 groups), on NARA M23 (Despatches from US Consuls in Algiers): copy 1 on roll 9
  (frame 0182; frames 0187-0199, "Triplicate"), copy 2 on roll 10 (frame 0072; frames 0075-0082, "(Copy)"). The Madison Papers'
  Early Access on Founders Online prints both letters with the groups as numbers (99-01-02-2308, 99-01-02-2490), following copy 2.
- **Transcription.** Two readers on both copies (one forward on copy 1 and from the end on copy 2; the other blind on copy 1,
  doubtful groups checked on copy 2). The copies differ only at P4 group 3 (980 kept; copy 1 could be 986) and in a 663 near the
  end of P6 that only copy 2 has (kept). 281 groups. The small 3-shaped marks under 972 and 606 in P6 are the caret (doubles the
  last letter), not groups; Founders prints one as a group "3", which in key v5 is "greatbritain" and would mislead if decoded.
- **Decode** (`ct/lear_18071108.txt`, `ct/lear_18071231.txt`, `texts/*_decryption.txt`, `decode_v5.tsv`): 222 of 281 groups
  have a key v5 value (0.790). Seven more take local values kept out of the key (`local_values.tsv`): five from the pencil
  decipherment of the postscript (894 only, 1455 cu, 573 rity, 742 can, 1333 na) and two fixed by recurrence (374 first, three
  places; 988 tri, two). 48 groups have no value. Since 3 Dec 2026 eight more groups (11 occurrences) take local values from
  the 1793 clear text (issue #1138, section below; `local_values_1138.tsv`), and 37 groups have no value.
- **Readings** (`texts/lear_18071108_reading.txt`, `texts/lear_18071231_reading.txt`): plain words are key values, word° holds
  a local value, [?word:n] is a guess for group n, [n] a group with neither. read_share 0.792 and 0.777 (0.833 and 0.830 since
  3 Dec 2026, issue #1138): read in part. The
  passages read as continuous English inside Lear's clear sentences.
- **Control.** The first reader's figure (0.950 against a shuffled maximum of 0.947, share of decoded letters covered by a word
  list) is withdrawn: it scored how word-like each table value is alone, which shuffling keeps, so it could not fail. The second
  reader's control: a character 5-gram English model over letters joined across group boundaries gives the real table -0.856
  per letter; 200 tables with the occurring values reshuffled give a mean of -1.037 and a maximum of -0.950 (real table rank 1 of
  201, 5.9 standard deviations above the mean; 4.4 against whole-table shuffles); Lear's own clear text scores -0.722.
  `scripts/control_char5.py` reruns it from the repository with the same figures. Neither control was declared before the
  numbers had been seen in print.
- **The postscript checks the table.** Lear repeated it in his letter of [4] Jan 1808 (M23 roll 10 frame 0008), where a pencil
  interlinear in another hand reads "the only real security we can have in this Sea is a naval force". All 13 key values in it
  agree with the pencil.
- **Corrections by the second reader, applied:** the English consul "has done al(l) in his power to [?hur]t us" (the verb ends in
  924 = t; not "injure"); "no [?dou]bt", not "nothing but" (the letters spell it); "will [?call] him" is a guess (606 is not in
  the table); "[?pi][?ra]cy can" rather than "[depred]ation can", since 1176 = cy is grade A (the S1 value 956 = ration is set
  aside there); in "ten thousand [?dollar]s" (since 22 Dec 2026 "dollars", 1026), the number is key values, but "ten" (1340) is a weak single fit in key v5 (grade S1)
  and the plural "s" (800) is grade S2; "dollars" and "presents" are guesses; Tri and first are
  fixed by their other occurrences, "follow" and "struggle" are guesses; the nation "at present not wel(l) [?dis][?pos]ed toward
  us" is Britain by context only, and "urged" and "disposed" are partly guessed (since 3 Dec 2026, issue #1138: "urged" is a key value
  plus the local value 1324 ged, and the verb reads "[?af]fected", 180 = fect a local value and 1477 = af a conjecture).

What the passages say (as read since 22 Dec 2026; guesses marked; "ten" is a weak key value, S1): Lear was [?oblig]ed to dispose of ten thousand
dollars [?among] the great men who brought the thing about; he had reason to think the Algerines would be urged on by the representative of a nation at
present not well [?af]fected toward us; the English consul has done all in his power to [?hur]t us; it is im[?possib]le that this system of piracy can last
long, Tripoli will quit it first, and here there will be a strou[?gle]; he was [?sor]ry to find so much secret [?work]ing to involve the United States in
war; the Dey dreads the [?event] of peace [?among] the powers of Europe, knowing that one nation at least will call him (the Dey, from context) to an
account, and there is no [?dou]bt a latent flame in this country, which will [?bu]rst [?out] on the first favorable occasion; the only real security in
this sea is a naval force.

Established history, from print checked on 14 Nov 2026: in October 1807 an Algerine frigate took the ship Eagle, the brig Violet
and the schooner Mary Ann, the annuities for two years not having been sent in naval and military stores (Lear's circular of
16 Dec 1807, Naval Documents Related to the United States Wars with the Barbary Powers vol. 6, p. 583). The Mary Ann was retaken
by her master and part of her crew and brought into Naples on 4 November (Ducoster's letter from Naples, 9 Nov 1807, ibid.
p. 577; the circular's postscript of 17 Dec). On 16 December Lear settled with the Dey, who received the two years' annuities in
cash, and the vessels were liberated (circular, p. 583; American State Papers, Foreign Relations vol. 3, pp. 32-33; Irwin,
Diplomatic Relations of the United States with the Barbary Powers, 1931, pp. 168-169). That the Eagle and the Violet sailed on
18 December is from Lear's clear text of 31 Dec (Founders 99-01-02-2490), as the two readers read it; not re-read for this
note. Richard Cartwright was British consul general at Algiers in 1806 (Naval Documents vol. 6, p. 335 and index); whether he
still held the post in November 1807 was not checked, and the passage says only "the English consul here".

Inference (ours): the passages add to the clear text Lear's private view that the English were behind the seizure and that the
settlement cost money given to the men who arranged it. This is Lear's opinion as he wrote it, not established fact. (Until 22 Dec 2026
the reading had "make presents" and the unit as guesses; 314 = dispose and 1026 = dollar replace them.)

Who read them before: the postscript was deciphered at the time (frame 0008, hand not identified). For P1-P6 no decipherment
was found on the film (roll 9 frames 0176-0199; roll 10 frames 0005-0016, 0042-0044, 0054-0056, 0070-0084; text layer of rolls
8-11), in Naval Documents vol. 6, in American State Papers, Foreign Relations vol. 3 (pp. 32-33 print only Lear's circular of
16 December) or in Irwin (pp. 168-169); Brighton's biography of Lear was not searchable and was not checked. The Madison Papers
editors hold a Lear family key; their printed Secretary of State Series has reached vol. 14, 1 April-30 September 1807
(University of Virginia Press, https://upress.virginia.edu/series/PJM, seen 14 Nov 2026), so a later volume may print a decoding.
This is the first reading known to us.

- **Lear, 9 March 1808.** The preliminary decode of the stained copy (`beling/round_2026-11-14_lear1807/lear_18080309/`) is superseded: the letter has a
  clean copy on frame 0087 and a decipherment of the time on frame 0014 itself. See "Lear's passages of 1808-09".
- **Pointer for the Eaton material.** The bare "Duplicate" copy of Hammuda Bey to Jefferson, 8 Sep 1802 (T303 roll 2 frames
  0302-0303) is a second coded copy of the letter in `eaton_18021009` (transcribed from the "Triplicate", frames 0299-0301). It
  was not transcribed here; it could settle the doubtful digits in that transcription (for example 1058?, 1350?, 371?-1184?,
  1432?, 610-564?).

### Reading review of the two Lear 1807 entries

Replaced on 22 Dec 2026: the review of PR #3046 (an AI agent, for the maintainers) recorded grade B for both, and grade A for the four passages of 1808-09.
What follows is the state before that.

Preliminary. `CONTRIBUTING.md` (14 Nov 2026): a reading merges only with a `reading_review` graded A or B,
"recorded by the reviewer, not by the author of the reading". The grades in `profile.json` (2 entries) were
written by Andrew Beling's own AI agents and are kept as preliminary grades: `by` is "Author's agents (Andrew
Beling, with AI agents)" and each note begins "PRELIMINARY: author's self-check, not a reviewer's grade. For a
maintainer to confirm or replace.", followed by the agents' own reading note. No grade letter was changed.
The seven other entries' reviews (integration review of PR #399) are upstream's and are not changed.

### Eight values for Lear's 1807 passages from the 1793 witnesses (issue #1138, 1 Dec 2026) [contributor's report, not checked here]

Willy Nilsson (GitHub WillyNilsson), with OpenAI Codex (gpt-6.2-astra), in https://github.com/dbourdeau/cyphersolver/issues/1138
(1 Dec 2026), aligns Pinckney's letter of 15 Aug 1793 (M30 roll 2, frames 0135-0136) with its clear transcript in PTJ 26
(Founders Online, Jefferson 01-26-02-0620), and uses the interlinears of 25 Sep (frame 0148), 25 Nov (frames 0178-0179) and
17 Dec 1793 (frame 0183), to propose for the unread groups of Lear's 8 Nov and 31 Dec 1807 passages: **7 = notwithstanding**
(frame 0135 line 14 g12; Lear P1 g21, P6 g2), **1232 180 = effect**, kept as one two-group value (frame 0136 R5 g14-15, "the
full effect of the treaty", and frame 0305 before "upon the court of Spain"; Lear P2 g17-19 "effected"; so 180 cannot be
"pos" in P3 "[?dis:1477][?pos:180]ed", which he would read "affected", 1477 having no gloss of its own), **1324 = ged** (urged;
P3 g5), **827 = country** (194 827 "this country" three times on frame 0135; P6 g54), **61 = occasion** (frame 0135 line 17,
after 616 194 "on this"; P6 g66), **1318 = dre** (1318 1466 "drew", frame 0148; P6 g6 "dreads"), **731 = count** (616 936 731
1518 "on account of", frames 0178-0179; P6 g32) and **264 = where** (264 1527 "whereby", frames 0178 and 0183; P5 g29). Credit
as asked: "OpenAI Codex (gpt-6.2-astra, Ultra) performed the document comparison and proposed the readings. Willy Nilsson
(@WillyNilsson) initiated and coordinated the work."

Checked against the repository only (2 Dec 2026, review of the issue): every group and position he cites stands in
`transcription/pinckney_m30.tsv` and `beling/round_2026-11-14_lear1807/decode_v5.tsv`, and the 1793 neighbours fit key v5
("si-tu-ation [7] al the", "the ful [1232 180] of the treat-"); all eight groups are "unknown" in key v5 and guesses or blanks
in `texts/lear_18071231_reading.txt`; 264 = where[by] and 1318 = drew are already in the October `key.tsv`, and 61 sits beside
"occasion" in Eaton 1801 (`beling/witnesses/eaton_1801-05-25/spans.tsv`). Not checked: the PTJ clear text of 15 Aug 1793 at
the places named, and the frame images (founders.archives.gov and catalog.archives.gov were not reached from the session).
**Decision by Daniel Bourdeau, 2 Dec 2026:** recorded as a contributor's report; the values are not applied (no change to
`local_values.tsv`, the readings, read_share or class) until that outside check is made. When it is, they go in as local
values with their 1793 source, key v5 unchanged.

#### Outside check attempted, 3 Dec 2026: blocked, nothing applied

One AI reader (Claude), 3 Dec 2026, with founders.archives.gov allowed in the session's network. The PTJ text of Pinckney to
Jefferson, 15 Aug 1793 (Founders Online, Jefferson 01-26-02-0620), could not be read: both the document page and the
Founders API (`/API/docdata/...`) answered with an AWS WAF bot check (HTTP 202, `x-amzn-waf-action: challenge`, empty
body), retried once a second apart; no browser session (Claude in Chrome) was available to this agent, and no CAPTCHA or
challenge was attempted. The NARA frames (catalog.archives.gov, frames 0135, 0136, 0148, 0178, 0179, 0183, 0305) were refused
by the session's network. The edition text Andrew Beling aligned on 10 Nov 2026 (`beling/key/scripts/code16_align_cribs_2026_11_10.py`,
`sources/raw/pinckney_edition_texts_2026-11-10/1793-08-15_TP_to_Jefferson_FO.txt`) was not committed, so it could not stand in;
none of the eight groups is among the values his aligner accepted (`beling/key/code16_aligned_values.tsv`), which neither
supports nor contradicts them (his acceptance rule needed known groups on both sides or two agreeing occurrences).
Result: not checked; none of the eight values applied; `local_values.tsv`, the readings, read_share (0.792 and 0.777) and the
class are unchanged; the report and its credit stay as recorded above. Next: open 01-26-02-0620 in a browser session and
compare its words at the five places on frames 0135-0136 (line 4 g3-4 urged; line 14 g12 notwithstanding; lines 10, 15, 26
this country; line 17 g11 on this occasion; R5 g14-15 the full effect of the treaty).

#### Values applied, 3 Dec 2026: Andrew Beling's check of the 1793 clear text (issue #1138)

Andrew Beling (GitHub ajbeling), in https://github.com/dbourdeau/cyphersolver/issues/1138 (3 Dec 2026, 02:15 UTC), reports that
he checked all eight values against the PTJ text of Pinckney to Jefferson, 15 Aug 1793 (PTJ 26:673-675, on Founders Online) and
the NARA images (M30 roll 2 frames 0135, 0136, 0148, 0178-0180, 0183, 0305; M23 roll 9 frames 0182-0197). He quotes the clear
words at each place: "Neutral situation, notwithstanding all the deductions", "the full effect of the treaty of peace", "I have
urged every thing", "this country" (three times), "on this occasion, prudence", the gloss "drew", "on account of the algerines",
"whereby". He says all eight hold, and that the cut inside 1324 494, 1318 1466 and 1232 180 is inferred. Two more places from
him, checked here against `transcription/pinckney_m30.tsv`: frame 0136 L3 "materia-ly ben [1232] it(t) ing 894 1262" stands as
70 675 1230 1232 1362 134 894 1262 (ben-ef-it-ing), so 1232 = ef and 180 = fect, and 894 = only (a local value from the 1808
pencil) gains a second witness; frame 0136 L12 "their treat [489] I told him" stands as 332 290 489 753 1292 1475 525. 489 cannot
be "ies" in both places: in Lear P5 800 = s follows it ("difficult-[489]-s"), so 489 is "ie" or "ies", a doubtful division.

Every position he quotes matches our transcription. Our session still did not see the PTJ text or the frames (Founders Online
bot check). **Decision by Daniel Bourdeau, 3 Dec 2026:** Andrew Beling's check, by a second party who did not make the proposal,
is accepted as the outside verification, and the values go in as local values with their 1793 basis; key v5 stays frozen.

- **Where.** `local_values_1138.tsv` (target root, a project file in the format of Beling's `local_values.tsv`). Beling's
  `beling/round_2026-11-14_lear1807/local_values.tsv` is listed in his `beling/SHA256SUMS.txt`, so it was not edited; the new
  file extends it for the two Lear readings only. Values: 7 notwithstanding; 1232+180 effect (one two-group value; 1232 ef and
  180 fect from 0136 L3); 1324 ged; 827 country; 61 occasion; 1318 dre; 731 count; 264 where; 489 ie(s), doubtful (kept as a
  guess in the reading). Credit: proposal Willy Nilsson, with OpenAI Codex; check Andrew Beling.
- **Readings.** `texts/lear_18071108_reading.txt` and `texts/lear_18071231_reading.txt` edited by hand with word° marks (Beling's
  `scripts/decode_lear1807.py` is a contributor's script and was not run; `texts/lear_1807*_decryption.txt` and `decode_v5.tsv`
  still show these groups as `?`). 11 group occurrences gain a value (7 twice, 180 twice, 1232, 1324, 827, 61, 1318, 731, 264);
  the open groups go from 48 to 37. P3 now reads "not wel(l) [?af:1477]fect°ed toward us", "affected", 1477 = af a conjecture
  (one occurrence, no gloss); P1 reads "since our late difference [511] with notwithstanding° his pro[?fes]sion to the [34]",
  where the frame of the sentence is still unclear.
- **Recount** (`research/reading_audit/v10_relabel.py` share(), as before): 8 Nov 0.792 -> 0.833 (20 of 24), 31 Dec 0.777 -> 0.830
  (161 of 194); the nine reading files 1,565 of 1,653 (0.947, was 1,553 of 1,652). The Lear texts stay read in part; the class
  (already solved) and the method do not change.

## Lear's passages of 1808-09, and values and corrections from them (Andrew Beling, 22 Dec 2026)

Contributed by Andrew Beling, with AI agents (Claude Opus 5.6); everything is in [`beling/round_2026-12-22_lear1808/`](beling/round_2026-12-22_lear1808/README.md). This is a
follow-up of corrections and coverage, not a new decipherment.

**Who read them before.** 9 March 1808: a clerk's slip headed "Decyphered." on frame 0014, printed in clear by the Madison Papers editors (Founders
Online 99-01-02-2797). 26 May 1808: pencil at the foot of frame 0044; the editors print the numbers only (99-01-02-3118). 12 August 1808: printed in
clear by the editors (99-01-02-3409) without a word that it is in code; the copy on the film (frame 0126) has no decipherment. 12 March 1809: pencil over
the numbers; not found in print. Our note of 14 Nov that 9 March 1808 was unread was wrong.

**Counts** (words with `research/reading_audit/v10_relabel.py` `share()`; groups with `decode_enlarged.py`):

| Document | Words read, holes: before | after | Groups with a value: before | after |
|---|---|---|---|---|
| Lear 9 Mar 1808 | not counted | 93, 0 (1.000) | 89 of 114 | 114 |
| Lear 26 May 1808 | not in the folder | 30, 0 (1.000) | 31 of 39 | 39 |
| Lear 12 Aug 1808 | not in the folder | 26, 0 (1.000) | 28 of 34 | 34 |
| Lear 12 Mar 1809 | not in the folder | 23, 0 (1.000) | 29 of 36 | 36 |
| Lear 31 Dec 1807 | 161, 33 (0.830) | 173, 18 (0.906) | 220 of 253 | 234 |
| Lear 8 Nov 1807 | 20, 4 (0.833) | the same | 24 of 28 | 24 |
| Eaton 25 May 1801 | 244, 5 (0.980) | 245, 5 (0.980) | 151 of 196 | 158 |
| Pinckney 28 Aug 1793 | 38, 1 | the same | 43 of 58 | 43 |
| Other five readings | 1,102, 45 | the same | | |
| All | 1,565, 88 (0.947; nine files) | 1,750, 73 (0.960; thirteen files) | | |

"Before" for groups is key v5 with the older local values. The values that complete the four new passages come from those same decipherments, so
1.000 there says the passages are read, not that the key passed a test; by key v5 alone they have 88, 28, 28 and 28 groups. The readings of the glossed
letters show the clerks' words, so new values do not change them.

**31 Dec 1807, old and new** (value and where else it stands): make presents -> dispose (314); [?dollar]s -> dollars (1026); principal -> great (214), all three
from 9 March 1808; representa[?tions] -> representative (552 = tive, "alternative", Lear 1813); [?sy]stim -> systim (200, "system", 1795); [?pi][?ra]cy ->
piracy (705 "happiness", 1802; 956 "declaration", 1813); [?whom] -> whom (1154, "with whom I converse", 15 Aug 1793); difficult[?ie]s -> difficulties (489);
[?much surprised] -> [?sor]ry (1559 = ry, "carryed", 1793); self pre[?ser]vation -> preservation (962, "serviceable", 1801); [?nature] -> [?natur]e (940 = e);
[?least] -> least (1083, "at least", 1795 and 1801); [?call] -> call (606 = cal, "calculation", 27 Nov 1793); [?break] [?ou]t [?up]on -> [?bu]rst [?out] on
(1544 = rs). Two guesses are only better guesses: [?breach] -> [?event] of peace and [30] -> [?el]swhere. Neither is counted.

**Changes that make a reading worse:** one. Eaton's cru-855-ing (22 Oct 1802, L18) would now read "cru-who-ing". The image has 855; it is Eaton's slip
for 885 = is. The reading shows the word written over it and does not change.

**Key v5** stays frozen. Four of its values are contradicted: 1155 "dec" (co), 956 "ration" (ra), 1479 "evi" (vi), 762 "can" (hap; from 742 misread on
M31 0111). 640 = iu and 598 = es settle the two conflicts of the integration check of 12 Nov 2026; for 640 this rests on our inference that i/j and u/v
are one letter each. 1064 = ou, written also where the word needs u.

**Not done.** Pinckney's bare frames of 1793-95 were not read again as a whole; `m30_image_corrections.tsv` lists the twelve wrong or doubtful groups met on the way,
and there are surely more.

## William Loughton Smith, Lisbon, No. 22, 18 June 1799 (warrofua, issue #4038, 26 Dec 2026)

Found, transcribed and decoded by warrofua with Anthropic Claude (CC BY 4.0 by the statement in issues #3719 and #3726). Smith was the United States
minister in Portugal. Pinto, the Portuguese minister, tells him that Portugal is about to treat with the Ottoman Porte, and asks about an
alliance. Smith had just been named for Constantinople himself.

Files: `ct/smith_17990618.txt`, `texts/smith_17990618_decryption.txt`, `texts/smith_17990618_reading.txt`, `local_values_smith1799.tsv` (82 values that a clerk
wrote over the numbers in Smith's letters of 25 February and 27 December 1798, and corrections).

Count: 48 cipher words, 41 whole, 7 holes (85.4%): read in part. The holes are 91 (open), three values from the sense (1326, 991, 783), and three
numbers with one figure off or blotted (641, 373, 1350). 661 = van was from the sense until 26 Dec 2026 (40 of 48); see the next section.

Corrections to the key proposed there, not yet applied to `key.tsv` or key v5: 1326 is not "british" (British = 1346, written three times over the number in Smith);
1116 = ta, not en; 1142 = f, not ren; 152 = reason, not nor; 775 = lea, not bear; M30 roll 2 frame 0107 line 2 has 391, not 991.

Checked in the review: the numbers on frames 0183 and 0184, both pages, agree with the transcription (373 looks like 873). Frame 0182 and the clerk's words in the two
letters of 1798 were not opened. No decipherment of the time or print was found by the author; Rogers, *Evolution of a Federalist* (1962), was not opened.

## Values from Cathcart, O'Brien, Eaton and Pinckney's own letters (warrofua, issues #4235 and #4038, 26 Dec 2026)

`local_values_1800.tsv`: 79 values that key v5 and the older local lists lack or have otherwise, by warrofua with Anthropic Claude (CC BY 4.0). 49 stand by a word of the time, 30 come from the printed
clear text of the same letter. Sources: NARA M466 roll 1 (Tripoli, [catalog 211287554](https://catalog.archives.gov/id/211287554)) frames 0362-0364, 0459, 0460; T303 roll 1 (Tunis, [211976506](https://catalog.archives.gov/id/211976506))
frames 0019-0068, 0350; T217 roll 1 (Malaga, [211837893](https://catalog.archives.gov/id/211837893)) frame 0130; M30 roll 2; M31 roll 7; Newkirk, *Tripoli* (1901), pp. 152-154; Founders Online. Corrections to `key.tsv` and key v5 are listed at the end
of the file and not applied to the key files. The key is Andrew Beling's; these values add to it.

- **Pinckney, 28 August 1793:** 447 = twelve ("a 12 pounder" in Cathcart), so "Twelve regiments". 1846 on the first line is 1546+ (ment-s). Sir Char-les Gre-y is 672-1426 417-1258; before, 672 was taken for *Charles* and 1426 for *Gre*.
  By the key alone, without the editors' print, 35 of the 40 words are whole (29 before; counted again in the review). Not whole: em-bar-[k], [sho]rt, com-[man]-ded, the name ?55-at-s, [the]: three numbers cut in the fold, 305, and the name.
- **Smith, 18 June 1799:** 661 = van, "advance" over 1521.661.1369 (T217 frame 0130). William Eaton deciphered the same postscript with "advance" (28 April 1801, Founders Online). 41 of 48.
- **Lear, 31 December 1807:** oblige 313, sor 1549, work 268, bu 195, out 197 were guesses and now have a source. 178 of 191 (0.932).
- **Eaton, 25 May 1801:** "discriminate", not "distinguish" (957 1112 1093 1465 782).
- By the contributor, not repeated here: over 29 texts and frames, 4,970 numbers, 4,390 had a value before and 4,459 have one now. Words closed in Pinckney's letters of 5 July and 15 August 1793, and frame 0305 (23 February 1795) with one number open.
- **Frame 0305, line by line** (issue #4235, 27 Dec 2026): `frame_0305_decode.txt`, Pinckney's letter of 23 February 1795 in 178 numbers. 172 have a value from another letter; 89 (once), and 618 (twice), 1576, 1169 and 1202,
  which rest on the sense of this letter only, do not. The word 89 stands in "the [89] reason of this delay". Six numbers of `transcription/pinckney_m30.tsv` are corrected or added. The review decoded it again by script and saw the left page and lines 14-16 on the film.
  It is not one of the fifteen counted texts.
- **Newkirk p. 153** (same post): `newkirk_1901_p153.tsv` gives the printed words for the 24 values taken from the print. The review found each phrase in the archive.org text of the book. It also has the words for 447, 313, 1549 and, across pp. 153-154, 1496.
- Seen on the film in the review: M466 frames 0362 (partly, the page is blotted), 0363 (left) and 0459; T303 frame 0350; T217 frame 0130; M30 roll 2 frame 0140. The numbers marked "seen" in the file agree. The other places and Founders Online were not opened; Newkirk was opened on 27 Dec 2026.
- Not settled: 1326 (*met*, sense only), 991, 783, 946, 89, 258.

## William Eaton, Tunis, 2 September 1800 (warrofua, issue #4141, 26 Dec 2026)

Found, transcribed and decoded by warrofua with Anthropic Claude (CC BY 4.0). Eaton, consul at Tunis, tells Marshall that the Danes have bought a truce of four
months, and suspects that "all commercial Europe" encourages the corsairs "against so dangerous a commercial rival as the United States".

Files: `ct/eaton_18000902.txt`, `texts/eaton_18000902_decryption.txt`, `texts/eaton_18000902_reading.txt`. NARA T303 roll 1 ([catalog 211976506](https://catalog.archives.gov/id/211976506)), frame 0316 line 6, frame 0317 left lines 8-11.

Count: 17 numbers, 9 cipher words (*United States* counted as one), no hole: read (the floor for short texts is not needed). Values: key v5; 558 = ci from Smith's clerk; 940 = e from the round
of 22 Dec 2026 (key v5 lacks both).

- In print: Prentiss, *Life of the Late Gen. William Eaton* (1813), p. 185, prints an extract with "Danes" in clear and leaves out the passage with the other two places (by the issue; not opened here).
- Checked in the review: all 17 numbers on both frames agree. The `?` after 71 is the question mark of the sentence.
- Not checked by the author: *The Papers of John Marshall*, *American State Papers*, Eaton's papers at the Huntington. No person has checked it.

## Transcription doubts

- 12 Aug 1808, group 6, 1119 or 1179: 1119 by the enlarged image; two readings of three agree; 1179 = rn in Pinckney's letter of 5 Jul 1793.
- 9 Mar 1808, copy 0014, groups under stains (855, 673, 214, 108, 1300, 557): settled by the clean copy, frame 0087.
- 12 Mar 1809, 251: one reader first had 257; the enlarged image shows 251, and the clerk wrote "bru" over it.
- Lear Jan 1813, 981-L12, 1455?: second digit a blot; 1155 is likely (Me-x-i-co, 1155 = co); kept as doubtful because the image does not decide it.
- Bey 1802, "actually": 1064 by the enlarged image (was 1063). Pinckney 1795, M31 0111-R-13: 742 by the enlarged image (was 762).

## Remaining gaps

- Pinckney 28 Aug 1793, ?55 668 800 (a general's name ending -at-s; the editors' [Dunda]s) - blocker: illegible; the first digits of ?55 are in the binding gutter, and 668 = at in Eaton 1801, Pinckney 1795 and the Bey's letter of 1802, so the groups do not spell Dundas (234 time and 501 secret are closed: attested in Lear 1813)
- Pinckney 28 Oct and 18 Dec 1795 (M31 roll 7 frames 0111, 0177), line ends and several groups - blocker: illegible; binding gutter and a shadowed last line, the NARA JPEG is the only image
- Eaton 22 Oct 1802 (T303 roll 2 frame 0320), six interlinear words - blocker: illegible; blotted on the film; the passage repeats the 9 Oct postscript, which reads
- Lear 31 Dec 1807 (0.932), 14 groups with no value (guesses marked in the reading: among 441 twice, af 1477, possib 85, fol-low 1422 715, gle 1108, oon 431, el 30, natur 201, ph 857, turn 931, event 1031, dou 208) - blocker: no-key-material; none stands clearly in another Code No. 16 text we hold with a decipherment (208 is a doubtful reading under "If" in Eaton, 22 Oct 1802; 85 a doubtful one in Pinckney, 28 Oct 1795). The guesses are elements of Weber's list, but nothing outside the passage shows them. The key sheet (Lear family papers, unprinted), or a decipherment of this letter in a later Madison Papers volume, would settle them
- Lear 8 Nov 1807 (0.833), 4 groups: 594 (hur), 511, 1356 (fes), 34 - blocker: no-key-material; as above, and no other occurrence of the four numbers
- Code No. 16 groups without a value (about 1,600 elements; 537 in key v4, 549 in v5; 58 rows added or corrected on 22 Dec 2026) - blocker: no-key-material; the original key (Lear family papers) is unprinted and was sold in 2010 to an unnamed buyer (contributor's notes)
- smith_17990618 `1326` (meet) - blocker: open-codes: value from the sense, or one figure off or blotted
- smith_17990618 `91` (#) - blocker: open-codes: no value
- smith_17990618 `1543.783.642` (sl.ow.ness) - blocker: open-codes: value from the sense, or one figure off or blotted
- smith_17990618 `1465.1190.558.373` (in.de.ci.sion) - blocker: open-codes: value from the sense, or one figure off or blotted
- smith_17990618 `641` (bring) - blocker: open-codes: value from the sense, or one figure off or blotted
- smith_17990618 `991` (promise) - blocker: open-codes: value from the sense, or one figure off or blotted
- smith_17990618 `450.1350.606` (poli.ti.cal) - blocker: open-codes: value from the sense, or one figure off or blotted

## Escalation

- [x] siblings: all 15 coded Pinckney frames of M30 roll 2 (1793-1795) transcribed, seven with decodings; the six later letters of the code (Pinckney 1795 on M31 roll 7, Eaton 1801-02 on T303 roll 2, Lear 1813) transcribed with their decipherments (PR #399)
- [x] clear-pages: TJ's "copy so far only" Tr omits the coded section; the 15 Aug 1793 clear Tr and the 25 Nov 1793 "Explication of the Cyphers" (frame 0179) used as cribs for Code No. 16 values; no clear copy of 28 Aug exists in RG 59
- [x] known-keys: no key sheet of Code No. 16 is public (Weber: not located; the Lear family key is unprinted); King's code (king1797) compared number by number: no value the same
- [x] print: Founders Online (PTJ 26), Founders search for each number, web search for the size of Grey's force (Aug 1793): no number found; the 1802 printed translation of the Bey's letter used for its body
- [x] key-rebuild: Code No. 16 values collected from seven decoded Pinckney letters and applied (30 of 58 groups of 28 Aug attested); then Beling's key of 537 groups from the six later letters (39 of 58 attested)
- [x] retry: 447/497 re-read at 2x on frame 0140; every open group searched in all transcribed frames; 11 Nov 2026: the 28 Aug 1793 passage regraded with the six other Code No. 16 letters (PR #399), 447 and 672 searched in them (absent)
- [x] print (14 Nov 2026, Lear 1807): Founders Online Early Access prints the groups as numbers only; Naval Documents vol. 6, American State Papers, Foreign Relations vol. 3 and Irwin (1931) searched: not decoded there; the Madison Papers' printed series ends at 30 Sep 1807
- [x] clear-pages (14 Nov 2026, Lear 1807): frames either side on M23 rolls 9 and 10 and the 1808 letters paged; only the postscript has a decipherment (frame 0008)
- [x] clear-pages (issue #1138, Lear 1807): Willy Nilsson's eight values checked against the PTJ clear text of 15 Aug 1793 and the NARA frames by Andrew Beling (3 Dec 2026), our own attempt having been blocked by the Founders Online bot check; accepted and applied as local values (decision by Daniel Bourdeau, 3 Dec 2026)
- [x] siblings (22 Dec 2026): four more passages by Lear found on M23 roll 10 (1808-09), three with decipherments of the time; the text layer of rolls 5-14 searched for further Code No. 16 pages: none found (it shows no pencil glosses, and only the pages named here were looked at)
- [x] key-rebuild (22 Dec 2026): every group open in Lear's letters looked up in all glosses of the target and in the clear text of 15 Aug 1793; 14 of the 33 open groups of 31 Dec 1807 closed
