# The same cipher in 1645, and how it works: three tables

23 December 2026, Brice Dudout, with Claude Opus 5.6 agents. No person has checked the signs. The texts of 1645 were **already read at the
time**: the clear is written over the numbers. **The key is not new either**; see the next section. What is added here is that the
commissioners of 1645 and Peder Juel used it, a test of that, and what it gives on the register of 1647.

**The alphabets and index numbers were already in this repository, in [`../../pentz1636/`](../../pentz1636/).** The three alphabets and the nine
index numbers are on the chancery sheet that Malcolm McBratney found, transcribed and linked to that cipher (Rigsarkivet unit 260610, image 150;
PR #974, 25 November 2026: [`keysheet_260610_150/`](../../pentz1636/keysheet_260610_150/)). The `COMPARISON.md` there also describes the sister sheet,
image 149, which gives the index numbers to the rows in the way found here for 1645: 8-10 to a = 37, 11-13 to the mirror row, 62-64 to a = 38.
Image 150 places them otherwise (62-64 to a = 37, 11-13 to a = 38, 8-10 to the mirror row) and has e = 33, g = 35 in the mirror row. The 73
letter values below are also the same, one by one, as key v3 of that target (`dudout/key.tsv`, our own PR #545 of 13 November, made in part from
a gloss of 1644), which places the index numbers as image 150 does. An earlier version of this page said that none of the key sheets of unit
260610 copied so far has these index numbers. That was wrong: we wrote it before looking at `pentz1636`. The key below was rebuilt from the
glosses of 1645, not copied from a sheet.

**Documents.** Letters of the Danish commissioners at Christianopel (Corfitz Ulfeldt, Christen Thomesen Sehested and others) to King
Christian IV, March-April 1645, during the peace talks with Sweden. Rigsarkivet (Copenhagen), TKUA, Sverige, Arkivalieronline unit 261575,
images 7, 8, 11-14, 22, 26, 28. No image is in this folder.

**System.** 8-13 and 62-64 are **not nulls**. They are index numbers: each one says which of three alphabets the next numbers belong to.

| index | table | letters |
|---|---|---|
| 8, 9, 10 | I (14-37) | 14 k, 15 l, 16 m, 17 n, 18 o, 19 p, 20 q, 21 r, 22 s, 23 t, 24 u, 25 w, 26 x, 27 y, 28 z, 29 i, 30 h, 31 g, 32 f, 33 e, 34 d, 35 c, 36 b, 37 a |
| 11, 12, 13 | II (14-39) | 14 z, 15 y, 16 x, 17 w, 18 u, 19 t, 20 s, 21 r, 22 q, 23 p, 24 o, 25 n, 26 m, 27 l, 28 k, 29 a, 30 b, 31 c, 32 d, 33 g, 34 f, 35 e, 36 h, 37 i, 38 open, 39 r |
| 62, 63, 64 | III (38-61) | 38 a, 39 b, 40 c, 41 d, 42 e, 43 f, 44 g, 45 h, 46 i, 47 k, 48 l, 49 m, 50 z, 51 y, 52 x, 53 w, 54 u, 55 t, 56 s, 57 r, 58 q, 59 p, 60 o, 61 n |

60 values come from glosses; 13 are filled from the regular run (`s` in `key_1645_frozen.tsv`); one is open. Sheet 149 has 12 of the 13; it has
no 21 and no 38 in table II, so 21 = r there is only our guess (the file is left as frozen). Example: 37 is a in "landen"
(8.15.37.17.34.33.17) and i in "restitution" (11.39.35.20.19.37.19.18.19.37.24.25). This accounts for the odd values of the single table in
`../key_frozen.tsv` (19 t, 20 s, 24 o, 25 n, 27 l, 35 e): those are table II.

Codes glossed in 1645: 6 and 159 Denmark, 120 Wrangel, 125 Koenigsmarck (123 or 125: the second copy doubts the last figure), 126 French, 127 the
States, 128 Swedish, 138 Glueckstadt, 164 Sweden (or 184), 168 Holland, 169 Livonia, 173 Funen, 178 the peace talks. 167 and 170 are not fully
legible. Juel's letters of 1648 use other code numbers (372 Sweden, 396 Denmark), so the code list is not the same.

**Check against the chancery sheet, image 149** (`sheet149/`). The rule was written and hashed first (`PROTOCOLE-FEUILLE149.md`, in French), by
an author who knew the key and McBratney's note, so the result was expected: this checks which sheet it is and is not a discovery. An AI agent
that was given only the image copied the sheet. The comparison script was hashed after that copy was made and before anyone here opened it. One
comparison:

| | result |
|---|---|
| index numbers given to the same table as in 1645 | 9 of 9 |
| letter values on both sides, read without doubt | 72 of 72 equal (60 glossed, 12 filled from the run) |
| 5,000 shuffles inside each row | mean 0.0415, best 0.1389 |
| only in our key | II 21 (filled), II 38 (open) |

It passes the rule (9 of 9; at least 95% on at least 60 values). It compares keys. It validates no reading and does not show that Juel or the
commissioners had this very sheet.

*Seen afterwards, outside that rule:* the sheet's name list fits the 13 codes of 1645 whose gloss is fully legible (6, 120, 125-128, 138, 159, 164, 168,
169, 173, 178), and it has the six codes of register p. 5. Image 150 has other names at these numbers.

