# Anonymous letter to Giovanni di Cosimo de' Medici with short cipher runs, 19 March 1443 (catalogue 2374)

Status: attempted, open (9 Dec 2026: 41 signs in seven runs; a sibling in the same hand and signs, MAP V 513 of
20 Mar 1444, adds 122 signs; the joint text is still unread; see Remaining gaps)

Archivio di Stato di Firenze, Mediceo avanti il Principato (MAP), filza CXXXVII, doc. 40 (pencil 49, old 23).
One leaf: recto 20 lines of clear news with seven short dot-separated runs of digit- and letter-like signs on lines
11, 13 and 14; verso 7 lines of clear postscript and the address. Catalogue 2374 (MAP paging sweep, 6 Nov 2026,
`research/sweep_2026-11_asf_map_paging/`).

Images: riproduzione ids 132599 (recto) and 132600 (verso); IIIF
`/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mediceo_avanti_principato/00100137/A0000083.ptif` (recto), `A0000084`
(verso). The native size is 1382 x 992 (info.json); `iipsrv.fcgi?FIF=...&QLT=100&WID=1382&CVT=jpeg` gives the same
size with far less JPEG loss and was used for the transcription. Local copies in `img/` (git-ignored).

## The letter

- **Date.** Heading `+ Al nome di dio adi 19 di marzo 1443`. The printed MAP inventory (vol. 4, 1963, p. 252,
  page image `001A0004/A0000252`) lists it as "Anonimo. s. l., 1443 mar. 19, n. 40", which settles 1443 against 1447.
- **Recipient.** Address on the verso: `Discreto giovane Giovanni di Chosimo de Medici ...`, with a third line read
  only in part (`... al bancho ...`?). The inventory files it under "A Giovanni di Cosimo di Giovanni de' Medici".
  Giovanni (born 1421) was at the Medici bank in Rome in 1443 (Contessina's letter to him there; see Ross, *Lives of
  the early Medici*).
- **Writer.** Unsigned; a friend or member of the household who writes with Florentine spellings (`Rigardo` for
  Ricciardo, `rachomanda`). Names in clear: Albertaccio, Benedetto, the Tornabuoni, Ricciardo, Giovanni, monna
  Antonia, Filippo, messer Giovanni; perhaps King Alfonso (line 7). The letter turns on a "faccenda" that Benedetto
  and the Tornabuoni fear; the verso repeats "se nulla o a fare ... questa faccenda ... avisa".
- **Where the runs sit.** Line 11 `... falle che ttu no(n) [group] . A`; line 12 ends `... e`; line 13
  `B . C . D . se nulla o a fare ... avisa`; line 14 `Rigardo si rachomanda a tte . a E . F . G . e da ogni ...`.

## Transcription

`runs.tsv` (with doubts), `runs.txt` (one run per line), `signs.txt` (space-separated, for counting).
41 signs, 12 distinct (`docs/_check_profile.py --measure signs.txt`):

| run | signs | | run | signs |
|---|---|---|---|---|
| A | 2 S 3 c y 3 4 7 | | E | 2 S 3 4 7 G 3 2 S T a 3 |
| B | G 8 T 1 | | F | 8 7 c 3 |
| C | G 3 | | G | G T 2 T |
| D | 2 S 3 4 7 2 a | | | |

S = long s, 7 = flat-topped z with a tail, T = crossed double t, G = g/9 form, a = a with a stroke. The unit
`2 S 3 4 7` opens A (with `c y` inserted), D and E, so it is probably one recurring word or name. The three
earlier descriptions (catalogue folio_note, vetting, paging flag) disagree with each other and with this reading
("z3z3z4z3", "z3cy34z3", "g3ʒ3ʒ"); this one supersedes them. The group before run A and the end of line 17 look
like abbreviated clear writing and are not counted.

## Attempts (9 Dec 2026)

1. **Simple substitution, word patterns** (`solve_words.py`): each run one Italian word, one sign one letter, candidates
   from the 15th-century Tuscan corpus (`lang/corpora/it-quattrocento-tuscan.txt`). Run E as one word has no
   pattern match; without E there is no key consistent across all runs. Pairs fit easily (B + G = *suoi . sono*,
   C + A = *la . mandato* ...), which only shows how loose the constraints are.
