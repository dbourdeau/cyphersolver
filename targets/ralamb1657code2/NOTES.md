# Clas Rålamb and Gotthard Vellingk, Constantinople, 27 November 1657: the code of numbers and geometric signs

Status: read, from the decipherment written above the cipher at the time. That period gloss is what gives the reading. New
here are the rebuilt key, the transcription of every sign and of the clear text, and the edition with an English translation.

Work of 24 December 2026 by KubaFracek with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz. No human
palaeographer has checked the signs, the gloss or the clear text.

## Document

Stockholm, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/2/2 (catalogue 2258), image series 40008933.
One letter in Swedish from the envoys Clas Rålamb and Gotthard Vellingk to King Charles X Gustav, dated "Constantinopel
den 27 Novemb. 1657" and signed by both. It begins on the right of image 49 (leaf 45, clear text only), and runs over
images 50 and 51 to the left of image 52. The back (left of image 53) has a receipt note, "Præsent. [?Götheborg] den 29
Aprilis 1658". Viewer: https://sok.riksarkivet.se/bildvisning/40008933_00050 (and _00049, _00051, _00052).

Other images with this code: none seen. Images 40-72, 84-103, 105-111 and 117-132 were looked at as whole pages 1000 px wide on
contact sheets; drawn signs show only on 50, 51 and 52. The numbers on 87, 102 and 105, looked at closer, use groups of the other code
(73, 34, 10, 33). Images 1-39, 73-83, 104 and 112-116 were not looked at here.

## A different key from ralamb1657

The folder `../ralamb1657` (LcCompany/WAINUT, with later work by minimumnz and kvant) treats another code of the same envoys.
It has numbers only, two to four per letter. This one has two full alphabets, one of numbers and one of drawn signs. Of the
11 or 12 numbers that both keys value (three versions of that key compared), none has the same value: 17 is a here and i
there, 37 e and t, 99 l and a (`scripts/compare_keys.py`). So it is a separate key and a separate folder.
The number half was also compared with 33 key files of 16 other targets, mostly Swedish or of the 1640s-1670s
(among them kock1655, adolfjohan1657, lilliecrona1657, torstenson1645, the Rákóczi targets; cantersten1648 has no key file of that form and was not compared).
At most 2 of 14 shared numbers agreed. `catalogue.json` names no such code. DECODE was not searched.

## System

Each sign stands for one letter. Every letter has one number and one drawn sign, and the clerk changes between the two sets
freely, also inside a word. å, ä, ö and sometimes a are written as themselves. There are no nulls and no code words.

| | a | b | c | d | e | f | g | h | i | k | l | m | n | o | p | q | r | s | t | u | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| number | 17 | 29 | 15 | 8 | 37 | 66 | 4 | 2 | 22 | 80 | 99 | 72 | 14 | 6 | 19 | - | 44 | 24 | 90 | 13 | 3 | - | 52 | 88 |
| sign | V | AN | X | PI | L | T | OH | LA | TD | SB | U | SQ | ARC | E | UU | PP | RX | OX | Z | OV | DS | BX | XC | - |

The shapes behind the names are in `SIGNS.md`. q and x were met only as signs, z only as a number. q, x and the sign for b, y
rest on few places (1, 1, 3 and 2). Word division is not marked in the cipher; it is ours, helped by the gloss.

## Method and order of work

The order rests on our own record (`blind_transcription_pass1.txt` SHA-256 b26782623cca..., 11:55; second pass 0525fc603743..., 11:56;
`gloss.txt` 760ff19e7041..., 11:58; the key frozen 11:59, all 24 Dec 2026).

1. **Signs.** The brown gloss was masked by colour and the cipher rows were copied by shape. This was not a strictly blind step: the
   whole pages had been seen first at small size with the gloss on them, the mask left traces of it, and while copying, some words could
   already be guessed.
2. **Second pass** over the left page of image 51 (291 signs), from larger crops: the two passes differ in one place, a mark over
   an o (51L07 ö or o?); in one more (51L13) both have a doubt. The same reader made both passes within minutes, so this shows few slips of
   copying and is not an independent check.
3. **Gloss** read from the unmasked scan into `gloss.txt`, 46 runs. It was read after the signs, by the same reader.
4. **Key.** `scripts/fit_key.py` aligns signs and gloss letters by itself (no hand-made pairs) on images 50 and 52 (29 runs, 487 signs) and
   writes `key_frozen.tsv`. Hashes: `FROZEN.sha256`.
5. **Test** on image 51, both pages (17 runs, 350 signs): `scripts/heldout.py`.
6. Values settled after the test are marked in `key.tsv` with their reason.
7. Clear text, reading and translation were made after the test. Two web searches for a print came before the reading file was written; they
   showed no line of this letter.

After the freeze one line of `fit_key.py` was changed (`tot[x]` to `tot.get(x, 0)`), because the second control stopped with an
error. The key it writes is the same, byte for byte. Its hash is now ead79d89d85f9989..., so that line of `FROZEN.sha256` no longer matches.

## Test on the held-out page

Score: 1 minus the edit distance to the gloss, divided by the length of the gloss.

| | Score on image 51 |
|---|---|
| frozen key | 0.930 |
| values shuffled among the signs, 1,000 times | mean 0.082, best 0.231 |
| key fitted again on training glosses shuffled among the runs, 100 times | mean 0.209, best 0.549 |

