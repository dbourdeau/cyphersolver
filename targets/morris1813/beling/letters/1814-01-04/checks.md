# The letter of 4 January 1814 and its enclosure: what was done (18 and 19 December 2026)

Work by Claude Opus 5.5 (AI agents of Andrew Beling's project): the builder (18 Dec), an independent cold check (18 Dec), and a
second round (19 Dec) with one blind helper agent (Claude Opus 5.5), and a third round (19 Dec) that transcribed copy A's frame 0051
with one more blind helper (Claude Opus 5.5). The work through 19 December was checked only by AI agents. Images: free NARA images of
M31 roll 14 (frames 0038, 0039 fetched 18 Dec 2026; 0050-0057 held since 23 Oct 2026). Work folders:
`output/finish_morris1813_2026-12-18/` (builder), `output/coldcheck_morris1813_2026-12-18/`, `output/finish_morris1813_r2_2026-12-18/` (round 2), `output/finish_morris1813_r3_2026-12-18/` (round 3).

## What the frames are

- 0036, 0037 and the top of 0038 are another letter: "(Triplicate) Cadiz Friday December 17th 1813" (clear text on 0040-0045;
  another coded copy on M37 roll 2 391R-392L). It has a separate reading in this target.
- Copy B, "(Duplicate)": 0038 lower, 0039 ("4"), 0052 right ("5"), 0053 left ("6") and right ("7"), 0054 left ("8", headed
  "Dec. 17. 1813" for no visible reason). Copy C, "(Triplicate) Cadiz Jany 4th 1814": 0054 right (cover, with Morris's clear words
  written above some lines) to 0057 left top (the whole proposal). Copy A: 0050, 0051 left and right, 0052 left ("4"), the proposal
  only, to "guaranty speci-"; frame 0051 was transcribed by two blind readers in round 3 (19 Dec 2026; below).

## Round 2 (19 Dec 2026): every doubt re-read on the image, blind to the decode

The cold check found that 32 doubts had been settled after the decode was seen, mostly toward the sense, that 54 counted words
rested on groups still marked [?], and that about 90 doubts and the 62 differences on 0039 had no verdict. Round 2:

- **Rule first.** `SETTLING_RULE.md` (work folder; sha256 recorded with UTC times in `SETTLING_RULE.sha256` before any crop was
  viewed; amendment 1 before any crop of C or A). No web request, so no RFC 3161 stamp.
- **Places (272):** the 32 post-decode settlements (each put back to its pre-decode value), every group marked [?] (110), every
  difference of the builder's two readers that was settled on the other copies rather than on B's image (122), the interlined 354
  above 0038 line 8, the 62 differences on 0039, and 20 places where the cold check's blind reading differed (`image_verdicts.tsv`).
- **Readers:** this agent and one helper agent, each blind to the decode, the clear text and the other's answers, with grey crops
  (1.5x) of each place, the neighbouring groups as anchors, and a sheet of Morris's own digits from lines where both earlier readers
  agree. Each answered digit by digit (S sure, L likely, U cannot tell). Settled = same digits from both, no U. Exception disclosed:
  the helper's hand-back summary named its readings at S002, S074, S089, S102/S103, S159, S178 and S234 before this agent read them.
- **Result:** 88 of 272 places settled on the image, 184 not settled (they keep [?] in `transcription.txt`, with both readings).
  Most open places are Morris's open 6 against 0 (both readers), his 1 against 7, and blots or gutter cuts.
- **The 32 post-decode settlements:** 1 stood on the image (524 -> 521, cer-tain); 10 reverted, the image showing the digit first
  written (1104 not 1164 very; 1304 not 1364 State; 1260 not 1266 now; 1357 not 1351 sons; 757 not 751 dist; 1057 not 1051 those;
  1157 not 1151 UV; 1357 not 1351 in Jefferson; 457 not 451 poli; 299 not 279 ter); 21 not settled, of which both readers' best
  reading is the pre-decode value at 8, the post-decode value at 2 (196, 406) and the same digits at 1 (1564^), and the readers split
  at 10. None of the 32 is now settled by the decode.
- **The cold check's 54 words:** 15 now rest on groups settled on the image; 7 are read as one-digit slips (README rule of 14 Nov
  2026); 13 rest on a group not settled but counted under the README sentence "Where the digit cannot be told on the image between the
  key's own group and the slip, the word counts as read either way" (syllable groups whose candidates are the key's group and a
  one-digit neighbour); 19 are holes in copy B alone (all but a few carried by copy C).
