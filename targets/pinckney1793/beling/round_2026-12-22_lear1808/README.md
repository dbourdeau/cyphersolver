# Addition of 22 Dec 2026: four more coded passages by Tobias Lear (1808-09), and values and corrections for Code No. 16

Andrew Beling, with AI agents. This is a follow-up of corrections and coverage, not a new decipherment: three of the four passages were deciphered
by State Department clerks at the time, and the Madison Papers editors print two of them in clear. `../round_2026-11-11/code16_key_v5.tsv` is
unchanged (sha256 17e3a2ef...773a, checked by the script). Images are local to the contributor and are not committed.

## The passages (NARA M23 roll 10, Despatches from US Consuls in Algiers, RG 59)

| Id | Letter | Frames | Groups | Deciphered before |
|---|---|---|---|---|
| `lear_18080309` | to Madison, 9 Mar 1808 | 0087 (fair copy, all numbers clear); 0014 ("Duplicate", stained) | 114 | slip headed "Decyphered." on 0014; in clear in Founders Online 99-01-02-2797 |
| `lear_18080526` | to Madison, 26 May 1808 | 0044; 0098 (second copy) | 39 | pencil at the foot of 0044; numbers only in Founders Online 99-01-02-3118 (1306 misprinted 1906) |
| `lear_18080812` | to Madison, 12 Aug 1808 | 0126 ("Triplicate") | 34 | not on this copy; in clear in Founders Online 99-01-02-3409, which does not say the passage is in code |
| `lear_18090312` | to the Secretary of State, not named (address on 0168), 12 Mar 1809 | 0165 | 36 | pencil over the numbers; not found in Founders Online |

## Readings of the numbers

`readings.tsv` has two readings of every passage group by group, and the settled group.

- 9 Mar, 26 May 1808, 12 Mar 1809: read by one agent, then read whole by a second agent before it opened the first reading: one difference in 189
  groups (12 Mar 1809, group 21, 251 or 257; the enlarged image shows 251, and the second reader agrees). Copy 0014 has 1376 where 0087 has 1367, omits 930, and is damaged at 855.
- 12 Aug 1808: three readings, the first by an agent that had not seen the printed text. They agree in 33 of 34 groups. Group 6 is 1119 in the first
  reading and 1179 in the second; the third, made at high enlargement with both in view, settles it as 1119 (the third digit has an inked hook but not
  the wavy bar of Lear's 7). Independent of the image, 1179 is "rn" in Pinckney's letter of 5 Jul 1793 ("when co-rn is under the act of parliament
  price"), so it cannot be "fast".
- The clerk's slip of 9 Mar leaves out 214 "great" before "hopes" and 663 "the" before "present concession". The first digit of its "50.000" is
  blotted; the cipher has "fifty thousand".

## The values (`code16_values_1808.tsv`)

Each row names its places and its support: `several` (two or more places or documents), `gloss1` (one word of the time over one number), `word1` (one
place, the word given, the neighbours known), and `cut` where the division inside the word is inferred. They came in two steps: the four passages,
then a search of the target's own glosses and of the clear text of 15 Aug 1793 for every group still open in Lear's letters.
Four rows contradict key v5, which stays frozen: 1155 = co (v5 "dec"), 956 = ra ("ration"), 1479 = vi ("evi"), 762 = hap ("can", from a misread 742).
**640 = iu.** The three-way conflict recorded in NOTES (in / es / iv) goes away if i/j and u/v are one letter each, as in Weber's list, which
has "iu" and "ie" and no "ju", "iv" or "je": pre-iu-di-ces, iu-sti-ce, iu-d-g-ing, suc-ces-iv-e-ly, equ-iv-al-ent. In Pinckney's private letter of
27 Nov 1793 (frame 0180) 640 1565 450 1350 1112 is then iu-st poli-ti-c, "just politic & popular". The clerk wrote "in st politic" and supposed an error
for "deemed"; the Jefferson Papers print "inst politic" with that note. This reading is ours (inferred from the other words).
**598 = es** has two more witnesses (rich-es, 9 Mar 1808; bl-ess-ings, 15 Aug 1793, with the doubling caret); the "fourth" over it on M31 0111 is
then a slip of the encoder.

## The enlarged table over the whole target (`decode_enlarged.py`)

`python3 beling/round_2026-12-22_lear1808/decode_enlarged.py` from `targets/pinckney1793` (Python 3.10 or later) writes `decode_1808.tsv`, `coverage.tsv`, `changes.tsv`
(every place that changes, old and new, with the word of the time where there is one) and Lear's `ct/` and `texts/*_decryption.txt` files. Of the
162 places that change, 47 are in the four new passages. **One gets worse:** Eaton, 22 Oct 1802, L18, cru-855-ing, now "who" where the word needs "is". The image has 855;
Eaton wrote it for 885 = is. Three others first looked worse and were transcription errors (`m30_image_corrections.tsv`: 0178 line 12, 1068 for 1058;
0196 line 8, 220 for 320; 0136 line 21, 220 for 230). Pinckney, 28 Aug 1793, and Lear, 8 Nov 1807, do not change. Pinckney's undecoded frames stay "decoded, not read".

Because most values were taken from these same decipherments, full coverage of the four passages is not a test of the key. By key v5 alone they
have 88 of 114, 28 of 39, 28 of 34 and 28 of 36 groups.

## Corrected in the target

- `ct/pinckney_179510.txt` 0111-R-13: 742, not 762 ("they can offer"); `ct/eaton_18021009.txt`, "actually": 1064, not 1063 (act-u-ally). Corrected at
  the source, in `../witnesses/`, and rebuilt with `make_code16_texts.py`.
- Eaton, 25 May 1801, L06: 855 is "who", not "is"; the word over it, crossed by tails from the line above, fits "who is", not "professd".
- Lear, 31 Dec 1807: 15 places gain or change a value; see NOTES.
- Lear, Jan 1813, 981-L12 "1455?": the second digit is a blot; 1155 (Me-x-i-co) is likely. Inferred, so the transcription keeps its mark.
- `lear_18080309/` in the folder of 14 Nov (a preliminary decode of the stained copy) is superseded.
