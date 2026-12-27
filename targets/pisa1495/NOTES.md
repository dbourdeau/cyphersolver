# pisa1495: letters of the Pisan envoys in Rome to the Anziani of Pisa, 1495-96, in their key A (and key B1)

Status: in progress (no page yet: under 80%, and the clear text of the Rome letter can still be worked) · read in part · two glossed letters, 251 of 315 cipher words (79.7%) counted as read, only where the key gives
the whole word: Borgondio Leoli's letter of August 1495 (f. 250), 25 of 33 (75.8%), and the letter of 1 March 1496
(ff. 230r-231v), 226 of 282 (80.1%). With the decipherment the recipient's clerk wrote over the cipher, 279 of 315 (88.6%);
that is a second figure, not the count. Two letters are **decoded, not read**: the Rome letter of 22(?) November 1495
(ff. 81-83), where key A gives 125 of 220 cipher words whole in agreement with the clerk's gloss but the clear text is read
only in a first pass (about 60% of its words without doubt), so the letter does not yet read as sentences; and the letter
of Leoli and Pietro Griffi (f. 80, end of January 1495, no decipherment of the time), where key A gives every sign a value
in 18 of its 76 cipher groups. Counted by `count.py`; recounted by an agent that did not build the keys (see "Checks").

**Who read it before us.** The Anziani's clerk at Pisa deciphered the letters of ff. 81-83, f. 250 and ff. 230-231 on
arrival: his decipherment is written letter by letter over the cipher. The readings of those cipher words are his.
**Mark Vladimir Prizmic** published a transcription and reading of the seven cipher lines of f. 80, with an alphabet
taken from the clerk's glosses of 1495, on 26 December 2026 at 00:30 UTC (working paper v1, Zenodo record 25643750,
<https://zenodo.org/records/25643750>). He read the letter signs first; we did not see his paper before the maintainers
pointed to it (see "f. 80"). What is new here: the transcription of the cipher and of the clerk's glosses; key A,
rebuilt from his glosses, tested on a letter held out, and found to serve the envoys from 1495 to 1496; key B1, the
second key of the 1496 letter, and the change of key in that letter; a check of every glossed word against the keys
(`words.tsv`); f. 80 settled on the image sign by sign against Prizmic's transcription and decoded with key A as far as
it goes; and the English. No edition was found. Not an independent solution.

Sibling folders from the same DECODE record: `targets/leoli1495` (16 Aug 1495, f. 243, its own key, read from the cipher
alone) and `targets/pisa1495lucca` (Lucca, 28 Aug 1495, key B3). **The record holds four keys**: key A (this folder),
key B1 (this folder, first part of the 1496 letter), key B3 (Lucca) and the key of f. 243.

## The letters

Archivio di Stato di Pisa, Comune di Pisa, letters to the Anziani; DECODE record R1924
(<https://de-crypt.org/decrypt-web/RecordsView/1924>). DECODE's photographs (4368 x 2912 pixels) are not included;
publishing them needs the archive's permission.

| document | folio, photograph | what it is | key | cipher words |
|---|---|---|---|---|
| rome1495 | ff. 81 (P2, right page), 82v and 82 (P3, both pages), 83 (P4, left page) | the Pisan envoys in Rome to the Anziani, dated at the foot of f. 83 "Ex urbe, die .. novembris xxij(?) 1495" (the day is not sure; the year is clear) | A | 220 |
| leoli1495aug | f. 250 (P9) | Borgondio Leoli, Rome, to the Anziani, "augusti 1495", signed "Servus Borgundius" | A | 33 |
| rome1496 | ff. 230r (P5), 230v and 231r (P6), 231v (P7) | the envoys in Rome, "ex Urbe die p(rim)o martii 1496", postscript "die iij martii", signed "li medesimi" | B1, then A from "per piu cautela //" (f. 231r) | 282 |
| leoli-griffi 1495 (not counted) | f. 80 (P1; upstream lead 11323) | Leoli and Griffi, signed "Borgundius Leolus et Petrus Griffus", Rome, "die xxx[i?]" (or xx[ix?]) January 1495: seven lines of cipher between clear lines | A (no gloss) | 76 groups |

In January 1495 the Pisan year (from 25 March) and the common year agree. Our first package named the second envoy of
f. 80 "Simone Griffo"; that was wrong. The signature reads Petrus Griffus (Prizmic reads the same); a "Simo(ne?)
Franc(isc)o" is named in the clear text after the cipher.

## One key

The 1495 letters and the second part of the 1496 letter are in one key. The tables first built from them separately
(A2 from the 1495 glosses, B2 from the 1496 glosses after "per piu cautela //"; both kept in `keys_source/`) give the
same value to all 14 signs they label alike, and key A2 alone reads the 1496 part: 26 of 29 fully valued words agree
with the clerk's gloss (D. Bourdeau's check; key B1 on the same pages, 7 of 32). `build_key.py` joins them into
`key.tsv` (key A). Seven signs were written under different labels in the two tables; on the images (P2, P3, P6, P7,
26 Dec 2026) they are the same sign, and they have the same value:

