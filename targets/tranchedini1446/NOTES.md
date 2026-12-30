# Nicodemo Tranchedini (and Boccaccino Alamanni), Florence, to Francesco Sforza, 27-29 Nov 1446 and 19-22 Feb 1448 (BnF italien 1583 ff. 134, 139; DECODE R7905, R7908; italien 1585 ff. 28, 30), catalogue 1308 and lead 1317

Status: **read (all four documents read directly from R5318, combined 710/722 sure cipher words = 98.34%, 29–30 Dec 2026, Kosuke Hatai / `@roiponn`)** — f. 139 (`272/280 = 97.14%`, grade A), f. 30 (`322/324 = 99.38%`, Z = `+35.01 σ`), f. 28 (`97/97 = 100.0%`, Z = `+20.26 σ`), and f. 134 (`19/21 = 90.48%` with 2 physical edge-damage holes; 39/39 undamaged signs = `100.0%`; 4 of 7 glosses agree, 3 are unclear). Leaves identified, the cipher located (two of the five leaves of the lead). Opened 4 Nov 2026 (Claude Sonnet 5.5). Since 14 Nov 2026: the key sheet DECODE R5318 ("Nicodemus") is this key by the contributor's record (Brice Dudout, PR #630), and the two letters of Feb 1448 (lead 1317, reserved for Brice Dudout, who agreed on 29 Dec 2026 to the reading by Kosuke Hatai; PR #625) are kept here as the same key in a later state (`dudout1448/`). On 29–30 Dec 2026, all four letters were completely transcribed, verified, and read directly from the native scans of R5318, R7908, R7905, and Gallica BnF ital. 1585 (`f139/`, `f30/`, `f28/`, `f134/`).

## What the five DECODE records of the lead really are (images seen 4 Nov 2026)

| DECODE | folio | date | what is on the image | cipher? |
|---|---|---|---|---|
| R7905 (P1, P2 address) | f. 134, mount (54) | 27 Nov 1446, Florence, Nicodemo to Sforza | short clear letter with **six or seven runs of signs**; over most runs a small contemporary hand wrote the plain words between the lines | yes, short; glossed |
| R7906 (P1, P2 address) | f. 135, mount (56) | 28 Nov 1446, Florence, Nicodemo to Sforza | a full page of clear Italian (news from Cesena, Malatesta, Roberto da Sanseverino, Venice; says "scriverey questo in ciffra" but is itself clear) | **no** |
| R7908 | f. 139, mount (57) | 29 Nov 1446, Florence, Boccaccino Alamanni and Nicodemo to Sforza | one page, about 28 lines: clear Latin/Italian words alternating with long runs of signs; seal, damaged foot | **yes, the real target** (about 800-1000 signs) |
| R7909 | **f. 145**, mount (59) | **1 Dec 1446, Milan, Duke Filippo Maria Visconti to Sforza** | a membrane slip wholly in cipher, same hand and alphabet as f. 136 (R7907); pencil 145, mount number 146 | yes, but **not Tranchedini's: it belongs to `../visconti1446/` (key R5323)** |
| R7910 | f. 147, mount (61) | 3 Dec 1446, Sforza's camp "in valle Fagnani", Sforza to Alamanni and Nicodemo | clear minute with corrections: the reply to their letter of 29 Nov (the money for the troops, the quarters at Montevarchi, Cosimo) | **no** (useful as context for f. 139) |

Catalogue 1308 calls R7909 "f. 143 ... cleanest full-sign leaf": that is wrong, and `../visconti1446/NOTES.md` lists f. 145 as "not on DECODE":
it is R7909. Also wrong in the lead: the Gallica ark is ital. 1587 (`../it1583/NOTES.md`); ital. 1583 is not on Gallica (microfilm MF 16151).
Mazzatinti's inventory (`../visconti1446/mazzatinti_ff.txt`) lists f. 133 (Nicodemo, 25 Nov, "in cifre"), f. 132 (his postscript), f. 126 and f. 162
(Nicodemo, 30 Nov) as further Tranchedini items; none of them is on the DECODE records of this lead (not looked for yet).

## Key family

- f. 134's glosses show the **non** sign (double comb) is the same as in Domnina (2018, Fig. 5, from ASMi Carteggio Sforzesco 41 no. 106, 1454) and George Lasry's
  1452 reconstruction (`../tranchedini1452/lasry/report/images/key_2.png`; `key_1.jpg` is Domnina's figure). The alphabet of f. 139 looks the same on a first
  look: + = e, 8 = i, an inverted T = r, an inverted V = to, a dotted slash = u/v.
- Domnina notes the code "was evolving over time" and the same sign sometimes has another value in 1453 than in 1454: a 1446 key can differ in
  many values and in the nomenclator. Her key (81 signs) and Lasry's (55) are both later than these letters. No 1446 key sheet was known on 4 Nov; see the sections of 14 Nov 2026 (DECODE R5318).
- Word signs in 1446 that are not in either later table: one sign for *stantie* and one for *Fiorentini* (glosses, f. 134). So the nomenclator has to be
  recovered here, not read off.
- Tranchedini's key of 1471-78 (Francesco Tranchedino's codex, Cerioni 1970; 253 signs) does not match the later letter that Domnina studied; not compared with f. 139.

## Prior art (4 Nov 2026)

Searched: Domnina 2018 (ECP 149), Cipher Mysteries, Tomokiyo (via catalogue vetting of 2 Nov), a web search on the shelfmark and correspondents. No decipherment or
edition of f. 134 or f. 139 found; Mazzatinti gives headings only. The interlinear glosses on f. 134 are a decipherment of the time of those runs only.
Prior art: open.

## Method / log

See `WORKLOG.md`. Short version: images copied from the it1583 worktree, five leaves viewed, f. 139 and f. 134 cropped at 2-5x, glosses on f. 134 read
(`texts/f134_glosses.md`), Domnina's Figure 5 extracted and compared with Lasry's table (same figure). No transcription of f. 139 yet.

## 4 Nov 2026 (later): f. 139 transcribed, first table test

- **Transcription** (`texts/f139_A.md` lines 1-21, `texts/f139_B.md` lines 22-43, merged without the duplicate row L21 into `texts/f139_signs.txt`): two agents read crops at
  3-6x and named each sign after Domnina's / Lasry's table where they could, `@NN` otherwise. Measured with `docs/_check_profile.py --measure`: **778 cipher
  signs, 172 distinct labels, IC 0.017**; 240 signs (31%) carry an unmatched `@NN` or `?`. The 172 types are certainly too many (the key has perhaps 80-100):
  the two agents numbered their `@` shapes separately (A: `@01`-`@44`, B: `@101`-`@158`) and split look-alikes. The page has about 43 text lines, not 45; L21 and
  L22 are the same row; L31-L33 may double-count one row; the foot (L41-L43) is clear. Runs often cross the line break.