- **0039:** of the 62 differences, 16 settled, 46 not. Several 0039 words the 31 Oct 2026 reading counted become holes in copy B
  alone (for example soon, Cortes, organized, effectuate, President); 1351/1357 (son/speci) was read 7 by both readers in Madison,
  Jefferson and "as soon as", where the 1 Nov 2026 rereads (made with the clear text in view) had 1.
- **Group 354** ("has"), interlined with a caret above 0038 line 8, is restored in the transcription.

## Copies C and A

- **Where:** at every word that is a hole in copy B after the verdicts, at every hole the builder's reading had, and at the ten
  holes of the 0039 reading (155 places; `collation_three_copies.tsv`). Copy A's frame 0051 was not read in round 2; round 3 transcribed
  it in full (below).
- **How:** the helper read each place on C's and A's own images, blind to the 31 Oct 2026 one-reader transcription of C and A; a
  group is settled when the two agree with no U; where they differ this agent read it as a third reader (for P001-P059 not blind to
  the 31 Oct values). 228 of 264 C/A readings agreed with the 31 Oct transcription at once.
- **Agreement in general:** 100 undoubted groups of B chosen at random (seed 18121814): copy C has the same group at 90 of 98 places
  located (reader 2 on the image; 95 of 98 by the 31 Oct transcription); of the 8 differences two are cut groups, one a misplaced
  read, and five real: C has 1481 (hil) where B has the slip 1181 in annihilate, 102 for 1102, 365 for 364, 776 and 1093 against
  775 and 1092. Copy A has the same group at 31 of 31 (`copy_agreement.txt`).

## Round 3 (19 Dec 2026): copy A's frame 0051 transcribed and collated

- **Image.** NARA M31 roll 14 frame 0051 (copy A, pages "2" and "3", 28 lines each), the free NARA image held since 23 Oct 2026
  (`sources/raw/erving_duplicate_cipher_1814_2026-10-23/M31-014-0051.jpg`, sha256 8b88313284d8...). No web request.
- **Blindness.** Before transcribing, the nine holes of round 2 in this range and copy B's and C's groups there were written to a
  folder set aside and hashed (round 3 work folder, `aside/`). Reader 2 (helper) saw only the image, line crops, round 2's digit
  sheets and the format. Reader 1 (this agent) had seen the nine hole words (not their groups) while finding the frame, and round
  2's digit sheets, which show copy B's groups of 0052R L13, 0053L L2 and L6, 0053R L10 and 0054L L3; five of those lines fall in
  frame 0051's range, so agreement there is reported apart. Neither reader saw the decode or the clear copy while transcribing.
- **Readings.** Both readers transcribed both pages in full from the same four-line crops (`copyA_frame0051_reader1.txt`,
  `copyA_frame0051_reader2.txt`). Of 1,342 aligned group places, 1,215 had the same likeliest reading and 1,165 the same reading
  with no digit marked "cannot tell". The other places were grouped into 144 sites. Both readers read each site again on
  enlarged crops before seeing the other's answer, digit by digit (S, L, U), under round 2's `SETTLING_RULE.md`, unchanged.
- **Verdicts.** Six sites were settled whole and one more group inside a site. In all, 1,170 of 1,336 group places are settled.
  The other 166 keep [?] with both readings (`copyA_frame0051_transcription.txt`, `copyA_frame0051_verdicts.tsv`). Most of the
  open places are Morris's open 6 against 0, 1 against 7, 4 against 9, faint groups and blots. Reader 1 marked "cannot tell" at
  most sites, and under the rule that alone keeps a place open.
- **Collation** (`collation_copyA_frame0051.tsv`, `copy_agreement.txt`). Frame 0051 runs from copy B 0052R L15 to 0053R L16 and
  from copy C 0055L L26 to 0056L L24.
  - Copy A's settled groups equal copy B's settled groups at 1,067 of 1,124 aligned places (0.949). Without the digit-sheet lines
    the figure is 1,002 of 1,057 (0.948).
  - They equal copy C's groups (the 31 Oct 2026 one-reader transcription) at 1,077 of 1,147 places (0.939).
  - At the 1,101 places with unflagged groups in all three columns, all three agree at 1,020. A and B agree against C
    at 25, A and C against B at 16, and B and C against A at 38. All three differ at 2. The 20 December check excluded
    13 further A and B agreements where the sole C transcription marks the group doubtful. The readings are unchanged.
