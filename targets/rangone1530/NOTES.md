# Guido Rangone to Anne de Montmorency, Venice, 10 January 1530 (BnF fr. 3070 f. 81, DECODE R4249)

Status: read in part (243 of 265 cipher signs, 91.7%; by cipher words 27 of 36 and 28 of 32)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

25 Dec 2026: every sign checked on the scans by Jacob Houtrouw (with Claude, issue #3866); nine places corrected. See the
section of that date. Figures and readings in older sections are those of their dates.

22 Oct 2026, reading audit (George Lasry's test: can sentences be built and translated?): both cipher insertions
read as Italian sentences with one-sign holes (A1-A5a, B1-B5), reviewed B in `profile.json`; only the last clause of
A (A6, 12 signs) is a fragment. The audit's C (holes in most clauses) is refined: the holes are the five places listed
under Remaining gaps. Translation of the sure part in `reading.md`.

Catalogue item 181 (class C, "Guido Ramgone (Venise)"). DECODE R4249, "Non-decrypted", 2 pp., Italian; access
"Authentication required" (8 images fetched with the project cookie; git-ignored in `img/`).

Outcome: the cipher is a homophonic substitution with about 50 signs for Italian. The key was rebuilt
ciphertext-only from this letter and a sibling found in the same series (Rangone, 24 Dec 1529, fr. 3082 f. 42).
243 of 265 cipher signs (91.7%) read as sense, measured by `measure.py` (25 Dec 2026; 245 of 264 before the check of that day). Both passages are about Cesare Fregoso, Rangone's new
brother-in-law: A says that Venice sent word to "Signor Cesare" and made him great offers while Rangone was
slighted; B names "il Fregoso" and the business he took on "con spada et cappa". The unread signs occur once
each and the two letters are all the ciphertext there is. Reading and translation: `reading.md`.

## The documents

- **A. BnF fr. 3070 f. 81r-v, no. 40** (Gallica btv1b9059934c; DECODE R4249 images 1-8): "Lettre, en italien, et
  avec chiffre, de GUIDO RANGONE ... a monsignore gran maestro de Franza ... De Venezia, il X di zenaro M.D.XXX".
  Autograph signature "S.re Guido Rangone Co. et c. di mano pp.a"; address on f. 82v "Alo Ill.mo et Ex.mo sig.r
  Mons. Gran maestro de Franza". Seven lines of cipher on f. 81r after "adesso lo diro piu brevemente che io potro.
  Mons.r", interrupted by the clear words "vida V. Ex. che tratti sono questi"; the rest is clear (news of Venice:
  the Duke of Urbino gone to Pesaro, the Count of Caiazzo dismissed, the Turkish envoy's audience, Bentivoglio
  taking possession of Milan for the Duke, the Swiss and Grisons going home, Genoa arming twelve galleys).
- **A'. Clair. 331 f. 15** (Gallica btv1b9000761d view 15): Clairambault's 18th-c. copy, headed "Vol. 134 fol. 81",
  cipher copied sign by sign, no decipherment. Tomokiyo (cryptiana `francis.htm`, Clair. 331) lists it as
  undeciphered and as the same cipher as Clair. 330 f. 206.
- **B. BnF fr. 3082 f. 42r, no. 19** (Gallica btv1b9060318p view 65; not on DECODE): Rangone to Montmorency, Venice,
  24 Dec 1529, same cipher, five cipher lines after "haura visto sua bona voluntade" and "li giorni passati con spada
  et cappa".
- **B'. Clair. 330 f. 206** (Gallica btv1b9000769q view 210): copy of B ("Vol. 143 fol. 42"), undeciphered.

Clairambault's "Vol. N" is the old Béthune volume number: Vol. 134 = fr. 3070, Vol. 143 = fr. 3082. That is how B
was found from Tomokiyo's Clair. 330 reference (the BnF catalogue does not flag fr. 3082 no. 19 as ciphered).

## Transcription

`cipher.txt` (lines with witness labels) and `tokens.txt` (signs only; 265 signs, 52 types as transcribed),
checked against both witnesses of each letter at 1.4-3x crops. The copies misread a few signs (Clair. 331 has
"M·N·8" for "M x 8", б for the looped ɕ); the originals were followed. Three splits made here at
first (`E2`, `Th`, `S`) were withdrawn after the checks of 29 Nov and 25 Dec 2026: they are `r`, `O` and `A`.

## The system

Homophonic simple substitution, no word division, no nomenclator found. Homophones (from `key.json`):

| letter | signs | letter | signs |
|---|---|---|---|
| a | I, J, U, U2 | l | W, xi, hex |
| e | w, P, oo, S2 | m | X, iii |
| i | L, r, theta, M, l, G | n | k, ob, B |
| o | 8, q | c | x, O, dv |
| u/v | Z, g, E | d | V, + |
| s | p, N | t | phi |
| r | t | f | pi, e (tailed) |
| p | D2, A | g | m, # |
| b | D | h | 6 |

`vt` (in "Fre·goso") is a null. Vowels have 2 to 8 signs, consonants 1 to 3: the usual Italian homophonic design
of the 1520s.

## How it was broken

1. Literature: DECODE Non-decrypted; Tomokiyo lists the Clair. copies as undeciphered; Lasry's `GL.htm` has no
   Rangone key; none of the keys rebuilt in this repository for 1528-29 Italians in French service (Visconti,
   Bizozola, Sormano) shares the sign set.
2. Siblings: B found through the Clairambault volume concordance. Four other Rangone letters of 1529-30 (fr. 3012
   no. 44, fr. 3013 no. 19, fr. 3034 no. 18, fr. 2980 no. 44) checked by an agent: all clear. The ciphered letter of
   Joachin de Vaux, Ferrara 13 March 1529 (fr. 3012 no. 51, view 162) uses a different Greek-letter sign set.
3. Simulated annealing (`solve.py`, then the incremental `solve2.py`) over sign→letter maps against
   `it-cinquecento` (5-gram, no spaces) with a letter-frequency penalty. Short runs gave pseudo-Italian and no
   consensus; genuine Italian of this kind scores about -1.72 per 5-gram, the short runs -2.3, so the search, not the
   model, was failing. 40 restarts of 2 million moves: one restart reached -1.97 with "malissimo satisfato di lui",
   "mandato a dirlo al signore Cesare", "il Fregoso", "una pratica di lei mi dispiacera" (`sa2_run2.log`,
   `key_fregoso.json`). Low-temperature restarts from perturbed copies of that key all return to it.
4. Sensitivity of each sign (`sens.py`): 35 signs are pinned by the text (margins 6-85 log units), the rest occur
   once or twice.
5. Hand corrections from the words: 6 = h ("ha mandato", "e hara", "ho una"), tailed `e` = f ("grande oferte"),
   D = b ("le cose ben disposte"), `vt` null, the Θ/θ, ∋/-∋ and star splits above.
6. Word-aware scoring (`spaced.py`: best segmentation under the spaced model, coordinate ascent over the rare
   signs, and brute force of pairs such as `xo`/✳ in A6 and `y`/`oc` in A1-A2): no alternative wins by more than
   noise, and with a null option the model deletes letters. These signs stay open.

## Context

Cesare Fregoso married Rangone's sister Costanza in autumn 1529. He had commanded Ravenna and Cervia for Venice
since September 1528, the towns the clear text of B is about, and in January 1530 the Venetian Senate made him
military governor of Verona at 2,500 ducats a year (DBI, "Fregoso, Cesare"). A's "grande oferte" to "Signor
Cesare" and Rangone's "vida V. Ex. che tratti sono questi" are that episode seen by the brother-in-law left out. In
October 1530 the French dismissed Rangone over his complaints that his pension had been cut.

## 30 Sept 2026: A1 gap (quotation list)

For George Lasry's quotation list the A1-A2 gap was reopened. The cipher reads "l fa instantia" and then the two
signs `y S`; the "a" printed before "[? ?]" on the page and in `reading.md` is not in the cipher. `y S` is now
printed "[a m]e" (grade I): "me" from context (the clear lead-in "uno certo caso acaduto mi" makes the writer the
one urged to enter Venetian service; the page already noted that "me" fits), the "a" supplied as elided into the
last letter of "instantia". `S` occurs only here, so "e" is contextual as well. In A2 "o[?] le mie" q = o is sure
and `y` alone is open: m, b, n, e, a, i, v, g, d and s were each tried by hand and none gives Italian, so the
sign is left unread. The encipherer's slips stay bracketed on the page as in `reading.md`: ven[i]re (the h sign
for i), al [s]ignore (t sign for s). The quotation therefore keeps one cut, over "o[?] le mie". Counts unchanged
(the A1 signs remain counted unread; the conjecture is not a key value).