2. **Homophones allowed** (`solve_homo.py`, up to three letters with two signs): no solution in the top candidates.
3. **The 1431 Medici family structure** (`solve_vc.py`). The key of Bernardo d'Alamanno de' Medici
   (`targets/lorenzana1432`, MAP V) mixes digits and letters, with digits as vowel homophones (7/3 = a, 8 = o, 2 = i).
   That key read directly gives nothing (A = *i?actaia*). With digit signs taken as vowels: 2 must be a consonant
   (A starts 2 S 3); with vowels {1,3,7,8,T,a} single runs fit (A = *scandalo*, *trattato*; D = *cronica*, *tradito*)
   but no key is consistent across all runs, also with the first sign of B taken as a separate sign.
4. **Homophonic hill-climb** with an Italian 4-gram model and the dots as word breaks (`anneal.py`, 150 restarts):
   best -2.00 per character, gibberish (*renzesi deir de resima ...*); shuffled sign order gives -2.12 to -2.16 in
   five runs and the model drifts to strings of *i*. At 41 signs and 12 types the search has no usable signal.
5. **More text in the same system.** Searched the letters to Giovanni di Cosimo in filza CXXXVII (inventory vol. 4,
   pp. 251-254): docs 35-38 and 43-46 opened (positions 73-80, 89-94). Doc. 35 is a short poem in clear, 36-38 and
   43-46 clear letters in other hands (45 is the other anonymous letter to Giovanni, 1438). No other run of these
   signs found. The Laurentian key sheets (MAP CXIX 115-127, LXXII 178-188) belong to the 1470s-90s chancery.
6. **Prior art.** Catalogue vetting (6 Nov 2026: DECODE, Tomokiyo, Lasry, MAP inventory vol. 3, Google Books, web)
   plus web searches 9 Dec on the letter, Giovanni di Cosimo's youthful correspondence and Florentine private
   ciphers of the 1440s: no study, edition or decipherment of this letter found.

7. **A sibling in the same hand: MAP V 513.** The hand of the letter matches three letters to Giovanni di Cosimo in
   filza V: doc. 436 (signed "G.", 1442), doc. 444 (unsigned, 1442, opens *Charo fratello*) and doc. 513 (signed
   *G. Macinghi e Jacopo Bini*, 20 Mar 1444; riproduzione 6890, filza V position 1063). The writer is probably
   Giovanni Macinghi. Docs 436 and 444 are in clear throughout; doc. 513 has 24 runs (122 signs, 17 distinct, measured on `signs_v513.txt`) in the same
   signs (2, S, 3, 7, 8, T, 4, 1, G/g, y, c, a) plus X, +, I, 6 and 9; its verso holds only the address.
   Transcription in `sibling_v513.tsv`, joint word list `all_words.txt` (2374 then V 513, 163 signs, 17 types,
   IC 0.0785, which fits a monoalphabetic or lightly homophonic substitution of Italian). Re-reading the last line
   at 4x showed that the two long runs, first read `7S3...` and `3S3...`, both start `2S3`: the same 11-sign unit
   `2S3 X8+28I27` follows clear *che* and clear *ha fatto venire*. `2S3` also opens three runs of 2374, and `2S`
   (2 joined to a long s) occurs only in that unit, so it may be a single sign (`all_wordsP.txt` writes it `P`).
   The native size of the V 513 image is 1272 px (info.json); no sharper copy exists online.