Neither control reached the frozen key. Six of the 350 signs were not in the frozen key (19, 88, XC). Most of the rest of the distance is
spelling: the clerk writes *skrifft*, *åther-*, *opbryta*, *mundteligen* where the cipher has *skrift*, *åter-*, *upbryta*, *munteligen*. Four frozen
values were wrong or misleading (32, 52, a, and the missing difference of u and w); see `key.tsv`. One loss is our own rule: ü in the gloss is dropped by the
comparison. The gloss was read by someone who had already seen the signs, so the test shows that signs and gloss fit one fixed key, not that the gloss was read
independently.

## Result

837 signs, 147 cipher words. 145 come letter for letter from the key; two carry a mark for one letter (`scripts/check_marks.py`).
`decryption.txt` is the unedited output of the key.

The envoys report that they still have no leave to go. The new Kaimakam is without understanding or experience; to press harder might bring a dismissal
with half an answer. They have written to the Vizier himself. They hold back their reply to Prince Rákóczi and to his "locumtenens" Ákos Barcsai, who
accuse the King harshly: it will go off when they leave, with an earlier date put on it. They fear that the Vizier will leave the old maxims
of the Porte, "for he has been far too good an Austrian". In clear they report that the Estates of Transylvania have deposed Rákóczi, and that Tenedos and Lemnos have fallen.

## Repository checks

`_check_reading.py` prints "not a reading" (clean share 0.116). Its Swedish word list is of 1800-1920 and does not know the spelling of this
letter (*wij*, *medh*, *uthi*, *ähr*, *hafwe*). The reading is given as sentences with a full translation, for a person to judge.
`_validate.py` was not run: its Swedish model has to be downloaded from Project Gutenberg, and the certificate check of that connection failed on this
computer. `validation.tsv` is ready for it.

## Remaining gaps

- Sign 32, once (52L03, öst[32]rikisk) - blocker: too-short; the word wants e, which is 37 everywhere else, so it is probably a slip. Left open in the key.
- The clear word written above a struck word at the end of a line on 51 right ("Hwilke [?hwart] dee ähre ansedde") - blocker: illegible; small and blotted.
- Two places of the gloss, marked [?] in `gloss.txt` (after "uthi stort" on 50 right, and the first letter of "remonstrerat") - blocker: illegible; the signs there are clear, so the reading does not depend on them.
- An independent reading of signs, gloss and clear text - blocker: not-attempted; one AI reader made all of them.
- Images 1-39, 73-83, 104 and 112-116 for this code - blocker: not-attempted; earlier descriptions of them in `../ralamb1657` mention numbers only.
- Print: Callmer's edition of Rålamb's diary (1963) - blocker: not-attempted; not found online, so an appendix with this letter is not ruled out.
- The enclosed copy of the envoys' reply to Rákóczi and Barcsai - blocker: not-attempted; not looked for in the volume.

## Transcription doubts

- 3 (50L02, bådh[e]) - read: 3; checked: image, decode; the scan shows 3 with a point and no 7, the word and the gloss want 37 (e). Kept as written and marked in the reading.
- 32 (52L03) - read: 32; checked: image, decode; the figure is clear although a gloss stroke crosses it.
- 22 (50R04, first sign) - read: 22; checked: image, decode; the second figure is written over another one and blotted; the word is intett.
- o? (51L20) - read: o with no dots seen; checked: image, decode; a gloss stroke lies over the place; ö in sökia.
- ö (51L07, 51L13, 52L06 in ögonen) - read: ö, ö, o?; checked: image, decode; the dots run into the gloss line above.
- a (50R10 twice, 52L07) - read: a without a mark; checked: image, decode; the gloss of the first has elliest, of the second ähr, of the third wår.
- L (50R13, hofwet) - read: L; checked: image; in the masked crop it looked like UU, the unmasked scan shows that the right-hand stroke belongs to the gloss.
- U (51L17) - read: U; checked: image, decode; the right end is curled in like a 9.
- 6 with a heavy rising stroke, BX (52L02) - read: a sign of its own; checked: image, decode; x in maximer, once.

## Prior art

Searched on 24 Dec 2026: two web searches (Rålamb, Vellingk/Welling, November 1657, cipher, Barcsai) gave general work on the embassy and no
print of this letter. C. Forss, "Knowledge and Agency", Legatio 5 (2021), searched as a text for cipher, code and the date, has nothing on it.
Callmer's edition of the diary (Historiska handlingar 37:3, 1963) was not seen.

## Credit

The clerk who wrote the decipherment above the lines (1657-58) for the gloss; LcCompany (WAINUT) for the earlier target in the same volume, which
described the volume and left images 49-72 open; KubaFracek with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz, for this folder.

## Files

`transcription.txt` (signs), `SIGNS.md`, `gloss.txt`, `key_frozen.tsv`, `key.tsv`, `decryption.txt`, `reading.md`, `translation.md`, `validation.tsv`,
the two blind passes, `FROZEN.sha256`. Scripts, standard library only, run from `scripts/`: `fit_key.py`, `heldout.py`, `make_key.py`, `decrypt.py`,
`check_marks.py`, `compare_keys.py`, `make_validation.py`. Scans are not in git.
