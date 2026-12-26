# pisa1496: the Pisan envoys in Rome to the Anziani of Pisa, 1 March 1496 (postscript 3 March), keys B1 and B2

Status: read in part · 253 of 282 cipher words (89.7%), with the decipherment the recipient's clerk wrote over the
cipher in 1496. Counted by `count.py`; the count was rerun by an agent that did not build it (see "Checks").

**Who read it before us.** The Anziani's clerk at Pisa deciphered this letter when it arrived: his decipherment is
written letter by letter over the cipher groups in light brown ink. The readings of the cipher words are his. What is
new here: a sign-by-sign transcription of the cipher and of his glosses; the two keys rebuilt from his glosses
(`key_B1.tsv`, `key_B2.tsv`); the finding that the writer changes key in the middle of the letter; a check of every
glossed word against the keys (`words.tsv`); and the letter's content in English. No edition of the letter was found
(see "Escalation"). This is not an independent solution.

Sibling folders from the same DECODE record, in other keys: `targets/leoli1495` (16 Aug 1495, read from the cipher
alone), `targets/pisa1495` (key A2, 1495) and `targets/pisa1495lucca` (key B3, Lucca, 28 Aug 1495).

## The letter

Archivio di Stato di Pisa, Comune di Pisa, letters to the Anziani, ff. 230r-231v; DECODE record R1924, photographs 5
(right page, f. 230r), 6 (f. 230v and f. 231r) and 7 (left page, f. 231v). <https://de-crypt.org/decrypt-web/RecordsView/1924>.
The images are DECODE's photographs (4368 x 2912 pixels); they are not included here, and publishing them needs the
archive's permission.

