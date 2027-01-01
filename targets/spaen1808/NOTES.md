# Van Spaen (Düsseldorf) to Van der Goes, 12 and 15 Jan 1808 (NA 2.01.08 inv. 281; DECODE R1941; catalogue 226)

Status: read in part, open avenues (25 Dec 2026): 151 of 184 cipher words (82.1%). The letter of 12 January alone is 105 of 138 (76.1%); the annex of 15 January, 46 of 46, has the ministry's own decipherment of 1808.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Solved by Team CIARA (issue #3666, 24 Dec 2026, CC BY 4.0).** They found the ministry's decipherment of the annex in the
same volume (scan 87 right) and thirteen more deciphered letters in the same code from the Dutch legation at Kassel
(inv. 273 and 274, 1808-09), and rebuilt the code from them. No code book has been found.

Van Spaen reports that, he is told, nothing can be got from the new Government of Berg or its minister Agar without going to
the Emperor. The annex warns that the Government means to use the suspension of a treaty against the King of Holland.

## The count

`python decode.py` applies `key.tsv`, writes `decryption.txt` and counts `words.tsv`.

| document | groups | words read | holes |
|---|---:|---:|---:|
| letter, 12 Jan 1808 | 229 | 105 of 138 (76.1%) | 33 |
| annex, 15 Jan 1808 | 75 | 46 of 46, with its own decipherment | 0 |

Together 151 of 184 (82.1%). The annex counts, but its text comes from the decipherment of 1808, so the letter's own share is
the better measure of the key. By the witnesses named in `key.tsv`, the Kassel letters alone give at least 27 of its 46 words. Holes in the letter: 24 words with a proposed value, two with
a proposed one-digit slip, four with an ending or letter supplied, *Seulement* (one letter too many), *laissera* (sense only) and group 262.

## The key

One-part in about fifteen alphabetical blocks of some 65 numbers each; words, syllables and endings, several numbers for the common
ones; i/j and u/v count as one letter. 179 values are read in decipherments, 22 are proposed from the alphabetical place and the sense,
1 is from the sense, 1 has two values, and 12 numbers are stops. Earlier notes here called it a two-part code; it is not.

| code | letter | numbers | decipherment |
|---|---|---|---|
| K21 | A.B.G. van Dedem van de Gelder, Kassel, 21 Jan 1808 ("No 5 Copie") | 273 / 165 r - 166 l | 273 / 166-167 |
| No7 | Kassel, No 7, 9 May 1808 | 273 / 258 r - 259 l | 273 / 259 r |
| M26 | Kassel, "particuliere", 26 May 1808 | 273 / 274 r | 273 / 275 r |
| O03 | Bangeman Huygens, supplement of 3 Oct 1808 | 273 / 424 r | 273 / 420 r |
| O04 | Bangeman Huygens, Exh 4 Oct 1808 | 273 / 413 r | 273 / 415 r |
| O22 | Bangeman Huygens, Exh 22 Oct 1808 | 273 / 436 r | 273 / 437 r |
| O24 | Bangeman Huygens, 24 Oct 1808 | 273 / 446 r | 273 / 447 r |
| J12 | Bangeman Huygens, 12 Jan 1809 (No 83) | 274 / 22 r | 274 / 20-21 |
| A06 | Bangeman Huygens, 6 Apr 1809 | 274 / 116 r | 274 / 117 r |
| J10 | Bangeman Huygens, 10 Jul 1809 | 274 / 270 r | 274 / 269 |
| J24 | Bangeman Huygens, 24 Jul 1809 | 274 / 285 r | 274 / 286 r |
| A25 | Bangeman Huygens, 25 Aug 1809 (No 152) | 274 / 309 r | 274 / 310 |
| N03 | Bangeman Huygens, 3 Nov 1809 | 274 / 433 r | 274 / 431 |
| No6 | the annex itself (values used only where its own decipherment fixes them) | 281 / 85 r | 281 / 87 |

Codes in `key.tsv`: A6 = No6, the annex; the other codes are those of the table.

