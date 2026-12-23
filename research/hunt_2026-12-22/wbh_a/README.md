# Lane wbh_a: CAW-WBH I.301.8.660, parts 1 to 8

22 December 2026. The eight PDFs hold 1,095 pages: 140 in each of parts 1 to 7, and 115 in part 8. Every page was
seen on contact sheets, and every message with no known match was zoomed.

**Result (second round, after the key tests and the regrouping):** 117 ready messages in 57 ready records
(`ready.json`), and 25 items in `held.json`. `messages.json` lists the 117 messages one by one (pages, date, number,
route, opening and closing groups, the key test of each, and the group it belongs to). `check.py wbh_a` passes; the
literature note is a series note and repeats across records (warning only).

## Routes

- Page images: the PDFs from wbh.wp.mil.pl, as saved in the Wayback Machine. The coordinator downloaded them; this
  lane made no request to web.archive.org.
- Repeats: an index of adjacent cipher groups over the catalogue, the leads, and all target and research files, and
  (22 December, second round) the ready lists of wbh_b, wbh_c, wbh_d and nara_other as they stood. Two shared pairs
  mean the same message.
- Four web searches, for the 1920 SALAMBO traffic, the German wires, the 1921 SWET traffic and the Stockholm SOBOL
  traffic. No published reading was found.
- The local DECODE harvest has no record for this file.

## Key tests (second round)

Transcriptions and scripts are in `key_tests/` (`swet/`, `solnze/`, `salambo/`).

- **SWET**: all 32 SWET and SWET-like messages, and relay 179 found on the second reading, were transcribed in full and
  deciphered with the Russian table of `targets/swet1921` under its 55 held orders (fills 0-4), scored by Russian
  trigrams against 199 group-shuffled copies (`swet/test_log.txt`). Eleven read (L.167, 545, 809, 231, 232, 207, 116,
  157, 1903/s, 361 in German with the `swet1921_latin` table, and 45154 in fragments), and relay 179 reads: 12 held
  entries with their readings. One (the first-pass "242") is catalogue 9093. Eighteen do not read and form the SWET
  group record (641/s, Moscow 114, which is cut at the edge, and the headless 3/8 message stay single records); for ten of them the head is lost, so the test is weak. The German and French table and the indicated
  order alone were also tried; nothing.
- **SOLNZE** (four-digit): tables C1-C4 of `targets/solnze1921c*` against 2,000 random tables. 620, 116 (6015),
  4312/s (two receptions) and 322 read: 4 held entries. The Sevastopol four-digit message 1141/10 does not read with
  them nor with the pair tables natisk1920, sevastopol1921no53, burja1921, konsul1921, bandit1920, kaspij1921; nor does
  Kopp 126 w41 with the pair tables.
- **Letter transposition**: SALAMBO 44228, 50437 and 22910 and RAION 20, 42 and 410 transcribed in full and tried
  against all 79 held columnar orders (both ways; the SALAMBO ones also with one gap to the indicated cell count), and again with the second reader's
  script of wbh_b (`order_test/second_reader/`, 172 orders with column drift, 170 shuffled orders;
  `salambo/sr_log.txt`). A few top scores pass the shuffled maximum by a little; the decodes were read and are noise.
  None reads.
- **Not tested**, said in each record: German code (no codebook held), the other SALAMBO, RAION, VIOLET, DJIM and
  letter messages (not transcribed in full; orders are per message), FORUM, SOBOL, OLGA, MARTA, SLEZA, SOKRAT,
  six-figure, and the five-figure messages of no known system. kodst1920 (a Polish code of 1920) does not apply.
- **Persian** message (2/89): the code words run together in a cursive hand and cannot be transcribed reliably; held.

## Regrouping (user's rule of 22 December)

One ready record per key or system; a per-message transposition order is not a new key, but letter dispatches whose
transposition order is their own stay separate. Groups were joined only on evidence on the sheets:

| Record | Messages | Evidence |
|---|---:|---|
| German Foreign Office code | 16 | shared five-figure code groups (74181, 04483, 26070, 25712 91997 ...) with other German wires here, in the US copies and in the catalogue; Soviet messages share none or one |
| SWET, not read with the held table | 18 | 9 headings name SWET; 9 carry its counter group every 25 groups, most with a matching closing indicator |
| FORUM | 2 | named in both headings |
| Groups all beginning with 1 or 2 | 2 | code range |
| Six-figure field messages, Lwów telegram 2218 | 2 | group length and the same preamble |
| SOBOL | 2 | named in both headings |
| SALAMBO, one record per message | 21 | own order each |
| RAION, one record per message | 5 | own order each (one by indicator layout only) |
| DJIM, MARTA, OLGA, SLEZA, SOKRAT, VIOLET | 1 each | named in the heading |
| System not determined | 44 | single records: 16 German-addressed wires with no shared group, 8 letter messages, 20 others |