A letter of the Pisan envoys at the papal court, in clear Italian with cipher words and phrases between, dated at the
foot of f. 231r "ex Urbe die p(rim)o martii 1496", with a postscript that ends on f. 231v "ex Urbe die iij martii" and
is signed "li medesimi" (the same). 1496 is the year in both the Pisan and the common style; if the writer used the
Florentine style it would be 1497, which the content (Venetian troops for Pisa, the League's protection) does not
favour. Upstream lead 11323 describes only photograph 1 of this record.

## How the cipher works

A substitution of single signs for letters, with a few homophones, signs for doubled letters, and code words for powers
and persons. The cipher words are short runs between clear words; the writer leaves a point or a space between words.

**Key B1** (ff. 230r-231r, to "per piu cautela"): 9 and 20 = a, 2 and 30 = b, 6 = c, m and 8 = d, 5 = e, 3 = f, y = g,
7 = h, p = i, 4 = l, ϕ and δ = m, B = n, θ = o, G = p, q = q, 10 = r, # = s, oo = t, R = u; γ = nn, ǂ4 = ll, ǂm = mm, ǂ3
= ff, ≢ = tt. Code: the sign = (two strokes) = et; Ⓑ (B in a circle) = Pisa; 36 = lega; "Angel" = Genovesi; "Gimel" =
Fiorentini; a barred 8 = Re.

A worked line, f. 230r L25 ("Circa il sollicitare ..."):

    4 9 | B θ # oo 10 9 | @36  | 6 θ B | @Angel   | @=  | 4 p 9 4 oo 10 p
    l a | n o s t  r  a | lega | c o n | Genovesi | et  | l i a l t  r  i     "la nostra lega con Genovesi et li altri"

The clerk wrote "la", "nostra", "lega", "con", "genovesi", the Tironian et and "gli altri" over these groups.

**Key B2.** At the foot of f. 231r the writer puts "per piu cautela //" ("for greater caution", itself in key B1) and
from there to the end of f. 231v uses another key. The same shapes change value, each change supported by two or more
glossed words: 2 b > e, 6 c > d, 7 h > c, 8 d > n, # s > o, 5 e > g, R u > q, δ m > t, ϕ m > ss. Code words in B2 are
written in ordinary letters: "Pilos" = Appiano (twice), "Caf" = Pisa, "fo" = papa (twice, glossed "pp"). Example, f. 231r
lower L06: `p ƶ θ` immo, `θ 5 8 p y 8 θ` ogniuno, `9 A 2°` alla, `h 7 θ 3 2 π δ 9` scoperta: "... immo che ogniuno alla
scoperta facesse il debito" (rather that everyone should openly do his duty).

## What was happening

Pisa had thrown off Florentine rule on 9 November 1494, when Charles VIII of France came through on his way to Naples,
and kept its freedom until 1509 (Guicciardini, *Storia d'Italia*, book I). In 1495 Charles went home; Florence
recovered ground round Pisa and paid the King to have the city back (Treaty of Turin, August 1495), but the French
captain of the citadel handed it to the Pisans instead on 1 January 1496 (Guicciardini, book III). In early 1496 Pisa
looked for protection to the League of Venice (the Pope, Venice, Milan, Spain and the Emperor) and above all to Venice.
This letter shows the Pisan envoys at the papal court reporting that the Venetians are giving men for Pisa and "un homo
di auctorita" (f. 230r L33), that the Florentines are trying to enter the League and to make an agreement with the
Genoese, that the League means to take Pisa under its protection and to warn Florence that an attack on the cities
under it would be defended by "la lega grande" (f. 231r R21-R25), and that the Pope told the envoys that everyone should
openly do his duty (f. 231r lower). The Duke of Urbino (Guidobaldo da Montefeltro) and a Savelli appear in cipher; "Appiano" is presumably the lord of Piombino (our inference). Everything about persons
beyond the clerk's words is inference.

## How it was read and counted

1. **Transcription.** Every cipher sign and every gloss letter was transcribed from 2-4x crops of the photographs by AI
   agents (f. 230r-231r upper by one agent; f. 231r lower and f. 231v by a second). Doubtful signs and gloss letters
   are marked `?` and were left as seen. An agent that did not make the transcription compared 40 random units of key
   B1 and 40 of key B2 with the image: 79 agree, 1 doubtful, none disagree.
2. **Keys.** Each sign was aligned with the gloss letter over it; the value is the letter it carries in the glossed
   words listed in the key files. Values marked `?` are not used.
3. **Count** (`count.py`, writing `words.tsv` and `decryption.txt`). A cipher word is read when the clerk's gloss over
   it is legible, or, where the gloss is faint or missing, when the key gives every sign a value and the result is the
   word (decisions with reasons in `judgements.tsv`). Holes: code words without a legible gloss, words with a doubtful
   or unvalued sign and no legible gloss, and key outputs that are not words.

| | words |
|---|---|
| key and a legible gloss agree | 181 |
| legible gloss; the key gives no value to a sign in it | 12 |
| legible gloss; the key output differs (mostly the clerk's spelling, e.g. dissi/disse, franzesi/fransesi) | 16 |
| no legible gloss; key output accepted as the word (`judgements.tsv`) | 44 |
| holes (one of them a code sign whose gloss is only "Lu") | 29 |
| **read** | **253 of 282 (89.7%)** |

Where the key gives every sign of a word and the clerk's gloss is fully legible, they agree in 181 of 197 words; the 16
differences are listed in `words.tsv` (status GLOSS-KEYDIFF).

## Transcription doubts

- barred double-letter signs ǂ4, ǂm, ǂ3 (f. 230r L32, f. 230v L02, L07, L08, L29, L30; f. 231r R24-R25) - read: values from the clerk's glosses (ll, mm, ff), base shape under the bar not settled; checked: image, decode, transcription; marked `?` where the base is unclear, and those words are holes unless the gloss is legible.
- Ib and Ξ (f. 230r L23, L34; f. 231r R18) - read: Ib = b (dubitare), Ξ = e (et) from the glosses; checked: image, decode; the two look alike and may be one sign.
- s-like sign (f. 230r L34, "s? G # 5", glossed "?psi") - read: no value; checked: image, decode, transcription; hole.
- f. 230r L37 (edge torn) - read: "9 5?", "2 5 10?"; checked: image, decode; holes.
- f. 231r lower L01, sign in "cautela" - read: oo; checked: image, decode, transcription; typed "00" in the working file, corrected in this copy.
- f. 231v V19, the groups "ci pote..." and "fare" - read: one π in each (the working file had two); checked: image (independent check and a blind helper), decode, transcription; corrected in this copy; "fare" agrees with the gloss.
- f. 231v V13 last sign - read: "?"; checked: image (independent check), decode; probably clear text, not cipher; the word is a hole either way.
- f. 231r lower L03 first sign of "potesse" - read: 5?; checked: image, decode; 5 or 3, hole.

## Remaining gaps

- Code words Ruf (twice, f. 230v L05), BP (f. 230v L07), B⊢D (f. 231r R21), 48 (f. 231r R22), Gel (f. 231r lower L02), oL9f (f. 231r lower L04), Þ4 glossed only "Lu" (L04) and the joined sign P8 glossed "pp~" (L08) - blocker: no-key-material; unglossed or with an unread gloss, and no other glossed letter in R1924 uses them; the Pisan key book or a glossed sibling letter in the Archivio di Stato di Pisa would settle them.
- Words with a doubtful sign and a gloss we cannot read: f. 230r L32 (2), L34, L37 (2, torn edge); f. 230v L02, L08 (2), L29, L30; f. 231r R20; f. 231r lower L03, L07; f. 231v V03, V13, V14, V18, V19 - blocker: illegible; faint gloss or doubtful sign on DECODE's photograph, the only image; the original or a sharper image would settle them.
- Key outputs that are not words, with no gloss: f. 230v L08 "ec", f. 231r lower L08 "ao" - blocker: too-short; one occurrence each.

## Escalation

- [x] siblings: all eleven photographs of DECODE R1924 opened; three other keys (A2, B3, P8) found and worked in their own folders; none glosses these code words.
- [x] clear-pages: the clear text of the letter frames every cipher run; the clerk's interlinear decipherment is the period reading.
- [x] known-keys: keys A2 (1495), B3 (Lucca 1495) and the P8 key compared: shared shapes, different values; the code word "OL" of 1495 may survive as "oL9f" here (unread in all).
- [x] print: online searches (25 Dec 2026) for the envoys, the Anziani letters of 1494-96 and the Bollettino Storico Pisano found no edition. A 1940 Bollettino Storico Pisano article reported to concern these letters was not found and **has not been checked**; upstream lead 11323 records the same.
- [x] key-rebuild: both keys rebuilt from every glossed group; the unglossed groups decoded with them and judged word by word.
- [x] retry: every hole retried with both keys; an independent image sample checked the transcription.

## Checks

- `python3 targets/pisa1496/count.py` (writes words.tsv, decryption.txt, counts.json; prints the counts above).
- Independent recount: an agent that did not build the transcription or the keys reran the counts with its own parser
  (1169 of 1214 units, 242 of 282 groups with every sign valued, on the transcription before the two π of V19 were removed) and sampled the image; this folder's word count was
  rerun from the files by a second agent before submission.

## Who

Andrew Beling (ajbeling) directed the work. AI agents transcribed the cipher and the glosses, rebuilt the keys, counted,
translated and wrote this folder; other AI agents, which had not built them, checked the transcription on the image and
reran the counts. The decipherment of 1496 is the work of the Anziani's clerk. The files here are CC BY 4.0.
