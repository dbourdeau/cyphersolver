# morsztyn1660: Jan Andrzej Morsztyn to Jerzy Sebastian Lubomirski, [Warsaw, after 20 July 1660], a three-alphabet number cipher with person numbers (DECODE R7517; lead 441)

Status: read in part (25 Dec 2026): 35 of 52 cipher words read (67.3%, strict count). All 17 unread words are person
numbers, and no key sheet or other letter in this key is known. Every letter and syllable of the cipher is read.

**Result first.**
- The cipher is a table of two-digit numbers. The plain numbers 22-99 run through one 26-letter alphabet three times,
  in order. Marked numbers (two dots, a bar) are syllables, also in alphabetical order. Numbers with a circle, and barred
  numbers from 63 up, are persons.
- A reader of the time wrote the clear words over 53 of the 115 groups. From those glosses and the order of the table
  the key can be rebuilt and the rest of the letters and syllables read (Mark Vladimir Prizmic published this first, on
  24 Dec 2026; our agents did it separately on 25 Dec, see Prior readers): **factia przeciwko** ... (a faction against ...),
  **cnota ma** (virtue has [enemies]), six times **y** (and) between the names, **dissimulare cum** (to dissemble with),
  **sequi** (to follow), **po sobie krola** (the King on his side), **sobie gwałtu** (do violence to yourself).
- Count by words: 35 of 52 (67.3%). If the glossator's "Królową" (the Queen) is accepted for °25, 37 of 52 (71.2%).
  Without the five words that rest on a loosely placed syllable, 30 of 52 (57.7%). By groups: 98 of 115 (85.2%), 11 of
  them nulls.

**Prior readers.**
- The glosses of the time give 18 of the 52 counted cipher words whole (19 with "Królową" for °25): *a chętni*, *magnum consilium*, *on musi partis*,
  *gwałtu nie ślubuję y za Królową bo to*, *kto iey zamisli przerwie*, and the syllable *di* of *dissimulare*.