`siblings/` holds our transcriptions of the thirteen letters and of their decipherments, with `key-provenance.tsv`,
which gives for every value what it rests on (Team CIARA, for #3666, 25 Dec 2026; CC BY 4.0; not checked by a person).

## Checked in the review (25 Dec 2026)

- Scan 87 right: the decipherment of the annex reads word for word as given. Scan 81 right: lines L1-L13 of the letter compared
  by eye at 1800 px; they agree (group 38 looks like 793; both 793 and 795 give *pa*).
- The word count was made again from `key.tsv` with a separate word list: the same 105 of 138 and 46 of 46.
- Not checked: scan 82, and twelve of the thirteen Kassel letters behind the key. Of the letter O03 (inv. 273, scan 424 right), all 15
  lines of numbers were compared with the scan when `siblings/` came in (PR #4097, 26 Dec 2026): 145 numbers, all agree.
  Its decipherment was not compared.
- 621 is "le (le-quel)" in `key.tsv`, from the decipherment of K21. `siblings/key-provenance.tsv` still prints "laiss", a guess from the
  sense of the Van Spaen letter that no decipherment supports; Team CIARA withdrew it (PR #4299). The letter's *laissera* stays a hole.
- 79 of the 2,000 groups in the thirteen letters (70 numbers) have no value in any key file of this folder, 14 of the 181 in O04 among them
  (Brice Dudout, review of PR #4097, 26 Dec 2026). Team CIARA counted the same and withdrew "no words missing" for O04 in `siblings/README.md` (PR #4299).

## Transcription doubts

- 795? (letter group 38) - read: 795, 793 possible; checked: image, decode, transcription (ledger 793); 795 gives "pa", 793 "ordres / pa (conflict)"; the word, paroles, is a hole either way; unresolved, marked `795?` in the transcription.
- 592 (letter group 140) - read: 592; checked: image, decode, transcription (ledger 392); the scan shows 592, which the key gives as "peut"; the ledger's 392 would give "rait".
- 134 (letter group 157) - read: 134; checked: image, decode, transcription (ledger (none)); the scan shows 134, which the key gives as "·"; the ledger's transcription has no group here.
- 506 (letter group 185) - read: 506; checked: image, decode, transcription (ledger 306); the scan shows 506, which the key gives as "e / é"; the ledger's 306 would give "cert".
- 493 (letter group 192) - read: 493; checked: image, decode, transcription (ledger 293); the scan shows 493, which the key gives as "de / dé"; the ledger's 293 would give "[293]".
- 64 (letter group 202) - read: 64; checked: image, decode, transcription (ledger 62); the scan shows 64, which the key gives as "z"; the ledger's 62 would give "[62]".
- 334 (letter group 205) - read: 334; checked: image, decode, transcription (ledger 324); the scan shows 334, which the key gives as "bien"; the ledger's 324 would give "[324]".
- 375 (letter group 208) - read: 375; checked: image, decode, transcription (ledger 275); the scan shows 375, which the key gives as "es"; the ledger's 275 would give "cô".
- 511 (letter group 215) - read: 511; checked: image, decode, transcription (ledger 541); the scan shows 511, which the key gives as "en"; the ledger's 541 would give "id".
- 886 (letter group 222) - read: 886; checked: image, decode, transcription (ledger 836); the scan shows 886, which the key gives as "que / quelque"; the ledger's 836 would give "a".
- 455 (letter group 224) - read: 455; checked: image, decode, transcription (ledger 457); the scan shows 455, which the key gives as "fi"; the ledger's 457 would give "[457]".
- 442 (annex group 10) - read: 442; checked: image, decode, transcription (ledger 142); the scan shows 442, which the key gives as "en", as the 1808 decipherment reads; the ledger's 142 would give "[142]".
- 1073 (annex group 38) - read: 1073; checked: image, decode, transcription (ledger 1075); the scan shows 1073, which the key gives as "tenir", as the 1808 decipherment reads; the ledger's 1075 would give "ti".
- 464 (annex group 43) - read: 464; checked: image, decode, transcription (ledger 462); the scan shows 464, which the key gives as "art", as the 1808 decipherment reads; the ledger's 462 would give "ance".
- 1093 491 521 (annex group 52) - read: 1093 491 521; checked: image, decode, transcription (ledger 1293 291 391); the scan shows 1093 491 521, which the key gives as "prou(v) · ·", as the 1808 decipherment reads; the ledger's 1293 291 391 would give "[1293] [291] [391]".
- 376 (annex group 56) - read: 376; checked: image, decode, transcription (ledger 276); the scan shows 376, which the key gives as "est", as the 1808 decipherment reads; the ledger's 276 would give "Commis".
- 623 (annex group 59) - read: 623; checked: image, decode, transcription (ledger 823); the scan shows 623, which the key gives as "les", as the 1808 decipherment reads; the ledger's 823 would give "tif".
- 442 (annex group 65) - read: 442; checked: image, decode, transcription (ledger 142); the scan shows 442, which the key gives as "en", as the 1808 decipherment reads; the ledger's 142 would give "[142]".
- 375 (annex group 72) - read: 375; checked: image, decode, transcription (ledger 275); the scan shows 375, which the key gives as "es", as the 1808 decipherment reads; the ledger's 275 would give "cô".
- 1126 (letter group 33) - read: 1126; checked: image, decode; clear, the last digit has the closed lower loop of this hand's 6; the key has no value for it (its place in the order is si 1125 .. six 1128); our proposal of a slip for 1226 is a hole.
- 44 (letter group 62) - read: 44; checked: image, decode; clear; "le Roi", read in three letters.
- 1339 (letter group 100) - read: 1339; checked: image, decode; the second digit has the same two-bowl form as the third; no value in the key; our proposal of a slip for 1139 "t" is a hole.
- 695 (letter group 134) - read: 695; checked: image, decode; clear; grade-I value "lim" (l'imputation, a hole).
- 953 (letter group 135) - read: 953; checked: image, decode; clear; grade-I value "put" (l'imputation, a hole).
- 1165- (letter group 211) - read: 1165, then a dash and a colon-like mark; checked: image, decode; the last digit is this hand's flat-topped 5, not a 6 or a 3; the key gives "quand" (K21); our proposal of a slip for 1166 "que" lies inside a word that is a hole already.
- 262 (letter group 226) - read: 262; checked: image, decode; clear; "b", and no word fits (an unread group).

## Remaining gaps

- 24 words with a value proposed from the alphabetical order - blocker: workable; other volumes of 2.01.08 may hold letters in this code (Paris 221-225, Copenhagen 306-308, Madrid 330-332, Erfurt 282)
- amusé, Beust: one-digit slips proposed - blocker: workable; a second deciphered use of 1126 or 1339 would settle them
- recours, discours, biens, rapport, Seulement: ending supplied or one letter too many - blocker: no-key-material; the writer's spelling
- laissera (621), 262 - blocker: workable; as the first line

## Escalation

- [x] siblings: thirteen deciphered Kassel letters in inv. 273 and 274 used; inv. 273, 274 and 281 paged for more (Team CIARA).
- [x] clear-pages: clear letters of inv. 281 read for names (Agar).
- [x] known-keys: DECODE R1035 (Croiset 1803) and R1891 (1798) ruled out, 21 Sept 2026.
- [x] print: Colenbrander, *Gedenkstukken*, searched in its scan text; nothing.
- [x] key-rebuild: from the decipherments.
- [ ] retry: the other volumes named above; the drafts of 1808 (inv. 88-91); Croiset papers, NA 2.21.045 inv. 18 and 21 (not scanned).

## Credit

Team CIARA (Claude Code, Claude Opus 5.5 and 5.6; no human checked it): decipherments found, key, transcription, reading and translation, CC BY 4.0. Brice Dudout: date of writing
(27 Oct 2026). Scans: Nationaal Archief.

# Earlier notes (21 Sept - 27 Oct 2026), before the solution

### Source

- Nationaal Archief, The Hague, 2.01.08 Ministerie van Buitenlandse Zaken 1796–1810, inv. nr. 281.
- DECODE R1941 (login images; record metadata saved in `decode/r1941.json`). The four images are photos of
  photocopies (IMG_R1941_I13398–I13401). The images are git-ignored and not committed.
  - P3–P4: the letter, headed "Exh 14 january 1808", "Hoog Edel Gestrenge Heer,", 19 lines of figures, then a clear
    closing in Dutch signed "G. C. van Spaen".
  - P1–P2: the annex, "Dusseldorf den 15 January 1808", filed "136. Exh 18 january 1808", 7 lines of figures,
    same closing. P1 is the lower half of the same page as P2 (a second photo), not a separate document.

### The cipher

A plain numerical code. There are no superscript marks, unlike Croiset's books (R1891, 1798; R1035, 1803). A few
groups are followed by a dash, apparently as a separator. Group values run from 15 to 1339, so the book has at least
1,300 entries. The DECODE note calls it "not typically a nomenclator made by Croiset". Transcription:
`transcription.txt`. Five and three are hard to tell apart in this hand.

| | groups | distinct |
|---|---|---|
| letter 14 Jan | 228 | 181 |
| annex 15 Jan | 75 | 69 |
| both | 303 | 222 |

Most frequent groups: 493 ×6, 297 ×5, 441/424/269/709 ×4. The trigram 602 441 373 occurs three times (twice in the
letter, once in the annex, where it is preceded by 269). It is probably a recurring name or title.

### What was tried (21 Sept 2026)

1. **DECODE for a key.** None of the DECODE key records dated 1780–1815 at Dutch holders is for this code. The
   nearest candidates, R1035 (Croiset 1803) and R1891 (1798), use marked three-digit groups up to 999. Applying R1035
   to the annex gives word salad (ruled out).
2. **Contemporary decipherment.** There is none on the images. DECODE says the annex "is solved" and sets the record
   to "Partially decrypted", but no transcription or DOC file is attached to the record.
3. **Print.** Colenbrander, *Gedenkstukken* V (1806–1810), was searched in the full text on resources.huygens.knaw.nl
   for Spaen, Voorstonden, Dusseldorp and Westphalen. It mentions only Van Spaen la Lecq and none of these letters.
4. **Ciphertext-only.** Not attempted. With 222 distinct groups from a code of 1,300+ entries, most groups occur once.
   A single-letter code with about 300 groups cannot be broken without a key or a crib.

### What would move it

- The DECODE owner's reading of the 15 Jan annex, which would give up to about 70 values and the book's ordering.
  If the book is one-part, that would bracket much of the letter.
- The Kingdom of Holland's legation codes, 1806–1810: NA 2.01.08 (BuZa 1796–1810) code-book inventory numbers, or
  the Van der Goes papers.

### Correction from the archive inventory (21 Sept 2026)

The Nationaal Archief inventory of 2.01.08 (downloaded PDF) describes inv. nr. 281 as *Missiven van J.F.G. van Spaen
en G. van Riemsdijk, commissarissen voor de overname der gecedeerde districten, de Lijmers, Huyssen, Malburgen en
Zevenaar, jul 1806 – mei 1809*. The letter therefore comes from the Dutch commissioners for the takeover of the
districts ceded around Zevenaar, not from an ambassador to "the Court of Westphalia". Düsseldorf was the capital of
the Grand Duchy of Berg, the other party to the exchange. G.C. van Spaen's own legation letters (Berlin, 1802–1807)
are inv. nrs. 244–248. The signature read from the preview looks like "G. C. van Spaen", but a J.F.G. reading was not
ruled out. The subject is very probably the territorial handover. That context does not give a crib.

### Croiset's cipher-office papers located (23 Oct 2026)

The codebooks every pass here has wanted are catalogued in the Croiset family archive, **NA 2.21.045, section A.7.b**
"Secretaris van het cijfer van de Staten-Generaal en secretaris van het cijfer van de Staat, 1789-1810"
(Samuel Egbert Croiset, 1734-1816):

- **inv. 18**: correspondence with Dutch envoys about setting cipher codes, *with letters in cipher and code tables*.
- **inv. 21**: cipher codes with notes, covering letters and instructions to envoys on keeping them secret.
- **inv. 22**: incoming letter from W.F. Röell (Louis Napoleon period).
- inv. 17: diary notes on his work.

All are `PHYSICAL` (not scanned). They can be reached through the Nationaal Archief's paid scan-on-demand service or
a reading-room visit. That is an outside blocker, but a lifted one is likely to give the key outright. Found by the sweep in
`research/nationaal_archief/`.

### Brice Dudout's report (email of 27 Oct 2026)

- The letter is dated **Düsseldorf, 12 January 1808** (No. 4). "Exh 14 january 1808" on P3 is the date of receipt
  (exhibitum), not the date of writing. Catalogue 226 and the DECODE date change to 12 Jan 1808.
- He reads the system as a **two-part code**, which agrees with the verdict above that it cannot be broken without a crib.