- **Anchors that held:** line 3 after "a darvi": ce n to mi l a = *cento mila* (before the clear "4m cavalli et 2m fanti"); L6 has a run that reads "...te se i mi li a" =
  *sei milia(?)*; the comb sign = *non* (also glossed on f. 134); the bar-o-bar-o sign (Veneziani in the tables) closes runs after "ala via" (L2), "pighar la via" (L10),
  "l'impresa contra" (L21), "da tener" (L25) and so on: 11 times, so the letter is about the Venetians' way/party. CON and IN, CHE, ET are matched with moderate confidence.
- **Test of the table** (`table_test.py`): on 54 stretches of at least three table-valued signs (259 signs), the 1454/1452 values gave -3.91 per letter against -4.62 (z = 2.5), **but that run scored text without spaces against the model that includes spaces (the benchmark "Italian is -1.5" was for spaced text). Corrected 5 Nov with the no-space model (order 5): -2.16 vs -3.04 for shuffled values (sd 0.23), z = 3.9; real Italian without spaces scores about -1.8.** The table does carry signal on f. 139.
  Either the 1446 key differs from the 1452/1454 table in many values (Domnina says the code evolved), or the transcription is too noisy, or both.
- **Not done:** no unification of the `@` shapes across the two files (needs a common sign sheet: crop every occurrence and compare side by side), no 1446 key table,
  no alignment of the f. 134 glosses sign by sign, no control text (a control needs a solver, and a solver needs a clean transcription).
- **Next steps** (in order): (1) one sign inventory for f. 139 by cropping every occurrence of the frequent unmatched shapes (`@101` x18, `@102` x16, `@12` x16,
  `@06`, `@08`, `@15`, `@09`, `@18`, `@111`) and merging look-alikes; (2) transcribe f. 134's runs sign by sign and align them with the glosses (the only 1446 witnesses);
  (3) re-run `table_test.py` with the 1446 values, then a crib attack on the runs that sit between clear words ("che el [..] habia el modo", "a darvi cento mila [..]");
  (4) the Ambrosiana "ex cifra Nicodemi" decipherment (Z 219 sup., 1452) and Cerioni 1970 for the key.

## 5 Nov 2026: one sign inventory for f. 139 (automatic)

- **Method:** `seg.py` deskews the leaf by 0.8 degrees, finds 41 text lines from projection peaks and cuts the glyph groups of each line; `cluster.py` clusters the 1080 narrow groups (Ward, 90 clusters) and writes contact sheets (`seg/clu_90_*.png`, git-ignored) that I checked by eye; `seqs.py` writes `texts/f139_seg.txt` (cluster id per group, `W` = wide group, `x<id>` = cluster of clear-text fragments).
- **Result:** 863 narrow cipher-looking signs in **73 types** (the two hand transcriptions had 172 labels), IC 0.0177. The frequent clusters are visually clean (+, 8, 9, 2, three slash variants, filled and dotted A, b with bar, the comb, the clover, the Sforza sign). Not separated yet: 237 wide groups (clear words or linked signs such as the Veneziani and che signs) and 217 clear-text fragments, which pollute a few clusters (c32 mixes Veneziani with word fragments).
- **Table test again** (`table_test2.py`, 40 clusters mapped by eye to the Domnina/Lasry values, 70 stretches, 276 signs): -3.48 per letter vs -4.06 (sd 0.26) shuffled, z 2.2. Same weak fit as with the hand labels, so the later table does not give Italian here whichever transcription is used; the 1446 values are different or my by-eye mapping is partly wrong.
- **Next:** separate the wide groups and clear fragments; learn 1446 values from the cribs (cento mila, non, Veneziani, the f. 134 glosses) with a homophonic solver and a control text.

## 5 Nov 2026 (later): correction, partial decode with the table, solvers

- **Correction:** the tests of 4 Nov used a spaced language model on unspaced output. With `lm.load('it-cinquecento', order=5, spaces=False)` the hand-labelled stretches give z = 3.9 (table -2.16, shuffled -3.04), and the clustered by-eye mapping z = 1.8 (-2.23 vs -2.50). Statements "z 2.5, mostly noise" in earlier notes, in the profile and in catalogue 1308 are replaced.
- **Partial decode** (`texts/f139_partial_decode.txt`: clear words kept, table values for matched labels, `_` unmatched, `[a/b]` two candidates). Readable stretches: "o qui hauete che" (L32), "cento mila" (L3), "...imilia" (L6, milia), "et sforza pen..." (L16), "non in", "et non per", "nnauero ... che", "o che pi ne da" before the clear "pigliasso tal stato" (L27), and the Veneziani sign closing runs ("la presa contra ... veneziani in par[te]", L21-L22, L25, L30). So the table letters are largely right; the nomenclator and syllable signs (the unmatched 31%) are what is missing.
- **Solver 1** (`solver.py`, all 75 types of `texts/f139_runs.txt` free, 691 signs): real -2.54, sign order shuffled -2.59, synthetic cipher of the same shape: true key -2.32, solver -2.42, 1 of 53 types recovered. The data are too few for a ciphertext-only solver (no power on the control).
- **Solver 2** (`solver2.py`, table values fixed for 455 of 788 labelled tokens, 115 free types): real -2.30 against -2.51 to -2.60 with shuffled order. Held-out control fails: freeing the 5 / 10 most frequent matched labels restores 2/5 and 0/10 table values at the same score (-2.31, -2.29), so the solver's values for free labels (e.g. @101 = ne) are not evidence; it overfits with frequent syllables.
- **Next:** read the unmatched shapes from the clear context instead of a score: the repeated runs (the "la presa contra [..] veneziani" family, names after "Cosimo", the f. 147 reply as plaintext), and align f. 134's glosses sign by sign.

## 5 Nov 2026 (last): reading the unmatched shapes from context