- **The nine holes in the range:**
  - *ancient* (0053R L14) is closed, carried plainly by A. A writes 49 528 393 (an-ci-ent), settled by both readers with no
    doubt digit. B and C both write 449 (point) for 49.
  - *not* (0053L L9): A writes 1206 (faction), settled, as B and C do. The key's group for "not" is 1260, so the same
    transposition stands in all three copies.
  - *are* (0053L L10): both readers read A's group as 981, the same as B and C. It has no value in the key (are = 984). The group
    is not settled (reader 1 could not exclude 951). A does not carry the word.
  - *[264]* (0053L L5): A writes 264 too, settled, after a monarch-group not settled (1567 or 1367) and 95 (B and C have 953). The
    unread 264 stands in all three copies.
  - *named* (0053L L22): A writes 953 930 (Y mean), settled, the same as B (C has 95 930). A does not carry the word.
  - *his* (0053L L26): A writes 1284 (sub), settled, as B and C do (his = 1484). The slip stands in all three copies.
  - *those* (0053R L11): A's group is not settled. Reader 1 reads 105 with perhaps one more figure; reader 2 reads 1057 (thro).
    The key's group is 1051. The word is open in all three copies.
  - *collected* (0053R L8): A writes 540 1018 (col-ect), settled, as B and C do.
  - *declare* (0053R L10): A writes 711 156 (dec-large), settled, as C does (B has 711 157).
- **Words round 2 took from copy C in this range** (32 words; round 3 work folder, `work/C_words_vs_A51.tsv`):
  - A has C's group at 24 of them, so it carries those words too.
  - A's group is not settled at 7 of them.
  - A differs at 1: legitimacy, where A writes 1080 (traction), one digit from C's 1086 (le). A's own slip; the word stays from C.
  - No word changes.
- **A variant against the reading.** At "can not exist" (B 0053L L1), A writes 1266 (now), settled by both readers. B and C
  write 1260 (not). The reading keeps copy B's word.

## The two counts as first reported on 19 December

| Reading | File | Coded words | Holes | Share (word_share.py) | Upstream v10 measure_text |
|---|---|---|---|---|---|
| Copy B alone | `reading_copyB_alone.txt` | 1,991 | 159 | 0.920 | 0.929 (2,171 words, 167 holes, not split) |
| Three coded copies (B base; C or A where B gives no word), round 3 | `reading.txt` | 1,990 | 35 | 0.982 (0.9824) | 0.983 (2,430 words, 43 holes, not split; the header line is counted) |
| Three coded copies, round 2, superseded | (round 2 work folder) | 1,990 | 36 | 0.982 (0.9819) | 0.982 (2,424 words, 44 holes) |
| Builder's count of 18 Dec, superseded | (work folder) | 1,991 | 56 | 0.972 | 0.973 |

The 20 December check supersedes the earlier counts. The headings of the base and collated texts now both use
the standard prefix, so `word_share.share` omits them automatically.

## Five groups in the enclosure

The enclosure to Morris's dispatch of 4 January 1814 describes how a president had formed
a model. The two strips in `winter_recheck.tsv` show this same clause in two coded copies.
The pointers enclose four groups. Include the preceding group to see where the word starts.

| Image label | US National Archives, M31 roll 14 | Image evidence |
|---|---|---|
| X01 | A, 0050 line 19, groups 24–28 | The loop of the proposed 9 descends. The last group is crowded at the edge. |
| X02 | C (Triplicate), 0055 left line 15, groups 1–5 | The middle figures run together. Compare the long downward strokes on the two occurrences of 797 on this line. |
| Base | B (Duplicate), 0052 right line 4, groups 6–10 | The filed base reading is `683^ 1324 136[?] 618 797`. |

On 20 December Andrew Beling favored 196 in X01 and X02 and drew attention to the fifth group.
His check followed the proposed readings. Two more AI readers (GPT-6), each given one wider
strip without the proposed numbers or words, both favored 196. The reader of A also considered
176 and could not settle the last group. The reader of C questioned the first digit of 196
and read the preceding group as 1324 where the first two readers had 1329. The earlier blind
reports stand as filed.