**The name list copied a second time.** The rule was hashed before the copy (`sheet149/RULE-NAMES.md`), by an author who knew the first copy, so agreement
was expected. A new AI agent got only the image and a mixed list of 39 numbers (the six, the 13 and 20 drawn at random), and was not told that some matter more.

| | result |
|---|---|
| 13 glossed codes of 1645 against the second copy, taken first and apart | 13 of 13; best of 5,000 shuffles 5 |
| the six codes of p. 5, copy 1 against copy 2 | 6 of 6 the same, no doubt marked |
| the 20 others | 20 of 20 the same name (one umlaut apart; one marked doubtful in copy 1 only) |

At 120 the first name, Baudissin, is struck out; the new one is blotted and in another hand, and both copies mark it as doubtful ("Vran..gell", "Wrangell").
Both copies are by AI agents of the same model and from the same photograph, so they can share an error.

**Applied to p. 5: read with the list of sheet 149.** 83 Queen in Sweden, 84 Government in Sweden, 123 Gustaf Horn, 124 Torstensson, 129 Chancellor
Oxenstierna, 158 Germany. The list comes from an undated chancery sheet without a user's name. It fits the letters of 1645, **but this is not proven for 1647**:
Juel's letters of 1648 use another list. For 124 there is other support: the p. 6 entry of the same day, in another cipher, has Torstensson as the man
they would gladly have.

| | with the list | without it |
|---|---|---|
| p. 5 to the King | 7 of 7 | 3 of 7 |
| p. 5 to the chancellor | 22 of 30 | 18 of 30 |
| target, with p. 6 (5 of 7) | **34 of 44 = 77.3%** | 26 of 44 = 59.1% |

**Tests.** The key was built on images 7-22 and frozen before its author opened the test pages. Test pages were chosen by image number before
any image was opened and copied by agents without the key. Controls: 5,000 shuffles inside each table. Pass: at least 0.85 and 0.30 above the
best control, on at least 60 letters. The hashes were kept locally, not posted before the measurement.

| test | letters | key of 1645 | best control | result |
|---|---|---|---|---|
| 1. images 26 and 28, copy A | 48 | 0.9375 | 0.2917 | **inconclusive**: under the 60 letters fixed in advance |
| 1, second copy (sensitivity only) | 70 | 0.9583 | 0.3056 | not a test |
| 2. Juel's glossed letters of 1648-53, images 117-119, 121, 134 | 99 | 0.9158 | 0.2551 | **passes** |

Test 2 was set after test 1 was known, with the key unchanged and the rule hashed first. The older single table gives 0.4898 on test 1 and 0.8469
on test 2. Several words of test 1 also occur in the building pages (Osel, Jemtland, Bornholm, "summa penge"). Test 2 includes three
numbers of image 134 (1653) that look like another cipher; they were left in, as the rule said.

**Copies.** Building pages: 496 numbers in the author's copy, 50 differences with the second copy, most of them runs under stains that the
author left out; 41 of 97 glosses differ, mostly in spelling or in letters marked unread. Test pages: 131 numbers, 3 differences, all a
question mark. Files as frozen (in French): `protocol/`, `copies/`, `tools/`, `measure/`; hashes in `FROZEN.sha256`.

**Not checked.** The printed editions of the Broemsebro talks; the originals; the two copies of sheet 149, by a person. DECODE was
searched on 23 December 2026 (Juel, Ulfeldt, Sehested, Christian IV, Rigsarkivet: no record; Denmark, Danish, Copenhagen: none of 1645-1648).

## Register p. 5, to the chancellor: what changed against version 1 of the reading

- "krigsrad", "gierne", "til" and "tilsagn" now read verbatim. Version 1 had a guess, a repair and two holes there, because 11, 12 and 13 were unknown.
- "tage" reads after one figure was corrected on the image (57 -> 37); that look was made with the key known.
- "quarter i holsten": 44 must be 42, and the overwritten 36 must be an index number of table III (62-64). Two repairs, both marked; "i"
  and "holsten" rest on the second one and are no longer counted as verbatim.
- Count of the 26 cipher words: 18 verbatim (holdis, krigsrad, ok, wilde, de, gierne, hafue, til, general, i, tilsagn, at, bliwe, rigens,
  felther, tage, som, wilde), 4 with a marked repair (sterk, quarter, i, holsten), 1 guess (fylge), 3 holes. Version 1: 14, 4, 3, 5.
- The codes 124 and 158 are read with the list of sheet 149 only (see above): Torstensson, Germany. The p. 6 entry of the same day says the Swedes would gladly have
  him and that he wants to be Marshal of the Realm; in the letters of 1645 the codes 120 and 125 are the generals Wrangel and Koenigsmarck.
