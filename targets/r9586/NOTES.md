# Castelcicala to Naples, two undated letters in a second code (ASNa Esteri 2337, DECODE R9586, R9588)

Status: attempted, open (relabelled 7 Dec 2026 from "in progress": not being worked) (transcribed 21 Sept 2026, not attacked; the pencil glosses are an untried crib). Written up in docs/r9586.html as attempted, not solved.

Split on 14 Oct 2026 from `castelcicala1816` under the one-key rule (George Lasry, 14 Oct 2026): one entry per key.
The old entry included these two letters because they share the sender, the busta and the catalogue items (166 and
167) with Castelcicala's despatches in the Segreteria di Stato code, but they are in another code. The Segreteria di
Stato code is a different cipher, with its own page ([`targets/castelcicala1816/`](../castelcicala1816/),
docs/castelcicala1816.html). Shared material stays there: the DECODE metadata (`decode/`) and the images (`img/`,
git-ignored, not public domain; main checkout `targets/castelcicala1816/img/IMG_R9586_*`).

Catalogue items 166 (R9588) and 167 (R9586) were restored on 14 Oct 2026, narrowed to these records, as
"attempted, open". Removed 2 Nov 2026 as partly read on the strength of a few glosses, then restored the same day as
one entry, catalogue 166, because both letters are in one code (167 merged into it).

## The letters

- **R9586** (ASNa, Ministero degli affari esteri, busta 2337; catalogue 167): three pages, no number, address or date
  visible; signed "Castelcicala". 537 groups (`cipher/R9586.txt`), 240 distinct.
- **R9588** (same busta; catalogue 166): two pages, no number, Eccellenza or date; signed "Il Principe di
  Castelcicala"; the top four lines of p. 2 photographed blurred. 432 groups (`cipher/R9588.txt`), 220 distinct.

## The code

Numeric groups mostly 100–1100, plus a few 1405, 1415, 1657, 1697, 1698, 1858, 1930, 1952; dots between groups.
Frequent: 224, 1043, 1698, 294, 784, 319 (R9586); 294, 319, 1043, 269, 287, 456, 697, 101 (R9588). Many groups carry
short overbars, not all transcribed. Almost none of the 1400–2450 groups that dominate the Segreteria di Stato code;
the two letters share their frequent groups with each other, so they are one system. 344 distinct groups over both.

**Pencil glosses.** Sparse and faint syllabic glosses over a few runs, transcribed as `P:` lines in
`transcripts/R9586.txt` and `transcripts/R9588.txt`: e.g. R9586 p. 2 "se dell … cam bia … an … cut … ver", "ba li , che
non effett in o la sol tan za", "tta con … si … ri … chi … ed ella", "ei di san"; R9588 "tal … in che stato". They are
a possible crib, not yet aligned with the groups.

## Log

- 2026-09-21: transcribed with the rest of busta 2337; found to be in a different code; set aside.
- 2026-10-14: split from `castelcicala1816`.

## Remaining gaps

- R9586 and R9588 (different code, values 100-1100) - blocker: workable; a surviving key sheet is reported: BL Add MS 32297 ff. 76-77 ("Cifra Circolare. 1814. 1820.", DECODE R3586; companion index ff. 80-81, R3588), a 322-entry table by prabal-rje (issue #2015, 12 Dec 2026; his repo prabal-rje/branicki-1757, castelcicala-1817/). Applied to our transcriptions it decodes 528 of 537 tokens (R9586) and 416 of 432 (R9588), as he states (checked here 12 Dec 2026), and his readings are Feb 1817 (Franco- and Anglo-Neapolitan commercial conventions) and June-July 1817 (the 1667 Anglo-Spanish treaty); not checked against the sheet itself (DECODE and BL images restricted), no reading of ours is counted, and his files are not in this repository. Needs: his pull request, or a transcription of the table from DECODE R3586 by a person with access. Pencil glosses are not aligned here.

## Escalation

- [ ] siblings: not done beyond the busta 2337 sweep of castelcicala1816 (no other letter in this code found there)
- [ ] clear-pages: the pencil glosses are the only clear text; not aligned
- [ ] known-keys: the Segreteria di Stato key.tsv does not fit (other value range); a surviving key is reported on BL Add MS 32297 ff. 76-77 (DECODE R3586, issue #2015): the table applies to our transcriptions, not verified on the sheet, so not ticked
- [ ] print: not done
- [ ] key-rebuild: not done - align the pencil glosses with their groups, then extend by repeats
- [ ] retry: not done

## Issue #2015 (prabal-rje, 12 Dec 2026), closed unanswered on 17 Dec 2026

Four days after our comment of 12 Dec, with no reply and no pull request, so under the project's four-day rule the issue was closed. Still open:
1. A pull request only inside `targets/r9586/` (for example `targets/r9586/prabal_1817/`) with the key table, the verbatim decodes and the readings.
2. A small script that applies the key to `cipher/R9586.txt` and `R9588.txt` and prints the counts.
3. A count of words read for each letter (words, not tokens; unresolved or bracketed words are holes).
4. A note of what he opened, and the conditions of use of the images.
5. His credit line.
6. The pencil gloss "sol tan za" in our transcript of R9586 against "sos tan za" in his key at that place: is it one of his 34 glosses, and which way did he count it?

If the pull request comes: method "read after matching with key from external sources", solution credit to prabal-rje, transcription credit to Daniel Bourdeau, DECODE queue entries for R9586, R9588, R3586 and R3588 (nothing is sent to DECODE before then). He has not been credited in the profile until the table is verified.