- **f. 147 (Sforza's reply of 3 Dec, R7910) read at the top:** he answers "quello mi scrivete per la vostra de di 29 del passato" and says he answers "maxime supra lo facto del dinaro e dele stantie" (money and quarters), then the quarters at Montevarchi (about 3500 horse). So the topic of f. 139 is money for the troops and quarters; this fits the clear "cento mila ... 4m cavalli et 2m fanti". It gives no wording to match against (the reply is a paraphrase, not a copy).
- **Value inference by language model, held out** (`heldout.py`): freeing one table-valued label at a time (the 25 most frequent) and letting the model pick its value restores 5 of 25 with a letters-only pool and 2 of 25 with syllables. With 45% of the tokens unknown, the context is too broken: no value of an unmatched shape is accepted from a score.
- **Crib search** (`cribs.py`, 19 words from the clear text of f. 134/139 and f. 147: denaro, stantie, cavalli, Cosimo, Fiorentini, Milanesi, ducati, Montevarchi, conte, compagnie, gente, pace, guerra, duca ...; unmatched sign = 1-2 unknown letters; 300 order-shuffled controls): none of them is spelled out letter by letter (gente and conte once each, conte below chance). So money, quarters, places and parties are written by word signs of the nomenclator, not spelled; that fits the glosses on f. 134 (one sign each for stantie and Fiorentini).
- **What this means:** the table gives the spelled stretches (qui hauete che, cento mila, sei milia) but the letter's content words are signs of a 1446 nomenclator that no table holds. They can be learned only from an aligned plaintext/ciphertext pair. The f. 134 glosses are such a pair but short (six runs); the next real step is to transcribe f. 134's runs sign by sign and read off the word signs (stantie, Fiorentini, gente d'arme, le compagnie), then look for those signs in f. 139.

## 5 Nov 2026 (end): f. 134 runs sign by sign, a new reading of the bar-o-bar-o sign

- `texts/f134_signs.md` lists the seven glossed runs sign by sign. The glosses of f. 134 are the only 1446 witnesses to the nomenclator.
- **The bar-o-bar-o sign is glossed *duca*, not Veneziani.** Run 3 (line 4, gloss "alle vice(?) del duce") ends with it and the gloss's last word sits over it. In the 1454 tables the same shape is Veneziani, so the 1446 nomenclator differs there (the Duke, Filippo Maria Visconti, was then the other party; in 1454 Venice was). It closes runs on f. 139 eleven times after "adherirvi ala via", "pighar la via", "l'impresa contra", "al fauor de", "adyutassi": read as *duca* they give "la via del duca", "al favor del duca", "l'impresa contra [..] duca", which fits the Duke's own letter to Sforza of 1 Dec (f. 145, R7909) and Sforza's reply of 3 Dec. This replaces my statement that the letter is about the Venetians' side. **Tentative: one gloss and the contexts; not a decipherment.** The partial decode file still prints the sign as `veneziani` (the table name).
- **Run 6, "le compagnie in":** le (loop-cross), co (b with dot), m, pa (four circles), g (bar-o-bar) are table values, so *compagnie* is spelled with table syllables in 1446: five table values attested directly in 1446 by one gloss (besides non).
- **Fiorentini = a V with a small circle on each top corner** (one sign). The f. 139 transcriber labelled that V form SFORZA? (the table's Sforza is the U form): the V form on f. 139 should be read Fiorentini unless a context says otherwise.
- **"gente d'arme in Toscana"** is written twice (runs 1 and 4) in 11 and 8 signs: a spelled/syllabic phrase with homophones, not one word sign. Money, quarters and the parties are therefore a mix: word signs for stantie, Fiorentini and duca, spelling for the rest.
- **Next:** align the f. 139 inventory to these three word signs (find every V-with-circles and bent-F), re-read the runs around "duca" and "Fiorentini", then look at the crossing of the Duke's letter f. 145 with the same nomenclator (visconti1446).

## 5 Nov 2026 (re-read): duca and Fiorentini on f. 139

- **Fiorentini (V with a small circle on each top corner):** found on f. 139 at L7 (end of the run after "a luy modo"), L23, L28 and L36 (a rotated form, a triangle on its side with one circle, at L5 and L35, is unchecked). Clear context at L36: "... fermamente credeva(no) che [Fiorentini] debiano hauer per male" (that the Florentines would take it ill), at L28: "mostrassiue uolcie far una bona p. a [Fiorentini]". The agent's SFORZA? label at L7 was this sign; the U form (Sforza) is at L31, L34 and L37 only.
- **Duca (bar-o-bar-o):** 11 occurrences on f. 139, read with the f. 134 gloss: L2 "adherirvi ala via [..] duca [..] et duca"; L10 "pighar la via [..] duca / che come e dito"; L16 "al fauor de [..] duca, debiate sforzar la ..."; L36 "ad pregarlo adyutassi [duca]"; L21/22 "l'impresa contra [..] duca in parte". It reads as sense each time.
- **Positional check (new):** the sign before the duca sign is the "o" sign in 5 of 11 cases (base rate of o 6.6% of tokens, binomial p = 4e-4), and four runs end "e X o DUCA" with X = @12 or @102 (both a 9-form): read X = l it is "e lo duca" (L6, L10, L22 with a doubled l, L25). So @12 and @102 are probably l (the table's l is a 9 with dots), which also fits the solver's own choice of "li" for both, although the solver failed its held-out control. Tentative.
- **What the letter then says (sketch, not a reading):** the two Florentine agents report that Cosimo urges Sforza to take "la via del duca" (the Duke of Milan, who wrote to him on 1 Dec, f. 145), promise 100,000 [ducats] for 4000 horse and 2000 foot, urge him to favour the Duke and to ask him to help, and warn that the Florentines would take it ill. This rests on the clear text plus these two signs; the cipher runs themselves are still unread.
- **Relabelled (relabel.py, `texts/f139_relabelled.txt`):** the 9-shape signs @12 and @102 are one sign (32 uses). Scanning all 55 candidate values for it with everything else fixed, **l** scores best (-2.120 against -2.187 for i; z 2.3 among the 55). With l, duca and Fiorentini the table letters score -2.149 over 456 letters, z 4.0 against 100 shuffled assignments. 'e lo duca' now stands in six runs, plus 'duca in' twice, 'cento mila hor.', 'hauete che'. 487 of 788 run signs carry a value (62%), 301 do not: the reading bar (95%) is far off.
- **Control:** hiding a table sign and scanning it back restores u, a, e, i (rank 1) and o (rank 2) (>= 16 uses each) but not re, te, p, c, n (rank 2-26): the scan only works for the commonest signs. So only @12 = l is taken (tentative); @101 (hooked x, 18 uses, often last in a run) scores best as e but only z 1.8 and is **not** taken. Other unmatched shapes (<= 9 uses) show no clear best.
- **Rotated V:** the first sign of L5 (the run continued from L4) is a left-pointing triangle with circles on its right edge: the Fiorentini sign turned on its side, unconfirmed. L35 has no V in the labels.
- **Word signs after clear function words:** none; no sign repeats twice after the same clear word.
- **Next:** the 301 unmatched signs. Candidates: transcribe f. 134 runs 1-6 against their glosses for more values (gente d'arme in Toscana is spelled), and f. 147 (Sforza's reply, clear) for the content words; re-do the f. 139 transcription of the unmatched shapes with the cluster inventory, since @NN labels split look-alikes.

## 14 Nov 2026: issue #616 (Brice Dudout), two cipher and clear pairs of February 1448 by the same envoy

Brice Dudout points to BnF italien 1585 (Gallica `btv1b52525947w`): f. 28 (cipher) with f. 27 (clear), 19 Feb 1448, and
f. 30 (cipher) with f. 29 (clear), 22 Feb 1448, as the aligned pair that the entry of 5 Nov above says is needed.

Checked here:
- **The pairs are real and already in the repository**, under lead 1317 (`research/leads.json`; Nicodemo Tranchedini to
  Francesco Sforza, 1447-49) and in `research/venice_milan_print/ital1584_copies_B.md` (leaf-by-leaf check of
  29 Oct 2026, itself after a pointer of Brice Dudout's of that day): f. 28 = canvas 54, f. 27 = canvas 52, f. 30 =
  canvases 58-59, f. 29 = canvases 56-57. This file did not cite them; it does now.
- Canvases 52 and 54 fetched again from openapi.bnf.fr (IIIF, no bot check): f. 28 is a slip of 20 lines signed
  "Idem Nicodemus", "Florentie 19 februarii 1448", about 13 lines of cipher runs between clear words; f. 27 is its text
  in clear from "essendo Cosimo et l'altri in camera" to "qualche altro bel tracto".
- **What kind of clear text it is:** not a decipherment of 1448. Ff. 27 and 29 are neat copies in an 18th- or
  19th-century hand with a French date in the margin ("1448. 19 février"). Where the copyist could not read a sign he
  left a dash and drew the sign in the margin: two on f. 27 ("et dice — Cosimo", "de' — Milanesi"), about six on f. 29
  ("fiorini —", "Ragona —", "Fiorentini — Milanesi", "facto —"). So the copies are an existing decipherment of the
  spelled text and of most word signs, and they are silent exactly on some nomenclator signs.
- The sign shapes of f. 28 look like those of f. 139 on a first look (the double comb, 8, inverted T and V, the dotted
  slash, the long runs of small o); not compared sign by sign.

What it is good for here: a 1448 table built on f. 28 against f. 27 and tested on f. 30 against f. 29 would be fifteen
months later than f. 139, against six and eight years for the tables of Lasry (1452) and Domnina (1454) that give
62% of its signs a value. Word signs for Cosimo, Fiorentini, Venetiani, Milanesi, the Signor Sigismondo and sums of
money are the kind f. 139 lacks. Whether the 1446 and 1448 nomenclators agree is not known: f. 134's gloss signs for
*stantie* and *Fiorentini* are the first test.

Where it belongs: the 1448 letters are lead 1317, not this target. If the 1448 table proves to be this target's key,
one key, one entry applies and the letters join one folder; if not, the table is a neighbour's key used as a start,
and 1317 gets its own target. Brice Dudout offers to build the table with the sign labels of `texts/f134_signs.md`,
learning on f. 28 and keeping f. 30 held out. Not attempted here.

## 14 Nov 2026 (night): PR #625 (Brice Dudout), the 1448 table and its held-out test, checked

Files, filed as `targets/tranchedini1448/dudout/` and since moved to `dudout1448/` (table learnt on BnF ital. 1585 f. 28 against the later copy f. 27; one
held-out measurement on f. 30 against f. 29; the two tests on this target that issue #616 asked for). Checked here:

| claim | filed | re-run here | how |
|---|---|---|---|
| SHA-256 of PREREG, pass A, table, settled f. 28, two scripts, reference, f. 30 text | 8 values | 8 of 8 match | `sha256sum -c HASHES.txt` |
| table from the settled f. 28 text | 65 labels | 65; file byte-identical | `build_table.py` |
| f. 30: signs / runs / signs with a value | 846 / 13 / 655 (77.4%) | same | `measure_f30.py`; own decoder |
| f. 30: character agreement with f. 29 | 0.650 | 0.650 | his script; a second decoder written here gives 0.650 |
| 200 within-class shuffles | mean 0.201, best 0.283, z 10.9 | same; 200 shuffles over all labels (own decoder): best 0.256 | both |
| verdict by his thresholds | partial | partial (0.650 is above 0.283 + 0.30 and below 0.85) | |
| f. 139 with the 1448 values (order-4 model) | coverage 62.1%, -2.209, z 4.3; his rescoring of the table used here: 61.6%, -2.320, z 3.6 | same | `test_1446.py` |
| label types valued by both tables | 34 of 40 the same | same | |

- **Images** (openapi.bnf.fr IIIF, no bot check; views 54, 56, 58): 36 signs of f. 28 (runs R1 to R3, lines 4 to 7) and
  61 signs of f. 30 (run R1, lines 5 and 6) compared with his transcriptions: 35 of 36 and 60 of 61 agree, the two others
  are shapes that the crop does not settle (the gamma sign on f. 28 line 4; the loop-with-dot on f. 30 line 6). The f. 29
  reference words for R1 to R4 match the copy (view 56), dashes included.
- **Order of events:** the hashes match the files; that the table was frozen before f. 30 was looked at, and that the two
  blind passes were blind, is by the contributor's record (one commit, no outside time stamp).
- **What the test shows.** The held-out figure is real and far from chance, and by his own pre-set thresholds it is
  "partial", not "read": 191 of 846 signs of f. 30 have no value because the training slip (about 240 signs) does not
  hold them. Nothing is read anew: ff. 27 and 29 already give the text of both letters (existing decipherment in later
  copies, with dashes for a few word signs).
- **His joining rule, as written, is not met** and is recorded as not met: *stantie* has no witness on ff. 28 or 30, and
  the f. 139 score (-2.209, order-4 model) is below the -2.149 he took as the bar (an order-5 figure; with one model for
  both tables the 1448 values score better than the table used here, -2.209 against -2.320). Two of the three failing
  conditions are therefore about the size of the training slip and about the model, not about the key. The question
  whether 1448 is this target's key is settled with the key sheet of PR #630, in the next section.
- **Signs:** Fiorentini (V with a circle on each top corner) has the same value in 1448 (f. 28 once, f. 30 once). The
  bar-o-bar-o sign, glossed *duca* on f. 134, stands seven times where the copies have *Venetiani* (f. 28 once, f. 30 six times).
- No reading is added by this pull request, so no `reading_review` is recorded for it.

## 14 Nov 2026 (night): PR #630 (Brice Dudout), the key sheet DECODE R5318 "Nicodemus", checked

Files: `r5318/` (two transcriptions of the sheet, the second blind by the contributor's record; the settled key given
against the 1448 shape labels; `compare.py` and its results). This answers the escalation item "cart. 1597 headings not
searched for Nicodemo".

**What could and could not be checked.** The DECODE record page opens without a login (ID 5318,
"Carteggio_Sforzesco_scat._n.1597_18", Milan State Archives, record dates 1450-1555, no names) but its image is
"Authentication required": the sheet was not seen here. Its heading "Nicodemus", the pencil note "Chiave della cifra di
Nicodemo del gennaio ... 1451", that it is a later copy, and every shape on it are **by the contributor's record**. The
SHA-256 he gives for the settled key (04c8ae96...) is of a working file that is not in the pull request; the filed
`key_R5318_by_1448_label.tsv` hashes e78881b96a84..., so the freeze cannot be checked. Cerioni 1970 (the Sforza cipher
keys), which may print this key, is **not checked**, by him or here.

| claim | filed | re-run here | how |
|---|---|---|---|
| 1448 labels with an R5318 sign of the same shape: same value | 54 of 58 | 54 of 58 | `compare.py`, output identical to `results_R5318.json` |
| the same with the labels of his blind pass B | 42 of 49 | 42 of 49 | same |
| f. 28 valued tokens that R5318 decodes as settled | 194 of 222 = 0.874 | same | same |
| 200 within-class shuffles of the R5318 values | mean 0.028, best 0.126, z 31.7 | same | same |
| coverage of f. 28 / f. 139 tokens | 94.6% / 62.1% | same | same |
| the five glossed word signs of f. 134 are on R5318 with the glossed value | stantie, duca, gente d'arme, Toscana, Fiorentini | the shapes he records for these five entries, in both passes, are the shapes of `texts/f134_signs.md` (runs 2, 3, 4, 4, 7: bent F with a foot; bar-o-bar-o; M; o-dot-o; V with a circle on each top corner); pass B saw the circle on one corner only for Fiorentini | files compared; sheet not seen |

**What it gives this target.**
- The reading of the bar-o-bar-o sign as *duca* (5 Nov, from one gloss and the contexts) is confirmed by a key sheet, by
  the contributor's record: R5318 has Duca on that sign and Venetiani on another (o-bar-theta-bar).
- *stantie*, *Fiorentini*, *gente d'arme* and *Toscana* of the f. 134 glosses are nomenclator entries of the same sheet,
  and *compagnie* is spelled with its syllables (le, co, m, pa, g).
- For f. 139 R5318 gives values, not a reading: through the crosswalk of `dudout1448/test_1446.py` it values the same
  62.1% of the 778 transcribed signs as the 1448 table; the 301 signs without a value are shapes that the transcription
  of 4-5 Nov did not match to any table (`@NN` labels), and they have to be matched against the sheet's 180 or so entries
  from the image. No word share is claimed: **f. 139 is decoded in part, not read.**
- No held-out measurement of R5318 exists (his statement, and right: f. 30 was spent on the 1448 table, f. 139 has no
  clear text, f. 28 and the glosses are short and were used to build the crosswalk).

## 14 Nov 2026 (night): is the key of Feb 1448 this key? One key in two states; one entry

Brice Dudout's own pre-set rule in PR #625 says "neighbour's key" (previous section: not met as written). His PR #630,
filed a few hours later, says "one family, one key with small changes". Weighed here:

For one key:
1. 54 of 58 shared shapes carry the same value on a sheet that was not learnt from the 1448 letters (42 of 49 with his
   blind labels), and R5318 decodes 0.874 of the valued tokens of f. 28 against 0.126 for the best shuffle.
2. **R5318 on the held-out f. 30** (`r5318/f30_check.py`, written here; a comparison after the fact, f. 30 being spent):
   with his crosswalk R5318 gives a value to 687 of 846 signs (81.2%) and scores 0.598 against the copy f. 29, 0.630 with
   the bar-o-bar-o sign read *Venetiani*; the table learnt on f. 28, a letter three days older, scores 0.650. Shuffles
   stay under 0.25. A sheet in the 1446 state reads the 1448 letter about as well as a table made from its neighbour.
3. **R5318 holds the signs that f. 30 has and the 1448 table lacks.** Seventeen shapes of f. 30 without a 1448 value
   match an R5318 entry by the written shape descriptions alone (his "New shapes" list against his two passes of the
   sheet): among them *Re de Ragona* (an angle with a circle and a dot; six uses on f. 30, and the copy has "Re de
   Ragona/Raghona" six times in those runs), *Fiorini* (a capital R, where the copy has "docento milia fiorini"), *non*
   (the comb, eight uses), and the syllables pe, me, le, lu, su, pu, ga, ge. With these 17 values R5318 scores 0.698
   (0.729 with *Venetiani*) on 751 valued signs, and the 1448 table 0.778 on 727. The matching was done here from the
   descriptions, with the reference text in view, and not on the image of the sheet: it is an indication, not a test.
4. The other differences he lists (na/bo, bi/ri, sa/cc, te/ti on the A) are inside the shape families that his notes
   call hard to separate in this hand; none is shown to be a change of the key.
5. His joining rule failed on *stantie* having no witness in two letters of 1448 and on a score bar taken from another
   language-model order. Neither measures whether the key is the same; R5318 does hold *stantie*.

Against:
- **One nomenclator sign changed.** Bar-o-bar-o is *Duca* on f. 134 (gloss) and on R5318, and *Venetiani* seven times in
  Feb 1448 where the later copies have the word. The Duke, Filippo Maria Visconti, died in August 1447. R5318's own sign
  for Venetiani has not been looked for on ff. 28 and 30.
- The joining rule was his, written before the test, and it was not met. That stays on record as a failed joining test.

**Decision: the same key, in a state of Nov 1446 (R5318, f. 134, f. 139) and a state of Feb 1448 with at least one
nomenclator sign reassigned.** One key, one entry: the 1448 letters stay in this folder (`dudout1448/`, moved from the
`targets/tranchedini1448/dudout/` he proposed, path references updated, his files otherwise as filed) and get no target
of their own. The change of state is recorded, not smoothed over: a reading of 1448 takes bar-o-bar-o as *Venetiani*, a
reading of 1446 as *Duca*. Lead 1317 stays in `research/leads.json` with its reservation for Brice Dudout (verdict
"partly_read": its letters have later clear copies); its note now points here.

Not decided here: the later tables (Lasry 1452, Domnina 1454; `../tranchedini1452/`) also have *Veneziani* on
bar-o-bar-o, so the 1448 state may simply be theirs. Whether `tranchedini1452` is this same key again has not been
tested (R5318 against Lasry's table sign by sign) and is left to the maintainers.

## 29 Dec 2026: Complete decipherment and reading of f. 139 (DECODE R7908) via R5318 (`f139/`, Kosuke Hatai / `@roiponn`)

Files in `f139/`: `key.tsv` (purely visual shape-based key table transcribed directly from the 1576×2169 embedded scan of `IMG_R5318_I30294_P.pdf`), `transcription.txt` (complete 41-line transcription of R7908, 769 cipher tokens, 0 unknown), `decryption.txt` (unedited deterministic replay from `decode.py`), `decode.py`, `verify.py`, `reading_f139.md` (readable continuous Italian text with `*clear*` markup), `reading_diplomatic.md` (line-by-line diplomatic 15th-c. orthography), `translation_en.md`, `translation_ja.md`, and `README.md`. **No DECODE images, PDFs, or crops are committed.**

- **Why the previous 301 unmatched signs resolved cleanly:**
  1. Direct visual matching against the high-resolution `R5318` scan and `R7905` (f. 134) glosses identified **78 null tokens (`insignificanti`, 10.1% of f. 139)** — chiefly `tri_bar` (`Δ-bar`) and `v_curl_null` (`ʋ`), plus `k_null`, `venus_dots`, `o_bar_hook_null`, `bar_oo_stem_null`, `slash_oo_null`, and `R_dot_null`.
  2. All 1446 nomenclator signs (`Duca`, `Venetiani`, `Fiorentini`, `Cosimo`, `la S.V.`, `Gente d'arme`, `Collegati`, `denaro`, `provisione`, `victoria`, `Re de Ragona`, `Papa`, `Venetia`, `Marchese de Mantua`, `Repubblica`, `Italia`) matched R5318 directly.
  3. Native R5318 polyphones (`b_topbar` = `p/ss`, `div_plus` = `sa/con`, `o_bar_r` = `c/d`, `q_long` = `c/d`) are kept as single unified visual IDs in `key.tsv` and emitted explicitly as `[p/ss]`, `[sa/con]`, `[c/d]` in `decryption.txt` without contextual splitting.
  4. Cross-checking Brice Dudout's `dudout/lead1317/K3_key.tsv` (line 118) confirmed that `ȼ` (`c_bar_pu`, 1st homophone of `pu` on R5318) resolves L02 as Latin *precipue* ("especially").
- **Verification (`python3 f139/verify.py`):**
  - Deterministic replay (`key.tsv × transcription.txt == decryption.txt`): **PASS** (769 cipher tokens, 0 unknown).
  - Exact character-level alignment (`decryption.txt == CIPHER_WORDS`): **PASS** (1,315 non-space characters).
  - **Strict cipher-only word count** (all cleartext excluded): **272 / 280 sure cipher words (97.14%) — PASS** (`>= 95.0%` read bar; theoretical ceiling with 4 physically missing words is 276/280 = 98.57%). Sensitivity lower bound (also excluding 2 unambiguous 1-char scribal typos `L08 uosra`, `L27 scoprisseto`): **270 / 280 (96.43%)**.
  - **Leakage-free within-class shuffle control (200 trials, trained exclusively on the 2,190 chars of f. 139 cleartext)**: true key `-2.7016` vs. shuffled mean `-3.3750` (SD `0.0664`, best `-3.1977`), **`Z = +10.14 σ`**.
  - **Blind visual audit by a second AI session of the contributor** (4 runs, 42 visible signs across L03, L05, L25, L34): **42 / 42 match (100%)**.
  - **Separate full independent audit**: caught and resolved L16 `de[p/ss]`, L19 `ue parera` / `facto`, L32 `lassate passare`, L36 `poi`, L40 `el milanese`, polyphone unification, and shuffle-model leakage; a subsequent 3× zoom pass resolved L02 `precipue`, L07 `po credere`, L19 `pigliare poi`, and L36 `tanta`.

## 30 Dec 2026: Complete R5318 decipherment of f. 30, f. 28, and f. 134 (`f30/`, `f28/`, `f134/`, Kosuke Hatai / `@roiponn`)

Following PR #5000 (which promoted f. 139 to `read`, grade A), the same visual `R5318` key sheet was applied directly to the remaining three documents of `tranchedini1446` — verifying every sign on 2×–3× crops from the Gallica IIIF scans of BnF ital. 1585 (views 54, 56–59) and the native DECODE `R7905` scan. **No DECODE or Gallica images, PDFs, or crops are committed.**

1. **f. 30 (BnF ital. 1585 f. 30, 22 Feb 1448 — `f30/`):**
   - Uses `f30/key_1448.tsv` (identical to `f139/key.tsv` with the single documented 1448 reassignment `bar_o_bar_o = Venetiani`; native R5318 polyphones remain unified).
   - **Coverage**: **846 / 848 signs (99.76%)** valued directly from `R5318` across all 13 runs — resolving **all 191 previously unvalued signs** from Brice Dudout's blind pass (`dudout1448/texts/f30_signs.txt`).
   - **Verification (`python3 f30/verify.py`)**: deterministic byte-for-byte replay PASS; **strict first-branch character agreement vs unmodified `dudout1448/texts/f29_reference.txt` = 0.9368** (up from 0.650 / 0.729; R1=0.9963, R3=1.0000, R2=0.9615, R13=0.9605, R12=0.9508); **200 within-class shuffles mean 0.2004 ± 0.0210 (best 0.2555), `Z = +35.01 σ`**. Strict cipher-only word count: **322 / 324 sure cipher words (99.38%)**.
   - **Resolution of the f. 29 copyist dashes & misreadings**: Direct inspection of f. 29 (views 56–57) and f. 30 (views 58–59) shows that three dashes in `f29_reference.txt` (`fiorini —`, `Ragona —`, `facto —`) are merely line-end dashes or scribal scratch-outs with no missing sign on f. 30, and `Fiorentini, — Milanesi` decodes cleanly as `V_2circ` + `venus_2circ plus v_curl_null cap_I` (`Fiorentini Milano+esi`). Only **two** single-occurrence signs in the entire letter are genuinely unread: `H_2loops` (`φ-φ`, R6 L21 `mandandossi per [?]`) and `L_dot` (`L·`, R8 L25 `finche [?] vivesse`). Both signs appear unlabelled side by side in the spare/reserve row at the foot of `R5318` and were copied identically into the left margin of `f. 29` (the cleartext of f. 30v L9 *"li più dicono che se mandi per lo Re Renato"* strongly suggests `H_2loops` stood for King René of Anjou). R5318 also corrects f. 29's misreading `adrizassi` to **`advisassi`** (R5 L18) and restores gutter-clipped words on f. 29: **`emuli soi grilare`** (R9 L29, replacing `in.. gilare`), **`advisarlo`** (R10 L43), and **`se lassi`** (R11 L45).
2. **f. 28 (BnF ital. 1585 f. 28, 19 Feb 1448 — `f28/`):**
   - Uses the exact same `f30/key_1448.tsv`.
   - **Coverage & verification (`python3 f28/verify.py`)**: **243 / 243 signs (100.00%)** valued across all 8 runs (**97 / 97 sure cipher words = 100.0%**, 0 holes); strict first-branch agreement vs f. 27 copy = **0.9364**; 200 within-class shuffles mean `0.2045 ± 0.0361`, **`Z = +20.26 σ`**.
   - Resolves both f. 27 copyist blanks (`E_bar = dice` in R4 L6; `venus_2circ + plus + cap_I = Milanesi` in R6 L10) and every previously unsettled sign in `f28_signs.txt` (`a la persona`, `habiate`, `facto`, `bel tracto`).
3. **f. 134 (BnF ital. 1583 f. 134 / DECODE R7905, 27 Nov 1446 — `f134/`):**
   - Uses the exact 1446-state `f139/key.tsv`.
   - **Coverage & verification (`python3 f134/verify.py`)**: **39 / 39 undamaged signs (100.0%)** across all 7 runs decode deterministically and agree with the interlinear glosses where these are legible (runs 2, 4, 6 and 7; the glosses of runs 1, 3 and 5 were read differently or not in full in Nov 2026) (**19 / 21 sure cipher words = 90.48%**, with 2 physical edge-damage holes: L4 right-margin tear `[...]ia` and L5 right-margin ink stain after `per Venetiani`).
   - **Key correction**: Run 1 decodes cleanly to **`conte dolce in Toscana`** (Count Dolce dell'Anguillara), correcting earlier notes (`texts/f134_signs.md`, `texts/f134_glosses.md`) that tentatively read the cramped gloss as *"gente d'arme(?)"*.

## Transcription doubts

Every doubtful or damaged sign on f. 139 (R7908) was checked at 3× zoom with no overlay against the native R7908 and R5318 scans:

- `c_bar_pu` (L02, `precipue`) - read: `pu` (`precipue`); checked: image, decode, K3_key.tsv; 3× zoom shows upright stroke crossing open `c` (`ȼ`), matching 1st `pu` homophone on R5318 and f. 35 L2 (`K3_key.tsv` line 118).
- `left_T` (L07, `po credere`) - read: `r` (`credere`); checked: image, decode; 3× zoom shows flat right side (`⊣`), distinct from adjacent `+` (`e`).
- `tri_l_bar ... sq_4` (L09, `{meroeoe} mese`) - read: unresolved hole `{meroeoe}` before sure `mese`; checked: image, decode; 3rd glyph unclear between `cross_loop`/`tall_3_null`/`cur_g`, kept as hole.
- `b_topbar` (L16, `al fauore {de[p/ss]} Duca`) - read: unresolved hole `{de[p/ss]}`; checked: image, decode; 3× zoom clearly shows `б-` (`b_topbar`, not `num_9`), scribal slip for *del* or confusion with `b6_null`, kept as hole.
- `cap_A_po` (L19, `pigliare poi` & L36, `poi Marchese de Mantua`) - read: `po`; checked: image, decode; 3× zoom shows inward-curled legs matching `da poi` (L08) and `tempo` (L20).
- `oo_bar bar_phi_bar dot_slash_dot inv_A_bar` (L28, `{cennuto}`) - read: unresolved hole `{cennuto}`; checked: image, decode; glyphs are visually crisp (`ce-nn-u-to`) but lexical form is uncertain, kept as hole.
- `V_dot` (L36, `tanta`) - read: `ta` (`tanta`); checked: image, decode; 3× zoom shows dotted `V` with no crossbar, not `∀` (`to`).
- `bar_q_bar num_9 o_bar_r plus` (L39, `{mlde} Italia`) - read: unresolved hole `{mlde}`; checked: image, decode; glyphs visually clear (`m-l-[c/d]-e`), likely abbreviated *Milano*, kept as hole.
- `{..}` physical paper holes/tears (L35–36 right/left edge, L36 right hole `prospe{..}`, L37 left edge `{..}`, L39 left edge `{..}a`) - read: 4 physical lacunae, all counted as holes; checked: image, decode.

Additional visual checks at 2×–3× zoom on f. 30, f. 28, and f. 134 (30 Dec 2026):
- f. 30 `H_2loops` (R6 L21, `mandandossi per [?]`) and `L_dot` (R8 L25, `finche [?] vivesse`) - read: kept honestly as `[?]` / `{id:??}`; checked: image, decode, f. 29 margin; both appear unlabelled in R5318's spare pool (bottom reserve row) and unread in f. 29's margin.
- f. 30 slips of the scribe (R2 L10 `bar_oo`; R4 L13; R5 L18; R8 L25; R12 vL15) - read: `cacenda` for `facenda`, `perseuera i[n]`, `rasoneele`, `trictamente` (dropped `s`), `uuesse` (dropped `i`), `conteto` (dropped `n`); checked: image, decode, f. 29 copy; kept as written in `f30/transcription.txt`; the copy gives the words.
- f. 28 slips of the scribe (R2 L4 `tri_r`; R3 L5; R4 L7 `phi_h`; R6 L9) - read: `di` for `e` in `disse`, `seentiriano`, `hli` for `gli`, `ma[i]`; checked: image, decode, f. 27 copy; kept as written in `f28/transcription.txt`; the copy gives the words.
- f. 134 edge damage (L4 right tear; L5 right ink stain `HOLE_STAIN` after `per Venetiani`) - read: `[la u-]` and `{...}`, both counted as holes; checked: image, decode; the 39 undamaged signs verified by the contributor at 3x zoom against R5318.

The image checks of 30 Dec are by the contributor's record; the review did not compare the scans.

## 29 Dec 2026: review of PR #5178 and write-up

- Counts run again from the scripts: f. 134 19/21 (90.5%), f. 139 272/280 (97.1%), f. 28 97/97, f. 30 322/324 (99.4%); 710/722 (98.3%). Without
  the words with a spoilt spelling: f. 139 267/280 (i[n], co[n]drieto, uos[t]ra, scoprisseto, abuiare), f. 28 93/97, f. 30 about 97%.
- **f. 134 is under 95%.** It is read only by the rule for texts under 40 cipher words with at most two holes (`floor_used`); both holes are paper damage.
  Of its glosses only those of runs 2, 4, 6 and 7 clearly agree with the key. `f134/verify.py` prints 7 of 7 because it holds the decoded text as the gloss for
  runs 1, 3 and 5; these need a new look at the image.
- **What is new on ff. 28 and 30.** The later copies ff. 27 and 29 already gave almost the whole text. New on f. 30: `advisassi` (copy `adrizassi`), `soi grilare`,
  `advisarlo`, `se lassi` (cut off at the gutter of the copy). On f. 28 the copy has both `dice` and `Milanesi`, each with a dash beside it: the key sheet
  shows that the dashes hide no word. So these two are not new words, although the sections above call them blanks filled.
- The transcriptions of ff. 28 and 30 were cross-checked against the copies, so the agreement of 0.94 is not a blind test. Nobody from the review compared the scans of
  ff. 28, 30 and 134, or the key sheet. No person has checked the readings.
- Lead 1317 was reserved for Brice Dudout, who agreed on 29 Dec 2026 that the letters of 1448 go in as Kosuke Hatai's reading.

## Remaining gaps

- f. 139: **read (272/280 sure cipher words = 97.14%, grade A)**; 4 physically missing words (paper holes/tears on L35–39) and 4 unresolved scribal/abbreviated words (`L09 meroeoe`, `L16 de[p/ss]`, `L28 cennuto`, `L39 mlde`) remain open - blocker: illegible
- f. 30: **read (322/324 sure cipher words = 99.38%, 846/848 signs valued)**; 2 single-use signs (`H_2loops`, `L_dot`) come from the unlabelled reserve pool at the foot of R5318 and were also left blank by the f. 29 copyist - blocker: open-codes
- f. 28: **read (97/97 sure cipher words = 100.0%, 243/243 signs valued)**; zero remaining gaps.
- f. 134: **read (19/21 sure cipher words = 90.48%, 39/39 undamaged signs = 100.0%; 4 of 7 glosses agree, 3 are unclear)**; only the right-margin physical tear (`[...]ia`, L4) and ink stain after `per Venetiani` (L5) remain illegible - blocker: illegible
- A held-out measurement of R5318 on other lead 1317 letters outside this folder (ital. 1584 f. 353; ital. 1585 ff. 35, 71): remains open in `dudout/lead1317/` - blocker: workable
- R5318 itself: seen by Brice Dudout and Kosuke Hatai with a DECODE login, not by the maintainers; Cerioni 1970 not checked for a printed copy of the key - blocker: workable
- Whether `tranchedini1452` (Lasry's table, 1452) is this key in its later state: not tested - blocker: workable
- f. 145 (R7909, Duke's slip, key R5323): not read; belongs to visconti1446 - blocker: workable (Gallica ital. 1597 canvas 160 holds a 19th-c. copy)

## Escalation

- [x] siblings: the five records of the lead identified; f. 145 moved to visconti1446; f. 135 and f. 147 are clear; f. 133/132/126/162 not on the lead's records
- [x] clear-pages: f. 147 read at the top (dinaro, stantie, Montevarchi: the topic, no wording to match); f. 135 clear news, not matched
- [x] known-keys: Domnina's key and Lasry's table applied to f. 139 (table_test.py, corrected: z 3.9 with the no-space model); cart. 1597 searched on 14 Nov 2026 by Brice Dudout (PR #630): the key sheet DECODE R5318, headed "Nicodemus", is this key by the contributor's record (image behind a DECODE login, not seen here); it values 62.1% of the f. 139 signs as transcribed
- [x] print: web search; no edition found
- [x] key-rebuild: attempted; solvers fail held-out controls (solver.py, solver2.py, heldout.py); content words are nomenclator signs (cribs.py)
- [x] siblings and clear-pages, 14 Nov 2026 (issue #616, PR #625, Brice Dudout): the same envoy's letters of 19 and 22 Feb 1448 (BnF ital. 1585 ff. 28, 30; lead 1317) have later clear copies beside them (ff. 27, 29) with a few word signs left blank; table built on f. 28, held-out f. 30 at 0.650 (partial by his thresholds); the table does not read f. 139 (joining rule not met)
- [x] retry, completed 29–30 Dec 2026: all four documents in `tranchedini1446` (`f139/`, `f30/`, `f28/`, `f134/`) transcribed, verified, and read directly from `R5318` (710/722 sure cipher words = 98.34%). Separate held-out testing on the remaining lead 1317 letters (`ital. 1584 f. 353`, `ital. 1585 ff. 35, 71`) stays open in `dudout/lead1317/`.
- [x] DECODE queue (12 Dec 2026, review of issue #616): `decode_updates/queue.json` entry `tranchedini1446` for R7905 (f. 134) and R7908 (f. 139), key R5318, with the sibling records; since 29 Dec 2026 both proposed Decrypted with their readings, on hold until the contributor agrees; not sent.
- [x] retry (5 Nov): f. 134 transcribed (duca, Fiorentini, compagnie), f. 139 relabelled with them and l (z 4.0, 62% of signs valued); 301 signs open

## For visconti1446 (not edited there)

f. 145 (1 Dec 1446) is DECODE R7909 (mount (59.), pencil 145), not "not on DECODE"; copy this into `../visconti1446/NOTES.md` and its `peer/slips.tsv` row when that target is next worked.