8. **Joint solving** (`solve_skip.py`, `anneal2.py`, `anneal3.py`). Word-pattern search with skipped words found no
   key consistent with all sure runs (three runs have no corpus pattern match). Annealing with a 4-gram model plus
   word frequencies (`anneal2.py`) gives gibberish. `anneal3.py` lets each run hold several words (Viterbi
   segmentation under a unigram model of the Tuscan corpus) in four models: one sign per letter; free homophones;
   vowels with up to three signs and one sign per consonant (the shape of the 1431 family key); and the same with
   `2S` as one sign. Real text scores better than shuffled text (-539 against -764), but restarts do not converge
   on one key and no decode makes sentences. The recurring partial fits are `T+28` = *egli*, `T2` = *el*,
   `41227` = *della*/*nulla*, `XIy8` = *fori*, `Ty3` (before clear *tropo lungo*) = *era*.
9. **Cribs tested by hand.** `X8+28I27` has the letter pattern of *figliola* (the letter itself writes *figliolo* in
   clear two lines higher), and *ha fatto venire la figliola* / *che la figliola* reads well with `2S3` = *la*.
   With X=f, 8=i, +=g, 2=l, I=o, 7=a it joins *egli*, *el*, *era*, *fori* and *a*, but it needs 3 and 7 both = a and
   turns run A of 2374 into *la c r a ? a*; annealing the remaining signs with these values fixed (`--fix`) gives no
   reading of either letter. *Pazzi* for `41227` (2=z) fails on the frequency of 2. The crib is recorded as untested
   beyond this and not adopted.
10. **The 1431 family key, by shape.** On the glossed page of 8 Dec 1431 (MAP V 140, riproduzione 6122) the family
   alphabet is a different set of shapes (x, o, n, q, = ...); only the round 3 and the 7 (both *a* there) and y
   (*t*) look alike. Fixing 3 = 7 = a (and y = t) in `anneal3.py` gives no reading.

11. **A second sibling: MAP V 576** (G. Macinghi, Florence, 8 Apr 1445; riproduzione 7016). Paged the Macinghi
   letters listed in the MAP inventory vol. 1: V 576, VI 120 (1451), VII 25 (1442, with Roselli), VII 320 (s.d.),
   VIII 104, 127, 198, IX 44, 175, X 141 (images in `img/sib/`, git-ignored). Only V 576 has cipher: three runs,
   15 signs, after clear *pigliano per* (`sibling_v576.tsv`): `TG1aBa . g321 43X3a`, with one new sign B. VII 25 and
   VI 120 are clear; VIII 198 is in another hand (the inventory OCR joined two columns). Pattern candidates for
   `TG1aBa` include *Albizi*, *Medici*, *Orsini*; none fits a key consistent with the other runs. `anneal3.py` on the
   enlarged joint text (`all_wordsP3.txt`, 178 signs) gives no reading.

12. **Visual sweep of filza V, docs 445-610 (1442-45).** All 163 rectos fetched at 420 px (`img/sweep/`,
   git-ignored) and checked on contact sheets for the hand and for digit runs. The hand recurs in docs 506, 512,
   513, 576, 581 and 594 (several open *Rosello k(arissi)mo*; 506, 512, 576 and 581 are signed Giovanni Macinghi,
   594 "G."). **V 506** (riproduzione 6876, signed *Giovanni M(acing)hi in Firenze*, 1444) is the richest: about 18
   runs, some 110 signs, first reading in `sibling_v506.tsv`. It repeats units of the other letters: `41227` (three
   times; five in all), `61 41227` (as in V 513), `gy3T... 8227` (as in V 513), `+28`, `X3+28`. It also shows that
   the small 3 written over a 7 is one stacked sign (Q), which V 513 had split into two. V 512, 581 and 594 have one
   or two short runs each. Joint annealing on 287 signs (`all_wordsP4.txt`, four runs, simple and vowel-homophone
   models) gives no reading and no agreement between runs. Hand cribs for `41227` (*disse*, *della*, *ha fatto*
   from `61 41227` after clear *non ha fatto nulla*) each fit some runs and break `X8+28I27` or `T+28`.

13. **Second reading of V 506 at 5x and the *figli* frame.** Corrected runs 2, 8, 9 and 18 (`gy3+a16822z`, which
   matches V 513's `gy3T12 6822z`; `23+81I723`; `T768T`; `+81I328`; `212T` carries an abbreviation tilde).
   `X3+28` (V 506) and `X8+28` (V 513, inside `X8+28I27`) differ only in 3/8, which suggests *figli* and *figliola*
   with 3 and 8 both *i* (and `T+28` = *egli*, `68227` = *villa*). Annealing the rest with X=f, +=g, 2=l, 8=3=i,
   I=o, 7=a, T=e fixed (`a3_fig*.txt`, four runs) converges on one key for the frame but reads no sentence in any
   letter (2374 run A *ci tr in a*), and the frame gives `X3X38` = *fifii*. Not adopted.

14. **The 1478 Mazzinghi key and the literature.** Web searches (9 Dec) on Giovanni Macinghi/Mazzinghi and his
   letters to Giovanni di Cosimo found no study or decipherment. The MAP inventory's "Giovanni Mazzinghi (cifrato)"
   is the Rome letter of January 1478/79 (`targets/mazzinghi1478`, key recovered from MAP LXXII 170). Its alphabet
   is of the same letter-like kind (+, double cross, 2, 4, z, 8, x), but its values do not fit these runs:
   with H/T = t, 2 = l, 4 = s, 1 = i, + = a, 8 = m, `41227` gives *sill?* and `T+28` *talm*. It is another system.

15. **Shifted-alphabet test.** Hypothesis: the letter-shaped signs (S, c, g, a, I, T) are plain letters shifted by a
   fixed k, the digits free substitutes. All 21 shifts annealed on the joint text (`shift_test.sh`,
   `shift_results.txt`): best -1033 (k=12), all worse than the unconstrained model (-930). No shift stands out.

16. **Name units left out.** On the hypothesis that the repeated units before clear names (`61 41227`, `gy3...`,
   `...8227`, the `2S3` openings) are code words, they were dropped (`all_wordsP5.txt`, 46 runs) and the rest annealed
   (vowel-homophone model, two seeds): still no sentence, and the two keys disagree.

## Remaining gaps

- **All seven runs (41 signs) unread, and the 24 runs of the sibling MAP V 513** — blocker: `too-short` and
  `no-key-material`. The joint text (163 signs, 17 types) has not given a key to four solver models or to the cribs
  above; no key of the 1440s for this private cipher is known; the 1431 family key is a different alphabet.
  Several sign readings stay doubtful at the servers' native 1272-1382 px.
- Third line of the verso address read only in part — blocker: `illegible` at 1382 px.

## Escalation

- Siblings: found in filza V (docs 436, 444, 506, 512, 513, 576, 581, 594; cipher in 506, about 110 signs, 513, 122,
  576, 15, and short runs in 512, 581, 594). Next: a careful second transcription of V 506 at 4x, run by run, with
  the stacked sign Q, and a re-check of V 513 for Q; then the joint solve again. The Macinghi
  letters the inventory lists in filze VI-X were paged (attempt 11). Not yet paged: the unsigned and "G." letters to
  Giovanni di Cosimo of 1443-46 in filze V-VII that the inventory does not attribute. A further letter with more runs, or a gloss, is the best remaining route.
- Clear pages: none found on the leaf or its neighbours (docs 39, 41 unrelated; 35-38, 43-46 clear).
- Known keys: lorenzana1432 (1431) tried; Gabbrielli 1865 Florentine keys and Vito 2025 are of another kind.
- Print: no edition of the letter found.
- Key rebuild: tried on the joint text (attempts 8-9). Anchors for the next try: `2S3` (five runs in both letters),
  `2S347` (three times in 2374), `2S3 X8+28I27` (twice in V 513), `T+28` (twice), `41227` (twice).
- Retry: re-read the runs if a higher-resolution scan becomes available (the server's native 1382 px is the limit).

## Session log

### 9 Dec 2026 (Claude Opus 5.5)
- ASF (`archiviodistatofirenze.cultura.gov.it`, and `cultura.gov.it`) timed out for about 15 minutes from curl,
  both browsers and Google's translate proxy (408); a retry loop fetched the images when it came back (15:56 CST).
- Transcribed the runs at native size, read the address and the inventory entry, ran the searches above.
- Found the sibling letters in filza V (docs 436, 444, 513) by matching the hand; transcribed the 24 runs of doc. 513
  (`sibling_v513.tsv`); corrected the first sign of its two long runs to `2` on re-reading; ran the joint solvers
  and cribs of attempts 8-10 (`anneal3.py` and its output files `a3_*.txt`). No reading.
- Paged the inventory's Macinghi letters in filze V-X; found cipher in V 576 (`sibling_v576.tsv`); joint anneal, no reading.
- Swept filza V docs 445-610 visually; found cipher in V 506 (rich), 512, 581, 594; first reading of V 506; joint anneal on 287 signs, no reading.
