# The Suriname governors' cipher, key of 1739: three documents of 1743, 1744 and 1768

Status: read in part. Read with the period key sheet of 1739; this is not an independent solution. Two of the three documents are under the
95% bar, and every open word is listed below with what would settle it.

**Result.** The Sociëteit van Suriname sent its governors a cipher on 2 December 1739. The key sheet survives in the Society's own register
(Nationaal Archief 1.05.03, inv. 86, scans 2-3). Applied sign by sign, it reads three military texts from the colony:

| document | what | cipher words | read | share |
|---|---|---|---|---|
| **1743** (inv. 274, scans 113-117) | Inventory of the war magazine at Fort Zeelandia and of the batteries at Fort Amsterdam, 28 Dec 1743, signed J. W. Bird and J. H. Mosterd | 605 | 554 | **0.916** (0.945 with 18 one-sign corrections) |
| **1744** (inv. 274, scan 770, f. 745) | "Notitie in cijffer geschreeven": the three mounted batteries at Fort Amsterdam, with Governor Mauricius's letter of 27 Dec 1744 | 122 | 116 | **0.951** (0.943 without the C/E rule below) |
| **1768** (inv. 337, scans 137-144) | Report of the Director of Fortifications A. Dircks (Dirkse) on the defence of the colony, November 1768 | 3581 | 3278 | **0.915** (0.950 only if word frequency may decide between two real words; it may not) |
| all | | 4308 | 3948 | **0.916** |

The 1768 report answers the Directors' rescript point by point: the repair of Fort Nieuw Amsterdam and the redoubts Leiden and Purmerend; six
trial shots fired across the Commewijne on the [...]-and-twentieth (probably the 29th) of November 1768 before Captain Gerhold and Lieutenant Weyghand; why no enemy can come at
the fort from the land side; the guard ships and the men a war would need (five or six thousand, not the 2,300 there were); why Fort Zeelandia
cannot be made defensible; the barracks, the sluice and moat, a raft of empty meat casks for moving guns; and where small powder magazines
could go. Governor Crommelin and Colonel de Jager are named.

## Sources

Nationaal Archief, The Hague, archive 1.05.03 (Sociëteit van Suriname). The scans are open on the archive's site; none are included here.

| | inventory number, scans |
|---|---|
| key sheet: "Nieuw Secreet Alphabeth aan den Gouverneur van de Schepper versonden pr missive van 2 december 1739" (scan 3: clear to cipher, left; cipher to clear, right) and the "Oud Secreet Alphabet" (scan 2) | inv. 86, scans 2-3 |
| 1743 inventory | inv. 274, scans 113 right to 117 left (ff. 99-103, items No. 134-135) |
| 1744 battery list | inv. 274, scan 770 right (f. 745) |
| 1768 report | inv. 337, scans 137 right to 144 right |
| clear inventory of the same magazine, 28 Jan 1745 (outside evidence, not a copy) | inv. 276, scans 153-157 |

**The date of 1768.** The heading reads "[op] den [...] november duysend [seeven] hondert agt en sestig": the day word (*negeepvnde* in the key) gives
no word. The report itself says the trial shots were fired "op den [...] en twintigste november 1768", and the doubtful word there would be *neegen*
(29 November) if one sign is a slip. So the report is of the end of November 1768 or later; our working list had taken the day as the 19th, which
does not fit. The archive's item list describes the piece as "Berigt van den Inspecteure Dirkse op de missive van 4 meij 1768 in Cijffer" under
Paramaribo, 21 January 1769, probably the date of the covering despatch (not checked).

The texts were found by searching the archive's machine-read text (Zenodo record 11209325, the handwritten-text recognition of 1.05.03) for
pages full of mixed letter-figure words, and from the archive's item index.

## The key

`key_1739.tsv` is the new key of 1739 copied from inv. 86 scan 3, row by row (45 letter signs, 9 nomenclature signs for *buscruyt*, *stuk geschut*,
*kogels*, *affuyten*, *snaphaanen*, *roopaarden* and the forts Amsterdam, Zeelandia and Sommelsdyck). sha256
`9490752ba5bea7a98263f3a9b5b6f195e1a41921b837c57d0d8cf2e2262a74fb`; it was frozen before the counts and checked against the sheet by a second agent. The codes
in the first column are ours, for typing the signs. The old key on scan 2 differs only in some capital and small-letter forms.

