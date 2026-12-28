# St. Gallen, Bern and Karlsruhe flagged pages sweep (2026-12-26)

Pages of the 7th to 11th century that a scholar or a catalogue had already flagged as secret writing, odd signs, unexplained alphabets or
unread, in St. Gallen (Stiftsbibliothek), Bern (Burgerbibliothek) and Karlsruhe (BLB). Outer leaves were not swept in general. Run by Claude
(Claude Code, Opus 5.6) from images; no person has checked the readings yet.

**Result: one text read, one unread strip, one letter figure read.**

| Page | Date | Result | Row |
|---|---|---|---|
| Karlsruhe, Hs. Karlsruhe 340, p. 110 | 800-825 | **Read**: two red lines in a mixed alphabet, *Magnus est labor, seu (?) maior est premia eterna* (corrected 28 Dec 2026). The alphabet comes from Vienna, Cod. 2223, where the same signs stand for known words. Bischoff printed the reading in 1952 (opened 28 Dec 2026). `targets/karlsruhe340/` | no (target folder) |
| Karlsruhe, Aug. perg. 176, f. 32v | book early 9th c., strip not dated | **Unread**: two dotted lines of about 23 letters and signs in the top margin, no gloss | yes |
| St. Gallen, Cod. Sang. 28, p. 263 | 9th c. | Letter figure, solved here (proposal): Proverbs 30, 18-19 around the name SALOMON. Not a cipher | no |

## Seeds

| Seed | Result |
|---|---|
| Cod. Sang. 176, back board | Seen. *ekkehart* in rows of dots (number of the letter in the alphabet); read by Bischoff (no. 142) and glossed on the board |
| Cod. Sang. 186, p. 193 | Seen. `SKIQFSYXT BMCXT FYYSFNBN QBSYFN TDSKQTKY`, each letter one place on: *Rihpertus albus extreman parten scripsit*. Known (Bischoff no. 13, e-codices). The rubbed lines below are plain Latin |
| Cod. Sang. 270, p. 52 | Seen. Rune names and alphabets, then the treatise on *isruna, lagoruna, hahalruna, stopfruna, clofruna*. The only example in all systems is the word *corui*, and the treatise says so. Then forms of Greek *grapho*. Nothing unread; the bottom line was judged in wave 1 and not repeated |
| Bischoff's St. Gallen item, "p. 21", number missing | **It is Cod. Sang. 899, p. 21** (Steinmeyer, Ahd. Glossen 4, 457). Seen. After *Roma tibi subito motibus ibit amor* the letter numbers give *simi-li-ter retrorsum lege*. Read by Steinmeyer. `bischoff_index.md` can be completed (not changed here) |
| Bern 207, ff. 2r-4r | Seen; e-codices labels them 1Av, 1Br, 2r. Alphabets (runes, Aethicus, ogham, others) with their letters; the red lines of f. 4r (label 2r) repeat the painted title in runes, read in print (Bischoff no. 29, Derolez 1953 p. 182). A heading in Aethicus letters on f. 81v is also read in print: *De partibus orationis* (not opened) |
| Bern 85, f. 117r | Seen. Aethicus letters: *Amen. Explicit prologus* (Bischoff no. 31; the clear words follow in red) |
| Karlsr. 340, p. 110 | Read, see above |

## Karlsruhe 340, p. 110