The proposed sequence is `683△ 1329 196 618 797`. These are five code groups, not five letters.
The triangle, transcribed `^`, marks a past participle. Thus 683 (*form*) with the triangle
gives *formed*. The other four values in the reversed sheet are *pu*, *rp*, *ose*, *ly*.
In contrast, 1324 gives *prom* and 136 gives *is*. This explains the proposed phrase
*formed purposely and intentionally*. It cannot identify the strokes. Multiple uncertainties
remain within the word, so *purposely* stays a hole pending a clearer copy.

## Final check, 20 December

(26 December 2026: one word more in each count, 1,821/1,991 and 1,950/1,990, with 981 = *are*; issue #4114.)

Copy B supplies **1,820/1,991** words. Comparing the three copies supports **1,949/1,990**. The other coded
sources are marked in `reading_three_copy_marked.txt`. Of the 130 marks, 120 identify C, three A, and seven a group
from C combined with B. The word consent already counts in B by the one-digit rule and is directly supported by
C's 393. The other 129 marks replace holes. B's [352] becomes the stop 362 in C, reducing the denominator by one.

The first recheck of the remaining seven places did not add any word. See the image comparisons in `seven_sites.tsv`.
An independent check then found alternatives attached to earlier digits as if part of a single number. We checked
all of copy B, corrected the four overlapping entries and the combined group on 0039, and regenerated the decode.
We also applied one test to every doubtful word in the winter letters. A syllable with one doubtful digit can count
if both alternatives give the word under the repository's rule. A second uncertain digit or a second repair rules it
out. That removes twelve words in B. The other copies support six of them.

- **Anglo-American** (F39.L14, S062, N01, N08). A 1101 doubtful and C 1565 doubtful. Remains a hole.
- **injuries** (F39.L15, S067, N02, N06). C 146 or 1416. A unclear. Remains a hole.
- **purposely** (F52R.L04, S101, X01, X02). 196 favored on review. See the five-group comparison above. Remains a hole.
- **philanthropy** (F52R.L05, S102 and S103, M01, M08). A and C agree on 427 121 49 1057. The last group is uncertain on both. Remains a hole.
- **Emissaries** (F52R.L05, S106 and S107, M02, M06). C F55L.L16 1043 568 649< = emi sa ry with plural. Counted from C.
- **Perdido** (F52R.L14, S123 and S124, M05, M07). A 423 734 then 51 or 57. C 422? 734 then 61 or 51. Remains a hole.
- **American** (F52R.L24, S136 and S137, A 0051). A F51L.L11 1565 1101 = America N, both settled. Counted from A.
- **aggrandizement** (F53L.L04, S146, N05). C F55R.L15 21[c] 829 733 966[55] 937, with 829 to 820 for ran under the one-digit rule. Counted from C.
- **faculties** (F53R.L05, S183, N07). C F56L.L12 1204 1177 115[5] = fac ult iest less t. Counted from C.
- **value** (F53R.L20, S209, M03, M04). C F56L.L27 and A F52L.L04 1154 1158 = val ve, U/V interchangeable. Counted from C.
- **usurpation** (F54L.L02, S226, N03, N04). The letters represented by group 414 remain uncertain in both witnesses. Remains a hole.
- **guaranteed** (F54L.L10, S241, N09, N10). C F56R.L17 supplies 338 for gu, then B 980 973 1020[c]. Counted from B+C.

See `winter_recheck.tsv` for the two image readings. Only the agreed groups enter the comparison.
The 19 December verdict labels are preserved in the earlier tables. This word-level check takes precedence.
The six additional holes require legible views of the original pages, as listed in NOTES.

## One-digit slips counted read

Earlier qualifying repairs retained in B include Ke, nt, mess, ced, tain, son,
qua, pri and ne. Further examples include poli (policy, 0039 and 0054L), str-o-ng, Madi-son
(twice), in-vol-ving, Me-x-ico (twice), Car-acas, dist-inguished, v-ulgarities, scand-al-ous, degrad-ation,
inim-i-cal, domin-ion-s, ter-ritories, sti-mul-ated, temp-orary, Reg-ency, ex-cited, relat-ive, fraudul-ent-ly,
Jeffer-son, cons-ent. Each is a syllable group one digit from the key's group, the word's other groups read.

## Remaining gaps of the three-copy reading (41 holes) and what would close them

- **Written the same, or slipped, in every coded copy that has the place (no-key-material; the words are known from Morris's clear
  copies, which are not counted as carriers):** enclosed (791 in B and C), unknown (1564 know, no 'un', B and C), presented (1310,
  no past mark, B and C), adoption (B and C), now (1260 not, B and C), thing (no group, B and C), sensibility (B and C), prudent
  (B 1306, C 1300), 1763 (B 1-8?-6-3, C differs, A 758), August (B 7, C 765, A 758), by (890 but, in B, C and A), causes (575 se, B, C
  and A), not (1206 faction in B, C and A; the key's not is 1260), his (0053L L26: 1284 sub in B, C and A), collected (540 1018 in
  B, C and A), declare (711 157 in B, 711 156 in C and A), named (953 930 in B and A, 95 930 in C), [264] (in B, C and A), case (575, B and A), sheltered (593, B and C),
  efforts (B and C), anti (49, B and C), whose (481, B and C). Twenty-three holes in all. (*are*, 981, was the twenty-fourth
  until 26 Dec 2026: the numerical half of the sheet gives *are*, and clerks of the time write it over that number; NOTES.md, "The number 981".)

- **Not settled on the image in any copy (illegible):** is (0038 L2, blot in B and C; Morris wrote "is" in clear above C's group),
  those (0053R L11: 1051 or 1057 in B and in C, and in A 105? or 1057, not settled; 0054L L17: 1051 or 1057 in B and in C), place
  (0054L L24, B 1430, C not settled).
- **Additional disputed words (6).** Anglo-American, injuries, purposely, philanthropy, Perdido and usurpation, listed above.
- **Closed in round 3:** ancient, carried by copy A's frame 0051 (49 528 393). Frame 0051 is now transcribed; no hole of the
  reading is left in its range for want of a transcription.
- **Seven further holes.** Two readers independently checked the other copies on 20 December. See `seven_sites.tsv` and the table in NOTES under Transcription doubts. Bonaparte, transformation, cultivation, obtained, acquired, renegados and [601.140.101.637] remain open. The film leaves one or both witnesses unclear at each place. A sharper image of 0052 and 0056 or another coded witness would be needed.

## Earlier work kept as it was

- Transcription before decoding: the builder's two readings (`blind_reader_transcription.txt`, `f38_lower_main_reader.txt`) and
  the settlements before decoding (`settle_B.tsv`, `settle_F38.tsv`). `settle_after_decode.tsv` is kept as a record; round 2 undid
  all 32 of its settlements and re-read them on the image.
- `collation_B_C.tsv` (builder) compared B with C's 31 Oct digits; `collation_three_copies.tsv` replaces it for the reading.

## Frozen measure of the key on the new pages (not a held-out test in the repository's sense)

Frozen before decoding (manifests and FreeTSA RFC 3161 receipts in the work folder `freeze/`: MANIFEST_v1 stamped
19 Dec 2026 00:07:46 GMT, MANIFEST_v2 00:37:11 GMT). Not a held-out test as the README defines it: the key is the surviving
code sheet applied unchanged, and the same pages were decoded once on 31 Oct 2026 with the same values. Pass mark set in
advance: recall >= 0.85 and precision >= 0.90 on 0052R-0054L, recall >= 0.80 and precision >= 0.85 on 0038 lower.

| Transcription | Pages | Recall | Precision | Shuffled max recall | Pass mark |
|---|---|---|---|---|---|
| blind helper, as written (primary) | 0052R-0054L | 0.840 | 0.890 | 0.054 | missed |
| blind helper, as written (primary) | 0038 lower | 0.733 | 0.810 | 0.058 | missed |
| settled before decoding (secondary) | 0052R-0054L | 0.895 | 0.925 | 0.057 | met |
| settled before decoding (secondary) | 0038 lower | 0.788 | 0.848 | 0.076 | missed |

The first run counted only 754 of about 2,600 groups: the scorer drops groups joined by dots. It was rerun with the dots
turned into spaces (nothing else changed); both runs are in `freeze/RESULT_v2.txt`. The misses come from the transcription
(Morris's open 6 and 1/7), not from the key: the settled text passes on the proposal pages, and every run is fifteen times
the shuffled level.

Who read it before: no complete contemporary decipherment was found on the coded copies; the text was known from Morris's clear copies (0046-0047, M37 roll 2
395-396, 0059-0064). Every word counted as read comes from the code sheet applied to a coded copy's groups; the clear copies were used
only to place the [?word] inferences.