**The key was known.** K. de Leeuw printed the new key of 1739 in "Geheimschrift op enkele kaarten en plattegronden van de verdedigingswerken rond
de Surinamerivier, 1782", *Tijdschrift voor Zeegeschiedenis* 16 (1997), pp. 160-178, where he read the cipher legends of Wollant's defence maps of
1781-82. J. Dinnissen and N. Kopal used both keys of 1739 at HistoCrypt 2024 ("Send someone to finish Fredenburgh's works", a Suriname ciphertext
of 1689, inv. 219). DECODE lists the key sheets as record 8049. We saw these only through De Leeuw's thesis (2000) and search extracts; the
1997 article was not seen. The class is *read with known key*.

**How the writers used it** (`key_1739_notes.md`, decided on the images):
- In 1744 and 1768 the C and E signs are one sign with two values (c, e). In 1768 y and Y are one sign for m and n, and the flat-topped & stands
  for s (90 times to once for b). A word with such a sign is counted only if exactly one value gives a Dutch word ("read-merged").
- In 1743 and 1744 the pairs g/9/q, b/6/&, c/e and y/Y separate by shape, and were settled word by word on the image.
- A large round capital O is not on the key sheet: the words resting on it in 1743 and 1744 are holes.

## Method and the count

All the work was done by AI agents (Andrew Beling, with AI agents). No person has checked the transcription, the reading or the translation.

- **Transcription.** Every page was transcribed by two readers, the second blind (it saw sign shapes and codes only, no values and no glosses). The
  differences were settled on the image. In 1743 a third agent then settled by shape every one of the 90 words that still turned on a sign pair.
  In 1768 there were two blind readers per page, a settler for each disagreement and two curators for the words that fit no word.
- **Decryption.** `python targets/suriname1743/decode.py` applies `key_1739.tsv` to the three transcriptions and writes `*_decryption.txt`; `--check`
  confirms they are the unedited key output.