Everything is in `targets/karlsruhe340/NOTES.md`. In short: the Vienna penitential book puts the first words of sections into these signs
(*D|omino eximio* in Fulgentius's letter 8, *F|irmissime tene et nullatenus du|bites* in his *De fide ad Petrum*, and three short ones). That
fixes 14 of the 33 Karlsruhe letter signs; the rest follow from Bischoff 1952 and the context, and the red dots of the original, not used for the reading, fall between
the syllables. The page also has *puer natus est nobis* in the vowel cipher and a square of nine capitals (V D H / L E X / C I R) whose
four lines through the middle are *hec vera lex Dei* (so Bischoff 1952).

## Karlsruhe, Aug. perg. 176, f. 32v

Red-brown ink, top margin, above Augustine on the first letter of John. `?` = doubtful, `/` = alternatives.

    line 1   Y(or r) · I · Y · P · P ·
    line 2   E(turned) · B · V · z(or 3) · Y(dotted) · 2(or r) · d d d(crossed) · N · t(or e) · g ;·  B · O · W(or turned M) :: K f H-like sign

Holder (I, 1906, 411-413) prints it as `Y-I-Y-pp- | J-B-V-.z-y. dddä.N.e.q,B-O. W::R:fM` (from the uncorrected machine text of his book) and says nothing about it. The same book has a riddle in
runes and a rune alphabet on f. 2r, both read in print. Tried with `test176.py`: every shift of the alphabet and of the reversed alphabet,
vowel = next or previous letter, each also backwards, over 64 readings of the doubtful signs. Best score -5.6 per letter; Latin test
texts of 23 letters in the same systems come out at -3.7 to -4.8 and are recovered. The signs of Karlsruhe 340 give no words. The frequent
dots and the doubled P and d suggest initials of words, or a row of letter signs as in a charm. That is only a guess, and 23 signs are too few to prove a reading.

## Cod. Sang. 28, p. 263

Scherrer: "ein Buchstabenräthsel in Kreuzform", without a solution. The red letters in the middle give *SALOMON*, the red corners *ISTA SUNT
QUAE NON INTELLEGIT*. The black arms, from the centre outward: *mulierem erantem*, *vestigium aquile in ae(re)*, *semitam serpe(ntis) in petra*,
*viam navis in mari*; small letters *in eccl(esia)*, *in Xpo*. That is Proverbs 30, 18-19, the things Solomon does not understand. The last
letters of the arm *in mari* (NON?) are uncertain. Two web searches found no printed solution; the literature on figure poems was not searched. No folder made: it is not a cipher.

## Paris, BnF, Latin 12048 (Gellone Sacramentary), f. 264r

Row of the BnF early Latin sweep (25 Dec 2026). Seen at native resolution on 26 Dec 2026 (Gallica view 529, `openapi.bnf.fr`, no block).

**ANNI is not part of the cipher.** The painted title above it ends *PER CIRCULU*: P with the bar for *per*, then square C with a small i in it, R,
square C with a small u in it, L, U. The red *ANNI* completes it: *In nomine sanctae trinitatis incipit martyrologium per circulum anni*. The
objection in that row, that Bischoff's reading leaves *ANNI* out, falls away.

**The signs** are D and omega under one bar, then six: gamma, turned N, I with long serifs, sigma, chevron, S-like sign with a double bar on
top; then three dots. Bischoff: probably *D(e)o gratas* for *gratias*.

| Sign | Bischoff | Vienna / Karlsruhe alphabet |
|---|---|---|
| omega | o | o, same shape: agrees |
| gamma | g | not there; Greek g |
| turned N | r | the r there is close (short v and a long right stroke), not the same: weak support |
| I with serifs | a | closest is i, which has one more bar on top: does not support a |
| sigma | t | the sigma-like signs there are s, once t; other form: no evidence |
| chevron | a | l: disagrees. The Paris form, thin left and thick right stroke, looks like an A without its bar |
| S with bars | s | not there; Bischoff compares the Samaritan samech |

So the alphabet does not give another reading and does not prove Bischoff's. One sign agrees, one is close, one disagrees. It is at most a related mixture, not
the same alphabet. *Deo gratias* stays the probable reading: it suits a red line under a title, and D and omega under a bar are plain. Proposal: the
bar on the last sign marks the abbreviation *grat(ia)s* or the like, so that no slip *gratas* is needed. That cannot be proved from eight signs.
The edition (Dumas and Deshusses, CCSL 159, 1981) was not opened; it may print the line.

## Other flagged pages seen

| Page | Flag | Verdict |
|---|---|---|
| Cod. Sang. 552, p. 133 | "Versuche in Kryptogrammen" (e-codices) | `oia lxrfbrbnt`: vowel cipher, *omnia lurearant*; not a word as it stands, perhaps a slip for *laurearant* (proposal). Pen trial, known system |
| Cod. Sang. 552, p. 263 | margin | `rbdkckbxs erbbrxm` = *radicibus erbarum* (catalogue) |
| Cod. Sang. 278, p. 514 | Scherrer | alphabet verse *Ferunt ophir ...* in the vowel cipher. P. 511, his number, has none |
| Cod. Sang. 232, front paste-down | Scherrer | `npkFR` = *Noker*, glossed |
| Cod. Sang. 459, pp. 17-18 | Scherrer | *karolus piissimus imp. obiit*, vowel cipher, in the catalogue |
| Cod. Sang. 127, p. 379 | runes | scribe's name in six runes, read (Ratger) |
| Cod. Sang. 237, p. 327 | alphabets | Hebrew, Greek, Aethicus with names; charm in plain Latin |
| Cod. Sang. 911, p. 290 | "runic" (Scherrer) | two words upside down in long charter letters; pen trial, not read, not runes and not a cipher. P. 291 nothing |
| Cod. Sang. 218, back board | "Runen" (Scarpatetti) | framed zigzag with uprights; ornament or a mark, too short to test |
| Cod. Sang. 731, p. 33 (AD 793) | monogram not read | letters q, A, T, V, O, S in the bowl of a Q; a monogram, not a cipher; still unread |
| Cod. Sang. 189, pp. 380-381 | odd script | *Iosepuss scripsit* in charter cursive |
| Cod. Sang. 681, p. 192 | recipe in vowel cipher | not on this page; edited text (Bischoff no. 134) |
| Cod. Sang. 1394 (part 20), p. 1 | dots for vowels (Scherrer p. 199) | very faint *Quomodo*, read by the catalogue; Hebrew letters and plain Latin verses |
| Karlsruhe, Aug. perg. 176, f. 2r | Holder | riddle in runes and rune alphabet, read in print. F. 32r nothing |
| Karlsruhe, Aug. perg. 254, f. 211r | Holder | rune alphabet with names. F. 210v nothing |
| Karlsruhe, Aug. perg. 60, f. 223 | "Versuch einer Chiffrierung" of neumes (Brambach) | 12th c.; ordinary neumes with clef letters on both sides, no cipher seen |

## Flagged, not opened

| Page | Reason |
|---|---|
| Cod. Sang. 845; 681 recipe | vowel cipher, edited |
| Cod. Sang. 876 pp. 278-281, 878 pp. 320-321 | alphabets; 876 seen in wave 1, 878 the *Abecedarium Nordmannicum*, studied |
| Cod. Sang. 904 | ogham glosses, read and published |
| Cod. Sang. 1395, p. 419 | already `targets/stgall1395` |
| Cod. Sang. 2, 11, 14, 40, 44, 70, 120, 126, 185, 188, 219, 221, 225, 238, 907, 1394 | scratched glosses in runes, published by A. Nievergelt (2009, 2019); not visible in ordinary photographs. His book was not opened: it may list scratches he could not read |
| Cod. Sang. 119, 390, 555, 579 p. 324, 732, 913 | catalogue note already gives the reading, or erased, or neumes |
| Cod. Sang. 855 (monogram), 1396 part 18 | not dated by the note, or 15th/16th c. |
| Bern 36, 218, 417, 200 | later than 1100 |
| Bern 88, 109, 250, 344, 347, 348, 357, 358, 394, 451, 611, 668 | shorthand (Tironian notes) or no cipher in the description |
| Karlsruhe, Aug. perg. 132, f. 165v | runes printed by Holder (*constitit argenti ...*); the online images stop at f. 106v plus a few unnumbered ones, so the leaf was not found |
| Karlsruhe 405; 399 f. 229r | 13th and 15th c. The second is unread (Bischoff no. 16c) and may suit a sweep of later pages |

## What was searched

- Printed: Scherrer (St. Gallen, 1875), Hagen (Bern, 1875), Holder I (Reichenau, 1906), Brambach (Karlsruhe): full texts on archive.org,
  about 20 terms each (Geheimschrift, Runen, Alphabet, notae, unleserlich, ignot-, Tiron-, Federproben ...) and Scherrer's register.
  Steinmeyer 4, list of manuscripts, St. Gallen part. The texts are machine-read; a misread term is missed.
- e-codices: full-text search, 24 terms in both collections (48 queries).
- BStK Online: all 188 entries of the three libraries; 25 name one of the terms, nearly all as titles of literature.
- `known.py`: 340 appears only as a comparison piece for Clm 6411; no hit for Aug. perg. 176, Cod. Sang. 28, 552, 731, 899. DECODE: no record under St. Gallen, Bern or Karlsruhe names.
- Derolez, *Runica manuscripta*: only as cited by e-codices.

Pages opened: 36 (21 St. Gallen, 7 Bern, 8 Karlsruhe), 11 of Vienna 2223, five of them only to find the leaf numbers, and 1 of Paris lat. 12048. Limit 60.

## Routes

e-codices, BLB Karlsruhe, archive.org, BStK Online, MGH and the ÖNB image server all answered scripts at one request in 2.3 seconds or slower;
no bot check, Chrome not needed. Refused: OAPEN (403, one request, not repeated) and Google Books (429, not repeated). The Würzburg
library server did not answer. ÖNB serves only about 900 by 1,300 pixels for Vienna 2223.

Scripts: `fetch.py`, `ecimg.py` (e-codices pages), `blbimg.py` (BLB pages), `blb_oai.py` (BLB list, 2,850 records), `crop.py`, `test176.py`.

## Left

1. Bischoff in *Libri Sancti Kyliani* (1952) 52 f.: does he print the Karlsruhe text? **Answered 28 Dec 2026: yes**, *magnus est labor seu(?) maior est bremia eterna*; the scan is at https://archive.org/details/librisanctikylia00bisc.
2. The Vienna alphabet was tried the same day on the two other pages that Bischoff places near it: Clm 6411, f. 1r, no reading
   (`research/clm6411/NOTES.md`), and Paris lat. 12048, f. 264r (own section above).
3. Bischoff's reprint with additions (*Mittelalterliche Studien* III, 1981) and Nievergelt's book on scratched runes were not opened.
4. The hand of the strip in Aug. perg. 176 needs a date from a palaeographer.