Kopp 126 w41 (4/114) is in the German group on its shared groups and address word, although it is signed Kopp; that
placement is open. Six messages are also in the US copies (nara_other): German 484, 485, 88, 486, 505 and the opening
of Stähler 613 (common opening only); each is noted in its record and in `messages.json`.

**Second reading of the figure records (22 December, `verified_figures.json`)** changed the table above:

| Record | Now | Why |
|---|---:|---|
| German Foreign Office code | 17 | Stähler 3453 (1/78) shares its vocabulary; 1/77 is not its first sheet but a SWET tail. Kopp 126 stays, marked uncertain |
| German-addressed wires, system not determined | 14, one record | no shared groups; one code or several cannot be told. Maltzan w155 stays apart: its groups repeat, so it is another kind of code |
| SWET | 19 | the 16 July Moscow to Prague message has the SWET counters. Ten headings name SWET |
| SOBOL and probable SOBOL | 6 | Lomonosov 5073 (six groups shared with catalogue 11229) and Chicherin 3667, 3669, 3670 (same relay as SOBOL 3668), marked probable |
| Czechoslovak code, Prague and Moscow | 2 | 977 and 2112 share two groups; probable |
| Soviet mission wires, system not determined | 5, one record | Mostovenko 25/s, Vorovsky 399, Rothstein 165, 641/s, Moscow 114 |

The headless Kopp message (3/8-9) is a second copy of SWET 630 (3/54, catalogue 669 and 9011, read in targets/swet1921)
and is held. The first reading took that copyist's 7 for 2, so the index missed it: other copies in the same hand may
hide the same way. A pencil reading of one word (приказ) stands on 7/95. Three "same message in the US copies" notes
(613, 88, 505) were wrong and are removed.

## Page account

Pages not listed here carry a catalogued message, a message in a project target folder, a ready message or a held one.
The pages of every ready message are in `messages.json` (and in the shelfmarks); those of the held messages in `held.json`.

| Part | Covers, blanks, versos | Pages with neither a catalogue page note nor a ready record |
|---|---|---|
| 1 | 2-5, 32, 75, 83 | 7 end of the message on p. 6; 8 second sheet of 11223; 10 = 6711; 16 = 6705; 19 = 6646; 33 = 9001/9002; 45 end of p. 44; 48 = 9101; 52-53 = 9062; 54 = 9066; 56 = 322; 57-58 = 184; 65, 67-71 = SWET 176-187; 103 = 8998; 105 = 6343; 109-112 = 313, 315; 113-114 = funkspruch 247 = catalogue 9093 (labelled 242 in the first pass); 117 = 689; 140 = 546 |
| 2 | 33, 62 | 17 end of 664/665; 23 = 313; 32 = 320; 44-45 = 590; 56-57 repeats of 596-600; 58 = 318/319; 63 = 609/610; 64 = 621; 66 = 731, 727; 67 = 727; 75 = 723; 79 end of 728; 91 end of p. 90; 93, 98 = 554; 115, 117-119 = 610, 611, 615 |
| 3 | 115-117 | 8-9 the lower message is held (second copy of 630), 9 below it = 669; 12-13 end of p. 11 and 649; 15 = 650; 18 = 326, 327; 26 = 560; 36 = 727; 54 = 630; 96 = 9049; 97 = 9052/9053; 108, 110 = 6274; 121-122 = 9066; 126 = tail (held) and 170; 127 ready |
| 4 | none | 31 = 290; 35 = 192; 36 = 286; 40, 42 sheets of the message on pp. 39-41; 48-49 = 276; 61-62, 88-92, 100 = 315; 74 = 271; 77 = 130; 82 = 308; 84 = 312; 93-95 = 263; 95-96 = 297; 111-112 = 329; 116 = 346; 117 = 9099; 134-136 = Moscow 187 |
| 5 | 73, 111 | 9-10 = 9174; 19 = 404; 24 = 378; 33 end of 6622; 45 end of 6547; 72 = 192; 78 held; 121 = 6645; 122 = 6644; 133-134 sheets of reception 3077, after 6646 |
| 6 | 32 | 1 = 10422; 23-24 = 6719; 28 = 6721; 31 = 786; 40 = 6813; 42-43 = 6724; 47-49 = 6811; 57 = 6890; 59-60 = 6891; 65-66 = 6692; 70, 80, 123 clear; 76-77 = 6814; 86 = 6815; 104 = 6894; 113 held; 115 = 6863; 117 = 6864; 120-121 = 6697 |
| 7 | none | 8-9 = 812; 22, 57, 94 clear; 59-60 = 11183; 65 = 6701; 98-101 = 11227; 119-121, 138-140 = 6771; 134 end of p. 133 |
| 8 | 22, 32, 34, 36, 38, 52, 57, 64, 97, 99, 101, 105, 107, 111 | 1-3 = 6770/6771; 9-10 = 6777; 13 = 6930; 16, 28, 33 = 6936; 30, 37 = 6937; 25-26 = 6769; 55-78 held; 79-82 = 11226 and clear; 87-93 = 6951 |