- Stefania Ochmann-Staniszewska's edition, *Listy Jana Andrzeja Morstina* (Wrocław 2002), no. 117, pp. 175-176, prints
  this letter from the original and from a copy (Biblioteka PAN w Krakowie, MS 1065, pp. 217-218). It gives the same
  words in brackets for 51 groups (the copy's solutions; *a* and *di* are not printed) and prints every other number bare.
  Its notes name none of the persons. The edition dates the letter after 20 July 1660.
- **Mark Vladimir Prizmic**, *"Factia przeciwko": the key of Jan Andrzej Morsztyn's cipher letter to Jerzy Sebastian
  Lubomirski, after 20 July 1660, and its unglossed words*, Zenodo, 24 Dec 2026, https://zenodo.org/records/25615698
  (CC BY 4.0), published the key and the reading of the unglossed words first: 37 of 52 words, 18 of them without a gloss.
  Our agents worked on this letter from 25 Dec 2026 and did not see the paper. A search of their session records finds no
  mention of it before the maintainers named it on PR #4093 (26 Dec 2026, 05:33 UTC). We read it and its data file after
  that. The key and the reading here are therefore a separate second result, not a first one.
- What this folder adds: the order tests with shuffles, a second transcription made blind from the images, the list of
  nine places where the 2002 print differs from the manuscript, and the open question about °25. DECODE lists R7517 with
  no key or decipherment.

**Comparison with Prizmic's data file** (`transcription.txt`, `key.py`, `words.tsv`; compared by script, 26 Dec 2026):
- Transcription: the same 115 groups, with the same digits and the same marks. No difference.
- Key: of the 86 different signs, two differ. ¯38 is *wi* in his table and *wie* here (*przerwie*, glossed at the time;
  he reads the word the same way). °25 is *Królowa* in his table and unread here, because run 1.1 makes it masculine; he
  notes the same difficulty in his section 6.
- Counts: his 37 words are our 35 and the two places of °25. His 18 words without a gloss are our 17 and °25 in run 1.1.
- Print: he lists two differences from the 2002 edition (the missing 72, and ¨77 for ¯77). Both are among our nine.
- His table also fills syllable places that the letter does not use. We give only the signs that occur.

Related folders, other keys of the same correspondence: `targets/morsztyn1661` (R7518, Jan 1661) and
`targets/lubomirski1663` (R7519, Nov 1663). R7517's key reads neither of them, and neither of their keys reads R7517.

## Document
Archiwum Narodowe w Krakowie, Archiwum Sanguszków, teka 247/13, ff. 145-147, DECODE record R7517 (2 images). Page 1
(f. 145r) is in a clerk's hand. Page 2 is the written left half of DECODE image 2. The postscript and signature are in
Morsztyn's own hand. The cipher is in 13 runs: one person number alone, then runs of 4 to 23 groups, set in the clear
Polish text. The glosses stand between the lines of page 2 and under the last run of page 1, in a lighter ink.
The archive's images are not shipped in this folder.

## How the cipher works
Each sign is a two-digit number; the writer runs the digits together, so the runs are cut into pairs (every run has an
even number of digits, and every mark sits on one pair).

| numbers | value |
|---|---|
| 00-21 | nulls (those used fall between words: 02 07 09 12 13 15 18 20 21) |
| 22-47, 48-73, 74-99 | a ą b c d e ę f g h i k l m n o p q r s t u w x y z, three times |
| two dots over the number | a syllable: bo 06, bu 07, ci 22, co 23, cu 24, di 32, ko 42, kro 47, la 52, li 54, lu 56, ma 57, mi 59, mu 61, ni 70, no 71, nu 72, pa 79, po 82, prze 90, re 96 |
| bar over the number | a syllable or word: se 07, si 08, sobie 16, ta 19, te 20, ti 21, to 22, tu 23, wa 36, wie 38, za 48 |
| circle over the number; bar from 63 up | a person (°15 °21 °24 °25 °37 °45 °84 °85, ¯63 ¯64 ¯76 ¯77) |

Worked example, run 2.8 (glossed at the time):

| 33 | ¯22 | 32 | 53 | 46 | ¯48 | ¨59 | 67 | ¨54 | ¨90 | 40 | ¯38 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| k | to | i | e | y | za | mi | s | li | prze | r | wie |

*kto iey zamisli przerwie*, "whoever breaks her designs". 33 is k in the first alphabet, 53 is e in the second, 67 is s
in the second; ¯22 and ¨22 are different signs (to and ci).

## What was happening
- The letter's own clear text: a Cossack messenger from Lubomirski arrived after the King had left Warsaw; Morsztyn
  followed the King to Falenty; the Chancellor will issue the dispatch to Rome for 200 ducats and 20 for a dispensation;
  the King asks Lubomirski not to recall Mr Czaplicki from Brest; Lubomirski was to leave Janowiec the day before; the
  King sleeps at Pęchery and Warka, then rests a day at Janowiec while the court crosses the Vistula to Kazimierz.
  (Our image reading; the edition prints "100" for the 200.)
- Date: after 20 July 1660, when the King left Warsaw (the edition's dating of no. 117).
- The writer: Morsztyn had been Crown Referendary since 1658 (edition, introduction, p. 16) and signs R7518 "Morstin
  Ref. Kor." (Referendarz Koronny). The addressee, Jerzy Sebastian Lubomirski, was then Crown Grand Marshal and Field Hetman
  (edition, p. 87, note 3). The edition's introduction (pp. 16-19) places Morsztyn's letters of these years in
  the Queen's plan to have a successor elected in the King's lifetime (*electio vivente rege*), which the Sejm of 1661
  rejected.
- In cipher Morsztyn writes of a faction at court, a list of persons by number, a "great council" (*magnum consilium*)
  that should settle everything, and the Queen's designs. Which persons the numbers hide is not known: the letter gives
  no gloss for them, and we do not guess.

## Transcription
`transcription/R7517.txt`: 115 groups in 13 runs. The first reader transcribed them twice at different zoom. A second
agent then transcribed all runs blind, from image tiles only (no key, notes, reading or earlier transcription seen).
The two agree on all 115 groups, digit for digit. On marks they differ only at ¯23 in run 2.7 (see Transcription
doubts); the blind reader also flagged marks that sit under gloss ink. `transcription/glosses.tsv` lists the 53 glossed
groups with the letters written over them. `transcription/R7517_words.txt` divides the runs into words for the count.

The 2002 print (checked on its page image) differs from the manuscript in nine cipher places: it drops group 72 (*y*)
and the bar of ¯76 in run 1.5; it prints ¨77 for ¯77 (run 2.1), °37 for 37 in run 2.3 (the ring there is the gloss
letter *o*), 23 and 48 without their bars (run 2.7), 22 and 54 without their marks and ¨38 for ¯38 (run 2.8). In the
clear text it prints 100 for the 200 ducats.

## Tests
`scripts/order_test.py` (output `test/order_test_output.txt`), from the glosses only:
1. Of the 24 plain numbers with a one-letter gloss, 23 fit one 26-letter alphabet repeated every 26 numbers from 22;
   the 24th is 28, glossed *e* (no ogonek) where the alphabet has ę, as 54 is glossed *ę*: the glossator writes e for ę
   there. The same letters shuffled over the same numbers 100,000 times fit at best 10 (mean 3.3). The period itself
   comes from the glosses: e 27/53, i 32/58, m 35/87, s 41/67, y 46/72, n 62/88 are glossed 26 or 52 apart.
2. The 13 glossed dotted syllables are in alphabetical order (13 of 13; best of 100,000 shuffles 10), and so are the 7
   barred ones (7 of 7; 18 shuffles in 100,000 reach 7).

What each value rests on (`key/key.tsv`, column basis):
- **On a gloss at that number:** 24 plain numbers (28 with *e* for ę) and 20 syllables.
- **On a gloss of the same letter 26 or 52 away:** a 22 and 48 (a glossed at 74), c 25 and 51 (c at 77), u 69 (u at
  43), y 98 (y at 46 and 72), and the rest of the alphabet places of glossed letters.
- **On order alone:** the letters never glossed, ą b d f p q w x z; in the text f 55 (*factia*), w 70
  (*przeciwko*), q 39 (*sequi*). Each sits in a gap of one or two places between glossed letters.
- **On tight order of the syllables:** ci ¨22, cu ¨24 (beside co ¨23), la ¨52 (li ¨54, lu ¨56), no ¨71 (ni ¨70, nu ¨72),
  po ¨82 (pa ¨79), se ¯07 (si ¯08), ta ¯19, te ¯20, ti ¯21 (to ¯22, tu ¯23).
- **On loose order and context:** ko ¨42 (*przeciwko*), kro ¨47 (*krola*), re ¨96 (*dissimulare*), sobie ¯16 (two
  places, *po sobie krola* and *sobie gwałtu*). These five words are counted as read and also given apart.
- **Against the gloss:** ¯20 is glossed *ti* (*partis*), but the order ta te ti to tu with to ¯22 and tu ¯23 makes it
  *te* (*partes*), and ¯21 is *ti* in *factia*. The word is read either way.
- **Nulls:** 00-21 by rule; none is glossed.
- **Spelling of ¨70:** the glossator writes *ni* over ¨70 in *chętni*, which stands for *chętnie*; elsewhere the writer
  spells *nie* as ¨70 27 (ni + e). The word is counted as read in the cipher's spelling, as glossed. A stricter count
  that takes *chętni* as a hole gives 34 of 52.

The key was rebuilt here from the glosses and the order (`scripts/build_key.py`), not copied from the first reader's
working key, our own file of a few hours earlier on 25 Dec 2026 (not shipped). No outside key file was used. The first reader had read the runs before freezing a key, so there is no blind held-out test. The evidence is the order
test above and the sense of the unglossed runs.

## Reading
`reading/reading.pl.md` (Polish and Latin, with the clear text), `reading/translation.en.md` (English),
`reading/decryption.txt` (the key's output, unedited), `reading/reading_lines.txt` (the reading in the cipher's spelling,
for `docs/_replay.py`). `scripts/count.py` gives the counts (`test/count_output.txt`).

Cipher passages, in English: "[°25] told me that [°45] had warned him that a great **faction against** [°37] is
forming ... In general **virtue** always **has** enemies, when it does not suit the manners of the age; and in
particular [°24] **and** [¯77] **and** [¯76] [°21] **and** [°84] **and** [¯64] **and** [°15] **and** [¯63] [°85].
**And I willingly** draw the conclusion for your lordship. The remedies could be these. First, **to dissemble with**
[¯77] until the **great council** comes, by which everything will be firmly settled; otherwise **he must follow the
party of** [¯64], confound us, and without fail have **the King on his side** ... Second, to write some letter ... to
[¯63], who greatly wants it, and [°85] told me ... If your lordship does not **do violence to yourself, I do not vouch
even for the Queen** [°25, glossed], **for** whoever **breaks her designs** will be an enemy."

## Remaining gaps
- Eleven person numbers in 15 places (°15 °21 °24 °37 °45 °84 °85, ¯63 ¯64 ¯76 ¯77) - blocker: no-key-material; no gloss, and no other letter in this key is known (the other cipher letters of the file and of the 2002 edition use other keys and spell names out). What would settle it: the key sheet, or another letter in this key, in the Sanguszko or Lubomirski papers. A request to the Kraków archive for the rest of teka 247/13 and any key sheet has been drafted.
- °25 (two places) - blocker: no-key-material; glossed "Królową" (the Queen) at run 2.7, and the next words have *iey* (her), but run 1.1 has "Powiadał mi °25, że go przestrzegał" (masculine), so the gloss and the letter disagree; counted as unread. The same key sheet would settle it.

## Escalation
- [x] siblings: the other records of the file, R7518 and R7519 (`targets/morsztyn1661`, `targets/lubomirski1663`), and the 2002 edition's other cipher letters to Lubomirski (nos. 119-121) were tried: other keys. DECODE's neighbouring Kraków records from the Sanguszko and Lubomirski papers (catalogue 440, 442) use other systems.
- [x] clear-pages: the clear text of the letter was read whole; it explains none of the numbers. The copy BPAN Kraków 1065 is known through the edition's brackets, which give only the glossed words.
- [x] known-keys: the keys of R7518, R7519, no. 120 of the edition and `targets/wasowicz1662` (Lubomirski's correspondent of 1662) do not read R7517 (tried on 25 Dec 2026: no run gives words).
- [x] print: Ochmann-Staniszewska 2002, no. 117, read on the page; it prints the person numbers bare with no note on them.
- [x] key-rebuild: key rebuilt from the glosses and the alphabetical order of letters and syllables (`scripts/build_key.py`); the person numbers have no order to use (one doubtful anchor, °25).
- [x] retry: every unread group retried in context; none can be fixed without guessing, so none is counted.

## Transcription doubts
- ¯23 (run 2.7, *gwałtu*) - read: ¯23 (tu); checked: image, decode, transcription; a horizontal stroke at bar height runs over 23 but merges with the glossator's darker *tu*; the blind reader gave 23 with ¯23 as the alternative; the print has 23 bare. Plain 23 would be ą. The word is glossed *gwałtu* at the time.
- ¯77 (run 2.1) - read: ¯77; checked: image, decode, transcription; a bar over both digits with a small hook at its right end; both transcriptions read a bar; the print has two dots.
- °85 (run 2.6) - read: °85; checked: image, decode, transcription; the circle sits near a descender of the line above; both transcriptions read a circle; a person number either way.
- °37 (run 1.3) and 33 (run 2.8) - read: 3; checked: image, decode, transcription; °37 is a person number either way, and 33 (k) gives *kto*, glossed at the time; the writer's flat-topped 3, alternative 5 rejected by both transcribers (his 5 has a flag on a stem).
- ¨61 (run 2.3), ¨70, ¯48 (run 2.7), ¯22, ¨54, ¯38 (run 2.8), ¯08, ¯20 (run 2.3) - read: as marked; checked: image, decode, transcription; each mark sits directly under a gloss, in the darker cipher ink and placed like the marks of unglossed runs; both transcriptions read the marks; the blind reader flagged them as possibly gloss strokes.
- ¨71 and ¨57 (run 1.4) - read: two dots; checked: image, decode, transcription; ¨71 no and ¨57 ma give *cnota ma*; the left dot is short and dash-like; both transcriptions read two dots.
