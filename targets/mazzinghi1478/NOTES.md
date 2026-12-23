# Rome, January 1478 (st. fior.): Giovanni Mazzinghi and a second writer to the Medici, cipher (catalogue 2307, 2320)

Status: in progress (20 Dec 2026: 268 of 394 cipher words, 68.0%, strict; gaps workable: 50 legible groups that do
not decode and 22 not yet rechecked, 8 groups the 6 Nov recheck calls clear writing (image check owed), the sibling
CXXXVII 63 (catalogue 2321) untried, the OLDP gloss to re-read when the ASF image server is back). Class: read in part.
Key recovered from the contemporary decipherment of the sibling MAP LXXII 170.
Strict count by words (`measure_words.py`, 20 Dec 2026): 268 of 394 cipher words read (68.0%; 2320 81/141 = 57.4%,
2307 187/253 = 73.9%). The 6 Nov figure of 76.1% (signs, `measure.py`, doubtful words counted) is superseded.
Reading and translation in `reading.md`.

## The documents

All three are in the Archivio di Stato di Firenze, Mediceo avanti il Principato (MAP). Images from the ASF MAP viewer
(full server size, 1272 px wide), fetched with `getdoc.py FILZA DOC` into `img/` (git-ignored).

| Catalogue | MAP | Date as written | Writer | State |
|---|---|---|---|---|
| 2307 | LXXXIX 142 (recto; verso is show-through plus endorsement) | "In nome di Dio a dì xvj di gennaio 1478" (no place; Rome by content) | Giovanni Mazzinghi (verso: "1478 ad 16 di gennaio / da G. Mazinghi / Cifra") | bare: about 40 lines of cipher words with clear connectives, no decipherment |
| 2320 | CXXXVII 252 (recto) | "a dì 13 di gennaio 1478" | unsigned (same signs and hand as 2307) | bare: about 17 lines, no decipherment |
| (lead 2308, closed read) | LXXII 170 (recto) | "a dì 2? di gennaio 1478" | same system | the key source: a decipherment written over the cipher words in a second hand |

**Dating.** All three say "gennaio 1478". A Florentine writer counted the year from 25 March, so this is very probably
January **1479** in modern style: nine months after the Pazzi conspiracy (26 April 1478), during the Pazzi War, with
Florence under Sixtus IV's interdict. 2307 names no place; the content (the Pope, the Cancelleria, Castel Sant'Angelo in the sibling) puts the writers in Rome. The overnight vetting (batches n08, n10, c32, c33)
called them January 1478 and Lorenzo's *Lettere* II-III were searched for both years without a hit; the catalogue
entries are corrected to "January 1478 st. fior. (1479)".

## The system (first look)

Words are enciphered one by one and left as words, separated by spaces or dots; clear words ("com[e]", "che", "quanto",
"papa", numerals) stand between them. The signs are letter-like (o, +, double-barred crosses, q, 4, r, z, t, s, b, m,
n, l, p, 8, x, =). Probably a homophonic substitution of letters with word division kept. The glossed letter LXXII 170
gives cipher-word / plain-word pairs.

