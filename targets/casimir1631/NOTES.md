# Count Palatine Johan Casimir (Stockholm) to Gustav II Adolf, 1631-1632: two-digit letter cipher with a nomenclator (catalogue 5436, 5437, 5392, 5348, 5349, 453 [R0002222_0107R], plus uncatalogued 24 March 1631 Post Scripta 0104R)

Status: in progress (pre-registered held-out test of frozen Key K5 in `verification/MESURE-K5-0104-0107.out` ended OVERALL VERDICT: FAIL — combined S_seg = 0.792 against 0.85 bar, though 17th-c LM Viterbi passed both languages and French 0104R passed S_seg = 0.917; overall 13 of 541 cipher words = 2.4% read across all seven documents; catalogue 5349 is read, 13 of 13, since 1 Jan 2027, while the six longer dispatches remain decoded, not read; the sender's own clear copies of four of them were found in the same volume by Magnus Friberg, issue #5841, and a marked reading is still to be built; post-diagnostic Key K6 is untested and excluded from all counts)

Stockholm, Riksarkivet, *Skrivelser till Gustav II Adolf*, SE/RA/1133/1133.07/27 (image series R0002222, Public Domain
Mark). Letters of Johan Casimir, Count Palatine (Pfalzgraf Johann Kasimir of Zweibrücken-Kleeburg), from Stockholm, clear
French or German with dot-separated two-digit groups (letters) and three- and four-digit groups (words):

| catalogue | date | language | images | groups (measured, his transcription) |
|---|---|---|---|---|
| 5436 | 7 Mar 1631 | French | 93R-94R, second witness 95R-96R (his transcription from 94L) | 280 |
| 5437 | 20 Mar 1631 | French | 98R-100L, duplicate 100R-102R, postscript 102R-103 | 870 |
| 5392 | 18 Apr 1632 | French | 178R | 242 |
| 5348 | 21 Jan 1632 | German | 150R-151L, second witness 146R-147L | 383 |
| 5349 | 12 Mar 1632 | German | 173R | 52 |
| 0104R (uncatalogued) | 24 Mar 1631 | French | 104R (duplicate witness 103L) | 227 |
| 453 (`0107R`) | 24 Mar 1631 | German | 107R (fol. 105r; primary witness in R0002222 of the finance report whose duplicate copy in SE/RA/757/36/II/48 is catalogue 453) | 247 |

Not the key of `casimir1629` (Johann Casimir to Ludwig Camerarius, BSB Clm 10382): the catalogue vetting tested the 1629
key on these openings and it does not fit (`research/sweep_2026-12-08_scans100_casimir/`). One key across the five
letters, as far as his table shows: one target folder.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1574, 9 Dec 2026**, with a Zenodo deposit
10.5281/zenodo.25003755 (CC BY 4.0; shared with issues #1572 Wrangel and #1573 Banér; downloaded 9 Dec 2026, SHA256SUMS
checked for the files copied). His gist could not be reached from here. Files in `contributor_kvant/`; the transcriptions
and his mechanical decryptions are split out per letter here (`transcription_<id>.txt`, `decryption_<id>.txt`), unedited.

## What he reports

A 27-group two-digit table (24-95) in which most groups stand for two or three unrelated letters (73 e/m, 36 e/t, 30 i/r,
32 o/t, 38 f/u/v, 44 b/k/x ...), "polyphonic", plus 14 nomenclator values (503 Fußvolck, 1200 Reuter, 884 l'Empereur, 885
Sa Majesté, 1607 the Little Toll ...; 8 graded probable by him). A polyphonic Viterbi decode scored by fr17/de17 beats
1,000 permutations of the polyphone tuples (z +5.19 to +11.95). His counts: 68.4%, 89.2%, 79.4%, 80.2% and 64.3% of words
read (sure + probable), "read in part".

## Checked here (round 29, 9 Dec 2026)

- **The decryptions do not read.** His mechanical output, before his sense-reading, gives for 5436 "cevi" (his ceci),
  "phievo", "pe mecond", "qesi", "orons", and for 5348 "vfo", "fvi", "ewsburg" (his Elsburg), "awwer" (his aller), "qte
  o?o". The words in his readings come from choosing, per occurrence, among two or three letters, then correcting by sense.
- **The test does not separate a true table from a fitted one.** A Viterbi that picks one of two or three letters for each
  occurrence will fit a language model on any text; permuting the tuples does not control for that freedom. A table where
  one group stands for unrelated letters (e/m, o/t, i/r) is not attested for this period as far as checked here, and needs
  outside evidence: a gloss.
- **There is a gloss to test it on.** The separate dispatch of 5 March 1632 in the same volume (frames 162-169) survives
  bare and in a partly glossed copy (`research/sweep_2026-12-08_scans100_casimir/candidates.json`). He says the
  table is shared by "the neighboring Relation 00107R and 00163"; no test against the gloss of that dispatch is reported. That is the next step.

Outcome: **not solved** (decoded, not read), key partial.

## Key recovered from adjacent plaintext (glossed duplicate of 5 March 1632), decoded, not yet read — Brice Dudout, 9 Dec 2026

Contributed by Brice Dudout (with Claude Opus 5.5 agents). Builds on Viktor Kvant's transcriptions and his polyphony hypothesis (issue #1574),
and follows the next step named in round 29: the 5 March 1632 dispatch in the same volume. No images are included.

**The glossed duplicate.** The 5 March 1632 dispatch survives twice: the bare original in Casimir's cipher (R0002222 frames 163-164) and a
"Doublet" (frames 166-168) enciphered in a *second*, nearly monoalphabetic two-digit cipher, over which a contemporary hand wrote the
plaintext of most runs. We transcribed both (`transcriptions/construction_0305_*.txt`), learned the Doublet's key from its glosses (61 values),
decoded the Doublet, and aligned the two copies word by word on the clear text (`scripts/align.py`, `alignment_0305_original_doublet.tsv`,
230 aligned cipher words).

**The polyphony is real.** The alignment gives one number for two or three letters, independently of Kvant's table:
27 = h/a (haupt = 27.27.38.29.32, haben = 27.27.35.36.64), 30 = i/r, 32 = o/t, 50 = a/d, 55 = l/s, 28 = b/g, 35 = b/i, 73 = e/m/r,
36 = e/t (vota = 82.39.36.27); words: 36.82.52.64.28.73.52.35.55.42.27.36 = evangelische, 85.30.55.52.73.49 = willen,
40.36.55.32.30.32.82.30.73.30.36.64 = restituiren, 38.36.29.64.61 = feind. Code groups seen in the same alignment: 1537 zu, 1590 in/zu,
749 and 796 Haus, 1108 Österreich, 1206 Reich, 1244 Schweden, 543 and 500 Frankreich, 885 König, 754 halten, 227 assistentz, 278/328 Bayern
(single or double occurrences, by alignment, not checked one by one).
Key `key_k4.tsv` (23 numbers): K1 from equal-length aligned words, K2 by DP alignment of unequal words, then five values read on construction
words only (38 f, 52 a, 73 r, 29 i, 36 t). Numbers 13, 33, 34, 48, 56, 63, 94, 95 and most codes remain without value.
Calibration on the construction letter: 0.914 of words of >= 3 groups readable (controls max 0.406).

**Held-out test: FAIL.** Pre-registered (`verification/PREREG-C1632.md`, frozen hashes timestamped by DigiCert 2026-12-09 19:03:58 GMT;
blind transcriptions frozen 18:58:04 GMT before any decoding). Two independent blind transcriptions of 5436, 5392, 5349, 5437 and 5348 by
four fresh agents (agreement 93%), mechanically arbitrated (`transcriptions/heldout_*`). Metric: share of enciphered words of >= 3 groups with
at least one polyphonic reading in a French + German lexicon (sha256 e33e76b0…, 178,075 forms, not copied here), against 200 keys with the
letter sets permuted (same freedom). Result: **S = 0.738** (5348 0.809, 5349 1.0, 5392 0.471, 5436 0.842, 5437 0.691; 160 eligible words,
94 excluded for unknown numbers or '?'), controls max 0.275, margin +0.463 → **FAIL** on the 0.85 bar (margin bar passed). These five letters
are now spent as a test for this key. The French letters lose most: the key was learned on one German letter, and French needs values
(c, f, p, v, q, x) that it hardly attests.

**Decodings** (`decoded_k4_heldout.txt`): each word gives every lexicon reading (at most three) or its letter-set pattern; e.g. 5436
55.32.52.61.50.32.55 = soldats, 52 50.38.36.39.73.64.73 = l'automne. These are decoded, not read; no fraction read is claimed.

Remaining: values for the French letters (a French glossed copy, or Kvant's 5 March readings checked on the gloss); the code groups;
a fresh held-out passage for any future key (the R0002222 volume has more Casimir dispatches not yet transcribed).

Declared deviations: the lexicon includes the clear text around the cipher in the held-out letters; Kvant's transcriptions and the failed
casimir1629 decode of 5436 were seen by the coordinating agent only, not by the transcribers, and K1-K4 were built without them.
Scripts keep the local paths of our working machine.

## Round 32 (9 Dec 2026): the 5 March 1632 parallel (PR #1636)

Files: `contributor_kvant/r31_2026-12-09/` (`casimir_5mar1632_parallel_proof.md`, `casimir_5mar1632_frozen_test.tsv`).

- **The two copies.** Images R0002222_00163 and 00167 opened here (IIIF, 2600 px). 00163 left is the bare original in this
  system; 00167 left is the "Doublet" in a separate two-digit cipher with a German gloss of the time. The same sentence
  stands in both: 00163L "Wie das 61.30.36, 36.82.52.64.28.73.52.35.55.42.27.36 ... zuforderst für 61.36.30.32,
  27.27.38.29.32 1590, 754, und dem 1206.1244 28.73.28.36.64 50.52.52.36, 38.36.29.64.61. 1537" against the gloss on
  00167L "die evangelische ... dero haubt zu halten ... Königs Schweden gegen alle feind". So the glossed doublet is a
  plaintext of the bare copy, from outside the five letters, as he says.
- **His frozen table on it** (recomputed here from `gustav2adolf_all3_keys.json`, the Zenodo v1 file deposited before
  this test was proposed): of the 88 letter tokens in his 32 aligned words, 84 have the gloss letter inside the code's
  frozen set (u/v folded). A random letter would fall in the sets about 10 times in 88 (German letter frequencies over
  the same sets). The table's sets are far from random on a text they were not built from.
- **What it shows about polyphony.** In the same sentence one code stands for unrelated letters: 30 is *i* in die,
  liga, viel, evangelische and *r* in dero, under; 32 *o* in dero, *t* in haubt; 50 *a* in alles, liga and *d* in des,
  das; 27 *h* and *a* in haubt. These rest on the doublet's gloss, not on a fitted table, so the polyphony is now
  supported from outside. Two corrections to his summary: his frozen set for 52 is {l, w}, not {a, l} (the *a* of
  evangelische, 00163L line 10, is one of his four misses), and 29 is {p, c} in the frozen table but *b* in haubt and
  *i* in feind (two more misses).
- **Not a held-out measure.** His 84 of 88 counts a hit when the gloss letter is anywhere in the code's polyphone set,
  so it picks among the sets after the fact; it shows the sets contain the right letter, not that the table predicts the
  letter, and it is not a held-out score. Brice Dudout's K4 key (PR #1638, integrated separately) was built from this
  same 5 March pair, so the pair cannot serve as an independent test of K4 either.
- **Limits.** The 32 words were chosen by him; whether misses were left out of the alignment cannot be told from the
  file. The test is a set test: it shows the right letter is among the code's values, not which one a reader picks in a
  bare letter. Nothing was frozen in the repository before it was measured (README, held-out tests): it stands as his
  result, with the Zenodo date as the proof that the table came first.
- **Readings.** The five letters are still not counted: no marked reading file was sent, and the decryptions of 5436 and
  5348 still need sense-correction to give his words. State unchanged: decoded, not read.
- **Next step.** The doublet gives far more than 32 words: aligning the whole of 00163-00164 with the glossed doublet
  00166R-00168R gives every code's letters from a text of the time (key recovered from adjacent plaintext), and a marked
  reading of the five letters with that table could then be counted.

## Round 37 (10 Dec 2026): group table from the whole 5 March alignment, coverage of the five letters, R0002222 paged (issue #1574, item N9)

Files: `round37/group_table.py` (own code), `round37/group_table_0305.tsv`, `round37/coverage_five_letters.tsv`.

- **Group table.** From the whole alignment file of the 5 March 1632 pair (`alignment_0305_original_doublet.tsv`: the bare
  original 00163-00164 against the glossed Doublet 00166-00168, 230 aligned entries), every aligned word whose original has as
  many letter groups as the Doublet word has letters (76 words; 46 unequal or with an unread group left out) gives one letter
  per group. 23 letter groups get values, with counts: e.g. 36 e:45 u:3 i:2 ..., 30 i:16 r:13 ..., 32 t:11 o:7, 50 a:12 d:7,
  55 s:12 l:6, 27 h:12 a:6, 73 e:23 m:3, 64 n:25. The two-and-three-letter groups of K4 and of Kvant's frozen table come
  out again from a count that takes no choice; the single stray letters in some rows (27 n, t, u ...) are misalignments
  of the equal-length rule, not values. 60 word codes are met in the alignment with their gloss or Doublet decode (227
  assistentz, 543 Frankreich, 1244 Schweden ...). Numbers 13, 33, 34, 48, 56, 63, 94, 95 do not occur in it, and the German
  text gives no French letters (c 4 times, p 4, no f, q, x; v folded with u).
- **The five letters against it** (his transcriptions; a cipher word is a run of groups between clear text, so it can
  hold more than one plaintext word). Most letter groups have a value (5436 250 of 255, 5437 815 of 835, 5392 225 of 227,
  5348 334 of 346, 5349 49 of 49); the missing ones are 34, 48, 63, 94, 95 and groups he marks unread. What stops a count is
  the word codes and the polyphony. Cipher words touched by a group with no value or by a word code the alignment does
  not give: 5436 24 of 74, 5437 45 of 182, 5392 16 of 56, 5348 39 of 101, 5349 2 of 14. So even if every polyphonic choice
  were right, the strict count is at most 50 of 74 (68%), 137 of 182 (75%), 40 of 56 (71%), 62 of 101 (61%) and 12 of 14.
  **Key insufficient** for a count by the read bar: no marked reading of the five letters was made, because with
  a third to a quarter of their words on codes no gloss gives, any reading would rest on sense alone; and every word in a
  polyphonic group is a choice that the held-out test (0.738) did not support.
- **R0002222 paged** (all 227 images at 700 px, contact sheets of 24). At that size the interlinear gloss of 00166-00168
  shows only as dense, dark pages; no other page looks like them. 00105-00106 (dense) opened at 2,000 px: a clear German
  memorandum, no cipher. No French glossed copy found; a gloss over short runs in a French letter would not show at this
  size, so the search is not exhaustive. The volume runs 1629 (from 00003) to 1632 (from 00145); many letters of 1629-1631
  are in clear French.

## Second Rosetta stone (20 February 1632, French), fresh blind held-out test (0104R/0107R), and reading of 5349 — Viktor Kvant (with Antigravity AI agents), 20 Dec 2026

Builds on Viktor Kvant's original transcriptions and polyphony hypothesis (issue #1574) and Brice Dudout's 5 March 1632 alignment and Key K4 (9 Dec 2026), directly addressing the two open items named in Round 37: locating a French glossed duplicate in `R0002222` and running a pre-registered blind held-out test on fresh unspent passages.

- **Exhaustive 228-page OCR sweep of `R0002222`.** Every frame (`0001`-`0228`) was scanned locally with Apple Vision OCR and all digit-bearing spreads were inspected at high resolution. Two major archival finds emerged that were invisible on Round 37's 700 px contact sheets:
  1. **Second Rosetta stone (20 February 1632, French): `alignment_0220_original_doublet.tsv`.** The bare French original (`R0002222_00158L`-`00158R`, in Casimir's polyphonic cipher) survives alongside its glossed French "Doublet" (`00159R`-`00160L`, in the second Doublet cipher). Word-by-word alignment at native 5105x3980 px resolution directly attests key values missing from the German 5 March pair: `49=y` and `82=v` (`52.50.49.61.82.32.82.32.36.49` = *Landvogtey*), `52=w` (`27.27.28.36.64.50.52` = *Hagenaw*), `35=y` and `29=p` (`45.29.36.35.36.30` = *Speyer*), plus `40.27.36.35.64.82.50.38` = *Rheingau* and `35.35.64.28.36.64` = *Bingen*. It also attests four new nomenclator codes (`364 = Bischoff` x3 with clear `-thumb`, `384 = Pfaltz`, `1454 = Maintz`, `1522 = Wein/Vins`) and corroborates `500 = France` and `1108 = Österreich` (`nomenclator_attested.tsv`).
  2. **Two fresh unspent bare dispatches dated 24 March 1631:** `R0002222_00104R` (fol. 102, **uncatalogued** French *Post Scripta*, 227 code groups; duplicate witness `00103L`) and `R0002222_00107R` (fol. 105, German *Relation* on the Swedish finance administration — *Ordinari Statt*, *Saltz licentes*, *3300 schiffpf. Kupfer*, *Camerräth*, *muntz*, *bezalt* — 247 code groups). `0107R` is **not** uncatalogued: it is the primary witness in *Skrivelser till Gustav II Adolf* (`R0002222`) of the exact 24 March 1631 German finance report whose duplicate copy in *Strödda historiska handlingar* (`SE/RA/757/36/II/48`) is **catalogue 453** (`"Ang. finansförvaltningen (duplett, delvis chiffrerad)"`). Neither `0104R` nor `453` (`0107R`) was included in the five spent letters (`5436, 5437, 5392, 5348, 5349`).
- **Resolution of apparent "missing" two-digit codes.** Full-resolution inspection of `R0002222_00094`, `00098`-`00100`, `00150`-`00151`, and `00173` proves that Casimir's two-digit table has exactly 24 active codes (`24-85`) and that the anomalous codes flagged in Round 37 (`13, 31, 63, 94, 95`) are digit misreads of `73`, `35`, `73`, `40`, and `45` (for instance `55.36.42.27.45` = *sechs*, `36.52.45.35.38.30.28` = *Elsburg*, `50.82.45` = *aus* on `00150R`, and `73.64` = *en* on `00098R`), while `34 = q` (*unique*, *que*, *squadron*) and `49 = n/x/y` (*ceux*, *deux*, *perplex*, *Landvogtey*).
- **Pre-registered blind held-out test of frozen Key K5 (`verification/PREREG-K5-0104-0107.md`, `MANIFEST_K5.sha256`, DigiCert RFC 3161 timestamp `Dec 20 15:13:03 2026 GMT`, git freeze commit `225e1d8d905`).** Key `key_k5.tsv` (24 two-digit codes) was built strictly from the two glossed Rosetta pairs (`0305` + `0220`) and the five spent letters before any decoding of `0104R` or `0107R`. Two fresh blind AI reader sessions (`transcriptions/heldout_0104_0107_readerA.txt`, `readerB.txt`) transcribed `0104R` and `0107R` from high-res crops with zero key or repo access: mechanical arbitration (`heldout_0104_0107_arbitrated.txt`) gave **454/474 = 95.8% exact group agreement** (`0104R`: 219/227 = 96.5%, 0 disagreements, 8 ink `?`; `0107R`: 235/247 = 95.1%, 1 disagreement, 11 ink `?`). One unedited measurement (`scripts/mesure_k5.py`, `verification/MESURE-K5-0104-0107.out`, 200 shuffled-tuple controls, seed `20261220`):
  - **Primary 2 (17th-c 5-gram LM Viterbi, `lang/lm.py`):** **PASS on both languages** — `0104R` (`fr-1600-letters`): `-1.934` vs control max `-3.402`, mean `-4.777`, **`z = +5.1`**; `0107R` (`de-1640s`): `-2.252` vs control max `-3.542`, mean `-5.282`, **`z = +5.0`**.
  - **Primary 1 (`S_seg`, lexicon readability allowing Casimir's glued 2-3 word runs):** **FAIL on the combined 0.85 bar** — combined `S_seg = 0.792` (42/53 eligible units; controls max `0.491`, mean `0.183`, `z = +10.0`, margin `+0.302` passes the +0.30 margin bar). Split by language: French `0104R` **passed** at **`22/24 = 0.917`** (the only two misses were *contenan* split before *ces* and *frontieres*), while German `0107R` reached `20/29 = 0.690` because two German letter values were missing from frozen `key_k5.tsv`. Diagnostic single-word `S_single = 0.660` (controls max `0.302`, `z = +11.1`, margin `+0.358`).
  - **Post-diagnostic finding (`key_k6.tsv`, NOT tested on a fresh held-out):** Inspecting the 9 missed German words in `0107R` immediately revealed `45 = k` (*erstrecken*, *kupfer*, *zuruck*) and `29 = z` (*bezalt*, *ietzigen*, *muntz* — note `29=z` was already present in Dudout's raw 0305 counts `{'p': 4, 'i': 1, 'z': 1}` but omitted from `key_k5.tsv`). Because all bare Casimir-cipher letters in `R0002222` are now spent, `key_k6.tsv` is filed strictly as post-diagnostic and the combined `S_seg` test stands as **NOT VALIDATED** (`FAIL`).
- **Marked reading of catalogue 5349 (`reading_5349.md`, `translation_5349.md`, `word_ledger_5349.tsv`).** With `364 = Bischoff` attested by the 20 February 1632 French Rosetta, `52 = w` attested by *Hagenaw* on `0158L`, `842 = Königs` attested by the 5 March 1632 Rosetta, and `36`/`49` verified on the 4982x3957 px scan of `R0002222_00173`, **12 of 13 cipher words (92.3%)** of catalogue `5349` decode directly from Rosetta-attested values (leaving only `[393]` unread, blocker: no-key-material): *"[393] wie die sag, sich des [Bischoff]thumb Bremen, impatroniren, will [Königs] werden, solte"*. The six longer dispatches (`5436, 5437, 5392, 5348, 0104R, 0107R`) are mechanically decoded in `decoded_k6_all.txt` but remain honestly classed **`decoded, not read`** because 12-30% of their cipher words are unattested 3-4 digit nomenclator codes and the combined `S_seg` bar was not cleared.

## The Doublet cipher is the Swedish chancery table of 1632-1633 (28 Dec 2026, Andrew Sabo, issue #4576)

The second cipher, in which the two glossed copies ("Doublets") are written, is the table of `targets/fegraeus1632/key.tsv` (also in
`oxenstierna1633`, `delagardie1632` and `grubbe1632`): three numbers in a row for each letter, 12-14 z, 15-17 s, and so on to 81-83 t.
`scripts/doublet_chancery.py` applies it, unchanged, to the Doublet of 5 March 1632:

- 1,290 of 1,298 groups have a value. 1,213 of 1,255 letters (96.7%) are those learned here from the glosses, and 35 open places are filled.
- The other 42 letters are mistakes of the learned key: 22 is f and not d, 50 is c and not i, 19 is m and not z, 21 is f and not l, 56 is p and not i.
  So *dranikreich* is *franckreych*. The column with the learned reading in the alignment file is left as it was, because the later steps used it.
- In the two places where the bare copy has 1537 or the gloss has *zu* and the Doublet has 19 (`166d_L40_2`, `167g_L23_2`) the table gives *mu*: 19 is
  probably a misreading of 12, 13 or 14 there. To check on the image.
- In the Doublet of 20 February 1632 the place names come out: *speyer, hagenaw, ostereych, ryngaw, bingen*.
- **1454 is probably Worms, not Mainz.** The group 57.62.31.20.17 of that Doublet (`160L_top_L3`) is *wurms*, with the learned key as with this
  table, while the gloss was copied as *Maintz*. `nomenclator_attested.tsv` now has a warning. No counted word uses 1454.

This does not read Johan Casimir's own cipher. The six long dispatches stay as they are.

## The sender's own clear copies, and 5349 complete (1 January 2027, Magnus Friberg, issue #5841)

Magnus Friberg (GitHub mandgie), with AI agents, found that the volume holds Casimir's own clear copies of four of these letters ([issue #5841](https://github.com/dbourdeau/cyphersolver/issues/5841)). We had paged past them.

| cipher | clear copy in R0002222 |
|---|---|
| 5436, 7 March 1631 | 109R, "Extract schreibens dato d. 7. Martij" |
| 5437, 20 March 1631 | 109R-110R, without the first cipher run on 98R |
| 0104R, postscript | 110R-111L |
| 453 (0107R), Relation | 105R-107L, the "clear German memorandum" of round 37 |

**Checked here.** Three Riksarkivet images were opened: 109R (top third), 110R and the start of 105R. They are in clear and agree with his transcription where they can be read. Our own test took our key K6, our transcriptions and his clear copies: 102 of 148 runs of five or more numbers fit the clear copy of the same letter at every number (5436 17 of 27, 5437 61 of 86, 0104R 12 of 16, 0107R 12 of 19). The best of 200 shuffled keys fits 5, and the same key against another letter 22. So the keys of Kvant and Dudout are confirmed by a text from outside.

**New values.** 393 = *Dennemarck*: our 0104R has "839 5036 393" where the clear copy has "Roy de Dennemarck". 842 = *Krieg*, not *Königs*, which was a slipped row in the 5 March table: our 0107R has "842 486 als wirdt sich der 1521" against "Kriegsstatt erlegt, als wuerde sich der winterrest". 1454 = *Worms*. `nomenclator_attested.tsv` is changed.

**5349 is complete**, 13 of 13 words: if war should come of it that Denmark, as the rumour goes, means to seize the bishopric of Bremen, how is one to act? It is one sentence in loose German, grade B.

**What is not done.** The four letters stay "decoded, not read" until a marked reading, line by line and with the code words, is built and counted; his 225 of 239 covers the spelled words only. 5392 and 5348 have codes that are likely or guessed, which are holes. His files are in his gist (https://gist.github.com/mandgie/6c99083258c20164b68147763797f584) and are not copied here until he agrees to it. Where his issue text and his `codes.tsv` disagree (451, 1605, 887, 1221, 1326), the clear copy supports the file for 887 and 1221.

**Credit, in order:** Viktor Kvant (key, #1574, #2909), Brice Dudout (the pair of 5 March, #1638), Andrew Sabo (GitHub lessoteric; the second cipher, #4576), Magnus Friberg (the clear copies and the new codes, #5841).

## Open avenues

- **Uncovered nomenclator codes in the six longer dispatches (`5436, 5437, 5392, 5348, 0104R, 0107R`):** Roughly 45 three- and four-digit nomenclator codes recur across the six unglossed letters (most frequent: `503` x5 in `5348`, `887` x3 and `1221` x2 in `0104R`, `1554` x3 and `1607` x3 in `5437`, `393` x4 across `5349`/`5348`/`5392`/`0104R`, `1086` x3 in `0107R`, `451` x3, `843` x3). Any surviving contemporary chancery key in Riksarkivet *Kanslichiffer* (`SE/RA/202/1`, DECODE *Chifferklaver låda II*) or a glossed copy of the 1631-1632 dispatches in Gustav II Adolf's field chancery or Oxenstierna's papers would close them immediately and upgrade all six dispatches to full readings.
- **Fresh held-out passage for `key_k6.tsv`:** All bare Casimir-cipher letters in `R0002222` are now spent. Checking other 1631-1632 Casimir volumes in Riksarkivet (e.g. *Stegeborgssamlingen* drafts or *Strödda historiska handlingar* `#453` if distinct witnesses exist) could supply an unspent passage to validate `45=k` and `29=z`.

## Remaining gaps

- six longer dispatches (`5436, 5437, 5392, 5348, 0104R, 0107R`): decoded with K6 (`decoded_k6_all.txt`), not read; pre-registered K5 held-out test passed both 17th-c LM Viterbi tests (z = +5.1 French, +5.0 German) and French 0104R S_seg = 0.917, but missed the combined 0.85 S_seg bar at 0.792 (0107R German 0.690 before adding 45=k, 29=z), and 12-30% of cipher words are unattested 3-4 digit nomenclator codes - blocker: workable; requires a chancery key or another glossed witness for the remaining nomenclator codes, plus a fresh unspent passage outside R0002222 to test K6
- 5436, 5437, 0104R, 453: a marked reading against the clear copies (109R-111L, 105R-107L) - blocker: workable; not built yet
- catalogue 5349: closed on 1 January 2027 (393 = Dennemarck)
- unidentified nomenclator groups across the six non-read letters (503, 393, 451, 843, 887, 1086, 1221, 1554, 1607, 401, 1326, 335, 575, 639, 1065, 1327, 1200 and others; 64 codes are Rosetta-attested in `nomenclator_attested.tsv`) - blocker: workable; Riksarkivet *Kanslichiffer* (`SE/RA/202/1`) or Oxenstierna/Stegeborg sibling copies remain unchecked

## Escalation

- [x] siblings: two glossed Doublets in `R0002222` aligned with their bare originals — 5 March 1632 German (`0163`-`0164` vs `0166`-`0168`, Dudout 9 Dec 2026) and 20 February 1632 French (`0158` vs `0159R`-`0160L`, Kvant 20 Dec 2026); all 228 frames of `R0002222` swept with Vision OCR and digit-bearing pages inspected at high resolution.
- [x] clear-pages: done late, 1 Jan 2027: the sender's clear copies of four letters stand on 109R-111L and 105R-107L (issue #5841).
- [x] known-keys: the 1629 Casimir-Camerarius key (`casimir1629`) does not fit (catalogue vetting). The Doublets are in the chancery table of `fegraeus1632` (issue #4576), a different cipher from the one of the letters.
- [x] print: checked in catalogue vetting (`research/sweep_2026-12-08_scans100_casimir/candidates.json`: *AOSB* and published Casimir correspondence contain no printed reading of these 1631-1632 cipher passages).
- [x] key-rebuild: K5 built from both Rosetta pairs + spent letters and pre-registered/tested blind on fresh `0104R` + `0107R`; post-diagnostic K6 adds `45=k` and `29=z` (untested on fresh held-out).
- [x] retry: every unread two-digit group and doubtful sign retried with K5/K6 and checked on full-resolution scans; catalogue `5349` upgraded to read in part (12/13 = 92.3%), while the six longer letters remain honestly classed decoded, not read pending a chancery nomenclator list (`SE/RA/202/1`).

## Transcription doubts

Two caveats from the earlier rounds. In round 29 nothing was checked here: the transcriptions are his (two AI readers)
and were not compared with the images; his own notes flag 4/9 confusions and blotted digits on 94L L17, 100L, 151L L5,
L8, L12, L13. Dudout's blind transcriptions of the five dispatches (two per letter, four agents, 93% agreement) were
arbitrated mechanically (`transcriptions/heldout_arbitrated.txt`); the divergent groups were not checked on the images
by a person.

20 Dec 2026 update: all blind transcriptions of `0104R` and `453` (`0107R`) (`heldout_0104_0107_readerA.txt`, `readerB.txt`) were performed by two independent AI reader sessions with no key or repository access; full-resolution image checks of `00173R`, `00158`-`00160`, `00150R`, and `00100L` were also AI-assisted (no independent human-eye review yet).

- 36 (00173R L02, 5th group of `35.73.42.50.36.30.39.64.30.30.73.64`) - read: 36 (`t` in *impatroniren*); checked: image, decode, transcription; clear `36` on 4982x3957 px scan (`R0002222_00173`), resolving Dudout's blind `?`
- 49 (00173R L03, final group of `52.73.30.61.36.49`) - read: 49 (`n` in *werden*); checked: image, decode, transcription; clear `49` on 4982x3957 px scan (`R0002222_00173`), resolving Dudout's blind `?`
- 45 (00150R L01, L04, L07, L12, L16 and 00151L L08) - read: 45 (`s` in *sechs*, *Elsburg*, *etwas*, *aus*, *das*, *volcks*); checked: image, decode, transcription; full-res scan of `00150R` and crisp second witness `00146R` confirm `45`, correcting earlier `95` misread
- 73 (00098R L02, `73.64`) - read: 73 (`e` in *en*); checked: image, decode; corrects earlier `63` misread
- 1271 (00104R L03, `apprenant le 1271 de 887`) - read: 1271 (possibly hurried `1221`); checked: image, decode, transcription; both blind readers read `1271` (3rd digit lacks lower foot of `2`), cf. `1221` on L01 and L11 (both unattested nomenclator codes in decode)
- 48 (00100L L03, `48.38.49.73.73.30.45`) - read: 48; checked: image, decode, transcription; clearly inked `48` on 4792x3895 px scan (single occurrence across all seven letters; remains unattested in Rosetta pairs and left unread in decode)