## 5 Oct 2026: re-transcription of the open stretches and a sense measure

Images re-fetched from Gallica natives (fr. 3070 = btv1b9059934c **view 127** for f. 81r; fr. 3082 view 65) and the
open runs cropped at full resolution (`img/`, git-ignored).

- B3 `d` is a cursive theta, the i sign. "volse r[c d 9]a" becomes r?i?a; in the it-cinquecento corpora the only
  common word of that shape is "ruina" (123 hits, next "raina" 14), and "volse ruina[r] le cose ben disposte in casa"
  reads. c = u, 9 = n are set by that word (each occurs once); key.json has d = i, c and 9 stay `?`.
- B3 "mai piu volse": one u sign serves "piu" and "volse".
- A1 and A2 `y` are the same sign; the A2 open place is that one sign, not 7 (q is the last o of "loro").
- A6: the sign transcribed `x` (c) is a straight-stroked X, unlike the cursive x of A2 ("servicio"); "?icon" is
  therefore doubtful as well as `xo`. No corpus string matches "la?icon?uorano" for any value. Open.
- B4: the sign after xi ("il f[?] da") has a back-loop that the tailed f of A4 ("oferte") lacks. Open.

**Measure.** The old count was by hand and by phrase (A2 counted 7 signs for one open sign; "r???a" counted whole).
`measure.py` aligns a word-segmented reading with the key decrypt sign by sign; a sign counts as read only inside a
word with no open sign that occurs at least 3 times in the it-cinquecento corpora, or is one of four listed
spellings (esendo, oferte, atenderui: the writer's single consonants; rouiare/olse: a sign not enciphered).
Writer's slips set against the key are listed in its output. Result: A 134/149 (89.9%), B 111/115 (96.5%),
overall 245/264 = **92.8%**. Not 95%: A6's 12 signs are the block.

## Image check (issue 2239, 14 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all internal) compared the five lines B1-B5 of fr. 3082 f. 42r (115 signs; the Clairambault 330 copy used) with `cipher.txt`. His readings equal `cipher.txt` except at the two knot positions (B4.14 and B4.29, which he draws as a knot where the transcription has `U`) and at B4.22 (`c` here, a loop on his reading; he says he cannot settle it, and the 29 Nov 2026 human shape check above made it the `c` of B3 "ruina"). No new key value, no word gained: 245/264 = 92.8%.

- `validation.tsv` was stale: it still carried the B4.22 sign as `e` -> `f`, and A1 `S` and A6 `x` as before the 29 Nov 2026 plate. Regenerated with `mk_validation.py` from `cipher.txt` and `measure.py` (now A -> p, N -> s, c -> u at those three places), and `docs/_validate.py` rerun: verdict pass, as before (see the profile).
- **Open shape question:** the drawings now both labelled `U` may be two shapes: a knot (B4.14, B4.29) and a plain `U` (B4.19, B2.15). All four read `a` in the transcription (key: U = a). The sign is not split: a person has to compare the shapes first. B3 `c`/9 also stays open.

## 25 Dec 2026: every sign on the scans (issue #3866)

Jacob Houtrouw, with Claude, compared all eleven cipher lines with the Gallica scans at full size (not blind). 255 of the
264 signs stand. The nine places:

- A1.10 `Th` -> `O` (c): "instancia". `Th` is not a sign.
- A2.11 `oc` -> `O` and `Q` (a filled oval, open): "le mie" falls, "l'è c[h]i è" (there is one who is). `oc` is not a sign.
- B3.18 `d` -> `theta`, B4.2 `E2` -> `r`: same letter, i; neither is a sign of its own.
- B4.14 and B4.29 `U` -> `U2`, an 8 with a loop on each side: a fourth sign for a. This settles the open shape question.
- B4.22 `c` -> `c2`, an open e crossed by a long stroke: a sign of its own, open. "il [u]" becomes "il [?]".
- B4.24 `I` -> `L`: "di roui[n]are", not "da".
- B4.32 `P` -> `p`: "s'ho una pratica", not "e ho".

The review for the maintainers (an AI agent) looked at the nine places on the same scans and sees them as described. In
A2 the second oval is blotted, so whether it is one sign or a cancelled one is not certain.

`measure.py`: 243 of 265 (91.7%). Two signs fewer than before, because "le mie" is no longer read. The contributor also
tried every letter in each open sign with a word model; its control failed (6 of 10, bar 8), so nothing was taken from it.

## Remaining gaps
- A1 "instancia [y p] de ven[i]re" and A2 "loro [y]" (3 signs) - blocker: too-short; y occurs twice, both times at the end of a phrase (a stop?)
- A2 "l'è c[h]i è" (3 signs) - blocker: too-short; Q occurs once, h by sense
- A6 "la [xo]ison puorano" (12 signs) - blocker: too-short; xo occurs once; no corpus word "?ison" for any value
- B3 "de [a]en" (3 signs) - blocker: too-short; sign a occurs once, "ben" and "Gen(ova)" both fit
- B4 "il [c2] di roui[n]are" (1 sign) - blocker: too-short; c2 occurs once

## Escalation
- [x] siblings: B (fr. 3082 f. 42) found via Clair. 330 f. 206 and read; four other Rangone letters of 1529-30 and the Joachin cipher of 1529 checked, not this cipher
- [x] clear-pages: none; both Clairambault copies reproduce the cipher without decipherment
- [x] known-keys: Lasry GL.htm keys and the repository's Visconti, Bizozola, Sormano, Gramont keys compared by sign set; none shares it
- [x] print: Tomokiyo francis.htm (lists both copies as undeciphered), DECODE, DBI Fregoso and Rangoni lives, web search: no decipherment or edition
- [x] key-rebuild: annealing from random starts found the key; sensitivity, hand corrections and word-aware coordinate ascent extended it
- [x] retry: every open sign brute-forced singly and in pairs with the spaced model; no reading beats the others
- [x] full check on the scans (25 Dec 2026, issue #3866): nine places corrected, two signs fewer read
- [x] re-transcription (5 Oct 2026): open runs re-read at full resolution from Gallica natives; B3 d = i gives "ruina"; A6 X, B4 sign doubts recorded; corpus pattern search over every open run

## Files

`cipher.txt`, `tokens.txt`, `key.json` (final; `?` = unread), `key_fregoso.json` (the annealer's key before hand
corrections), `reading.md`, `measure.py` (sense measure), `solve.py`, `solve2.py`, `sens.py`, `spaced.py`, `show.py`. Images git-ignored: `img/`
(DECODE R4249), `full3082/`, `full330/`, `full331/` (Gallica natives).

## Read share over cipher words only (16 Nov 2026)

README Conventions now count the read share over the words written in cipher only. Each reading's header names its
cipher stretch, so the clear sentences quoted around it were left out:

- B, fr. 3082 f. 42 ("il Fre·goso" and "tolse" to the end): 0.952 (whole excerpt, clear included, not the measure) ->
  **0.875** (28 of 32 words; holes [?]en, ruina[r], f[?], rovi[n]are). Read -> **read in part**.
- A, fr. 3070 f. 81 ("'l fa instantia" to "oferte", "essendo" to "tenderui"): 0.915 -> **0.778** (28 of 36; holes
  [a m]e as two words, ven[i]re, o[?], the unread stretch after "le mie" as one word, extent unknown, [s]ignore and
  [?]icon[?]uorano as two). Read in part already.

The target stays read in part. The sign count of `measure.py` (245/264, 92.8%) is a different unit and is unchanged.
Remaining gaps and Escalation are unchanged: the holes are the runs of once-occurring signs listed there and the
supplied letters (ruina[r], rovi[n]are, ven[i]re, [s]ignore), which the cipher does not have or writes with another sign.

## Blind shape check by a human (29 Nov 2026)

Blind shape check by a human (Brice Dudout), plate rangone1530-2911, 3/3 controls. Gallica natives only (fr. 3070
view 127, fr. 3082 view 65; "Source gallica.bnf.fr / BnF"); DECODE images not used; no image committed. Seven doubtful
signs and three hidden controls (8, N, φ), each boxed on its line with options shown only as shapes from sure examples
of the same hand, no value or word shown. The selection rule, its options and the integration criteria were written and
hashed before the vignettes: `REGLE-SELECTION.md` sha256
`6aeea7fc6a7e4518b2da57060d58e266faa36d754fa864869cb6529971551b02`; one dated amendment moved badly placed boxes
before any answer. Answers sha256 `36298c438713645efdc8a28de3061e1304cc5d3dc6cd912059c4263c47987c6e`. The reader is
not independent of the project; he saw only shapes, never the words.

Controls 3/3, so the conclusive answers are applied, by the key as it stands (key.json not edited):

- A1 blotted star (`S`): the ✳ `A` (p). Transcription `S` -> `A`. "instantia [y S] de" was "[a m]e" (grade I,
  conjecture); it is now "[y p] de": no Italian word (the corpus has no "?p"); left unresolved.
- A6 straight X: the `N` (s). Transcription `x` -> `N`. "la [xo]icon puorano" becomes "la [xo]ison puorano"; no corpus
  word "?ison" for any value; left unresolved.
- B4 sign after ξ: the `c` of B3 "ruina" (u), not the tailed f of A4. Transcription `e` -> `c`. "il f[?] da" becomes
  "il [u] da"; "il u da" is no Italian word sequence, so the sign stays unread (`u` added to measure.py's NOT, as
  `f` was).
- Not conclusive, nothing applied: the two `y` (A1, A2) and `xo` (A6) were both answered "none / another shape": signs
  of their own, kept as their own tokens with no value. B3 `a` ("de [a]en"): "none / another" with a remark; open.

Recount (`measure.py`): no word gained. The unread signs stay 19 (A1 2, A2 1, A6 12, B3 3, B4 1), 245/264 = 92.8%
as before. (A local fetch of the it-cinquecento corpora gives 236/264 before and after, because "satisfato" has 2
hits there; the difference is the corpus copy, not this change.) The plate removes two wrong readings (the "me"
conjecture and the f of B4) and fixes three sign identities; the holes stay where they were.

