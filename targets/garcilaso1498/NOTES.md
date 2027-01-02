# Ferdinand II to Garcilaso de la Vega, 31 August 1498: the passages in Garcilaso's cipher (catalogue no. 349)

Status: in progress. The ten lines are read in part: 63 of 111 words (56.8%) stand on sure signs. The letter key was found by Andrew Sabo in December 2026 (issue #4217). The word signs are mostly proposals, and the head line is not read.
Key state: partial (letters recovered; two word signs sure, the others proposed or open).

## The target

Barcelona, ACA, Diversos, Sástago 193 (Lío B), nº 79/83 = DECODE R10180 (7 images, "Authentication required";
DECODE status Non-decrypted). Parisi 2004 doc. 83 (ff. [134–137]): Ferdinand to Garcilaso de la Vega, his ambassador
in Rome, enclosing a copy of what he wrote to Joan Ram Escrivà at Naples on the general peace with France. Endorsed
"A Garcilasso", "Cifra d'Espanya de ses alteses 31 d'agost 98", "N. 83".

The letter is in two hands and two systems (Parisi n. 13, n. 71, n. 89):

| part | where | cipher | state |
|---|---|---|---|
| head, 1 line + 4 signs | image P5, above "Copia" | Garcilaso's cipher (the "fourth variant") | not read |
| "Copia" (the Escrivà letter) | P5–P7, P1–P4 | Escrivà cipher no. 2 | printed by Parisi 2004, pp. 105–109 |
| ten lines before the date | foot of P4, then "xxxi de agosto de xcviij" in clear and two rubricas | Garcilaso's cipher | read in part, 26 Dec 2026 |

Parisi printed the body and left both Garcilaso passages as "[...]": "este sistema no ha sido todavía descifrado"
(n. 13). The DECODE image order is not the folio order: P5 (with "N 83" and "Copia") is the first page.

## The reading of December 2026

Andrew Sabo (lessoteric), with Claude agents, issue #4217; texts CC BY 4.0, code MIT.
[Signs](sabo/ct_ours.txt) · [key](sabo/KEY.tsv) · [script](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md) · [blind run](sabo/blind/)

**What it says.** The king writes of "nuestro muy santo padre", "la dicha paz" and the Church. Seeing that [no ambassador is needed in Italy] "saluo ahy" (at Rome), Lorenzo Suárez, Don Juan Manuel, "el racional" (Joan Escrivà) and Claver are to come away, and Garcilaso is told "tened [mucho] cuydado daqui adelante". These are the king's envoys at Venice, Genoa, Naples and Milan (Parisi 2004, p. 57). The words in brackets are proposals.

**The key.** 43 letter shapes stand for 19 letters. Other signs, mostly a small letter with a second letter above it, stand for words. *a^q* = que and *.^e* = el are sure. The rest are proposed from the sense or open.

**Why the letters are right.**
- A second agent, which had only the transcription, gave the same letter to 220 of 225 letter signs; its solver alone gave 206 to 211.
- Our transcription of 26 October was made before anybody had a reading. Aligned with the new one, with one letter for each of our signs, 202 of 219 letter signs agree, and it gives "nuestro muy santo", "a lorenço suarez y a don iu", "y al racional y a clauer" by itself (review of 26 December).
- The posted files have the stated SHA-256, and the script gives the stated counts (276 signs, 76 different, 225 letter signs). The review did not run the blind solver again.

**The count.** 63 of 111 words stand on letter signs and the two sure word signs. The review comment said "about 68"; that count also took in *a^r* = que and *h^n* = nos, which are good but not sure. Corrected from 64 at the write-up (26 December): in line 7 the signs have one *y*, used in *ahy*, so the *y* before *mandamos* is supplied.

**Weak places.** "ec[e]p[t]ado" rests on a sign used once. The signs *arar* and *erer* (read -emos, -remos) may be delimiters instead (Jason Yao, issue #2177); then the verbs in brackets fall.

**A second letter in probably the same cipher.** Miguel Vázquez-Prada Baillet published a key for RAH Salazar y Castro A-11, ff. 121r-122v, on the same day ([Zenodo](https://doi.org/10.5281/zenodo.25657018), 26 Dec 2026, CC BY 4.0). The two keys were found separately. Compared by description only (Andrew Sabo), 20 signs have the same shape and letter, 8 more probably, and one differs: the chi-like sign is z here ("paz", "Suarez") and t there. The images were not compared.

From the plate in Parisi 2004 (Andrew Sabo, 26 December 2026, second part of issue #4217): the chi-like sign `x` stands twice, both times just before `9` = y ("paz y", "Suarez y"). It is a plain cross whose right stroke runs below the line. `X` = t is another sign, a p with a slanted stroke through the stem ("tened", "adelante"), and `P` = d is a crossed p with a shorter stroke. So the point to look at is the sign read as t in f. 121r, line 9 ("a la retificacion"): if it is a crossed p, the two keys agree; if it is a plain cross, the two letters use the sign differently. Andrew Sabo found no images of A-11 online, and nothing on *y^n* = no beyond the context.

**A correction to the notes below.** The letter of 3 October 1496 (A-11, f. 111), which Parisi took for the likely key, is in another cipher. Ff. 121r-122v have no clear text beside them (Vázquez-Prada Baillet 2026, as reported in issue #4217).

No person has checked the signs or the reading. A reader of old Spanish should look at lines 2 to 6.

## What was checked first (26 Oct 2026)

- Prior solutions: Parisi 2004 (UB mirror `revistes.ub.edu/index.php/pedralbes/article/view/35612`, the RACO copy
  is behind a Cloudflare check; `lit/parisi2004.pdf`), Tomokiyo's `unsolved.htm` and `spanish.htm` and his 2019 blog
  post (no comments, no solution), Cryptoole IT1498-1 (open), the DECODE record and siblings R10172–R10179 (all
  Escrivà letters of the Parisi corpus, none in this system). No reading exists anywhere.
- Parisi n. 13 names the probable key: RAH Salazar A-11 doc. 1067, a cipher letter of Garcilaso to Ferdinand of
  3 Oct 1496, whose decipherment is doc. 1076 (Galende 1994 gives it as RAH 9/11 ff. 109–111). Villanueva Morte's
  Claver monograph (Zaragoza 2025, `lit/claver2025.pdf`, n. 152) cites a second one: Garcilaso to the Catholic Monarchs,
  31 Dec 1496, A-11 ff. 121r–125v, "descifrado en ff. 125rv". Neither is on DECODE; the RAH Biblioteca Digital
  catalogues Salazar items but has none of the A-11 letters (searched for Garcilaso, Garci Lasso, Lasso de la Vega,
  embajador en Roma, Alejandro VI, Claver, A-11). D. W. McPheeters, "Una carta desconocida de los Reyes Católicos a
  su embajador en Roma, Garcilaso de la Vega" (1989), not seen.

## Keys tested and excluded

**BRAH 9/15 (Galende's "Cifras de los Reyes Católicos") is on DECODE**, as key records R9815–R9832 and R9486
(all "N/A", 1600–1699 dates are wrong): the esp318 NOTES say 9/15 "is not online"; it is. Images fetched to `key/`
(git-ignored). Compared sign by sign with the postscript:

| key | DECODE | why excluded |
|---|---|---|
| ff. 11–14v, Alonso de Silva ↔ Garcilaso | R9822 | alphabet has 9 = m, ʒ = v, ∝ = d, < = q, ⊤ = o, but no Λ, π, To, ⧺o, β-forms; 9 occurs 17× in 315 tokens, too often for m. Its code groups (VC for A-words, CVC b-/c-/d-/e-/f-/g-) look like the superscripted pairs (aᵠ, eᵗ, aᶠ), but the frequent signs are not in the alphabet |
| f. 16, a Rome cipher of c. 1495–96 (pope, College, S. Pietro in Vincoli, vice-chancellor, cardinals of Naples, Cartagena, San Giorgio) | R9823 p2 / R9824 | name capitals coincide (B, M, T, R, H, π), but the alphabet (Latin-letter substitutes with ^ marks) has none of Λ, ∠, To, zh, β. Galende calls f. 16 "fray Juan de Mauleón"; the name list is a Rome list |
| ff. 7–10, Cifra general | R9821 (Galende app. 1, `../esp318/keys/`) | different alphabet |
| ff. 1–6 Cifra del visorrey, f. 15 (Muros, Latin cover names), f. 17 (Latin-letter substitution with syllable names), f. 18 (Don Juan Manuel), ff. 19–25 | R9815–R9820, R9823 p1, R9825–R9832, R9486 | different sign sets |
| Escrivà ciphers no. 1 and no. 2 | Parisi 2004 pp. 70–73 | shares π, Λ, ∝, ∞, ⧺ as shapes, but read with alphabet 2 the postscript gives nonsense (z would be the commonest letter); Parisi tried both |
| ACA Sástago 193, no. 113 (DECODE R10184, a key) | R10184 | not tried, and not expected to fit: Parisi 2004, p. 59 n. 7, after R. Conde y Delgado de Molina (Saitabi 28, 1978, pp. 25–31), says that it is the key of the archbishop of Zaragoza's letters with the court of Charles I, not that of the Escrivà letters (pointed out by Mikael Hammarlind, issue #6026). DECODE dates it 1520 and names Ferdinand II as sender; he died in January 1516, so the sender is wrong |
| RAH 9/7–9/8 letters (Ferriz 1475, Leonor 1476, Carrillo, Claver 1500) | R9483–R9485, R9591 | different systems |

## Transcription

`ct.txt`: both passages, one row per written line (H0, H0b, L1–L10), 315 tokens, 79 types (57 when superscript
variants are folded into their base sign). Read by eye from 2× crops of the DECODE images (`img/`, git-ignored).
Sign names are explained in the file header. The ten lines have two water-stain lacunae (L1 mid-line, L3–L4 middle).
Confidence is moderate: several base signs (β with ring, β with z-tail, tall ß, the stacked ʃ/4) are close in shape, and
superscript letters are often uncertain.

What the transcription shows about the system:

- Most signs are symbols (Λ with a dot, ∠ with a dot, π, ⧺o, T with o, 9, ʒ, β-forms, ꝏ, zh), each frequent:
  the seven commonest cover 40% of tokens, so this is homophonic.
- Lower-case Latin letters with a superscript and a point (aᵠ·, eᵗ, aᶠ, aˢ, aᵈ, bⁿ·, hⁿ·, gᵉ·, kᵉ:) are frequent
  (about 40 tokens). They look like code groups written as letter + superscript, the style of the Silva–Garcilaso
  code (ab, eb, … bag, beg …).
- Capitals B, M, R, T, H occur as single signs: name codes.
- Repeats: "π bong zh" (L1, L6), "ꝑ π" ×5 (also in the head line), "aꝛaꝛ" ×4, "eꝛeꝛ".
- Ferdinand was at Zaragoza on 31 Aug 1498 (Cortes; princess Isabel died there on 24 Aug, prince Miguel was born on
  23 Aug), so the cipher before the clear date may close with the place. The crib "çaragoça a" fits the last tokens
  only if Λ = g, which its frequency rules out.

## Ciphertext-only attack

`solve.py`: homophonic annealer, one letter per sign type, 5-gram Spanish model without spaces built from
es-golden-age plus Parisi's printed Ferdinand–Escrivà texts of 1495–98 (×5), with a unigram (KL) penalty
against collapse onto vowels. `control.py`: the same annealer on 315 letters of Spanish from es-gutenberg (not in the
model) under a 57-symbol homophonic key.

Results (26 Oct 2026, `run_merge.log`, `run_control.log`):

- On the postscript (57 folded types, 315 tokens), restarts give different, non-Spanish strings at -2.7 to -3.0
  nats/char ("saitiocastiaeldesleaneracerea…", "qeicareniraelesabererrendo…"); no two agree. Without the KL penalty
  the annealer collapses to "iiieeaa". The campaign was stopped after seven restarts once the control had failed.
- Control: on clean synthetic ciphertext of the same length and homophony, six restarts of 250,000 steps recovered
  0–29% of letters (best -2.46 nats/char, "seyendoaencandeador…" for "resentoaestostiologos…"). So 315 tokens under 57
  homophones are below what this method can break even with a perfect transcription and no nomenclator. The real text
  also has code groups, name signs and transcription doubt.

Conclusion in October: the passages cannot be read ciphertext-only at this length. **This was wrong** (26 Dec 2026): a solver that lets a sign be a whole word, on a transcription that keeps the signs apart, found the letters. Our solver had no place for word signs.

## Transcription doubts

- `J?`, `H?`, `?^p` and the two `?` of line 2 - read: doubtful signs in sabo/ct_ours.txt; checked: image (the plate in Parisi 2004, a small half-tone), decode; open, to be looked at on a full-size image
- `5` (L3, once) - read: t; checked: image, decode; doubtful, the blind run gave i

## Remaining gaps

- Word signs of the ten lines, and words in holes (48 of 111 words) - blocker: workable; compare with RAH Salazar A-11 ff. 121r-122v, sign by sign, on the images
- Head line (H0, H0b; about 35 signs) - blocker: workable; the letter key was tried on our transcription only (Andrew Sabo, 26 December 2026) and gives pieces, no sentence: "[nos] ... a ... [que] ... nen ... y ... del de ... r s i ? u ? e n t e". The end is "siguiente" only if the sign before u is the beta without a ring (g); with the ring it is a. To be looked at on the image of f. 134r (DECODE R10180, P5)

## Escalation

- [x] siblings: DECODE R10172–R10179 (Sástago 193) are Escrivà letters; no other letter in this system on DECODE
- [x] clear-pages: the letter's clear endorsement and date only; the body is the Escrivà copy, already printed
- [x] known-keys: all of BRAH 9/15 (R9815–R9832, R9486), Escrivà 1 and 2, the Cifra general, RAH 9/7–9/8 records; none fits
- [x] print: Parisi 2004, Galende 1994, Villanueva Morte 2025, Tomokiyo; McPheeters 1989 not seen
- [x] key-rebuild: October, ciphertext-only homophonic annealing with an in-domain model; failed (control below the bar); December, letter key by Andrew Sabo, 43 shapes
- [ ] print/archive (next): AGS Patronato Real on PARES may hold Garcilaso's own Rome despatches of 1494-99 with their decipherments; the PARES search returned HTTP 429 (rate limit) on 26 Oct 2026, both scripted and in the browser, so it is untried. Search `catalogo/find?texto=Garcilaso de la Vega&anio1=1494&anio2=1500` first
- [x] print (later, 26 Oct): BNE holds five Garcilaso letters (datos.bne.es XX1338429: to the Monarchs 8 Nov [1496], to Cisneros, to Ferdinand 25 Aug 1500, to Almazán [1493]), none described as ciphered. Usoz printed his clear letter to the Monarchs of April 1498 (San Sebastián 1842, IA `cartalosreyesdf00spaigoog`): Cesare Borgia's Neapolitan marriage, the Calahorra bishop's trial, the infanta María and the duke of Calabria. Topics only, no crib that aligns with the postscript signs
- [ ] retry: the word signs against RAH Salazar A-11 ff. 121r-122v (Vázquez-Prada Baillet 2026), and the head line with the letter key

## Files

- `sabo/` transcription, key and script of December 2026, unchanged; `sabo/blind/` the blind run; `decode.py`, `decryption.txt`, `reading.md`, `translation.md`
- `ct.txt` our transcription of October; `solve.py`, `control.py`, `run_*.log` solver runs
- `lit/parisi2004.txt` (the model corpus); the Parisi and Villanueva Morte PDFs and the Tomokiyo pages are kept locally, git-ignored
- `img/`, `key/` DECODE images (git-ignored; not public domain)

## Dudout corrections, 29 Oct 2026
- ct.txt checked sign by sign on the full-resolution R10180 P4/P5 images: about 310 of 315 tokens agree. Suggested: H0 token 28 g^n is the same sign as L6 y^n (so y^n); L1 has a superscript 'oto' over S8 b (not noted); L5 ends with an extra division mark after BB; L7 has a three-dot mark between B and BB; L2 opening '? i' is more likely '- TA'. No key found: the Gran Capitan keys cover only 45% / 37% of tokens by shape.
(Brice Dudout, research/dudout_2026-10-29/; findings not re-checked here.)