- **The count.** A cipher word is read when the key gives a Dutch word sign by sign, as the signs were settled on the image. "Dutch word" means a
  form found three times or more in the machine-read text of the whole archive (Zenodo 11209325; that word list is not included, being machine
  output), or accepted after a look-up and listed in the notes of the word table. Every other word is a hole: a word one sign would correct, a letter
  the writer left out, a word that fits no word, and, in 1768, a word where both values of a merged sign give a Dutch word (*met*/*net*), whatever
  the commoner word is. Clear figures are not counted. `*_words.tsv` gives every cipher word with its signs, the key output, its status and the
  reason; `python targets/suriname1743/count.py --check` checks the tables against the transcriptions, the key and the readings, and prints the
  totals.
- **Independent checks.** For each document an agent that had built none of it re-examined the key, reran the counts and checked samples on the
  image. Their corrections are in the counts above:
  - 1743: two merge errors (*bassen* dropped, *brug* lost) fixed; words chosen toward the sense moved to holes (*lynen*, *capellen*, *stuk*, *hou*,
    *stvs*). In this package *snekken* (read in the working count from the clear list of 1745, while the key gives *snefken*) and *rievier* (capital O)
    are also holes, so the settler's 556 is 554 here.
  - 1744: 18 sign pairs settled on the image; the plain count is 115 of 122, and 116 with the C/E rule (*wissers*).
  - 1768: the 125 words decided by word frequency between two real words (met/net 45, kan/kam 20, dan/dam 16, meer/neer 11, man/nam 11,
    maaken/naaken 8, neemen/meenen 5, konnen/kommen 4, and five single pairs) are holes; *seilen*/*beilen* is a hole; *gewaagen* is a hole (the sign
    is q: *gewaapen*); the image gives *vaartvygen* (9, not g) and *fortres* (W, not w); *als konde* is two words; three $ written like 8 in the last
    block were confirmed (*heeft* twice, *schildwagt*); 19 words written with digit-shaped signs (*weg*, *is*, *vier*, *weer*, *teweeg*) are counted
    as cipher, of which five fragments are holes. The checker's own total was 3279 of 3582; the recount from the files gives 3278 of 3581, the
    difference of one word being in the first block of the working files.
- **Replay.** `python docs/_replay.py suriname1743`: every difference between the key output and the readings is marked.

**What the counts include.** 1768: 1474 counted words rest on a merged sign (plain words, with no merged sign: 1525, 0.426), and 77 on a sign the
settlers left between two shapes where only one gives a word. In 1768 the readers typed the capital O and the barless W as o and w, so words resting
on them (*rievier*, *Dirks*) are counted there. 1744: 24 of the 122 words are the one-sign *à* or nomenclature signs; without them 92 of 98.

## Who read it before

- The clerks glossed the heading and lines 1-8 of the 1743 inventory (scan 113) in Dutch; the gloss agrees with the key output, except that it
  first wrote "fort amsterdam" where the key gives Π as Fort Zeelandia, and struck it out. On scan 770 they glossed lines 1-4 and wrote *kogels*
  and *Stucken geschut* in the margin. The rest of 1743 and 1744, and all of 1768, have no gloss.
- The clear inventory of 28 January 1745 (inv. 276, scans 153-157) has the same headings and items and confirms *snecken*, *reijff klauw*, *paar
  hoede vilte schoenen*, *beurs tonnen*, *stels houten*, *vuillus schap*, *presening* and *handspeijken*. Its figures differ: it is not a copy, and
  no word is counted from it.
- No reading of these three texts was found in print or online (De Leeuw 1997 and 2000, Dinnissen and Kopal 2024, DECODE, Cryptiana; Wolbers'
  *Geschiedenis van Suriname*, 1861).

## Remaining gaps

- 1743: 18 words one sign would correct (edele, kruid, defecte, vuursteene, snekken, schuim, lepels twice, klossen, vuur, steenen, op, houten, van, vissers, twaalf, ongemonteerd, carabyns) - blocker: illegible; the signs were settled by shape on the image and the word needs another sign: a slip of the writer or a shape the scan cannot separate. Only a clear copy of the list would settle them, and none is known
- 1743: 8 words with a sign left out by the writer (koevoeten, baionetten, groote, aansetters, Suriname, beurs, hout) or under an ink blot ([s]eve[n] in the date) - blocker: needs-physical-access; the signs are plain and the key gives the word short. No clear copy of the 1743 list was found in the incoming papers (inv. 274-278, searched in the machine-read text); the Society's own registers (inv. 86-103) were not searched for one
- 1743: 24 words that fit no word or only by sense (trvqve, makt, cardons, havers, axten, driven, slop, kgen, vey, iyne, glatde, schgels, megr, sig, lepens, lynen, capellen, stuk twice, maalten ma for naalden in?, ien and ee for in and en, Commewyne) and rievier on the capital O - blocker: needs-physical-access; a clear copy of the list would settle them; the 1745 inventory has the items but not this list
- 1744: pyn twice, krvit, rentrant, beurs twice - blocker: illegible; the q of pyn is plain (pijn or gijn kogels is not a known term), sign 5 of krvit may be the key's 1 or a t without its bar, rentrant rests on the capital O, and beurs is written with c for e. Six words; the text is past the bar with the C/E rule
- 1768: 194 words where both values of a merged sign give a word (met/net, maar/naar, kan/kam, dan/dam, meer/neer, man/nam, mog/nog, magt/nagt, boeken/soeken ...) - blocker: illegible; this hand does not separate m from n, or b from s; frequency would decide 125 of them (95.0%), which the count does not allow. A clear copy of the report would settle them; none was found
- 1768: 109 words that fit no word, among them six where a $ may be written like 8 in the last block (geheel, driehondert twice, onderhovd, hier, geschieden) and four places where 4 stands where n is wanted - blocker: illegible; each was looked at by a settler and a curator; the checker confirmed three $ on the image (applied), the others need a closer look at the scan, and a clear copy would settle the rest

## Escalation

- [x] siblings: the other volumes of 1.05.03 searched in the machine-read text for pages in the same signs (listed below); the old key of 1739 (inv. 86 scan 2) compared
- [x] clear-pages: no clear copy of the three texts found; the 1745 clear inventory (inv. 276) compared item by item, as outside evidence only
- [x] known-keys: the period key sheet itself, as printed by De Leeuw (1997) and on DECODE (8049)
- [x] print: De Leeuw 1997 and 2000, Dinnissen and Kopal 2024, DECODE, Cryptiana, Wolbers 1861: no reading of these texts
- [x] key-rebuild: n/a, the key is the period sheet; only the hand's merged signs were added (key_1739_notes.md), tested on whole texts
- [x] retry: every doubtful word of 1743 and 1744 settled again by shape on the image; every word of 1768 that fit no word passed to a curator, and the independent checker's corrections applied

## Transcription doubts

- the 90 words of 1743 that turned on a pair (g/9/q, b/6, r/v, d/D, C/y, 5/7, $/S, c/e, y/Y) - read: as settled, each with its reason in 1743_words.tsv; checked: image (crops at 2x to 5x, compared with sure examples on the page and with the key sheet), decode, transcription (blind second reader)
- carabyns, 0114R L12 sign 7 - read: ? (hole); checked: image, decode, transcription (an ink blot covers the foot of the sign: k or n cannot be told)
- [s]even, 0117L L18 sign 1 - read: ? (hole); checked: image, decode, transcription (under an ink blot)
- kalf (0115R L15), mookers (0115L L14), stel (0116L L19) - read: b, b, g; checked: image, decode, transcription (moderate confidence: strokes of the line above cross the sign)
- rievier (0117L L01) - read: capital O (hole); checked: image, decode, transcription (not a sign of the key sheet)
- drie (0117L L19) - read: w (d), a script capital w without a bar; checked: image, decode, transcription
- the initials J. W. and J. (0117L L20-21) - read: 8 (i), 4 (w); checked: image, decode, transcription (one-sign tokens, not counted)
- the r/v braces kept in 1743 (kardoes, kruit, duisent and four gaps) - read: either; checked: image, decode, transcription (t and d both give the writer's spellings)
- krvit, 0770 L09b sign 5 - read: lambda (t), a choice (hole); checked: image, decode, transcription (a heavy upright with a hairline foot, slanting the other way to the lambda of L10b)
- pyn, 0770 L07a and L19a sign 1 - read: q (p); checked: image, decode, transcription (straight stem; every 9 on the page sweeps left)
- two abbreviations on 0770 L19b and L31b (an S and a q with a superscript r) - read: not transcribed; checked: image, decode, transcription (the blind reader saw them; probably p[on]t; not counted)
- the 77 words of 1768 with a sign left between two shapes - read: the one shape whose value gives a word, as listed in 1768_words.tsv (status read-choice); checked: image, decode, transcription (two blind readers and a settler)
- 1768: the capital O and the barless W - read: o and w; checked: image, decode, transcription (typed as plain signs by both readers; KEY notes 3)
- 1768: the two 53 at the line starts of 0141L L24 and L27 - read: figures, not counted; checked: image, decode, transcription (they could be the signs v e, completing desel-ve, which the sense wants; not settled)
- 1768: the single digit-shaped tokens (5 in leege 5 lees vaaten, 0142R, and the margin numbers) - read: figures, not counted; checked: image, decode, transcription (the 5 is probably the sign v of vleesvaaten)
- 1768: the six $ that both readers typed as 8 in the last block - read: 8 (holes); checked: image, decode, transcription (three others were confirmed as $ on the image and are applied)

## Other texts in this key, not in this folder

From the machine-read text and the item index (working list; kind judged on the images where seen):
- inv. 297, scans 567-603, and inv. 310, scans 22-52: W. Crommelin, "Remarques op de defensie deser Colonie", Paramaribo 25 Feb 1756. In 297 the
  clerk wrote the clear Dutch above every line of cipher; 310 is a second, bare copy. Not transcribed.
- inv. 375, scans 391-395 (index nos. 39/489 and 39/554, c. 1781): cipher with figures, the words mostly run together; the machine text does not
  decode cleanly. Not tested.
- inv. 267, 276-278, 289, 299-303, 322, 333, 353, 358, 359, 365, 368, 372-374, 378: letters with cipher passages, mostly with the clerks'
  interlinear Dutch. Not transcribed; inv. 299 scans 91-92 and 356-364 were used to confirm the key.
- inv. 274 scans 355 and 362, inv. 297 scans 528-542, inv. 337 scans 356-358: flagged by the machine text, not identified.

## Files

- `key_1739.tsv`, `key_1739_notes.md`: the key sheet and how the hands use it.
- `<doc>_transcription.txt`, `<doc>_decryption.txt`, `<doc>_words.tsv`, `<doc>_reading.md`, `<doc>_translation.md` for 1743, 1744 and 1768.
- `decode.py`, `count.py`, `replay.py` (with `replay.json`, `replay.tsv` from `docs/_replay.py`).