| key A2 label | 1496 label | shape | value |
|---|---|---|---|
| √ | v | v-shaped, the right arm long | m |
| b' | h | tall stem, foot curling right and back (an open b or h) | s |
| X- (and X) | ϕ | 9-like loop on a straight descender crossed by a bar | ss |
| Ꝃ | A | triangle with a bar below | ll (the 1496 table gave l: the clerk's glosses are alle, alla, allo, quelle, sulle) |
| o | θ | o with a bar on top | o |
| 2o | 2° | 2 with a small raised circle | a |
| Φ | φ | circle with an upright stroke through it | h |

ʃ and h are **not** one sign: ʃ is a tall 3 reaching above the line; the 1496 h is key A2's b'. Both are s. The 1496 #
(two uprights crossed by one bar, glossed o 33 times) is not the sign of f. 80 that we write ‡ (one upright crossed by two
bars); see "f. 80". A value is used when it is the sign's majority value with at least two glossed alignments, pooled
over both letters (the rule written before key A2 was built); values glossed once are listed in `key.tsv` with `?` and
not used: ⁊ = a (allo), £ = tt (lettera), ƶ = mm (immo). Key B1 (`key_B1.tsv`) follows the same rule.

## How the cipher works

A substitution of single signs for letters, with homophones for a few letters, signs for doubled letters, and code
words written in ordinary letters for persons and powers. Words are separated by points or spaces.

**Key A** (`key.tsv`): 9, 9' and 2o = a, n = b, 7 = c, 6 = d, 2, g and ǂ = e, B = f, 5 = g, Φ = h, p = i, 4 = l, √ and
~ = m, 8 = n, o and # = o, 3 = p, R = q, π = r, ʃ and b' = s, δ = t, y = u/v; Ꝃ = ll, X and X- = ss. Code words: Sat =
Vinegia (Venice; glossed three times), Pilos = Appiano (twice), fo = papa (twice, glossed "pp"); "zuo dixal", "regl.",
"9 gel.", Gel, oL9f and others carry no legible gloss.

A worked line, f. 81 L03:

    4 9 | p 3 3 o X  p n p 4 p δ 9 | ~ 9 8 δ 2 8 2 π y p | 8 2 7 2 X  p δ 9 | 6 p
    l a | i p p o ss i b i l i t a | m a n t e n e r u i | n e c e ss i t a | d i    "la ippossibilita ... mantenervi ... necessita di"

The clerk wrote "la", "ipossibilita", "mantenerui", "necessita", "di" over these groups.

**Key B1** (ff. 230r-231r, to "per piu cautela"): 9 and 20 = a, 2 and Ib = b, 6 = c, m and 8 = d, 5 = e, 3 = f, y = g,
7 = h, p = i, 4 = l, ϕ and δ = m, B = n, θ = o, G = p, q = q, 10 = r, # = s, oo = t, R = u; γ = nn, ǂ4 = ll, ǂm = mm,
A = u; ǂ3 = ff, ≢ = tt. Code: the sign = (two strokes) = et; 36 = lega; "Gimel" = Fiorentini or Firenze (the gloss is
"firen.." each time; counted as read, the two forms being one name). Glossed once only, so not used:
Ⓑ = Pisa, "Angel" = Genovesi, a barred 8 = Re, Ξ = et, 30 = b, x = x.

A worked line, f. 230r L25 ("Circa il sollicitare ..."), key B1:

    4 9 | B θ # oo 10 9 | @36  | 6 θ B | @Angel   | @=  | 4 p 9 4 oo 10 p
    l a | n o s t  r  a | lega | c o n | (Genovesi, glossed once) | et  | l i a l t  r  i     "la nostra lega con [Genovesi] et li altri"

At the foot of f. 231r the writer puts "per piu cautela //" ("for greater caution", itself in key B1) and from there to
the end of f. 231v uses key A: the same shapes change value (2 b > e, 6 c > d, 7 h > c, 8 d > n, # s > o, 5 e > g,
R u > q, δ m > t, ϕ m > ss). Example, f. 231r lower L06, key A: `p ƶ θ` i(mm)o, `θ 5 8 p y 8 θ` ogniuno, `9 A 2°` alla,
`h 7 θ 3 2 π δ 9` scoperta: "... immo che ogniuno alla scoperta facesse il debito" (rather that everyone should openly do
his duty).

**How the keys were rebuilt and tested.** Every sign of the glossed groups of ff. 81-83 and f. 250 was aligned with the
clerk's letters by dynamic programming; a sign gets the value it carries in most of its alignments, if it has at least
two. Before the build, an agent that did not open f. 80 settled on the image 85 glossed groups (the 24 that an earlier
parser had dropped, one missed line, and the groups with the signs ʒ, 3, 5 and ʃ); where key and gloss disagreed it found
13 sign misreads, 9 gloss misreads, 6 places where the clerk's gloss does not fit the signs, and 2 real second values.
The test was written and hashed before the build (`heldout/`): a key from ff. 81-83 alone read the glossed signs of
f. 250, held out, at 0.913 (150 units) against a pass mark of 0.85; 200 keys made by shuffling its values scored 0.052 on
average and 0.307 at best. Passed. That key (A2) was frozen (sha256) before f. 80 was decoded. Keys B1 and B2 were built
from the 1496 glosses in the same way, sign by gloss letter; B2 was joined to A2 on 26 Dec 2026 as described above.

## What was happening

Pisa threw off Florentine rule on 9 November 1494, when Charles VIII came through on his way to Naples, and kept its
freedom until 1509 (Guicciardini, *Storia d'Italia*, book I). Charles was in Rome in January 1495 and left it on
28 January; the f. 80 letter, of the end of that month, reports on persons named only by code words, someone who has
"a good commission" and may do something about Sarzana, and a man to be removed and another coming. In August 1495
Leoli writes of a crossing by sea "a tempo" and "aiuto di Napoli" (help for Naples, where Ferrante II was retaking his
kingdom from the French). Florence paid the King to have Pisa back (Treaty of Turin, August 1495). The Rome letter of
November 1495 turns on "la ippossibilita" of holding out, the "necessita" of choosing a course, the citadel ("la
citadella in deposito"), Venice (code word Sat) and the League, and its right page sets out, partly in Latin, terms on
the Anziani, the contado, the podestà, civil and criminal jurisdiction, gabelles and the customs house; reading it as
terms for Pisa's government in the months after the Treaty of Turin is our inference. The French captain of the citadel
handed it to the Pisans on 1 January 1496 (Guicciardini, book III). In the letter of 1 March 1496 the envoys report that
the Venetians are giving men for Pisa and "un homo di auctorita" (f. 230r L33), that the Florentines are trying to enter
the League and to treat with the Genoese, that the League means to take Pisa under its protection and to warn Florence
(f. 231r R21-R25), and that the Pope told them everyone should openly do his duty (f. 231r lower). "Appiano" is
presumably the lord of Piombino; "OL" also stands in Leoli's letter of 16 Aug 1495 (`targets/leoli1495`), where it is
linked to France only by inference. Everything about persons beyond the clerk's words is inference.

## How it was read and counted

`count.py` writes `words.tsv` (every cipher word: signs, key output, the clerk's gloss, status, read or not, read with
the gloss, why) and `decryption.txt` (the keys applied, unedited), and prints the counts. **A cipher word is read only
when the key gives the whole word** (every sign valued, none doubtful on the image) and the output agrees with the
clerk's gloss, or differs from it only in spelling, or stands where the gloss is faint and is accepted as the word. Each
decision on a differing or unglossed word is in `judgements.tsv` with its reason.

| | rome1495 | leoli1495aug | rome1496 |
|---|---|---|---|
| state | decoded, not read | read in part | read in part |
| key gives the word; agrees with a legible gloss | 81 | 22 | 174 |
| key gives the word; differs from the gloss only in spelling (salute / saluti, napuli / napoli, disse / dissi) or by the clerk's slip (alruno for alcuno) | 15 | 1 | 12 |
| key gives the word; gloss faint or missing; accepted (`judgements.tsv`) | 29 | 2 | 40 |
| **key gives the whole word (read, in the two letters read in part)** | **125 of 220 (56.8%)** | **25 of 33 (75.8%)** | **226 of 282 (80.1%)** |
| key gives a word that is not the gloss's word, or not a word | 48 | 3 | 4 |
| the key leaves a sign open; the clerk's gloss gives the word | 13 | 2 | 23 |
| the key leaves a sign open; no legible gloss | 34 | 3 | 29 |
| read with the clerk's gloss (second figure) | 152 (69.1%) | 29 (87.9%) | 250 (88.7%) |

Against the maintainers' figures (122 of 217, 25, 240): the Rome letter figure includes five places of the code word Sat,
whose value Vinegia the key now holds from three glosses, and one word found in the clear-text pass (P3L L31 aiuto); on
the 217 words of the earlier transcription and without Sat it is 119 (we also reject "testamento", P2 L12, where the gloss
reads tri ſtamen.., another word). Three cipher groups that the earlier transcription had missed (P2 L07, P2 L22, P3L L31)
were found in the clear-text pass and settled on the image, so the letter now has 220. The 1496 count is lower because a
value glossed once is no value here: genovesi, Re, Pisa (twice), bisognio, immo, lettera and allo are holes for that
reason (with those values it would be 234, and up to 238 counting four more words that depend on values glossed once: et,
Re, potte, al); and capit- | -re (f. 231v V19-V20) gives "capitre", no word, so both halves are holes.

A few words are split over two or three cipher groups (P2 L09 ri | soluere; f. 230r L23 ned u | b | itiamo; f. 231r lower
L12 dispo | sta; f. 231v capit | re); each group is counted as a word, as in the earlier package. Sign ζ (P4 L02, L07,
glossed "gabelle"; the L07 sign is doubtful) has one clean alignment, so no value; ʒ (10 places, all 1495) stands under s
or ss where it is glossed and has no value in key A.

## The Rome letter: clear text

Our first package printed the clear text of ff. 81-83 only roughly, with many "...". On 26 Dec 2026 an AI agent read it
line by line on 1.6-6x crops, without the key (`reading.md`, which now gives every line). It reads about 60% of the
clear words without doubt (f. 81 about 70%, f. 82v 65%, f. 82 50%, f. 83 60%); the rest is marked doubtful or
illegible, and no second reader has checked it. That is not yet a text that reads as sentences, so the letter is counted
as decoded, not read, as the maintainers asked. What the pass changed:
- There is no "Zanni": the word our rough copy read so many times is hauer / hauerui / hauessi ("to have"), with an h
  shaped like a z ("lettera hauerui", "lo ha facto").
- Most of the signs we wrote "&" are ch(e); the looped sign on a crossed descender is p(er).
- The date line reads "... nouemb(ris) [xxij?] 1495"; the day numeral is not sure (22, possibly 13), but the opening
  "Jo ho receuuto lettere de xiiij ... fino adi xvij, qui a [xxiij?]" (letters of the 14th to 17th received here on the
  22nd or 23rd) favours 22-23 November.
- The signature is not Leoli's: "[Iohe(s)?] ... mil(es)" and "Gu[.]o Bo[r?]g[ā?]dino" (or Bogardini) are the readings
  so far; who signed stays open.
- A postscript of three lines names Ser Mattheo, someone "fu preso et rubbato" (was taken and robbed), and Chiarugetto
  de' ferri; its one cipher group is glossed "vin?g..".
- The address panel reads "Mag(nifi)cis d(omi)nis ... Antianis ⁊ Vexil(lifero) iustitie ciuitatis Pisarum".

## f. 80

**Prizmic's paper, and whether we saw it.** Our transcription of f. 80 and its first decode were made on 25 December
2026 (about 22:05-22:11 UTC), after key A2 was frozen. Prizmic's paper was published on 26 December at 00:30 UTC; a
search of our agents' working notes finds no mention of it before the maintainers' comment of 26 Dec 05:33 UTC. We had
not seen it. He published the reading first, and he is credited for it (`profile.json`, role "prior solution"). He read
the letter signs with an alphabet taken from the clerk's glosses on ff. 81-82v, as we did, and gave the passage as
connected Italian with its 24 code words unread; his data (transcription, key, a recount script) are CC BY 4.0.

**The two transcriptions compared, sign by sign.** Of his 311 letter signs, 280 are the same in our first transcription
(`compare_prizmic_f80.py` in the working folder). We then settled every difference on 4-5x crops of the photograph,
before decoding with key A; the settled copy (v2, `transcription_P1.txt`) was hashed at 06:00 UTC on 26 Dec, and each
place is in `P1_settle.tsv`:
- **His readings confirmed**: the 9 with a stroke under it (15 places; we had written plain 9) is a sign of its own; the
  q with a barred tail (L03, L06; we had 9) is key A's X- (ss); the 2 with a raised a (L05, L07; we had 2o); the p with
  a barred tail (L02); the delta of L02 (we had a closed 6); the K-like code sign between dots (L02; we had R); the
  quanto of L04 has one delta (we had two); the sign after 9_ in L06 is 8, not B; L07 begins with one blotted 2o (we had
  2 2o); and the second envoy is Pietro Griffi.
- **His readings not followed**: L06 "tuotto" (we see two loops after the delta, δ oo f ‡: tutto); L07 "scrrivo" (one π,
  and the last sign is a clear 2: b' 7 π p oo 2, scriue). L04 note / none (δ or 8) and the blotted sign of L03 con stay
  doubtful in our copy; he reads them as t and n.
- Code words he reads as bion, huc, Qui nam, mast stand in our copy as bian, hue, gni. nami, moest?; they are not
  counted either way.

**Decoded with key A (the count).** 18 of the 76 groups have every sign valued, 241 of 332 units (`decryption_P1.txt`).
The maintainers count 31 groups: that is our first transcription with the 1496 values # = o, R = q, Φ = h. We take R = q
and Φ = h, but we do not count f. 80's ‡ as the 1496 #: the 1496 sign is two uprights crossed by one bar, f. 80's is one
upright crossed by two bars, and no gloss stands over the f. 80 form (with ‡ = o, 20 of 76). The 9_ of f. 80 is not the
1496 g (glossed e; a looped tail, no stroke) and stands under no gloss either; nor do oo, x, 2a, y°, m, p-, f, Z, z. So
the key does not give f. 80 as sentences, and it stays **decoded, not read**.

**Context test (a second figure, not the count).** Giving those signs the values the words of f. 80 suggest (‡ = o,
9_ = e, oo = u/v, x = i, 2a = nn, y° = i, m = bb, p- = rr, f = tt, Z = mm, z = z), and the doubtful signs the one value
that makes sense (L03 con, L07 aprite; L04 note / none stays open), 51 of 76 groups are complete, and the 54 letter-sign
groups read as Italian (`decryption_P1_context.txt`): "[OL] si parti hieri e pocho poi [rof] con li conpagni e sara con
[..] ad proibire [bian] e vedere se puo trarre li [K] [hier] [Ser] non dubitate perche a buona commissione fara forsi con
[bram] qualche cosa du Sarzana ... quanto vi abbiamo scitto ... benche ci busongna [vt] principale con [OL] quasi dice
che [..] anno ... tutto [mb] da [Ser] non ci e aviso [ful] sara rimosso e l'altro viene ... e nostro [ef] [Aron] scrive a
[moest?] aprite la lettera e vederete che [ram] vanno bene". This is Prizmic's reading in all but tutto, scrive and the
open note. None of these values is in `key.tsv`.

## Transcription doubts

- the ʒ / 3 / 5 / ʃ family (all 1495 pages) - read: short 3 = p, tall ʃ = s, 5 = g; ʒ (10 places) stands under s or ss in its glosses (speranza, feſſ, iudi?:ſſ, e·ercito) and has no value in key A; settled by height on 85 glossed groups before the key was rebuilt; checked: image, decode, transcription; 5 = z once (P2 L13 speranza) and the s-sign = z once are real second values, not used.
- P2 L05 group 1 ("p 8 7 7 9 ? ~?") - read: as transcribed; checked: image (independent check), decode; the checker sees a 5 in 5th place and perhaps 7 9 for 7 7; the word is a hole either way.
- P3R L11 group 2, first sign - read: R; checked: image (independent check, blind helper), decode; it looks like the B of this hand (open lower lobe); the word is a hole either way.
- P9 L25 group 4 - read: five signs; checked: image (independent check, blind helper), decode, transcription; still a hole.
- ç (P3R L15 "forte··e") - read: a new sign, small c-body with a separate hooked tail; checked: image, decode; no value, hole.
- P3R L22 "palasso" 4th sign - read: 9; checked: image (independent check), decode; the checker saw a 2; key and gloss agree with 9.
- P3L L29 3rd sign - read: ʃ?, doubtful; checked: image (two independent checks), decode; hole.
- f. 231r lower L05 group 4 ("6 9 4") - read: gloss "dal" (the first package had "del"); checked: image, 26 Dec 2026; key and gloss agree.
- barred double-letter signs of key B1 ǂ4, ǂm, ǂ3 (f. 230r L32, f. 230v L02, L07, L08, L29, L30; f. 231r R24-R25) - read: values from the clerk's glosses (ll, mm, ff), base shape under the bar not settled; checked: image, decode; marked `?` where the base is unclear, and those words are holes.
- Ib and Ξ (f. 230r L23, L34; f. 231r R18) - read: Ib = b, Ξ = et (glossed once, no value); checked: image, decode; the two look alike and may be one sign.
- f. 230r L37 (edge torn), f. 231v V13 last sign, f. 231r lower L03 first sign of "potesse" (5 or 3) - read: doubtful; holes.
- f. 231v, start of V20 - read: a 9-like mark at the margin edge, left of "π 2", not transcribed; checked: image, 26 Dec 2026; it may be the a of capit[a]re or a stray mark; capit- and -re are holes.
- f. 80: every place where our first transcription and Prizmic's differ - read: as in `P1_settle.tsv`; checked: image, 4-5x crops, before decoding with key A; doubtful in the settled copy: L01 group 9 ‡? (or a blot), L03 group 8 8? (or B), L04 group 8 δ? (or 8), L07 group 6 2o? (raised circle under a blot).

## Remaining gaps

- rome1495, clear text: about 40% of the clear words doubtful or illegible in the first pass; this is what keeps the letter decoded, not read - blocker: workable; no outside blocker: a second reader on DECODE's photograph (and a person for the doubtful hands) could settle much of it; the original sheets would settle the rest.
- rome1495, leoli1495aug, rome1496: 159 words the key does not give whole (a sign without a value, a doubtful sign, or an output that is not the word; 55 of them have a legible gloss), listed in `words.tsv` - blocker: illegible; most stand on f. 82 (P3), where the clerk's gloss is faint and the sign is doubtful on DECODE's photograph, the only image; the original sheets, or more glossed letters in key A, would settle the signs.
- rome1495, code words zuo dixal (3), regl. (2), 9 gel. - blocker: no-key-material; their glosses are faint or partly read and no other letter glosses them; the Pisan key book would settle them.
- rome1496, code words Ruf (twice), BP, B⊢D, 48, Gel, oL9f, Þ4 (glossed only "Lu"), P8 (glossed "pp~"), and the values glossed once (Genovesi, Re twice, Pisa twice, et) - blocker: no-key-material; unglossed, or glossed once, and no other glossed letter in R1924 uses them; a glossed sibling letter in the Archivio di Stato di Pisa would settle them.
- f. 80 (P1), code words OL, rof, bian, K, hier, Ser, bram, P, gni. nami, hue, gel, vt, mb, ful, ef, Aron, moest?, ram and the code sign ꝗꝗ - blocker: no-key-material; glossed nowhere in R1924; the cipher list that the postscript says was sent to Pisa, or a glossed letter of Leoli and Griffi of early 1495 (Archivio di Stato di Pisa), would read them.
- f. 80 (P1), signs ‡, 9_, oo, x, 2a, y°, m, p-, f, Z, z - blocker: no-key-material; they stand under no gloss in any letter of the record, so their values (context test above) cannot be checked against a period reading; a glossed letter that uses them would settle them.

## Escalation

- [x] siblings: all eleven photographs of DECODE R1924 opened; the record holds four keys (key A, B1, B3, the f. 243 key); none glosses these code words or the f. 80 signs.
- [x] clear-pages: the clear text frames every cipher run; the clerk's interlinear decipherment is the period reading of ff. 81-83, 250 and 230-231.
- [x] known-keys: the f. 243 key and keys B1 and B3 compared with key A: P = i and 6 = d are shared with the f. 243 key; other shared shapes have other values. Keys A2 and B2 joined as key A after the maintainers' review.
- [x] print: online searches (25 Dec 2026) for Leoli, Griffi, the Anziani letters of 1494-96 and the Bollettino Storico Pisano found no edition. M. Lupo Gentile's article in the *Bollettino storico pisano*, n.s., 1940, pp. 1-81 (cited so in the inventory of the Comune di Pisa, Divisione C, with letters of the Anziani in an appendix; Prizmic gives the author) **has not been checked**. F. Molard's sixty letters relating to Pisa (1889) and G. Scaramella's "Relazioni tra Pisa e Venezia (1495-1496)" (*Studi storici* 7-9, 1898-1900), which Prizmic searched for January 1495 only, **have not been checked** for the letters of November 1495 and March 1496.
- [x] key-rebuild: A2 rebuilt from every glossed group after the image settlement, with a held-out test; B1 and B2 from the 1496 glosses; A2 and B2 joined.
- [x] retry: every unglossed group decoded with the frozen keys; f. 80 settled again on the image against an independent transcription (Prizmic's) and decoded with key A; context values for f. 80 reported apart and not counted.

## Checks

- `python3 targets/pisa1495/build_key.py` (writes key.tsv and key_B1.tsv from `keys_source/`), then
  `python3 targets/pisa1495/count.py` (writes words.tsv, decryption.txt, decryption_P1.txt, decryption_P1_context.txt,
  counts.json).
- An agent that had built none of these files (26 Dec 2026) rebuilt key.tsv from `keys_source/` and recounted every word
  with its own parser and decoder: same words, key output and statuses; it accepted the spelling decisions except three
  (testamento, and capit- | -re), which are now reversed here. It reproduced f. 80's 18 of 76 groups and 241 of 332 units
  (20 with ‡ = o), confirmed on the images the seven sign identities between the A2 and B2 tables and A = ll, and looked
  blind at 4-5x crops of 15 settled places of f. 80 (seven of the 9_, both X-, both 2a, p- and δ of L02, quanto, tutto,
  scriue, the doubtful δ? and 8?, ‡?): the image supports every verdict. It saw f. 80's ‡ and the 1496 # as different
  written forms.
- Earlier checks (first package): an agent that did not build key A2 recounted f. 80 with its own script and checked
  10 units on the image; an agent that did not build the 1496 transcription compared 80 random units with the image
  (79 agree, 1 doubtful); the transcriptions of the 1495 pages were sampled on the image by an agent that had not made them.

## Who

Andrew Beling (ajbeling) directed the work. AI agents transcribed the cipher and the glosses, settled the doubtful signs,
rebuilt and tested the keys, counted, translated and wrote this folder; other AI agents, which had not built them,
checked the transcription and the counts. The decipherments of 1495-96 are the work of the Anziani's clerk. The first
reading of f. 80 is Mark Vladimir Prizmic's. The maintainers' review (D. Bourdeau, December 2026) found that keys A2 and
B2 are one key. The files here are CC BY 4.0.