Not the system of `targets/siena11` (Acciaiuoli, Rome, June 1478, Lasry's key).

## Plan

1. Glyph inventory and transcription of LXXII 170 with its glosses (`glyphs.md`, `t170.tsv`).
2. Transcribe 2320 and 2307 with the same tokens.
3. Fit the key on the 170 pairs; hold out a share of the pairs to test it.
4. Decipher 2320 and 2307; read, translate, check against the 1479 events.

## Prior work checked

- Lorenzo de' Medici, *Lettere* II and III (Google Books ids 1hpdAAAAMAAJ, MBxdAAAAMAAJ): no citation of LXXXIX 142
  or CXXXVII 252 (Chrome passes c32, c33, 6 Nov 2026). The Pazzi War letters of early 1479 fall in vol. III-IV;
  vol. IV was searched for LXXII 171 only. To repeat for these two shelfmarks.
- DECODE has no MAP records; Tomokiyo and Lasry's GL.htm have nothing on them (vetting batch n08).

## Draft reading (6 Nov 2026)

Files: `t170.tsv` (glossed sibling), `t252.tsv`, `t142.tsv` (transcriptions), `build_key.py` -> `key.tsv` (69 gloss
pairs; held-out letters 57-74%), `refine.py` -> `key_refined.tsv`, `decode.py` -> `draft252.txt`, `draft142.txt`.
The key is a homophonic letter substitution (a +, ^, d; e x, y, c; i s, 5, 1, 3; o r; u/v q, u; t H; tt {Hp}; r 6;
l 2+, #?, l; n n; s 4, f; m 8; g m; p p, {pbar}, {dbar}; c {sg}; d o; b =; f b; ss g), words kept whole, clear
words between. Numerals are persons: 10 (glossed "Duca n[ost]ro"? in 170: a duke, which one is not legible), 12 (glossed Zanobi), 30, 40, 51, 231.

**252, 13 Jan 1478/9 (unsigned).** The writer writes only to tell them that the Pope ("S.S.") has sent a brief;
a letter was presented yesterday morning to [10]; the king is so enraged that the writer fears they will seize
Antonio del Palagio, Pagolo Rucellai and Lionardo di Giunta and put them in Castel [Sant'Angelo]; Tornabuoni has
asked [10] ...; a fante was sent; "comandate niente", written in haste.

**142, 16 Jan 1478/9, Giovanni Mazzinghi.** "Io, persona fidata": this morning a bull under lead was published in the
Cancelleria annulling all the privileges the Church had granted ...; a very cruel process against them ("contra di
voi molto crudele"), "dannando la croce addosso a voi ... credo abbino el diavolo in corpo". Iacopo de' Rossi of
Pistoia, who stays in the house of ..., has told him many times about "la fine vostra"; he could not get anything out
of him yet; [10] told him he can trust Mazzinghi; another Pistoiese called Cola; at [10/3] o'clock [10?] called
Iacopo, "et quello ordinò la morte di [30] e mostra sia d'ordine sopra a voi"; if he learns anything certain he will
come in person; "aiutatevi l'occhio, ché ogni cosa fanno per la vostra fine". Later: [51] promised ...; [40] wrote to
[10] a letter ...; messer Lorenzo da Castello ... has become very bold; two men in disguise; the Lucchese ambassadors.

If [30] is Lorenzo, this is a warning of a murder plot nine months after the Pazzi conspiracy. Not yet claimed:
the code numbers need identifying from the content and the other MAP letters, and the misread look-alikes fixing.

## 6 Nov 2026: independent ciphertext-only break of 2307 (parallel session, PR #301)

A second session, started from the catalogue 2307 task prompt, worked 2307 at the same time without the sibling
key: its own coarser transcription (29 sign classes), a solver on the ciphertext alone, then a word-by-word reading.
Files: `transcription_89_142_v1.txt`, `reading_89_142.txt`, `key.md`, `solve.py`, `measure_ctonly.py`, `decode_lines.py`,
`WORKLOG.md` (images in `images/`, git-ignored). It is a cross-check on the reading above, not a rival one: the
key from the 170 glosses is the better one, and `t142.tsv` the finer transcription.

**Agreement.** The two keys were reached separately (ciphertext-only here; the 170 glosses there) and agree on the
main values (+ a, x e, 5 i, r o, n n, H t, 6 r, o d, q u, 4 s, 8 m, m g, = b, P p). Both drafts read "persona",
"cancelleria", "tutti i privilegi", "contra di voi molto crudele", "addosso a voi/noi", "abbino el diavolo in corpo",
"Iacopo de Rossi da Pistoia", "un altro pistolese che si chiama Co[la]", "ordinò la morte del 30 e mostra sia ...
ordine sopra a voi", "...tevi l'occhio, ché bisogna ogni cosa", "messer Lorenzo da Castello", "dua travestiti",
"gl'imbasciadori lucchesi". Differences to settle against the image: "abbiatevi" here / "aiutatevi" there; "rine"
(open here) / "fine vostra" there; "accennando la..." here / "dannando la croce" there.

**System.** Monoalphabetic substitution in letter-like signs, word division kept, numerals for persons, barred p for
*per*, many clear words. About 1,050 cipher signs in 189 cipher words, plus about 190 clear words. The key is in
`key.md`.

**How the key came out.** A first-pass transcription (`transcription_89_142_v1.txt`, 29 sign classes) went into a
homophonic annealer (`solve.py`, it-cinquecento order 5 with spaces, KL penalty on letter frequencies; without the
penalty it collapsed onto all-*i*). It returned sense straight away ("contra di voi molto crudele", "la vita", "molte
volte", "di loro altro", "grandissimo", "gli crede assai", "messere ... da castello"). Control: an Italian passage of
537 signs in a random 29-sign homophonic key came back 655/667 letters right. Then each line was re-read in 3x crops and
deciphered word by word (`reading_89_142.txt`). One gloss pair from the sibling 72/170 ("publichamente mostra lectere")
agrees with the key (p q = 6 s o + 8 x n H x; 8 r 4 H r +).

**What the letter says (so far).** News from Rome after the Pazzi conspiracy, so 16 January 1479 in modern style:
the chancery has revoked "tutti i privilegi" of the Church (`cancelleria ... arrivocati tutti i privilegi`) that the
Pope "aveva mai conceduti"; the Pope is "acceso contra di voi molto crudele", "abbino el diavolo in corpo"; a Iacopo
"da Pistoia" and another "pistolese che si chiama ..." are named; "ordinò la morte del 30"; "sarete avisato come
ognuno"; "è di venuto messer Lorenzo[?] da Castello ... molto gagliardo[?]"; "mi fanno mille carezze e spesso mi
dicono mille novelle"; "dua travestiti"; "gl'imbasciadori lucchesi"; "lettere del 40"; "al popolo". The clear words
("Bisognerà", "mille", "quanto", "effetto", "mostrando", closing "mi raccomando") are read only roughly so far.

**Measured** (`python measure_ctonly.py`): of 189 cipher words, 111 read (58.7%), 30 read with doubt, 48 open; by signs
61.8% read, 79.9% read or doubtful. Read in part.

**Date and post.** The cipher confirms the Florentine-style date: the content is after April 1478 (Pazzi conspiracy,
the papal interdict). Rome is implied by the papal news and the ambassadors; no place is written.

## A third letter in this cipher

MAP CXXXVII 63, an unsigned bare postscript of eight lines (catalogue 2321), is in the same cipher: the key gives
"medesime nave", "a Genova", "di Genova", "francesi", "vescovo", "imbasciadori" (found 6 Nov 2026 while checking the
key sheets). It is not transcribed or read here; its catalogue entry stays open.

## Read share over cipher words only (16 Nov 2026)

README Conventions now measure the read bar over the words written in cipher only. `measure.py` already counts only
the cipher (kind C) words of `t252.tsv` and `t142.tsv`:

| letter | recorded | cipher words only | state |
|---|---|---|---|
| 2320 (MAP CXXXVII 252) | none (state read) | 72 / 121 = 0.595 | read -> read in part |
| 2307 (MAP LXXXIX 142) | none (state read) | 166 / 209 = 0.794 | read -> read in part |

Words read with doubt count as read in `measure.py`, so both figures are upper bounds. Both entries carried state
read with no read_share, although their own measure was far under 95%. **The change to read in part therefore comes
from the read bar as it stood before 16 Nov 2026, not from the cipher-words rule.** The class was already read in
part (76.1% of the signs, unchanged). Remaining gaps are unchanged.

## Strict recount by words (20 Dec 2026)

`measure_words.py` replaces `measure.py` as the figure. Unit: a plain word written in cipher (a group that spells
"di voi" counts two; a word split over two groups or lines counts once); clear words are out; code numerals are cipher
words and holes, except 12 (glossed Zanobi). A word is read only when the key file spells it for the signs as
transcribed. Before: 238/330 by groups with doubtful words counted (72/121, 166/209), 76.1% by signs.

| letter | strict first pass | after the two key decisions below |
|---|---|---|
| 2320 (MAP CXXXVII 252) | 80 / 141 = 56.7% | 81 / 141 = 57.4% |
| 2307 (MAP LXXXIX 142) | 183 / 253 = 72.3% | 187 / 253 = 73.9% |
| both | 263 / 394 = 66.8% | 268 / 394 = 68.0% |

Holes (126): 83 groups that do not decode; 22 words one or two letters off (the sense wants a second value for o,
f or m: n[o]n, [f]acino, pigl[ia]re, Palag[i]o, G[i]unta, part[ì], Chies[a], in[f]ino, [o]rdinò, [in]dustria,
dett[o]mi, certissi[mo], riputa[zio]ne, bisogn[a] ...); 16 code numerals; 5 of the group OLDP/DLDP/EDP.

Moves on 20 Dec 2026:
- The decryption files `draft252.txt` / `draft142.txt` had been written with an earlier key (DUESTA, CANDELLERIA);
  regenerated from `key_refined.tsv` with `decode.py`.
- Word-final o reads o (key row `o$`): the LXXII 170 glosses give o for a word-final o in palagio 6/8, antonio 10/4,
  ridono 20/2, and d for none at conf m/h. Gains à domandato (252 10/7), ò (142 5/8), no (142 10/9); no word already
  read changes. Medial o stays d.
- The group OLDP/DLDP/EDP is very probably "del papa": LXXII 170 11/5 glosses `d e l o p` as "del papa", so `op` = pp
  (papa) and `o l` = dl, the writer's own abbreviation of del in his clear text ("dl [30]", "dl [40]"). It fits all
  five places ("questa mattina del papa [una] bolla piombata"). Not counted: one gloss, transcribed at low
  confidence, not re-checkable today.
- ASF image server unreachable (curl and WebFetch, connection refused/timed out): no sign re-read, no MAP filza paged
  for Jan-Mar 1478 siblings. No images are kept in the folder or the main checkout.
- Print: the Warwick index of persons in Lorenzo's *Lettere* of 1480-1486 (later than these letters) has no Mazzinghi and no Antonio del Palagio; web search
  for the three Florentines and Castel Sant'Angelo in January 1479 found nothing.

## Maintainer decisions, 20 Dec 2026

- Code 10 is counted as a hole: its gloss in LXXII 170 reads "Duca" plus an illegible word, so neither which duke nor
  whether the code is one word or two is known. Counting it read would add 9 words (277/394 = 70.3%).
- "ce" (sigma + x) is read as che: the writer's spelling, as the contemporary decipherer read the same form in
  LXXII 170 18/1 ("che d?"), parallel to the accepted "cuesta". Two words (142 3/6, 17/6).
- Word-final o = o is taken into the key (row `o$`), from three clear glosses in LXXII 170 and none against.
- "del papa" for OLDP/DLDP/EDP is recorded as a hypothesis and kept as five holes (one low-confidence gloss).
- A word the key spells one letter off a word, where the sense wants a second value the glosses do not give, is a
  hole (ndn, sacino, chiest, erdino ...), even where the 6 Nov recheck called the reading "supported". "Non bisogno"
  (142 19/9) is kept a hole: the key now spells a word, but the sense wants bisogna.
- The writer's spellings accepted unmarked: single for double consonants, cuesta, pionbata, pubricare, ghoverno,
  gaglardo, Lucesi, trauuestiti, egl'è, and the barred p for per inside a word (p[er]sona).
- 2320 is under 60% by the strict count; it keeps the state read in part (it builds sentences in most lines, grade B).
  The reason first given here ("every gap has an outside blocker") is withdrawn by the decision below.

### Coordinator decision after the claims review (20 Dec 2026, supersedes "every gap has an outside blocker")

- The gaps are workable, not blocked from outside, so the target is **Status: in progress**. The profile class stays
  "read in part" (it describes the extent; other in-progress targets with pages, e.g. sanchez1522, do the same). The
  figure stays 268/394 = 68.0%.
- The 83 groups that do not decode were sorted against `recheck.tsv` (6 Nov): 50 are legible signs that do not decode
  ("signs as transcribed", e.g. t252 2/6, t142 9/10, 27/2) and 22 were never rechecked; all 72 are workable (key
  rebuild, variants, the sibling CXXXVII 63). 8 are groups the recheck calls clear writing (t252 1/6, 3/5, 3/8-3/11;
  t142 5/4, 35/2; in t252 line 3 only 3/6 and 3/7 look like cipher signs): workable, "needs image check; recheck calls
  them clear writing". They stay in the denominator until an image check settles them. 3 stay illegible, where the
  recheck says a sign cannot be told: t252 9/7 (n n or m n), 13/3 (b or 6), t142 26/7 (clipped). Three groups the
  recheck marked "supported" (t252 7/4, t142 2/6, 29/2) are still holes in `measure.py` UNREAD: to settle.
- The ASF image-server outage of 20 Dec is temporary: the items it stopped (second image recheck, the OLDP gloss
  re-read, paging MAP filze for siblings) are workable, to retry.
- The sibling MAP CXXXVII 63 (catalogue 2321) is untried here: Brice Dudout applied `key_refined.tsv` to it in issue
  #357 (9 Nov 2026; 47%, not validated, not checked by the project). Added to Escalation.
- The 22 one-letter-off words and the code numerals keep the blocker no-key-material; CXXXVII 63 may give code
  values and is the next route.

## Transcription doubts

Every doubtful word of 252 and 142 was checked against the image at 4-6x on 6 Nov 2026 (`recheck.tsv`, crops in
`crops/recheck/`, git-ignored) and against the decode; 2307 also has the independent transcription of the
ciphertext-only session (`transcription_89_142_v1.txt`). The image check could not be repeated on 20 Dec 2026 (ASF
server unreachable). Unsettled doubts (unclear, not supported) are holes in `measure_words.py`.

- {sg} H q 2 + H + (t252 1/1) - read: questa (opening) (not supported); checked: image, decode; sigma whose flat top stroke runs into an H, q, 2+, H, +: six signs as transcribed; nothing where questa needs e and s
- {dbar} + q 5 4 + 6 q s (t252 1/3) - read: per avisarvi (supported); checked: image, decode; forked-top stem with two slanting bars = barred p, standing for per here
- m ^ H r m (t252 1/6) - read: (clear) mattina (unclear); checked: image, decode; faint cursive m, a, double cross, short stroke, minims: looks like clear writing after 'com s~', not cipher signs
- r l o p (t252 1/7) - read: (code group) (unclear); checked: image, decode; r, tall plain stroke, o, p as transcribed; recurring group olop/rlop/dlop, probably a code word
- + n {2bar} H s (t252 2/3) - read: a noti[ficargli] (unclear); checked: image, decode; s3 is a z with a flat top bar and no tail, the sign that reads o in fatto and verso
- 6 s {sg} + 6 m 2 + s (t252 2/4) - read: [noti]ficargli (not supported); checked: image, decode; s1 has the curved leaning ascender of 6 (r), not the straight b (f): ricargli as written
- g r (t252 2/6) - read: ? (unclear); checked: image, decode; looped g and r as transcribed
- x {ss} o (t252 2/7) - read: ello? (unclear); checked: image, decode; x, two tall strokes (ll), o
- b + {Hp} {2bar} (t252 2/9) - read: fatto (supported); checked: image, decode; s4 is the z with top bar, no tail = {2bar}
- {B} ^ o (t252 2/12) - read: ? (unclear); checked: image, decode; cursive stroke rising to a loop, a, o
- 6 + H r (t252 2/13) - read: grato? (unclear); checked: image, decode; 6, +, H, r at the sheet edge
- (no change) (t252 3/5-11) - read: clear Italian (unclear); checked: image, decode; from x 500 the line is in a looser clear cursive (ogne.., y g ll = egli?, mamado with a nasal bar); only 3/6 ll q r and 3/7 H r 8 r look like cipher signs; t...
- 8 r 2 + H r (t252 4/3) - read: molto (supported); checked: image, decode; s3 open hook running into a cross with descender (2+), no closed loop
- o r q o + (t252 4/4) - read: ? (unclear); checked: image, decode; o (with tail), r, q, o, + as transcribed; the word spans x 450-560
- q x 6 4 {2bar} (t252 4/5) - read: verso (supported); checked: image, decode; s5 = {2bar}; the word spans x 585-700
- {dbar} z (t252 4/7) - read: ? (unclear); checked: image, decode; s1 forked-top stem crossed by a long bar = {dbar}; s2 a z with tail
- x r 4 x n H + H + (t252 5/3) - read: presentata (not supported); checked: image, decode; s1 chi-shaped x with long descender, s2 small r: no p and no r-sign where pre- is needed
- b + {Hp} + (t252 5/8) - read: fatta (supported); checked: image, decode; s1 is a tall stem with the bowl at its foot (b), not the xi-shaped 3
- o s 2 + l q s (t252 6/2) - read: di llui (di lui) (supported); checked: image, decode; s4 is the looped l entered from above, not 6
- c {B} 4 (t252 6/3) - read: ? (unclear); checked: image, decode; c, tall looped l-like sign, 4
- n o n 4 s p + 6 H s q + (t252 6/5) - read: non si partiva (unclear); checked: image, decode; s2 a plain round o, the same shape as the o that reads d: the o/d merger is not separable by shape
- (no change) (t252 6/6-8) - read: ? (unclear); checked: image, decode; signs as transcribed
- n p s o z ^ (t252 6/10) - read: insidia / invidia (not supported); checked: image, decode; s2 is p-shaped (loop at x-height, straight descender), not s or f
- l {dbar} (t252 7/4) - read: per (questa cagione) (supported); checked: image, decode; s2 forked-top barred stem = {dbar}, standing for per
- {sg} q x 4 H + (t252 7/5) - read: questa (supported); checked: image, decode; sigma (flat top stroke) then q: spelled cuesta, c for q
- {sg} + m + n x (t252 7/6) - read: cagione (not supported); checked: image, decode; sigma, +, m, +, n, x: the ink has + (a) where cagione needs i o
- f + {sg} s n r (t252 7/9) - read: facino (supported); checked: image, decode; s1 crossbarred f; s3 has the flat top stroke ({sg})
- p s m 2 + (t252 8/1) - read: pigl[iare] (unclear); checked: image, decode; crop clipped; signs as transcribed
- o x 2 + p + 2 + + m r (t252 8/4) - read: del Palagio (supported); checked: image, decode; s8 has three minims (m = g): Palago, i not written
- 2 + s r n + 6 o r (t252 8/8) - read: Lionardo (supported); checked: image, decode; s1 open hook into cross (2+), not the closed 4
- s n {sg} + 4 H y (t252 9/3) - read: in caste- (supported); checked: image, decode; s3 has the flat top stroke ({sg})
- 2 # r (t252 9/4) - read: -llo (supported); checked: image, decode; a hook (2) runs into the double cross, as in 170 2/2 'in castello'
- {dbar} y (t252 9/5) - read: ? (unclear); checked: image, decode; s1 = {dbar}
- p o s {sg} + n r (t252 9/6) - read: (pre)dicano? (unclear); checked: image, decode; signs as transcribed
- b + m n r (t252 9/7) - read: fanno (unclear); checked: image, decode; b, +, then a minim group of four or five minims: n n or m n cannot be told
- {dbar} (t252 9/8) - read: per (voi) (supported); checked: image, decode; {dbar} standing alone
- c 2 m n 5 r (t252 9/10) - read: ? (unclear); checked: image, decode; signs as transcribed
- a o x + g + s (t252 10/5) - read: ? (bbe assai?) (unclear); checked: image, decode; bold a then round o: the same pair as in 11/9
- {dbar} d m o (t252 11/3) - read: ? (unclear); checked: image, decode; s1 = {dbar}
- s 4 {dbar} + {3bar} + H r (t252 11/4) - read: ispacciato (unclear); checked: image, decode; s5 is a stem crossed by three bars; value cc(i) only if ispacciato is right
- c {dbar} o (t252 11/6) - read: ? (unclear); checked: image, decode; s2 has the forked top of {dbar}, not a plain +
- d a o s + H x (t252 11/9) - read: abbiate (unclear); checked: image, decode; uncial d, bold a, round o, 5, +, H, x: abbiate only if the a o pair is bb
- 2 + r {sg} # s r (t252 11/10) - read: l'occhio (supported); checked: image, decode; s1 hook into cross (2+); s2 short r (c not excluded); s3 sigma; s4 double cross
- n s x n H x (t252 12/3) - read: niente (supported); checked: image, decode; six signs only: no y
- {dbar} (t252 12/4) - read: per (via nessuna) (supported); checked: image, decode; {dbar} standing alone
- q s q + 4 (t252 12/11) - read: ? (unclear); checked: image, decode; signs as transcribed
- m s b + q r 8 + n o r (t252 13/3) - read: mi racomando (not supported); checked: image, decode; s5 is q (loop, straight descender), not sigma; s3 b or 6 cannot be told; s1 a three-minim m (would need m = m)
- (no change) (t252 14/1-5) - read: closing formula (unclear); checked: image, decode; interlinear double cross over 14/2; signs as transcribed
- {sg} q x 4 H + (t142 2/3) - read: questa (supported); checked: image, decode; s1 has the flat top stroke into the q ({sg}): cuesta
- {pbar} = o 2 # + (t142 2/6) - read: per bolla (supported); checked: image, decode; barred p (per), =, round o, 2 joined to double cross, +
- {pbar} q = 6 s {sg} + 6 x (t142 2/9) - read: publicare (supported); checked: image, decode; one sign (q) between the barred p and =: pubricare
- {sg} + n {sg} x 2 # x 6 s + (t142 3/1) - read: cancelleria (supported); checked: image, decode; s4 sigma
- + 6 s q r {sg} + H s (t142 3/3) - read: (ri)vocati (supported); checked: image, decode; s6 sigma
- {sg} x 2 # + (t142 3/6) - read: che la (supported); checked: image, decode; ce lla: ce for che, as in 17/6 ce bisogna
- {sg} # s x 4 H (t142 3/7) - read: chiesa (unclear); checked: image, decode; s2 double cross after sigma (h); last sign H-like (two verticals), not +
- b s 2 + s {nn} r (t142 4/5) - read: Filippo (supported); checked: image, decode; n with a small n on top = pp here
- + {sg} q x 4 H r (t142 4/7) - read: a questo (supported); checked: image, decode; s2 sigma
- c g o {h} (t142 5/4) - read: ? (unclear); checked: image, decode; cursive, looks like clear writing
- + {sg} x n n + n o r (t142 6/7) - read: dannando (not supported); checked: image, decode; s2 is sigma: the word is acennando (accennando la croce), not dannando
- {sg} x (t142 7/1) - read: (cro)ce (supported); checked: image, decode; s1 sigma
- m 2 + s H r m # + (t142 7/6) - read: gli toglia (unclear); checked: image, decode; s2 hook into cross (2+) = gli; m # + reads gha, not glia
- {dbar} 8 + (t142 7/7) - read: ? (unclear); checked: image, decode; s1 = {dbar}
- {sg} {Hp} {sg} 6 x o r (t142 7/9) - read: ch' credo (supported); checked: image, decode; s3 sigma (credo); s2 the H-with-hooked-stroke form, here standing for h
- e m 2 + x (t142 9/1) - read: egli è (supported); checked: image, decode; large looped e: the token e reads e here, not i
- {sg} # x 4 H + (t142 9/6) - read: che sta (supported); checked: image, decode; sigma joined to a double cross (h); the H later in the word has the same shape
- r + n 8 s (t142 9/10) - read: ? (unclear); checked: image, decode; signs as transcribed
- o x {Hp} 8 r (t142 10/3) - read: dettomi? (unclear); checked: image, decode; signs as transcribed
- {sg} # y (t142 10/4) - read: che (supported); checked: image, decode; sigma + double cross
- o + {pbar} s 4 # 6 s + (t142 10/5) - read: da Pistoia (not supported); checked: image, decode; s6 a tall double cross (t here, not h), then a 6 with curved ascender where o is needed
- b 1 c r a (t142 10/6) - read: ? (unclear); checked: image, decode; b, short stroke, capped c, r, bold a
- o s = r {sg} # + (t142 11/5) - read: di bocha (supported); checked: image, decode; sigma + double cross = ch
- {dbar} g 5 (t142 11/7) - read: perché? (unclear); checked: image, decode; s1 = {dbar}; g looped
- y {dbar} 4 r n (t142 11/8) - read: è persona (supported); checked: image, decode; barred p standing for per
- {sg} # x g s (t142 13/7) - read: che ssi (che si) (supported); checked: image, decode; sigma + double cross
- {sg} # s + 8 + (t142 13/8) - read: chiama (supported); checked: image, decode; sigma + double cross
- {sg} q x 2 # r (t142 14/13) - read: quello (supported); checked: image, decode; s1 sigma
- c 6 o s n r (t142 15/2) - read: ordinò (unclear); checked: image, decode; s1 under an ink blot
- 4 r {dbar} 6 + (t142 15/10) - read: sopra (supported); checked: image, decode; s3 barred p-form
- q x {nn} r (t142 17/2) - read: verrò (not supported); checked: image, decode; the same n-with-superscript-n sign that is pp in Filippo; rr would make it a general doubling sign
- + a o s + H x q s (t142 17/4) - read: abbiatevi (unclear); checked: image, decode; +, bold a, round o, ...: abbiatevi only if a o = bb
- 2 + r {sg} # s r (t142 17/5) - read: l'occhio (supported); checked: image, decode; sigma + double cross
- {sg} # x r m (t142 17/7) - read: che og(ni) (supported); checked: image, decode; sigma + double cross
- {dbar} 2 + + (t142 18/4) - read: per la (supported); checked: image, decode; barred p standing for per
- + H r n (t142 18/11) - read: a Tom(m)aso? (not supported); checked: image, decode; s4 is a two-minim n, and 19/1 starts with m (= g): Tongaso as written
- q u n o r (t142 22/4) - read: quando (unclear); checked: image, decode; q, u, n, o, r: no a
- 4 + {Hp} r n m r n r (t142 22/5) - read: s'attengono (unclear); checked: image, decode; signs as transcribed (o, not e, after tt)
- o u n 4 {sg} r q r (t142 23/12) - read: ? (unclear); checked: image, decode; preceded by a slash; signs as transcribed
- o x # 3 1 (t142 23/13) - read: ? (unclear); checked: image, decode; s3 a tall double cross with a lead-in, not the barred p
- {sg} x 6 H s g 1 m o (t142 24/2) - read: certissimo (supported); checked: image, decode; s3 is 6 (curved ascender, filled bowl); s8 a three-minim m standing for m
- {sg} r 8 x (t142 24/6) - read: come (supported); checked: image, decode; s1 sigma
- r m n s d (t142 24/7) - read: ogni a(ltro)? (unclear); checked: image, decode; signs as transcribed
- m 2 + s {sg} 6 x o x (t142 26/6) - read: gli crede (supported); checked: image, decode; s2 hook into cross (2+); s5 6
- + 5 + s (t142 26/7) - read: ? (unclear); checked: image, decode; clipped
- 4 x r m r (t142 27/2) - read: ? (unclear); checked: image, decode; s1 closed 4
- 4 s m # r q x 6 n j (t142 27/4) - read: si ghoverno (supported); checked: image, decode; m + double cross = gh
- 2 + x {Hp} x 6 + (t142 28/7) - read: lettera (supported); checked: image, decode; s5 6
- g l 1 p + 6 x (t142 29/2) - read: gli pare (supported); checked: image, decode; clear-looking g l i, then cipher pare: g is a plain g here
- 2 + + {sg} # s x 4 + (t142 29/5) - read: la chiesa (supported); checked: image, decode; sigma + double cross
- o s {phi} s 4 + (t142 29/6) - read: di Pisa (supported); checked: image, decode; phi (filled loop on a through-stem) = p
- {dbar} (t142 29/7) - read: per (far dispetto) (supported); checked: image, decode; {dbar} standing alone
- {B} (t142 29/11) - read: ? (unclear); checked: image, decode; short stem with a filled loop on top (p-like)
- (no change) (t142 30/1-2) - read: ? (unclear); checked: image, decode; signs as transcribed
- 6 s p q H + + o n x (t142 30/4) - read: riputazione (unclear); checked: image, decode; the second + carries a hooked tail (z-like?)
- o q x o {sg} H x (t142 31/3) - read: due dette (not supported); checked: image, decode; sigma (with flat stroke) and H where dette needs e t t
- + p 1 {sg} + {phi} H s (t142 31/8) - read: ? (unclear); checked: image, decode; s4 sigma; with phi = p the word reads apicapti
- {sg} r 4 + (t142 32/1) - read: cosa (supported); checked: image, decode; s1 sigma
- 2 + r 6 x n z r (t142 33/4) - read: Lorenzo (supported); checked: image, decode; z with long tail: the key value z = i (LM fit) is wrong here; z = z
- m ^ {h} m (t142 35/2) - read: ? (unclear); checked: image, decode; looks like clear cursive
- H 6 + q q x 4 H s H s (t142 35/9) - read: travvestiti (supported); checked: image, decode; s2 6
- m 2 + s n = + q + o r 6 s (t142 36/3) - read: gl'imbasciadori (supported); checked: image, decode; s2 2+, s11 6; s7 q (no sci): gl'inbavadori as written
- 2 + q {sg} x 4 s (t142 36/5) - read: Lucchesi (supported); checked: image, decode; s4 sigma
- q q o 5 (t142 36/8) - read: ? (unclear); checked: image, decode; s4 is 5 (flag and belly), not z

## Remaining gaps

- 50 legible cipher groups that do not decode - blocker: workable; signs as transcribed in `recheck.tsv` (t252 2/6,
  t142 9/10, 27/2 ...); key rebuild, look-alike variants beyond `variants.py`, the sibling CXXXVII 63
- 22 groups that do not decode, never rechecked against the image - blocker: workable; t252 2/1, 2/2, 6/9, 7/1, 10/1,
  10/3, 10/4, 13/1; t142 3/2, 7/4, 9/9, 15/8, 15/12, 16/5, 20/5, 21/2, 21/4, 23/14, 26/10, 29/3, 29/4, 29/10;
  recheck when the ASF image server is back (down on 20 Dec 2026, a temporary outage)
- 8 groups the 6 Nov recheck calls clear writing (t252 1/6, 3/5, 3/8-3/11; t142 5/4, 35/2) - blocker: workable; needs
  image check, recheck calls them clear writing; kept in the denominator until checked
- 3 groups with a sign the recheck could not tell - blocker: illegible; t252 9/7 (n n or m n), 13/3 (b or 6), t142
  26/7 (clipped); signs 8-14 px at the ASF server's maximum (1272 px), no higher-resolution image online
- 22 words one or two letters off a word (second value wanted for o, f or m) - blocker: no-key-material; the signs are
  as transcribed at 5-6x and the LXXII 170 glosses give no second value in that position
- code numerals 10 (x9), 30 (x2), 40 (x2), 51, 231, 10/3 (16 holes) - blocker: no-key-material; only 12 = Zanobi is
  glossed in LXXII 170, and the gloss over 10 reads "Duca" plus an illegible word (re-read at 6x, 6 Nov: "nostro"?,
  not "di Calabria"); none of the Medici key sheets of 1472-1494 (MAP LXXII 178-189 bis, CXIX 115-127, LXXII 172,
  209-210, CXXIV 184) is this cipher or holds its code list (`keysheets.md`)
- the group OLDP/DLDP/EDP (5 holes), "del papa" by hypothesis - blocker: workable (retry); rests on the
  low-confidence gloss LXXII 170 11/5, to re-read when the ASF image server is back (down on 20 Dec 2026, temporary)

## Escalation

- [x] siblings: LXXII 170 (glossed) used as key source; LXXII 169, 171 and CXXXVII 251, 253 opened (171 is another system)
- [x] clear-pages: none filed with 142 or 252; the 142 verso is the endorsement only
- [x] known-keys: siena11 (Acciaiuoli, Rome 1478) compared, a different system; every Medici key sheet of the period checked
  (MAP LXXII 178-189 bis, CXIX 115-127 and others, `keysheets.md`): none is this cipher
- [x] print: Lorenzo de' Medici, Lettere II and III searched for the shelfmarks (Chrome passes c32, c33): no citation; vol. IV
  searched for LXXII 171 only (to repeat for these two shelfmarks); web search for Mazzinghi and the Pistoiese plot found nothing
- [x] key-rebuild: hard-EM on the gloss pairs (build_key.py), LM fill (refine.py), context fixes, image recheck (recheck.tsv)
- [x] retry: every unread word retried with look-alike variants against a period word list (variants.py)
- [x] 20 Dec 2026: strict recount; key rows from the 170 glosses (word-final o, ce = che); OLDP = del papa tested
  (not counted); image recheck and sibling paging stopped by a temporary ASF outage (to retry); Warwick Lettere index
  (1480-1486) searched
- [ ] sibling MAP CXXXVII 63 (catalogue 2321): transcribe and decode with `key_refined.tsv`; Brice Dudout applied the
  key in issue #357 (47%, not validated); may give code values and second values
- [ ] image recheck (when the ASF server is back): the 22 groups never rechecked, the 8 clear-writing candidates, the
  OLDP gloss LXXII 170 11/5