Continuation sheets were tied to a message by reception number, sheet mark and position. Where groups could be read
against a stored transcription, they were also compared by the index: 1/56, 2/75, 3/36, 3/54, 4/31, 4/116, 5/24,
5/72, 5/121 and 5/122. For the rest the link rests on the sheet marks.

`paging_notes.txt` is the raw log made while paging. Where it differs from this file, this file is right.

## Notes for the catalogue

- 1/113-114, read in the first pass as SWET 242, is funkspruch 247 of 17 April 1921, catalogue 9093; dropped.
- 2/19-20 and 3/6-7 are two receptions of one SOLNZE message (4066 and 4312/s); one held entry.
- 5/66 lower to 67 upper, SWET relay 179 of 16 June 1921, was missed in the first pass; it reads with the held SWET table (held).

- 1/8 completes catalogue 11223. It ends 05693 18542 09000, Angora no. 66.
- Second copies: 1/19 of 6646, 5/122 of 6644, 1/104 lower of 8998.
- Catalogue 9127 and the ready record DSHIM 73 share the number 73 but are different texts.
- 1/29 continues 11194: it opens with that sheet's last two groups, 75851 59104.

## Limits and what is left

- No page is left unpaged.
- Openings and closings of the ready messages were read a second time on 22 December (11 corrected); digits stay
  provisional. Only the tested messages are transcribed in full.
- The German group and the 14 undetermined German wires may rest on one code; the evidence on the sheets joins only 17.
- Not checked message by message: Tomokiyo, Lasry's list, Documents of Soviet Foreign Policy, Soviet-German Relations,
  Akten der Reichskanzlei.
- SALAMBO 70588 and 70183 share key family 70 with VIOLET 70679; not tested. The other SALAMBO, RAION and letter
  messages could be transcribed in full and run through the same two order tests.

## Second reader, letter messages (22 December 2026)

All 37 letter-cipher records (21 SALAMBO, 5 RAION, MARTA, SLEZA, VIOLET, the syllabic code-word message and 8 of no named
system) were transcribed in full twice, independently, from page images about 1,800 px high: `transcripts/rNN.passA.txt`,
`.passB.txt`, and `rNN.merged.txt` marking every letter on which the passes differ (agreement 75-100%, median about 95%).
Sheet II of SALAMBO 536 (part 5, PDF 127 upper, ending 47889 Kopp) was found and transcribed (`r07s2.*`). The neighbouring
pages (two before, two after) were looked at: no decipherment, translation or clear copy of any of these messages.
The openings and closings in `ready.json` were rewritten from the transcripts; `messages.json` still carries the first-pass
openings for these messages and is superseded by `ready.json` and `transcripts/` where they differ.

Tests (`key_tests/letters_sr2/`): wbh_b's second-reader order test (172 held orders and inverses, column drift, 170 shuffled
orders) on the consensus texts, at the transcribed length and at the cell count given by the indicator's last three figures
(which match the letter count of the complete SALAMBO, VIOLET and MARTA messages); nothing reads. Three drift-fit excesses
(SALAMBO 750 with the order of catalogue 9210, SALAMBO 764 with chicherin1920no7950, SALAMBO 50437 with kopp1920no627) were
followed up with a rigid one-gap fit (`gapfit.py`): only the first stays above its shuffled controls, and none decodes to
Russian. A shared-order screen over all 630 pairs (`shared.py`) found no pair that shares an order. `verified_letters.json`
lists the changes record by record. Nothing was moved to `held.json`.
