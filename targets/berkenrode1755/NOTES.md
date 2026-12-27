# berkenrode1755: Lestevenon van Berkenrode, Dutch ambassador in Paris, two letters in his code, 19 October 1755 and 8 August 1756

Status: no write-up (results record only, 27 Dec 2026: the letter of 8 August 1756 was deciphered in 1756, and the letter of 19 October 1755 is decoded, not read). Read in part. Andrew Beling, with AI agents, 25-27 Dec 2026. **The letter of 8 August 1756 was deciphered at the time:** the clerk of the States General entered it in clear in the register of secret letters (1.01.02 inv. 11787), and it is read here through that copy. The letter of 19 October 1755 to Grand Pensionary Steyn has no clear copy that we could find, and the code book is lost; with the values of Berkenrode's other letters, 162 of its 409 groups have a value (39.6%; 161 from the image alone), so it is decoded, not read. Its blocker is outside: Berkenrode's own copy-book of 1755 and Steyn's papers, neither digitised. This folder holds both letters, the key rebuilt from the clear copies of 1755-1756, and the two key-source letters with their clear copies. No person has checked the transcriptions or the counts; what the AI checks were is under "What was checked".

[8 Aug 1756: reading](1756aug_reading.md) · [English](1756aug_translation.md) · [clerk's copy](1756aug_clear_copy.txt) · [19 Oct 1755: decode](1755oct_reading.md) · [English of the stretches](1755oct_translation.md) · [key](key.tsv)

> The news has come here that Admiral Hawke has appeared before Port Mahon with nineteen ships of the line, six frigates and a transport of about three thousand men. It is feared that he will turn to Corsica and occupy a harbour there.

(8 Aug 1756, from the clerk's copy; the cipher has "nearly three thousand", see the translation.)

## The letters

Nationaal Archief, The Hague. Open scans on the archive's site; no images are included here.

| label | letter | cipher | clear copy of the time | groups |
|---|---|---|---|---|
| 1756aug | Berkenrode, Compiègne, 8 Aug 1756, to "Hoog Edele Gestrenge Heer" (not named), signed original | [1.10.29 inv. 4266, scans 15 right, 16 left](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/4266/file/NL-HaNA_1.10.29_4266_0015) | [1.01.02 inv. 11787, scan 135 right (fol. 127) to 136 left](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/11787/file/NL-HaNA_1.01.02_11787_0135): "Ambassadeur van Berkenroode, dat 8 Augustus 1756, rec. 16" | 325 |
| 1755oct | Berkenrode to Steyn, 19 Oct 1755, copy of the time | [1.10.29 inv. 4241, scans 5 right, 6 left](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/4241/file/NL-HaNA_1.10.29_4241_0005) | none found | 409 |
| key source | Berkenrode to Steyn, Paris, 13 Nov 1755, copy of the time (`source_1755nov_cipher.txt`) | 1.10.29 inv. 4241, scan 8 right | same folder, scan 7 right (`source_1755nov_clear.txt`) | 143 |
| key source | Berkenrode, Paris, 12 Feb 1756, signed original (`source_1756feb_cipher.txt`) | 1.10.29 inv. 4266, scans 2 right to 4 left | same folder, scans 1 and 2 left (`source_1756feb_clear.txt`) | 523 |

The finding aid dates inv. 11787 "1756 januari - juni"; the folio holds letters of 5, 8 and 12 August 1756. The opening and closing words of the two letters are in clear and are left out of the transcriptions.

The two key-source letters are not read here as documents: they are the letters from which the key was made, set against their clear copies, and they are open to anyone who wants to post them.

## How the code works

A one-part code (words in alphabetical order) of 3-figure numbers in nine series of about 1,000, told apart by a mark: none (a-b), one stroke (b-d), two strokes (d-h), three strokes (h-m), bar (m-o), tilde (p-s), caret (t-v), caron (vr-z and the number words), two round dots (names). A group with its first figure struck through holds names and affixes (s304 *ge*, s299 *be*, s308 *ont*, s324 *lijk*, s322 *zig*). A dash after a group marks an inflected form (geinformeert, gevonden). "ij" sorts as y. The code is not strictly alphabetical in places (*zullen* before *zulk*).

**The letter section.** Unmarked numbers 1-240 spell names and words letter by letter or by syllable. Unlike the word series, this table does not carry over from one letter to another: in 12 Feb 1756 the same number stands for different letters (unmarked 81 for n, m and u; 70 for s and r), and in 8 Aug 1756 125 is both a and r. No fixed table, line-wise shift or simple running key fitted (all tested, best fit at chance).

In the transcriptions a group is written mark + number: n = no mark; 1, 2, 3 before the number = one, two, three strokes (1791 = one stroke, 791); b bar, t tilde, c caret, v caron, d two round dots, s first figure struck through.

## The key

`key.tsv`: 380 values, each with the letters in which it was found by setting the cipher against the clear copy (284 from 13 Nov 1755 and 12 Feb 1756, 96 from 8 Aug 1756). 19 Oct 1755 gives none. `decode.py` decodes each letter with the values the other letters give: 8 Aug 1756 with the 284 values of the two key-source letters, 19 Oct 1755 with all 380.

The key was frozen and hashed (local time stamp, no outside one) on 25 Dec 2026 before 19 Oct 1755 was decoded: `frozen/keys/K_A1.tsv`, hashed in `frozen/HASHES_A1.txt`, has the same 380 group-value pairs as key.tsv.

**The order of the alphabet** (`order_check.py`; the check was suggested in Brice Dudout's review of this pull request, 27 Dec 2026, which first gave the 3-figure figures). Within each mark, the values put in order of number should fall in alphabetical order if the code is one-part. The score is the longest run of them, not necessarily adjacent, in alphabetical order; the baseline is the same values shuffled among the same numbers, 1,000 times. Under the bar 40 of 42 values are in order (shuffled: mean 10.7, at most 16), under the tilde 26 of 27 (mean 7.9, at most 12); counting only 3-figure numbers, as the review did, 35 of 36 and 25 of 26 (shuffled means 9.8 and 7.7). The other word series: no mark 23 of 27 (mean 8.0), one stroke 39 of 44 (11.7), two strokes 48 of 53 (12.2), three strokes 55 of 61 (14.0), caret 48 of 55 (12.4). The exception is the caron, 37 of 56 (12.4): it ends with the number words (*drie* 674 to *duizend* 700). The two-dot names (4 of 5) and the struck-figure groups (names and affixes, 4 of 10, shuffled mean 4.4) are not in alphabetical order. `python order_check.py --check` reproduces the table.

## 8 August 1756: read through the clerk's copy

- **Who read it before us:** the clerk of the States General who entered the deciphered letter in the register in August 1756. This folder is a reading with that copy, not an independent solution.
- **The count.** The clerk's copy has 272 words; 259 of them stand against groups of the cipher (`1756aug_words.tsv`), 13 have no group (short words the clerk supplied: *de*, *den*, *het*, *is*, *eene*, *hy*, *worden*, *werden*, and the second *Ambassadeur*). Every group is covered by a word of the copy, so the letter is read in full.
- **What the key alone gives** (the values of 13 Nov 1755 and 12 Feb 1756 only, `decode.py`): 85 of the 272 words (31.3%), in 83 units. In 8 more units the values give another form than the clerk's: *dog*/dogh (twice), *geen*/geene, *vinden*/gevonden, *werden*/werd, *werden*/worden, *naar*/nae, *aparent lijk*/apparentelyk. Most of the rest are names and words spelled in the letter section, and words no other letter has.
- **The key test of 25 Dec 2026** (written rules and hashes): the key from the two key-source letters was applied to 8 Aug 1756 before the clerk's copy was transcribed. On the part of the letter not seen while the rules were written (groups 30 to the end), 75 of the 87 groups it could test agree with the copy (86.2%); the best of 1,000 keys with the values dealt out at random reached 40.2%. With the key from 13 Nov 1755 alone: 37 of 41 (90.2%), best control 56.1%. None of the 12 misses is a wrong value: short words used as syllables (der-angeeren, Bukt-in, L'H-op-it-al), spellings the rules do not cover (dogh, nae) and *werd* against *werden*. Only 87 of the 295 groups could be tested; the copy, not the key, reads the letter. The written rules, hashes and results are in `frozen/` (see its README; local time stamps), added 27 Dec 2026. What the folder itself shows (review of PR #4457, 27 Dec 2026): of the 91 units in which every group has a value from the two key-source letters, 83 agree with the clerk (`decode.py`); with those values dealt out at random 1,000 times, the best result was 7. The alignment in `1756aug_words.tsv` was made with the key in view, so this check is not blind.
- **Where the cipher and the clerk differ** (not slips of ours; both noted in the translation): the cipher has 1349 b116, probably *bijna* ("nearly"), where the clerk has *by de* ("about") three thousand men; and the cipher has 362, which the clerk writes *hy* at its two other places, where he has *door dat middel* ("by that means"). In both places `1756aug_reading.md` prints the clerk's words in [ ], and notes 1 and 2 of the translation give the cipher's wording.
- **`docs/_replay.py`:** 245 of 253 cipher words with a value exact, 7 marked, 1 unread, no unmarked difference (by units: 249 of 254 exact, 4 marked, 1 unread); 334 open units (groups with no value in the other letters) are not counted.

## 19 October 1755: decoded, not read

- **The count, by the repository rule** (a word is read only when the key gives it): 162 of the 409 groups have a value from the other letters (39.6%): 156 whole words or phrases and 6 affixes (*ge* three times, *zig*, *lijk*, *on*). One of the 162 rests on a doubtful shape (c322?, *van*: the middle figure is written over another, c322 or c332; c320 and c321 are *van*, so the place in the alphabet fits); from the image alone it is 161 of 409 (39.4%).
- **No value:** 94 letter-section groups (in 37 runs), 137 other word groups, 11 s-groups and 5 d-groups. With no clear copy, the number of words cannot be given; `decode.py` counts 352 units (each group, a run of letter groups as one): 162 given, 190 open.
- **What it says, as far as the values go** (`1755oct_translation.md`): stretches run as Dutch: "In antwoord op …", "… zoude vertrekken als …", "plaats van den marquis de …", "commissie zoude …", "tot antwoord … dat", "naar … te zenden", "van wegens de Koning op nieuws te …", "Ik ben [ge]informeert dat", "aldaar volgens apparentie konnen". It mentions a minister, an ambassador, a commission, the King, a post (*plaats*) and a gentleman whose name is spelled out. That it is about appointments and a commission at the French court is an inference; nothing in the values names its subject.
- **A check of its own** (written rule, 25 Dec): neighbouring decoded words looked up as real pairs in his other letters: 48 of 63 = 76.2%, against a best control of 73.0%. The rule written beforehand says that under about 100 pairs this decides nothing, so it is undecided, not a pass.
- `1755oct_reading.md` writes `[...]` for every unit without a value; it is a decode, not a reading.

## The time

Berkenrode (Mattheus Lestevenon van Berkenrode) was ambassador of the States General in Paris from 1750. In 1755-1756 Britain and France were going to war, and the Republic, under Grand Pensionary Pieter Steyn, kept to neutrality and sought commercial concessions from France (salt fish and herring are the subject of the letter of 13 Nov 1755). The letter of 8 Aug 1756 falls in the first summer of the Seven Years' War: Minorca had been taken by the French in June, Hawke had replaced Byng in the Mediterranean, and the Abbé de Bernis, who had negotiated the first treaty of Versailles (May 1756), entered the council as minister of state in January 1757. These are general facts, not checked here against a source in this folder.

## Who read them before

- **8 Aug 1756:** the States General's clerk, August 1756 (the register copy).
- **19 Oct 1755:** nobody, as far as we found. The States General's register of secret letters for 1755 (1.01.02 inv. 11785) copies Berkenrode's secret letters to the griffier from 13 Feb to 30 Nov 1755 and has nothing between 2 Oct and 13 Nov; the secret resolutions (inv. 4435) record secret letters of his received on 8 Oct, 18 Nov and 25/27 Nov, none between. Inv. 11404 page 111 holds his open letters of 16 and 19 Oct 1755 (court news; a different text). So the letter of 19 Oct was a private letter to Steyn, never laid before the States General.
- **DECODE:** our index of 10,106 records (11 Dec 2026): the only Berkenrode record is 2831, the key 1.10.29 inv. 1246 ("Voor de Heeren van Berkenrode en Doublet", c. 1751), which does not fit these letters. The Dutch France keys there (records 2795, 2796, 2798, 2820) are of 1698-1744. No ciphertext record of the embassy in Paris in the 1750s.
- **Cryptiana** (read 27 Dec 2026): the list of unsolved historical ciphers has no Berkenrode item and no Dutch item of the 1750s; its article on Dutch ciphers (after De Leeuw) names Lyonet's work on the French ambassadors' letters in 1754-1756, not Berkenrode.
- **Print:** no edition of Berkenrode's dispatches or of Steyn's correspondence for 1755 was found (web searches; *Archives de la maison d'Orange-Nassau*, 4th series, begins in 1766). Several library sites could not be searched (Delpher, DBNL, Google Books, HathiTrust). A. C. Carter, *The Dutch Republic in Europe in the Seven Years War* (1971), built on Steyn's papers, was not seen. K. de Leeuw, *Cryptology and Statecraft in the Dutch Republic* (2000), does not name Berkenrode.

## What was checked

All steps were run by Claude Opus 5.5 agents in Andrew Beling's sessions of 25-27 Dec 2026.

- Every line of the four letters was transcribed twice from the images, the second time blind; the differences were settled on the image before decoding (`check` of 25 Dec, kept in the project's working folder). Doubtful shapes were written down with every shape the image allows before any group was decoded (Transcription doubts).
- The clerk's copy of 8 Aug 1756 was read from the full-size scans by an agent that had not built the key, and hashed before the decodes were opened. That agent ran the key test above and found four defects in the test script, none of which raised the score. It checked the 96 values taken from 8 Aug 1756 against the copy (none wrong) and recounted 19 Oct 1755 with its own script (162 of 409 confirmed).
- `python decode.py --check`, `python docs/_replay.py berkenrode1755 --check` and `docs/_validate.py berkenrode1755` (verdict below) were run on this folder.
- `docs/_validate.py` on 8 Aug 1756 (`validation.tsv`, every value of key.tsv, model nl-modern): **underdetermined**. A code has too few tokens per type (1.29) for a letter model to tell the reading from a key fitted to shuffled text; the test neither confirms nor refutes it. The evidence for the key is the held-out test and the clerk's copy.
- `python order_check.py --check`: the order of the alphabet within each mark (The key). `frozen/`: the rules, hash lists, script, keys, decodes, the clerk's copy as transcribed, and the results of the tests of 25 and 27 Dec 2026, copied unchanged; every hash recorded there still matches, and `code/a2_test.py` rerun there gives 75 of 87 again (27 Dec 2026).
- No person has checked the images, the transcriptions or the counts.

## Remaining gaps

- **19 Oct 1755: 247 of 409 groups without a value** (the letter section, 137 word groups, 16 s- and d-groups) - blocker: needs-physical-access. Berkenrode kept copy-books of his letters to the griffier and the Grand Pensionary: Nationaal Archief 1.02.14 (Legatie in Frankrijk) inv. 42 (1755), with his subject index inv. 79, and inv. 89 (letters to and from Steyn, 1750-1772). Steyn's own papers, 3.01.24 inv. 15 (Berkenrode's letters of 1755, "partly in cipher") and inv. 2 (Steyn's letter-book), would hold the letter as received or his answer. On 27 Dec 2026 the inventory pages of all of these show no scans ("availability: PHYSICAL"); 3.01.24 has no digitised item at all. Scans on request or a reading-room visit would settle it.
- **19 Oct 1755: the letter section** - blocker: no-key-material. Its table changes from letter to letter, so the other letters cannot give it; a clear copy (above) is the only way.
- **8 Aug 1756: s11? (16L, line 13)** - blocker: illegible. The second figure is wavy (s11, s13 or s15); the clerk's copy gives the word (*Spagne*).

## Escalation

- [x] siblings: Berkenrode's four folders in the Fagel papers seen in full (1.10.29 inv. 4216 for 1754, 44 scans; 4241 for 1755, 15; 4266 for 1756, 28; 4295 for 1757, 23). Only 13 Nov 1755, 12 Feb 1756 and 8 Aug 1756 are in the same code; all three are used for the key. His secret letter of 4 Aug 1754 is in clear, and says he would not write of the change of ministry "selfs in Cyffer".
- [x] clear-pages: 8 Aug 1756 found in the register of secret letters (1.01.02 inv. 11787). For 19 Oct 1755 the registers of 1755 (1.01.02 inv. 11785, 11404), the secret resolutions (inv. 4434, 4435) and the machine text of every other States General inventory were searched for the date and for his name; nothing.
- [x] known-keys: the scanned code books of the Fagel papers compared: inv. 1246 (Berkenrode and Doublet, c. 1751) fails the written coverage test (at most 73 of 143 groups of 13 Nov 1755 could have an entry); 1240-1262 by sample pages and 1263-1266 by their first openings (27 Dec 2026) have other layouts or other numbers (for example *bij* at 539 and 615 in inv. 1265, against one-stroke 349 here).
- [x] print: short searches (above); nothing found.
- [x] key-rebuild: `key.tsv`, 380 values from the three letters with clear copies; the order of the alphabet used only as a check.
- [x] retry: every line transcribed a second time, blind; doubtful shapes looked at again; the neighbour-pair check on 19 Oct 1755 (undecided).

## Transcription doubts

- s11? (1756aug, 16L line 13) - read: s11; checked: image, decode; shapes: s11, s13, s15; the copy gives *Spagne*.
- b848 (1756aug, 15R line 5) - read: b848; checked: image, decode; a tilde written first, then a thick bar through it: the bar counts (*op*).
- c322? (1755oct, 6L line 2) - read: c322; checked: image, decode; shapes: c322, c332; counted (*van*, see above), left out of the image-only figure.
- s313? (1755oct, 5R line 13) - read: s313; checked: image, decode; shapes: s313, s323; no value either way.
- d600? (1755oct, 6L line 3) - read: d600; checked: image, decode; two dots and a slanting stroke: d600, 1600 or s600; no value either way.

## Related

- Issue 3990, group 1 (the hold for these letters).
- `../bonnac1753` and `../affry1757`: the French ambassadors at The Hague in the same years, whose letters Lyonet deciphered.
- `../larrey1748`: Larrey's letters of 1749-1750 name Berkenrode's appointment to Paris.
