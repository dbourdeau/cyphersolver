# Sforza chancery letters in cipher, ASMi Carteggio Sforzesco cart. 1597 (catalogue 1310; DECODE R5380-R5474)

Status: read in part, open avenues (17 Dec 2026: the two letters of the write-up are read, 1,184 of 1,204 cipher words, 98.3 %; the box's other letters are decoded, not read, or unread, and stay open). **R5464 read** (17 Dec 2026, contributed, issue #2581, Jakub Frąckiewicz): read after matching with the key sheet Biblioteca Statale di Cremona, ms. Albertoni 97, f. 75r (Federico da Montefeltro's key of 10 June 1457, the key of `targets/montefeltro1458/`), 943 of 953 words unmarked (98.9 %), `r5464_f75r_reading.md`; it replaces the reading of 13 Dec 2026 (622 of 862 words, 72 %, key corrected by context by William L. L. Williams V on prabal-rje's and the project's keys, `r5464_reading.md`, kept as earlier partial work). **R5463 read** (16 Dec 2026, contributed, issue #2533; 241 of 251 words, 96.0 %; one AI-assisted reader; image not checked here). The two together: 1,184 of 1,204 cipher words (98.3 %). R5465 and family A show signals; the rest unread. Details at the end of this file.

## Fetched (6 Nov 2026, via the DECODE cookie, `fetch_all.py`)
All 174 cart. 1597 records: 115 key sheets (record_type 2, R5301-R5414 less R5380 and R5391, R5469-R5471; nos. 1-114 less 80 and 91, 169-171) and 59 ciphertext
records (record_type 1, R5380, R5391, R5415-R5468, R5472-R5474). PDFs in `pdf/`, page renders in `png/`, contact sheets in
`sheets/` (all git-ignored: DECODE images are not ours to republish). Record pages in `rec/`.

## What the box holds
- Keys (nos. 1-114): 18th-century style copies headed with correspondent names (Angelus cum cifra Vincentii, Cosimo de
  Medici, Roberto de Malatestis a Sagramoro de Arimino 1468, Chiave di Antonio da Pistoia 1458, ...). Each is a letter
  alphabet with homophones, nulls (insignificantes), doubles (ss, ll ...) and a few word signs. Signs are geometric.
- Letters (nos. 115-168, 172-174): not one hand or one key. R5415-R5424 are whole letters in a cursive Greek-looking sign
  alphabet, no word division (R5416 and R5419 are dense full pages); R5421 and R5423 are clear text; R5425/R5426 are dense
  small-hand ciphers. R5430 (no. 130, ~15 lines) repeats one sign string four times (a name or title).
- So this is a pool of many alphabets, each needing its own key, not one cipher.

## Next steps
1. Match each letter's sign shapes to a key sheet (the key sheets seen so far, nos. 1-60 sheets k00-k02, use geometric
   signs unlike the R5415-R5419 Greek-looking letters; keys not yet viewed: sheets k03-k22).
2. Transcribe the shortest unmatched letter (R5430) and run a homophonic solver if no key fits.

## 6 Nov 2026: catalogue 1310 split into sign families (ids 2399-2408)
`split1310.py` retired #1310 and promoted ten entries by sign hand, seen on the full PDFs: A (R5425-5430), B (R5420, 5434,
5438, 5441, 5450, 5454, 5455, 5458, 5466), C (R5415, 5417, 5418, 5424), D (R5416, 5419, 5456), E (R5433, 5435, 5437, 5443-5445,
5447, 5457, 5467), F (R5459, 5460, 5463-5465), G (clear letters with cipher passages: R5422, 5436, 5440, 5442, 5446, 5451,
5452, 5461, 5472-5474), H (R5448, 5449), I (R5453, 5462), J (R5380, 5391, 5439). R5421, R5423, R5431, R5432, R5468 are clear
leaves or wrappers, not ciphers. Families are a proxy for keys: split further when a key sheet is matched.

## 6 Nov 2026 (later): families F and E, key matching attempted, no match
Viewed R5460 (cart. 153, family F) at 330 dpi. It is Italian, about 330 signs in 8 lines of continuous cipher with a few clear
words inside (a line has "cum ... Re de Franza"), then a clear postscript: "Lo figliolo de lo signor Tiberto hogi e partito de
qui, licentiato sotto pretensione de la fera che ritornera de qui a uno mese". So the language is fifteenth-century Italian and
the clear tail names Tiberto (Brandolini, d. 1455) as the context. Sign inventory by eye: #, 8, infinity, o-bar-o, phi, perp, T,
double-stroke "ff", "tt", "bb", barred q and p, slashes; some arabic numerals (12, 2, 8) are mixed in.
Compared by eye with the alphabet rows of key sheets R5329-R5344 (Ottone del Carretto, Antonio da Trezzo, Bartolomeo da Recanati,
Angelo de Amelia ...): the Angelo de Amelia keys (R5337, R5341) use tally-like bar and dot signs and a nomenclator of
"o-bar-o" groups, close in kind to F but not shape-for-shape; nothing confirmed. The remaining ~85 key sheets were not
compared in detail. A match needs a transcription of R5460 as sign tokens and a column-by-column check, not an eyeball scan.

## 6 Nov 2026 (later still): R5460 transcription attempt, stopped
Automatic route failed: thresholding plus connected components (OpenCV, `seg5460.py` in the local checkout) cannot separate the
signs, because the long slash, p and q tails run through neighbouring lines and the ligatures (ff, tt, bb, o-bar-o) touch their
neighbours; boxes merged two to five signs. Lines were cut by an ink-projection profile (rows at y = 318, 428, 549, 672, 803,
939, 1067, 1198 on the 330 dpi render; the clear postscript follows). Reading lines 1-2 by eye shows a clean enough hand, but a
usable token transcription (about 330 signs, about 30 shapes, with the tall slash either part of a sign or a word mark) is a
manual job; no tokens exist yet and no solver has been run. Do not treat R5460 as attempted-and-failed: it is not yet attempted
as a solve.

## 6 Nov 2026 (night): own sign reader + CTTS solver on R5460, first signal
`signreader.py` (this folder): deskew, track and straighten each text line, segment glyphs (connected components merged by x
overlap, neighbour-line fragments and specks dropped), cluster by shape (28x28 blurred bitmap + aspect, Ward, 45 clusters). On
R5460 it finds 374 glyphs in lines 1-8; the cluster montages are mostly coherent (8, #, ff, infinity, o-bar-o, tt, T, two
slash families, b-bar ...), with some mixing (b/d/h, 9/1/p-tail). `ctts/r5460_tokens_v1.txt` holds the tokens.
CTTS solver (ITALIAN, 5-grams, max 4 homophones, 120 s): real tokens 9.54 M (first run 9.65 M); four runs on the same tokens
shuffled in order: 9.41, 9.08, 9.05, 9.14 M. Real beats every shuffle, z about 2.7: suggestive of Italian under the clusters but
NOT proven (run-to-run spread about 0.1 M, and shuffled text also yields Italian-looking fragments such as "questa", "altrimente").
Fragments in the real decryption ("consilio", "mostra", "per", "persone") are not evidence on their own. Next: fix cluster
errors, add R5459, R5463-R5465 (same family F) for power, test with a held-out check, treat "/" as a separate token.

## 6 Nov 2026 (late): pooled clustering of family F, F2 solve, entry split
`signreader.py extract` now processes any page (pitch-aware line finder, tracked and straightened strips); `pool.py` and
`f2tokens.py` pool glyphs across pages. Results: R5464 and R5465 share clusters (about 40-60% each) and are one hand (F2, about
4,100 signs on their first leaves); R5463 has its own clusters (59-73% of several come from it); R5459 and R5460 share with each
other. Catalogue 2404 therefore keeps R5459+R5460 (F1) and gains 2409 (R5464, R5465) and 2410 (R5463).
F2 through the CTTS Italian solver (5-grams, 4 homophones, 180 s): real 3.35 M, shuffled tokens 3.53 M, i.e. no language signal.
Repeat test independent of the solver (3-, 4-, 5-gram repeats, real against shuffled, n = 20-300 clusters): real about equals
shuffled everywhere. So either the clusters are too noisy or the key spreads each letter over many homophones. The earlier
R5460 z of about 2.7 should be read as inconclusive. Not done: a held-out check (nothing to hold out while no key candidate
passes), cluster errors still unmeasured (no hand-labelled ground truth).

## 6 Nov 2026 (night): reader fixed, family A and F2 tested, no reading
**Correction.** The 'strong repeats' in family A (42 repeated 8-sign strings, none in shuffles) were an artifact: the line tracker
followed one line twice (R5425 lines 17-18, R5427 lines 2-4, R5429 lines 18-19), and on dense pages (pitch 55-70 px at 330 dpi)
the strips were taller than the line spacing, so glyphs merged across lines (median glyph height 123 px). Fixed in `signreader.py`:
strip half-height = 0.55 x pitch, each tracked line floored 0.6 pitch below the previous one, duplicate lines dropped. The earlier
F2 result (no signal) was produced by the same bug.
**After the fix** (`repeats.py`: repeated k-gram counts of the token stream, real against shuffled order):
- Family A (R5425-R5430, tiny hand, glyphs about 17 x 23 px at 330 dpi): real equals shuffled, no sequence structure; the reader fails
  on this hand (fragments in the clusters); needs a higher-dpi render and a finer segmenter before any test means anything.
- F2 (R5464, R5465, 3,788 glyphs, 60 clusters): 3-gram repeats 183 vs 60 (shuffled), 4-gram 12 vs 2; at 90 clusters 106 vs 27 and 5 vs 1.
  Real sequence structure. Hand check of 15 clusters (16 glyphs each): about 88 % pure, two mixed clusters (arc/L/q and a misc one).
- CTTS solver on F2, 240 s, real vs shuffled tokens: Italian 4 homophones 4.26 M vs 3.53 / 3.57 M; Latin 4.42 vs 3.69 M; Italian 6
  homophones 4.91 vs 4.01 M. A steady +20 % in both languages, which points to generic repetition structure, not to one language.
  Decryptions are not readable; dictionary-fragment counts are close to the shuffled ones (89 vs 56 for Italian 6).
**Status of F2:** sequence structure present, language not identified, no reading. Possible reasons: sign errors (about 12 %),
a nomenclator or syllabic key (the cart. 1597 keys have syllable tables and word signs), a language other than Italian or Latin.
Next for F2: split the mixed clusters, test a syllabic hypothesis (pairs of signs as units), compare the repeated 4-grams with the
syllable tables of the geometric keys.

## 6 Nov 2026 (night, later): F2 splits again; R5464 converges
Simulation (3,788 Italian letters, 60 signs, 0/8/15 % mis-read signs, CTTS solver 240 s): scores 13.8 / 10.5 / 8.2 M, accuracy
86 / 79 / 75 % (limited by the 4-homophone cap). The pooled F2 score (4.26 M) was far below even the 15 % case, so noise alone did not
explain it. Cluster-share cosines between leaves: R5465 P1/P2 0.94, R5464 P1/P2 0.86, R5464 vs R5465 only 0.46-0.63. So R5464 and
R5465 are different alphabets and pooling them mixed two keys. Run separately (5 homophones, 300 s, real vs shuffled tokens):
R5464 (P1+P2, 3,198 signs) 6.68 M vs 4.06 M (ratio 1.65); R5465 (P1+P2, 5,737 signs) 4.61 M vs 3.49 M (1.32).
R5464 decryption: 36 Italian dictionary words of 5+ letters against 10 in the shuffled run ("impedito", "venire", "rotto", "certa",
"senti"); variants (45 / 80 clusters, 6-grams, 6 homophones) keep finding "venire", "della", "etiam", "amici", "tornare", "havea".
The solver locked 11 single-sign letters after matching 12-letter stretches of the Italian corpus. Three runs on the same tokens
agree on 40 of 60 cluster-to-letter assignments (chance would be about 1 in 20 each): `ctts/lock64_v1.txt`. HeadlessSolve now takes a
lock file (cluster=letter) so the key can be refined the way Lasry does in the GUI. Status: R5464 partly decoded, not read.
Also note: the pencil stamps show R5464 P1 and P2 may be two separate letters (nos. 158/159 vs 165); not yet checked.

## 7 Nov 2026: reader v2 (dots kept), languages, R5464 and R5465 as separate keys
- Language test on R5464 (same signs, real vs shuffled, 5 homophones, 300 s): Italian 6.68/4.06 = 1.65, Latin 1.38, Spanish 1.36,
  French 1.32, German lowest (2.8 M raw). Italian it is.
- Reader errors seen in the outlier montages: many signs differ only by a dot (V / V with dot, circle / circle with dot, perp / perp with
  dot) and v1 threw the dots away as specks. v2 (`signreader.py extract2`, `segment_strip2`, `feat2`) attaches small components to the
  nearest sign and adds dot-position flags. R5464: 6.68 M -> 8.13 M (per sign 2,088 -> 2,572); both seeds reach the identical optimum.
  Simulation reference per sign (3,788 letters, 60 signs): clean 3,632; 8 % mis-read 2,760; 15 % 2,162, so the real reader sits near 10 %.
- k-means refinement of the Ward clusters and 45/60/80/100 clusters made no difference (2,294 / 2,452 / 2,564 / 2,570 per sign).
- Rejected: language-guided re-assignment of signs (`em_reader.py`): the same procedure on shuffled glyph order improves the letter model
  as much (-3.8 to -2.4 against -3.4 to -2.3) and erases the real text's dictionary advantage. Do not use it.
- Decryption of R5464: about 8 % of letters fall in Italian dictionary words (shuffled 1.6 %); fragments only (scrivere, tornare, amici,
  venire, della, havea, atione). Not read. What is missing is probably not sign accuracy alone: doubled-letter signs, nulls, word signs and
  abbreviations are outside the solver's model and cap the score even with perfect signs.
- R5465 (v2, 80 clusters, 5,636 signs): 5.13 M vs 3.37 M shuffled (1.52). Catalogue: 2409 now R5464 alone, 2411 = R5465.
- Tried and failed: ranking the 115 key sheets by shape against the sign clusters (no sharp winner: bars, circles and crosses occur in all of them).
Next: model doubles and nulls explicitly (extend the wrapper's reference text with doubled-letter tokens), try the same on F1 (R5460, R5459),
F3 (R5463), the geometric E family; test cribs from the standard salutation at the head of R5464 P1.

## 7 Nov 2026 (later): alphabets of family F, small groups, key-column test
Cluster-share cosines with the v2 reader (100 clusters, all F leaves): R5464 P1/P2 0.89, R5465 P1/P2 0.95, R5459/R5460 0.94, R5463 alone;
between groups 0.24-0.49 (R5465 and R5459/R5460 are the closest pair, 0.44-0.48). Four alphabets, no further pooling possible.
Small groups through the CTTS Italian solver, real vs shuffled: F1 (R5460 + R5459, 779 signs, includes by mistake the three clear lines
of R5460) 6.85 vs 6.45 M (1.06); F3 (R5463, 988 signs) 6.98 vs 6.26 M (1.12): too little text for the solver to separate from chance.
Key-column match (`keycols.py`): for the 23 key sheets whose letter header and columns could be extracted automatically, the solver's R5464
cluster-to-letter assignments fit none of them beyond chance (best z 2.9 over 23 sheets, not significant); the column extractor finds only a
fraction of each sheet's signs, so this does not exclude any key.
State at the end of this session: R5464 partly decoded (about 8 % of letters in Italian dictionary words), R5465 shows a language signal
(1.52) but no reading, nothing read. What would still move it: (1) Lasry-style manual iteration in the CTTS GUI on R5464 (transcription
fixes by eye, key locking and editing, doubles and nulls marked), (2) hand-built key-sheet columns (read the sheets by eye, 23 letters x up
to 5 signs) to test each of the 115 against the four alphabets properly, (3) the Milan inventory entry for cart. 1597 (fetch via Chrome)
to learn sender and date and so which key sheet applies.

## 7 Nov 2026 (end): shape-family check, coarse families, Chrome leads
- **Independent check of the R5464 key.** The solver never sees sign shapes, yet its letter groups are visually coherent families
  (`ctts/h64_keytable*.png`, medoid sign per cluster): all four V-clusters (V, V with dot, ...) -> e; the phi shapes -> o; the q/9 shapes -> n;
  the R shapes -> s; the left-arrow shapes -> i; x-with-loop shapes -> a; perp-with-dot and = -> r; o-bar-o and = -> t. This is how the Sforza
  keys are built (a letter's homophones are variants of one base sign), so the main letters of the key are very probably right.
- Coarse tokenisations (22 / 26 / 30 / 36 shape families, 3 homophones, 180 s): dictionary coverage of the decryption 4.9 / 6.0 / 6.9 % against
  8 % for 60 clusters: the true alphabet is not just the families. The remaining letters (c, v, d, h, p, m, g, f) are the weak part.
- **Milan inventory (VS 2/1)**: the host resets the connection from this machine (curl, WebFetch and Chrome all fail), so it is not a bot check.
- **Senatore and Tricarico, Dispacci sforzeschi da Napoli VIII/1 (2022)**, https://www.iris.unina.it/retrieve/4a7500c7-3240-42f4-922c-4a69ec731e6b/
  (Cloudflare check passes by itself after about 8 s in Chrome; the PDF viewer gives no text, pages are read from screenshots, page box accepts a number):
  inventory with regesti of the Sforza correspondence from Naples, 8 Sept 1451 - 31 Dec 1459 (ASMi, Sforzesco 195-201), says letters in cipher
  without a contemporary decipherment "sono state tutte decifrate" and has a section of Tavole with the reconstructed ciphers (Antonio da Trezzo
  and others; the 1597 box holds two late-19th-century reconstructions used for them). If R5464 and the other letters are Naples dispatches of
  those years, their contents are summarised there and the key tables are printed there. Not yet matched (the Tavole section is near the end,
  about pp. 340-363; not read).
Open: read the Tavole of that inventory and compare with the four alphabets; hand-read key sheet columns; CTTS GUI iteration on R5464.

## 7 Nov 2026 (final of session): key sheets vs R5464 families, period language model
- Shape-family test of the 97 key sheets with enough glyphs (distance from the e/a/i/o/n/r/s/t/l families of the solver key to the nearest glyph
  of each sheet): best sheets R5350, R5348, R5345 at mean distance 1.35-1.40 (median 1.65): no sheet contains these shapes. R5464's alphabet is
  probably not among the surviving key sheets (or they are redrawn too freely to match).
- Period language model (`ctts/lm_qc/italian.txt` = lang/corpora it-quattrocento-tuscan + 1.2 MB it-renaissance + 1.0 MB la-latlib-letters, replacing the
  CTTS Italian corpus on the class path: `java -cp "lm_qc;headless/classes" ...`): R5464 v2 tokens 15.44 M against 9.23 M shuffled (ratio 1.67);
  dictionary coverage of the decryption (6,000-word list from the same corpus) 10.9 % against 3.7 % shuffled. Fragments only (scrivere, tornare,
  amici, molto, rima, dio); no sentence reads. The corpus file is derived from lang/corpora (git-ignored) and is rebuilt by the two lines in this note.
Conclusion for R5464: key partly right (families check), text not readable with the signs as read (about 10 % errors) and a solver without doubles,
nulls or word signs. A full reading needs hand correction in the CTTS GUI.
- Latin-only corpus (la-latlib-letters + 5 MB la-gutenberg) on R5464 v2 tokens: 14.18 M against 9.42 M shuffled (ratio 1.51), below the period Italian corpus (1.67) and the generic Italian one: the language is Italian (with Latin words in the chancery manner), not Latin.
- Cloudflare "Verify you are human" appeared on the Naples inventory PDF (iris.unina.it) on 7 Nov; not clicked (policy). The Chrome tab is left open on it; once a person clears the box the Tavole (pp. ~340-363) can be read from screenshots (page box accepts a number).
- R5465 v2 tokens (5,636 signs, 80 clusters) with the period Italian corpus (420 s): 10.75 M against 7.89 M shuffled (ratio 1.36); dictionary coverage of the decryption 6.0 % against 2.2 % shuffled. Weaker than R5464 (1.67, 10.9 %) in spite of 1.8 times the text: its reader (80 clusters, three leaves) is probably less accurate or its key has more homophones.
- Learned glyph embedding (`train_emb.py`: SimCLR-style CNN, 40 epochs on 10,440 v2 glyph masks of the F pages; `tok_emb.py` clusters R5464 on it): period-corpus solver score 12.63 M (60 clusters) and 12.83 M (80) against 15.44 M for the handcrafted v2 features (same 3,160 signs, same model): worse. The generic augmentations (shift, scale, thickness, noise) blur the small dots and loops that separate signs here; the handcrafted features with explicit dot flags stay the best reader so far.
- Resolution is a hard ceiling: the DECODE PDFs embed 1,671 x 2,337 px images for R5464 (1,854 px wide for R5465); my 330 dpi renders were upsampled and carry no extra detail. Signs are 15-25 px tall natively and the dots that separate signs 2-3 px. Lombardia Beni Culturali (MIBA002409) has no images and says high-resolution photographs must be requested from the archive. Draft request (Italian and English, not sent) in `asmi_request_draft.md`.
- Hand review sample of R5464 (`hand_review.py`, `hand_review_out.py`; tiles of glyph | own-cluster medoid | nearest other medoid): the 360 lowest-margin glyphs (11 %) are mostly over-split pairs (two clusters for the same circle, V or phi: harmless, the solver gives them one letter); the 360 glyphs farthest from their own cluster (11 %, d > 2.06) are mostly broken or degraded signs (partial strokes, stray marks, dots lost), not recoverable by choosing between two candidate clusters from 20-px crops. That fraction matches the 10 % error estimate and is a resolution limit; the sample was not hand-labelled, since a label from such a crop would be a guess.
- Family E (geometric, clear Italian between runs): pooled clustering gives three alphabets: R5437/R5443/R5444/R5467 (cosines 0.79-0.89, R5445 0.64-0.77), R5433/R5435 (0.73), R5457 alone. Catalogue 2403 keeps the first group, 2412 = R5433+R5435, 2413 = R5457. First group through the solver (1,788 glyphs, period corpus): 10.64 M against 10.99 M shuffled: no signal (short, and the reader counts clear handwriting as signs).
- Consensus clustering (`tok_consensus.py`: 24 clusterings of the R5464 signs, Ward and k-means, n = 50-80, handcrafted, learned and hybrid features, combined through a co-association matrix, then average linkage to 60 / 80 clusters): period-corpus score 15.40 M / 15.88 M against 15.44 M for the handcrafted Ward baseline: no gain. The reader's ceiling is the image resolution, not the clustering method.
- Null test on R5464 (period corpus, 300 s, real vs shuffled with the same removal): the clusters whose assigned letters fit their context worst were s12 (g, mean log-prob -6.85), s19 (m), s14 (c); treating s12 as a null gives ratio 1.691, s12+s19+s14 1.695, against 1.67 with all signs kept: within noise. No evidence of null signs among the frequent clusters.

## 7 Nov 2026 (night): detection recall was the real bottleneck; R5464 starts to read
- **Finding:** an overlay of the boxes on the page showed many faint signs with no box (thin = bars, light strokes): missed signs are deletions, which hurt the solver more than mislabelled ones. `signreader.py` now has a sensitive ink mode (`SR_SENSITIVE=1`, adaptive Gaussian threshold OR-ed with Otsu; `SR_BLOCK`, `SR_C`): 12 % more signs on R5464 P1 (2,105 against 1,884).
- **Result** (period corpus, 60 clusters, 300 s): real/shuffled ratio 1.67 -> 1.844; dictionary coverage of the decryption 10.9 % -> 16.9 % (shuffled 3.1 %). Threshold sweep (block, C): (41,6) 9.7 %, (41,9) 16.9 %, (41,12) 18.8 % best, (41,15) 15.2 %, (41,19) 15.8 %, (41,24) 18.5 %, (31,9) 15.2 %, (61,9) 15.4 %, (51,15) 13.8 %. Cluster count at (41,12): 45 -> 18.2 %, 60 -> 18.8 %, 70 -> 17.3 %, 80 -> 17.0 %, 100 -> 13.9 %.
- **The decryption now shows real 15th-century chancery words** (segmented with the period corpus, `ctts/segment_qc.py`): facto, bona, matina, dela, gratisima, arivo, amici cia, desiderat, mandai, presto, noi, non, alcuno, cose, dice, torna, "piero felice", "dispositi cone", "servat ione". Still not sentences; gaps between words are the remaining wrong or missed signs.
- **CTTS project for hand correction** (`export_ctts.py`, `ctts_proj/R5464/`): positions (x y w h colour-index), symbol types (colors.txt, names #N = cluster), key.txt (machine key, 60 homophones) and both leaf images (images are git-ignored, regenerate from sr_R5464_P*/gray.png). Verified by launching CTTS 3.7 in the folder: "Read key.txt - 60 homophones", "60 assigned", "1,884 symbols (1,884 assigned)", "1,276 symbols (1,276 assigned)". The project in the repo was made with the first detection (3,160 signs); re-run `export_ctts.py` after switching to the sensitive reader to refresh it.

## 7 Nov 2026 (late): R5464 partly read
Best chain so far (all in `ctts/r5464_best/`): sensitive detection (SR_SENSITIVE=1, block 41, C 12, SR_BIGAREA=100, overlap 0.4) -> v2 features, Ward 60 clusters -> CTTS solver with the period corpus (`lm_qc`) -> `keyrefine.py` (word-segmentation-guided hill-climb of the key, words of 4+ letters, KR_MINW=4).
Coverage of the decryption by words of 5+ letters: solver key 21-23 %, refined key 27.1 %; shuffled tokens 4.5 % -> 7.0 % with the same refinement (so the refinement itself adds only 2-4 points of fitting; the real text stays about four times above shuffled). Refined text, segmented: "...presto..visa..onde... videt..viero felice..mesi... pratica..mandai... eses..tere alcvna cosa..aiti... dele letere...gravisima... abito..arivo..esere..cose... ferito..avere..acta..asione..pose.. sene tornare..facto..stamatina.. pier felices tornato..molte cose..porta dela bona..ione..dice.. sempre desiderat..amici.. beni..genti..servat ione..fini tamen..impedito..dispositi tene..forsa..ragione..medesima..desiderio..deve..stati..parti..sperare". A letter of business and goodwill, written in the Italian of the Sforza chancery; names (Piero Felice?) not secure. Status: read in part, key recovered from ciphertext-only (no external key or plaintext used), not read as sentences.
Next: apply the same chain to R5465, R5459/R5460, R5463, family A (needs a higher resolution), E and the rest; refresh the CTTS export with the sensitive detection.

## 7 Nov 2026 (late): the improved chain on the other leaves
Same chain (sensitive detection block 41 / C 12 / big area 100, v2 features, Ward, CTTS solver with the period corpus, `keyrefine.py`):
- **R5465** (5,828 signs, 80 clusters): ratio 1.52 (was 1.36), coverage of the decryption 10.7 % (was 6.0 %), 14.9 -> 17.0 % after key refinement; shuffled 2.8 %. Fragments of Latin and Italian ("avisato", "mondo", "tuam", "item", "etsi", "meis", "datis", "sint", "tres"). Latin corpus alone: ratio 1.37, lower than Italian 1.52: Italian with Latin phrases, the chancery mix. Not read. `ctts/r5465_best/`.
- **R5463** (1,372 signs, 50 clusters): ratio 1.61 (was 1.12), coverage 12.8 % against 5.1 % shuffled, 13.6 -> 15.1 % after refinement; fragments "desideroso", "sperare", "perche", "stare", "stava", "avea". Weak partial. `ctts/r5463_best/`.
- **R5460 + R5459** (652 signs): ratio 1.10, coverage 7.8 % against 7.4 %: still too little text for the solver.
Pattern: the leaf with the largest clean text (R5464) reads best; the shorter or less legible ones give fragments only. Sign-detection recall was the common limit.
- **Family A** (R5425-R5430, one alphabet: page cosines 0.80-0.95 with the sensitive detector, 13,473 signs, 70 clusters, `ctts/a_best/`): CTTS (period corpus, 540 s) 12.55 M against 7.65 M shuffled, ratio 1.64 (none with the first reader); coverage by 5+ letter words 6.1 % against 1.9 %; `keyrefine.py` lowers it (11.2 -> 10.2 % in its own metric). A signal but no words yet: the tiny hand (signs about 17 x 23 px) still costs too many signs, and 70 clusters on 13 k noisy glyphs are too coarse.
Overall state at the end of 7 Nov: R5464 partly read (27 % of letters in words of 4+ letters, phrases such as "dele letere gravisima", "facto stamatina tornare", "sempre desiderat amici"), R5463, R5465 and family A show real signals, F1 and the E groups too little text; nothing read as continuous sentences.

- Lasry-style loop on R5464 (lock the 20 signs with 70+ occurrences from the refined key, re-solve the other 40, refine again, two seeds): 25.8 % coverage (22.5 % before the second refinement) against 27.1 % for the single refinement: the chain saturates near 27 % with this reader. Further gain has to come from the signs (resolution, merged boxes, the 10 % still unread), not from the key search.
- Detection sweep on two family A letters (R5427 + R5428, about 3,700 signs, 60 clusters, 300 s): (block, C, min area) (41,12,100) 4.0 %, (31,12,100) 3.8 %, (31,9,100) 5.9 %, (25,12,70) 4.3 % of the decryption in 5+ letter words (shuffled about 2 %): the parameters make little difference for A; its hand needs more than a better threshold (higher-resolution scans, or hand marking in CTTS).
- Letter classifier (`letter_clf.py`: SVM on the v2 glyph features trained to predict the refined key letter, cross-fitted odd/even lines): agrees with the key letters on 95.1 % of glyphs and does not improve the text (4+ letter word coverage 53.1 % for the key letters, 50.9 % for the cross-fitted predictions; shuffled-label control 11 %). The sign errors are not recoverable from shape alone with these crops.

## 7 Nov 2026 (night): the Naples inventory read (Cloudflare check cleared)
Senatore and Tricarico, Dispacci sforzeschi da Napoli VIII/1 (2022), Tavole (PDF pp. 23-25, printed pp. XXI-XXIII): the only cipher printed is Tavola 1, "Cifrario di Bartolomeo Antici da Recanati con Francesco Sforza, duca di Milano, anni 1458-1459. Ricostruito da Francesco Senatore e Gabriella Tricarico sulle lettere in ASMi, Sforzesco, 200-201, a partire da due ricostruzioni dello stesso databili al tardo XIX sec. e conservate in ASMi, Sforzesco, 1597." This is the cart. 1597 sheet R5332 (Bartolomeo da Recanati, 1458); its signs (bars, crosses, hooks, o-bar-o) are not R5464's V / phi / q shapes, so it does not read R5464. It confirms that the 1597 key sheets (at least the Naples ones) are 19th-century reconstructions from letters in cartelle 195-201, so a key sheet for R5464 may not exist at all. The inventory's regesti record, for the Naples dispatches of 1451-1459, which letters had a contemporary decipherment and which cipher they use ("Cifrario di Antonio da Trezzo", etc.), but our cart. 1597 letters are not identified there. Volume pages XXIV-326 (PDF pp. 26-352) are the dispatch summaries, searchable only from screenshots.

## 7 Nov 2026 (night): reading lines by eye (hand-review pilot) and what it fixed
Pilot: lines 1-5 of R5464 P1 (numbered boxes + current cluster, `hand_lines.py`, ~210 boxes), judged by appearance only. About 10 % of boxes were doubtful and most of those were not wrong labels but: smudges and blots at line starts (1-3 boxes per line), two signs joined by a descender/ascender of a neighbouring line into one box (labelled as the double-circle cluster), the double-circle sign written with a gap and boxed as two circles (lines 4 and 5, three times), and shapes whose box width the features ignore (o-bar-o filed with the double-circle cluster, a "7" too).
Automatic fixes tried from this: blind splitting of wide boxes (1.9x median: 17.4 %, 2.3x: 19.6 % against 19.9 %: no gain, many wide signs are genuine); hairline removal (no change in box counts); stronger aspect weight in the features (3.0: 20.3 %, 5.0: 21.4 %: no gain); **merging adjacent ring-shaped boxes** (`SR_RING=14`, both boxes with an interior hole, gap <= 14 px): 58 merges, coverage 19.9 -> 21.6 %, refined 27.1 -> 27.5 % with a lower word cost (19,324 -> 18,355). Adopted: `ctts/r5464_best/` and the CTTS project (2,031 + 1,248 symbols, loads in CTTS 3.7) and the review draft were regenerated with it.
What remains is not systematic: smudges, descender joins between lines (a per-box judgement), faint or missing signs, and ambiguous shapes: that is the work left for a hand pass in CTTS. Estimate of its value: the errors I could name are about 10 % of the boxes; simulation says 8 % errors cost about 7 points of letter accuracy, so a clean transcription could lift the 27 % to the mid-30s, not to a full reading.

## Hand correction pass on R5464 (7 Nov 2026)
Every line of P1 (50) and P2 lines 1-3 viewed by eye against numbered boxes; edits (delete, merge, split, relabel) in `ctts/hand_edits.json`,
applied by `apply_edits.py`, then `token_rules.py` pair rules (3,279 boxes -> 3,169 tokens). P1 line 50 is the archive stamp, not cipher (deleted).
P2 lines 1-3 matched the page; the rest of P2 was not reviewed.
Dictionary-word coverage of the solver decryption (5-12 letter words): ring-merge 0.216, rules only 0.232, edits lines 1-17 + rules 0.242,
lines 1-31 + rules 0.250, lines 1-46 + rules 0.248, all edits + rules 0.242. The gain over rules only is about one point, inside run-to-run noise:
the 15-25 px scan resolution, not the box list, is the limit. R5464 stays read in part; next step needs the ASMi high-resolution images
(`asmi_request_draft.md`, unsent).

## Hypothesis loop, 7 Nov 2026 (stopped after 3 loops without progress)
Benchmark `ctts/bench.py` (dictionary-word coverage of the solver decryption, 5-12 letter words) on `ctts/hfin_rules.txt`; progress = more than 1 point over the best.
- Loop 1, solver settings: n-gram 4 0.214, **n-gram 6 0.257** (baseline n-gram 5: 0.242), homophone cap 3 0.059, cap 8 no output.
- Loop 2: n-gram 6 repeated 0.257 (stable, not noise), 900 s run 0.257, n-gram 6 cap 6 0.252, n-gram 7 no output. No progress.
- Loop 3, n-gram 6 on other tokens: ring-merge only 0.217, edits without rules 0.245, edits with rules 0.257, cap 4 0.214. The edits and rules are worth about 4 points under n-gram 6. No progress.
- Loop 4, word-guided key refinement (`keyrefine.py`) on the decryptions: n-gram 6 0.344, n-gram 5 0.345. No gain from n-gram 6 after refinement. No progress.
Best plain solver score 25.7% (n-gram 6); best refined 34.5% (hand edits + rules + refinement, own coverage measure). Settings are exhausted; the limit is sign accuracy.

## 12 Nov 2026: an outside partial read of R5464 and R5465 (issue 492, prabal-rje)
Contributor prabal-rje (issue 492, files at github.com/prabal-rje/branicki-1757, folder `sforza-1597`) built their own keys for R5464 and R5465 from the
ciphertext alone, on our sign tokens (`ctts/r5464_best/tokens.txt`, `ctts/r5465_best/tokens.txt`), with a letter model of the printed Milanese
dispatches of the 1460s-70s. They state: R5464 shows a letter on 86% of the signs, two blind language-model readers found sense in 65-70% of the shown
letters (56-61% of all signs); R5465 shows a letter on 68%, sense in about 55% of those (37% of all signs); no key sheet or clear text checks either;
their key equals ours on 87% of the R5464 signs; a records 5425-5430 read is held in an encrypted file with its passphrase to be published later.
Checked here (own script on their `key.tsv` and our tokens): the shown shares reproduce (2,808 of 3,249 signs; 3,961 of 5,828), and their R5464
shown letters equal our refined key's letters on 2,520 of 2,808 (89.7%). Not checked: the blind-reader sense figures, the translation, the 90-95% simulation figures.
By the README read bar nothing here is a reading: shown letters and sense judged by language models are not 95% of tokens read, and the key is not
confirmed by an outside plaintext. Both records stay "read in part" at most, by the contributor's record, and the folder stays `Status: in progress`.
Prior work credited: the sign transcription and the first key are ours; their key is independent in the letter model (published dispatches rather than our word list), so its 87-90% agreement with ours is partial support for the main letters, not an independent proof (same tokens, same errors).
Open: the tokens' ~10% error limit is unchanged.

### 13 Nov 2026: PR #494 integrated (keys, decodes and check of R5463, R5464, R5465; prabal-rje)
Files: `outside_prabal-rje_2026-11-12/` (`check.md`, `r5463|r5464|r5465/key.tsv` in our sign labels, `decode.txt`), the contributor's files unchanged, moved into the folder layout. Their readings in Italian and English are on their own pages (github.com/prabal-rje/branicki-1757/tree/main/sforza-1597): external, not copied here, not read by us.
Checked here with own scripts on the files and our tokens (`ctts/r54xx_best/tokens.txt`): line and sign counts of every `decode.txt` equal the token files (R5464 line 50, 30 signs, all dots, is the archive stamp, so 3,249 counted signs); shown shares reproduce: R5463 1,070 of 1,372 (78.0%), R5464 2,808 of 3,249 (86.4%), R5465 3,961 of 5,828 (68.0%). R5464 shown letters equal our refined key's on 2,520 of 2,808 (89.7%) and their main key equals it on 2,815 of 3,249 signs (86.6%): both reproduce. **New for R5463:** their key equals our refined key (`ctts/r5463_best/key_refined.txt`) on only 48.8% of all signs (669 of 1,372) and on 55.7% of the shown signs (596 of 1,070), so for R5463 this is a different key, not a confirmation of ours; our own refined text of R5463 (coverage 12.8-15.1%) builds almost no words, their decode builds many Italian words and phrases by eye (e.g. "desidero", "per che cognosco", "ho receuuto che spero receuere", "certificando come ho dicto"), so their key is the better one. Not verifiable here: the blind-reader 'sense' figures (51-59% of all signs for R5463, 56-61% R5464, 37% R5465) are language-model judgements, not readings, and were not re-run; the artificial-letter accuracy figures (85-95%), the rival R5463 hill (17 starts, 5.2 lower, 15 labels, 125 shown letters), the 55% shuffle share and the start counts need their solver and corpus and were not re-run. Their `decode.txt` comes from a fitted sign table, so `key.tsv` alone does not give it. By the README read bar none of the three is a reading (shown letters are not letters read; no key sheet or clear text checks them); the contributor accepts this. Family E1 (R5437, R5443-R5445, R5447, R5467): they report no main hill, not read. Status stays in progress, no page. Credit: prabal-rje (keys, decodes, check), the sign transcription and first key are ours.

## 20 Nov 2026: PR #825 integrated (10 pages of 9 records, keys and decodes; prabal-rje)
Files: `outside_prabal-rje_2026-11-19/` (rows, key tables, decodes, frozen reads, record pages, `check.md`), the contributor's files unchanged. His nested `profile.json` is folded into `profile.json` here and removed from the folder (no checker reads a nested profile; git history keeps his, commit 5b535700b6): 9 documents, 6 parts (one per catalogue entry, and one for R5421 and R5432, which have none), 9 texts, his two credits (transcription, solution), his three steps and one step for our review; provenance "mixed"; the profile title now names the nine records.
Everything is decoded, not read: no word division, no reading in sentences, cipher words not counted. Keys he recovered from the ciphertext alone: family C (2401) R5415; D (2402) R5416, R5419, R5456 (all three read since, see the note of 2 Jan 2027 below); J (2408) R5439; E1 (2403) R5445; I (2407) R5453 pp. 1-2; no entry: R5421, R5432.
Checked here with own scripts: each key table applied to its rows gives his decode on every line of the 10 pages; the "Agree" figures of his `check.md` recount exactly (5,925 of 6,590); the cartella numbers equal `list1597.json`; the document lengths are `_check_profile.py --measure --drop-first` on his rows (7,902 signs, 97 of which he does not read).
R5445 p. 1 (225 signs, 44 labels): key not confirmed (first review: his key scores below a hill-climb on the shuffled signs; not run again here). Its key table takes its values from his frozen read (21 labels valued, 23 not), so its 100% agreement holds by construction. By his statement that read gives the firm letters of the decode with his key of R5516, R5519 and R5522 (cart. 1598, catalogue 2634); his public page of 19 Nov (commit b1b2f51) says the same and its rows equal the frozen read here; the folder holds that key in other labels only, so the link rests on his record.
R5421 and R5432: our split of 6 Nov calls them clear leaves; his rows give 1,397 and 1,443 cipher signs. The images were not looked at again.
Not checked: the rows against the DECODE images; the language, clear-text and plaintext fields of the 9 documents and the year lead for R5453, which are his; the frozen reads against his repository beyond R5445. His conditions, as his profile gave them: images and his own transcription, ciphertext-only, language models not named at his request, own Python scripts, 16-19 Nov 2026; no earlier solution of these pages known to him.
The write-up page (`docs/sforza1597.html`) covers R5464; it now names the contributed decodes under "What remains uncertain" and in Sources.

## Contributed readings (PR #928, merged 24 Nov 2026)
24 Nov 2026: PR #928 (prabal-rje) added strictly aligned Italian readings with English translations of R5416, R5439, R5453 and R5456 (`outside_prabal-rje_2026-11-19/readings/`), on his keys from the ciphertext of 19 Nov (family D: R5416, R5456; J: R5439; I: R5453 pp. 1-2). Our review recounted them with its own aligner against `key/*_decode.txt`: R5439 145 words, 122 sure, 23 holes; R5453 158, 131, 27; R5416 166, 131, 35; R5456 136, 98, 38 (482 of 605 in all), no unmarked departure; with each bare [...] sized from the decode (an estimate) 122 of 157, 131 of 167, 131 of 167 and 98 of 139. All four read as coherent Italian sentences (the reviewer's grade B for each; a model's reading, the rows not checked against the DECODE images). `profile.json` is not yet updated: the four texts stay "decoded, not read" and the class, method and parts are unchanged, because the readings stand on three keys (D, I, J; catalogue 2402, 2407, 2408), and whether to fold them as parts of this box-level target or split each family into a target of its own is an owner decision under the one-key rule, to be taken with the two keys of `targets/sforza1598` (PR #929).

2 Jan 2027: **R5416 and R5456 are read and have moved to `targets/sarzana1477`**. Mikael Hammarlind (issues #6045 and #6061) read them with the Sarzana key `keyB2.json`, unchanged: 146 of 166 and 128 of 139 cipher words. Family D (catalogue 2402) is therefore the key of catalogue 2629, without R5419, which has its own key (`targets/r5419`, read, 1 Jan 2027). The six letters of family A (catalogue 2399, R5425 to R5430) are read in `targets/r5430` (Andrew Aymeloglu, PR #6054, 3,245 of 3,411 words; first key and partial readings by Prabal Gupta, November 2026). The decodes of these letters in this folder are Prabal Gupta's earlier work and stay here under his name.

## 12 Dec 2026. Parallel manuscript text on R5391

The smaller writing below the cipher on cart. 1597 no. 91 carries a version of the upper passage. The [five-line transcription and phrase comparison](r5391_parallel_text.md) record what can be read directly on the leaf. The smaller text could be a decipherment or a parallel draft. The upper cipher signs remain to be transcribed and aligned.

## 13 Dec 2026: R5464 read in part (contributed)

William L. L. Williams V, with Google Gemini, changed 14 values of `ctts/r5464_best/key_refined.txt` on the same
tokens (unchanged): s15 null, s22 d, s30 l, s37 con, s39 per, s42 qve, s44 t, s46 o, s49 et, s50 et, s51 e, s56 qve,
s57 v, s59 e. Checked and written up with Claude:

- **Score check.** Gemini's script reproduces (de-geminated 4+ coverage 44.6 -> 46.2 %), but on shuffled tokens the
  same 14 changes add the same (10.2 -> 11.9 %): the gain in score is not evidence, and the 3+ measure counts the
  added *per*, *con*, *qve* as words. The evidence is the text: *per lo piv presto*, *no dovese scri[v]ere alcvna cosa
  per evitare one pericolo dele letere*, *se ne tornare qve non laverie facto ... qvesta matina*, *Pier Felice
  tornato et fra molte cose*, *benivolen[t]ia inteligentia et conservatione de afinita*, *liga et inteligentia ...
  defesa deli stati*, *del vno et del altro*, *e gran [d]i[f]erentia da laverlo secreto ad laverlo [p]vblico*,
  *a Napole*, *la sva tornata [a] Milano*.
- **Mixed clusters.** s07 (m/t), s29 (o/p/s/none), s37 (con/b/n/none) and s55 (o/e) each hold two or more sign
  shapes (s37 gives *con* in *conclvsione*, b in *la bona*, *o-b-ligato*, nothing in *del vno*). They are read by
  context at each place, every other value bracketed in the reading and declared in `replay.py` (POLYPHONY). A
  re-split on the images would fix them; the DECODE images need a login and were not seen.
- **s37 split by size.** The positions in `ctts_proj/R5464/positions/` give each mark's box: 13 of the 38 s37 marks
  are no taller than 25 px (about 15 x 21 px), the other 25 about 35 x 50 px. The small ones, relabelled s37x in
  `ctts/r5464_best/tokens_s37split.txt` and read as null, give *del vno*, *del altro*, *come*, *tirato non*, *daltro*,
  *qve io so bene* with no bracket. The large ones still mix *con* and *b*.
- **Files.** `r5464_key_v3.tsv` (the 60 values, source of each, the mixed clusters), `replay.py`,
  `r5464_decryption.txt` (unedited key output, one line per detected line), `r5464_reading.md` (reading with holes,
  English translation, summary, count). `r5464_reading_draft.md` (7 Nov) is superseded.
- **Count** (`docs/_replay.py sforza1597`): 622 of 862 words read, 72 %, read in part, key corrected by context; 488 words exact key output,
  14 with a declared polyphonic value, 49 with bracketed letters, 71 unmarked (58 silent, 13 dropped), 240 unread (488 + 14 + 49 + 71 + 240 = 862;
  the proposed `[?ad]` is a word no sign carries, outside the 862; earlier versions subtracted it and gave 621, recounted 17 Dec 2026). 71 words listed as unmarked are mostly alignment slips of the replay on a
  text without word division (identical words among them). The 72 % counts those 71 words as read although their reading
  differs from the key output with no marker (not checked word by word): exact key output is 488 of 862 (56.6 %), exact or
  marked 537 of 862 (62.3 %). PR review of #2231, 15 Dec 2026.
- **Content.** A Milanese envoy at the court of the king (Naples is named, L76) on Pier Felice's mission: sent
  without writing, a gracious audience, the king's offer of a league for the mutual defence of the two states, secret
  or public, and Pier Felice's return to Milan. Writer, date and addressee are not in the cipher read so far.

### 14 Dec 2026: comparison with prabal-rje's R5464 key and decode (review of PR #2231)

prabal-rje's independent key and decode of R5464 (`outside_prabal-rje_2026-11-12/r5464/`, PR #494, same tokens) came
first; his decode already shows *per lo piv presto* and *Pierofelice*. Compared sign for sign on
`ctts/r5464_best/tokens_s37split.txt` (84 lines, all of equal length): of the 3,191 signs this key values, his decode
shows the same letter on 2,591 (81 %), a different letter on 212 (7 %) and no letter on 388 (12 %); by label, 46 of the
60 values agree (2,867 of 3,266 signs, 88 %). The labels that differ are the 14 changed here (s15 and s37x null; s39 per,
s42 and s56 qve, s37 con, s49 and s50 et as syllable or word signs where he has single letters; s30 l for his h, s44 t
for his i, s29, s53, s55, s57, s59).

What is new here, against his files: the syllable and word signs (per, qve, con, et) and the two nulls, the 600 signs
where the two decodes differ or his shows no letter, and a word-divided reading with holes marked and an English
translation. What is his: the key family and most letter values (2,591 signs agree), which this reading builds on.
Outcome wording: read in part, key corrected by context (the 14 changes raise the score no more than on shuffled
tokens; the sentences are the evidence).

### 16 Dec 2026: image check of the s07 + s15 pairs (issue #2521)

KubaFracek (AI-assisted with OpenAI Codex, DECODE research access; the expected reading was known and no person has
checked it) tested the rule of `token_rules.py` (7 Nov 2026: s07 followed by s15 is one sign, s00 = t, five such pairs
already in `hand_edits.json`; the priority of the rule is ours) on `tokens_s37split` with key v3: 24 s07 + s15 pairs in 21
rows (median gap to the next box 4 px against 14 px for 75 other non-final s07; language-model preference for t over m at
19 of 21 pairs against 16 of 69 others, post hoc). On the DECODE images he reports that in all 24 places the two boxes
cover one sign, t, including L17.07-08, L45.18-19, L27.19 and L41.09. His first image test failed as a control (t also in
70 of 75 other s07 + neighbour joins); the second (the second box looks like the right end of a t) gives 24 of 24 against
1 of 75, but it was designed after the first failed, on the same signs, by eye with the expected reading known, so it is
not an independent error rate. Status here: the s07 + s15 pairs are **checked: image (one AI reader)**; we did not
re-check them (the images need DECODE access). The 72 % is unchanged. s07 elsewhere, s29, s37 and s55 stay open.

- **L41.06 (s07 + s29, one complete t): proposed, not applied.** One image reader; a maintainer is to look at the crop
  before the key edit. If applied, recount with `docs/_replay.py sforza1597`, do not copy a number.
- **L45 *fin tanto*** (his reading of `osm.aresecretafinm.ant.o`, *... stare secreta fin tanto ...*): noted as a
  suggestion, not applied.

## 17 Dec 2026: R5464 read with the key sheet f. 75r (issue #2581)

Jakub Frąckiewicz (KubaFracek; one AI-assisted reader, Anthropic Claude, who knew the earlier partial text, prabal-rje's
decode and these notes, and says so) matched R5464 to the key sheet **Biblioteca Statale di Cremona, ms. Albertoni 97, f. 75r**
([DECODE R2853](https://de-crypt.org/decrypt-web/RecordsView/2853), image P87, right page), headed "Mcccclvii x Junii in
Mediolano. Cum Magnifico domino Federicho comite Urbini etc.", made a new sign list from the scans and read the whole letter.
His files, unchanged (MIT): `outside_KubaFracek_2026-12-17/r5464/` (commit 478012f9d4fb7de094dd58d994f89d2656f8d230).

- **One key, three entries.** The sheet is the one matched to catalogue 2633 (issue #2567) and to catalogue 2411, R5465 (issue
  #2579), now `targets/montefeltro1458/`. So catalogue 2409 (R5464), 2411 and 2633 are one key. The split of 6 Nov 2026 (R5464
  apart from R5465) came from the homophone mix, not the key: in his two sign lists 44 labels are shared, 3,000 of 3,157 R5464
  signs fall on shared labels, and the clerk of R5464 prefers other homophones for the same letters (a: `x` 369 times in R5464
  against `+` 491 in R5465; i: `t` 254 against `I`/`I1` 396; o: `f` 260 against `xo`/`8-` 363; review of #2581). R5464 stays
  in this folder (maintainers' decision, 17 Dec 2026); `targets/montefeltro1458/` holds the key and the other letters in it.
- **Additions over the R5465 table:** `6` for f (38 times), `qq` *la S. V.* (24), `c=` *la Maestà soa* (12), `vd` g, `pk` *con*,
  nulls `2~` and `q3`. The review saw the 6 under f and the S. V. sign at the end of the word-sign row on the sheet image.
- **Files here:** `outside_KubaFracek_2026-12-17/r5464/signs_r5464.txt` (83 rows; `--measure --drop-first` 3,162 tokens, 58
  distinct, with clear words and gap marks; 3,157 signs on 55 labels, 24 nulls, 5 holes or cancelled marks by the review's
  decoder) and `key.tsv`; `r5464_f75r_decryption.txt`, the unedited key output, written by `r5464_f75r_decode.py`
  (`python r5464_f75r_decode.py outside_KubaFracek_2026-12-17/r5464/key.tsv outside_KubaFracek_2026-12-17/r5464/signs_r5464.txt
  r5464_f75r_decryption.txt`); `r5464_f75r_reading.md`, his text with marks, English, date and people, doubts.
- **Reproduced.** The review's own decoder on the issue's key and rows gives his decode on 83 of 83 rows; no sign lacks a value.
  Re-done here with `r5464_f75r_decode.py` (17 Dec 2026): every row equal, and his edition departs from the decode only at
  marked places (letters compared row by row, `[x<y]` taken as the cipher's y). Image: the review checked row 1.08 by eye on
  the full-resolution DECODE PDF (2507 x 3506 at 300 dpi): `- x L v 6 v % t oo f 2p t 8h L t x L - x 8h v % v - ...` fits, and
  at *[l<h]a conclusione* there is one bar (h), as he says. Nothing else was checked on the image.
- **Count** (review of #2581, from the text of the reading): 953 words, 943 unmarked, 10 with supplied or corrected letters
  (*[l<h]a*, *quan[do]* twice, *h[a<l]rà*, *[ad]*, *scrip[t]ure*, *[r]eferire*, *[me]*, *l[a]*, *conmandament[o]*), no holes:
  **943 of 953, 98.9 %: read.** Open: the sign before *Quanto* (1.46, two short uprights through one bar; the sheet gives z,
  which makes no sense there; left out) and a faint stroke in 1.02.
- **Method:** read after matching with key from external sources (it was "key recovered from ciphertext-only", key corrected by
  context). His control (letter pairs of the four Urbino letters of his EXP29: −2.37 a letter against −2.96 for the best of 200
  shuffled keys) shows little; the sheet is the evidence.
- **Comparison with the 13 Dec reading** (`r5464_reading.md`; the review's `cmp5464.py`, aligning after case, u/v, accents and
  brackets are normalised; on its tokenisation the old reading has 848 words, 610 read and 238 holes, against the official
  862 / 622 / 240): **433 of the 610 read words are the same** in his text; 28 more differ only in word division (*dele* / *de
  le*, *pier felice* / *pierfelice*), *que* / *che* or *l* / *h*; **about 150 differ in substance**, and his text makes sense at
  nearly every one (*que* becomes *che*: s42/s56 read as *qve*, where the sheet has a separate sign for *che*; *lauere*,
  *lauerlo* become *hauere*, *hauerlo*: s30 was l, the sheet's h is a bar; the *la S. V.* and *la Maestà soa* signs stood as
  letters or holes; *tanto* becomes *tamen*, *de ferito* becomes *ha deferito più dì*, *e un errore* becomes *è uero*,
  *defendere* becomes *ofendere*, *tera o* becomes *terzo con lo Papa*); **all 238 holes are filled**, including lines 24-32,
  50 and 83-84, which were put down to segmentation errors. The L41.06 and *fin tanto* items of 16 Dec are settled: his text
  has *fintanto*. What his text confirms of the old one: the content summary (Pier Felice's mission, the league for the defence
  of the states, secret or public, his return to Milan) and the Williams V reading where it was read.
- **Content.** The writer has not written sooner because he ordered his envoy Pierofelice not to write about his mission to the
  King of Sicily. The King wants a league and understanding with the addressee for the defence of the states, and a contract
  for the writer shared in thirds with the Pope; he will not attack anyone unless the Florentines agree. The writer weighs
  having the Pope secretly against publicly, and asks whether Pierofelice should come to Milan.
- **Date and people (the contributor's inferences, not proofs):** writer Federico da Montefeltro (the key is Federico's, the
  writer is a captain with a shared contract); Pierofelice very probably Piero Felici, chancellor of Urbino; addressee
  Francesco Sforza (*la S. V.*, "affinity" with the King); the King Ferrante rather than Alfonso (*lo re de Sicilia*, not the
  sheet's *Rex Aragonum* sign), so between mid-1458 and the beginning of 1460, before Federico entered the joint pay of Milan,
  the King and the Church in January 1460. No document outside the cipher confirms the date.
- **Reading review:** grade A, by the review of #2581 (AI agent for the maintainers; not a person), 17 Dec 2026; it replaces
  the grade B of #2231 as the review of the main reading.
- **Credit:** Jakub Frąckiewicz: the key match, the new transcription, the reading and translation (the solution of R5464).
  Earlier partial work, kept: this project's machine transcription and first key (Nov 2026), Prabal Gupta (prabal-rje: key and
  partial decode, PR #494), William L. L. Williams V (14 key changes and the 72 % reading, PR #2231), as the contributor asks.

## Remaining gaps (R5464)
- the sign before *Quanto* (1.46; the sheet gives z, no sense) and a faint stroke in 1.02, left out - blocker: illegible; two marks with no readable value on the DECODE image
- the 10 marked places (*[l<h]a*, *h[a<l]rà* and eight supplied letters; *[r]eferire* under a hole) - blocker: illegible; the clerk's slips and a hole, the cipher has no other sign there
- sign list by one AI-assisted reader who knew the earlier text (four rows corrected and re-checked by him) - blocker: workable; a blind second transcription of a sample of rows on the DECODE image
- the box's other letters (R5415, R5421, R5432, R5439, R5445, R5453 decoded, not read; R5416, R5419, R5425 to R5430 and R5456 are read in their own folders, `sarzana1477`, `r5419` and `r5430`; the rest unread) - blocker: workable; each key family is owed its own entry and reading
- the printed volumes not opened (*Dispacci sforzeschi da Napoli* II, ed. Senatore, 4 July 1458 - 30 Dec 1459; Cerioni 1970; Federico's published letters): an edition or calendar of R5464, or a dispatch that dates it - blocker: needs-physical-access; not online in full (web search of 17 Dec 2026 found none of them)

## Escalation (R5464)
- [x] known-keys: the key sheet Albertoni 97 f. 75r matched (issue #2581); the 115 key sheets of this box were viewed on 6 Nov 2026 and none matched.
- [x] siblings: R5465 (catalogue 2411) and the letters of catalogue 2633 are in the same key (`targets/montefeltro1458/`).
- [n/a] clear-pages: no clear copy of R5464 is known; the clear leaves of the box are other letters.
- [x] print: web search, 17 Dec 2026 (round 12 review), for an edition of the letter (Federico, Pierofelice/Piero Felici, the King of Sicily's league, Sforza, 1458-60): no edition or decipherment of R5464 found. The volumes most likely to hold the letter or its context were identified but not opened: *Dispacci sforzeschi da Napoli* II (4 July 1458 - 30 Dec 1459, ed. F. Senatore), Cerioni, *La diplomazia sforzesca* (1970), Federico's published letters. Lasry GL.htm and Tomokiyo not checked for this letter. Kept as a gap (needs-physical-access).
- [n/a] key-rebuild: the key is the period sheet, not a rebuild.
- [x] retry: every sign has a value; the old holes were retried with the sheet (all 238 filled).
- image access: DECODE full-image permission requested (William L. L. Williams V, 13 Dec 2026); ASMi high-resolution request drafted (`asmi_request_draft.md`), not sent.

## Transcription doubts (R5464)
- row 1.08 *[l<h]a conclusione* - read: one bar, h, where the sense wants l; checked: image (the review of #2581, by eye), decode.
- row 1.22 *h[a<l]rà* - read: two bars (l) where the sense wants a; checked: decode; image: the contributor's reading only, not seen here.
- row 1.46, the sign before *Quanto* - read: two short uprights through one bar, `[zz]`, left out; checked: decode and the key sheet (z, no sense); image: the contributor's reading only.
- row 2.22 *[r]eferire* - read: a hole has destroyed most of the sign (a bar with a dot above is left), r supplied; checked: decode (the row decodes with the gap); image: the contributor's reading only.
- rows 1.32, 1.39, 2.23 - read: cancelled signs, left out; checked: decode (the rows read without them); image: the contributor's reading only.
- rows 1.29, 1.34, 2.03, 2.22 - read: as corrected by the contributor while drafting (the 2.22 correction withdrawn); checked: decode; image: the contributor's re-check only, not seen here.
- the 13 Dec transcription's clusters s07, s29, s37, s55, s15 at L04, L50 and L83-84 - read: superseded (they belong to the project's machine transcription, `ctts/r5464_best/`); checked: decode, against the new sign list, which separates the shapes; image: not seen here.

## 16 Dec 2026: R5463 read (contributed, issue #2533, Jakub Frąckiewicz; added 17 Dec 2026)

R5463 is catalogue 2410, one page, 37 rows, ASMi Carteggio Visconteo-Sforzesco cart. 1597 no. 163 (DECODE R5463, image I30503). Its own sign hand and key (split from catalogue 2404 for that reason), so it is kept as a part of its own, as R5464 is.

- **What was submitted.** A word-divided Italian reading with English of the whole page, built on prabal-rje's second-read transcription (`R5463_p_signs.txt`, 37 rows) and key (23 values), repository prabal-rje/branicki-1757 at commit 8adfb9ea0159dda5f4910bb3876f976a57e7a63f (`sforza-1597/`). Changes against his key, made by the contributor: 3 key values (G094 a to *con*, G112 and G047 l and e to *et*) and 13 single places from the DECODE image (9 by shape, 3 struck out, 1 kept as written). Files, copied unchanged under the MIT licence of his repository: `outside_KubaFracek_2026-12-16/r5463/` (edition, corrections, per-cell reading table, write-up, script). prabal-rje's own second-read files are not copied: his repository has no licence file, and the reply on the issue asks him to confirm that they may be added here (the script downloads them from the pinned commit, hash-checked).
- **Reproduced here** (17 Dec 2026, `run.py --fetch` in a scratch folder): 1,140 cells, 1,135 with a value, 23 distinct values (21 letters, *con*, *et*), basis key 1,110 / key change 17 / shape 9 / struck 3 / kept 1, *et* in 13 places; the edition equals the decode of the cells row by row. The text is Italian-like (e 166, i 128, a 119, o 87, r 86, n 68, t 59). The note under the text, "figure xxiij senza nulle", agrees with 23 values if the two dotted variants (s, n) are merged; the contributor says he decided that after reading the note, so it is not an independent test.
- **Count** (by the PR review of #2533 from the reading text, not by `docs/_replay.py`): 251 words. Ten contain a sign whose value was set from context (*con* three times, *conpagno*, *etiam*, *letera*, *fareti* twice, *haveti*) or a letter supplied ([p]er, row 21, where the cipher gives *mer*): 241 of 251 = 96.0 % without them. If the 8 standalone *et* are also counted as holes it is 233 of 251 = 92.8 %; we do not count them (one key value used 13 times with consistent sense). Read at the bar, narrowly.
- **Method.** Key recovered from the ciphertext alone by prabal-rje (first pass PR #494, `outside_prabal-rje_2026-11-12/r5463/`, a different and earlier key: our own refined key agreed with it on 48.8 % of signs, 669 of 1,372, see the check above); second read and the context refinements by the contributor. Not checked here: the DECODE image (the full-size image is refused to new accounts; the 1,671 px copy is too small for sign calls). One AI-assisted reviewer, no blind second transcription, and the reviewer knew the expected text (his own caveat). The three key values (17 cells) and the 13 single-place changes were proposed from the Italian context and then compared with the image, so the sense of those words is not an independent test of them.
- **Content.** The writer promises Messer Zohane Antonio, at the lord's wish and for the sake of the pupil's father, to teach him the cipher craft; he sends an easy cipher to solve and asks for the answer in the same one; he says that in thirty years in the craft he has never seen a rule for solving, but has heard that Zohane Antonio da Pavia has some in writing and would like to see them. The addressee and the third person share a name and the letter treats them as different people (an oddity, not resolved). Writer, pupil, father, lord and date are not identified. R5463 may itself be the easy cipher the letter announces; the text can equally refer to a separate enclosure.
- **Prior art.** First partial reading: prabal-rje (PR #494, Nov 2026, in this folder). No complete reading found by the contributor or by the review (web search for "Zohane Antonio da Pavia", "mestiero de zifrare", the ASMi cipher letters). Not consulted: Cerioni, *La diplomazia sforzesca* (1970); Cicco Simonetta's rules (Pavia, 4 July 1474) are not linked to this name.
- **Reading review.** Grade A, by the PR review of #2533 (an AI agent for the maintainers; not a person), 17 Dec 2026: 37 rows of continuous 15th-century Italian, cells join to the stated reading, one letter supplied; transcription not checked against the DECODE image.
- **Credit.** prabal-rje: transcription, key, first partial reading; Jakub Frąckiewicz (KubaFracek): reading, context refinements of the key, translation.

### Remaining gaps (R5463)
- the three key values (17 cells), the 13 single-place changes and the five cells without a value (3 struck out, 2 marks) not checked against the DECODE image by anyone but the contributor - blocker: workable; images: DECODE full-image permission needed (see R5464 above)
- whose error *l'errore del conpagno* means; writer, pupil, father, lord, date - blocker: workable
- Cerioni 1970 and the printed Sforza correspondence not consulted - blocker: needs-physical-access
- prabal-rje's second-read transcription and key are not in this folder until he confirms the licence - blocker: contributor reply

### Escalation (R5463)
- known-keys: none exists (the key was recovered from the ciphertext). Siblings: R5464 and R5465 have other hands. Print: Cerioni 1970 not seen. Key rebuild: done by prabal-rje and refined by the contributor. Image check: not done here.

### Transcription doubts (R5463)
- the 13 changed places (corrections.tsv): read as listed; checked by sense and by the contributor's shape reasons only; not seen on the image.
- the three value changes *con* (G094), *et* (G112, G047): read from context; the two *et* signs look like one on the image.
- the dotted s (twice) and the n with two dots below (six times): taken as quick forms of s and n.
- row 21 *mer* for *per* and the final *et*: kept as the cipher gives them.

## 17 Dec 2026 (later): families E2, F1, F4, H and J record moved to register-key targets (pointers; issues #2569, #2570, #2573, #2579, #2580)
- **Family F4 (catalogue 2411; R5465):** read with Federico da Montefeltro's key, Albertoni 97 f. 75r, in `targets/montefeltro1458/`. The 6 Nov split of F4 from R5464 (2409) was wrong: the same key sheet (issue review of #2579/#2581). Our first machine key and prabal-rje's partial decode (`outside_prabal-rje_2026-11-12/r5465/`) stay here and are credited there.
- **Family H (catalogue 2406; R5448, R5449):** read with the key with Otto del Carretto, Albertoni 97 f. 69v, in `targets/ottocarretto1458/` (R5448 read in part, burnt top). The family note "possibly a syllabic table" was right: f. 69v has a vowel-consonant group table.
- **Family E2 (catalogue 2412; R5433, R5435):** read with DECODE R5318 'Nicodemus' (Brice Dudout's identification) in `targets/tranchedini1451/`, a sibling of `targets/tranchedini1446/`.
- **Family J (catalogue 2408):** R5391 read in `targets/gradi1461/` with the key 'Cum nobili Blasio de Gradi'; Andrew Beling's `r5391_parallel_text.md` stays here: the small text at the foot is a decipherment of the cipher passages. R5380 and R5439 stay in 2408.
- **Family F1 (catalogue 2404; R5459, R5460):** read in `targets/gradi1461/` with the same Blasio de Gradi key. Correction to the 6 Nov notes below: the R5460 postscript reads *soto p(ro)misione de la fede che retornera de qui a uno meise* (not *pretensione de la fera ... mese*), and R5460 is cart. 1597 no. 160 (the leaf is marked 153), not "cart. 153". The 6 Nov text is kept as history.

- **Key sheet R5311 "Stephanus Taberna" (cart. 1597 no. 11):** the key of R5493 (cart. 1598 no. 19, `targets/capituli1520/`), matched on 17 Dec 2026: same paired-letter alphabet and word signs che = erit, ff = mi, tt = barred b (`targets/capituli1520/key_r5311.tsv`). R5313 is a pair-letter alphabet of the same kind with other values.
- **Family I (catalogue 2407) split, 17 Dec 2026 (issue #2603):** R5462 (no. 162) is a different cipher from R5453 (d-, 2- and cross-signs with small letters above, word stops; review of #2603, both images compared). It is read in part with a key Jakub Frąckiewicz recovered from the ciphertext, in `targets/r5462/` (93 of 103 cipher words). Catalogue 2407 is narrowed to R5453. The 6 Nov family list above is kept as history. The key-sheet search for R5462 found sheet no. 96 (R5396) built the same way with other values.

## 18 Dec 2026: family B (catalogue 2400), R5466 decoded in part, R5420 and R5441 transcribed (issue #2688; working material)
Jakub Frąckiewicz (with OpenAI Codex, GPT-6; no independent human reading), files in `outside_KubaFracek_2026-12-18/`. Not counted as read; no write-up.
- **R5466** (no. 166, I30510): decoded in part under a 30-label working key, **82 of 110 words (74.5%)**, 28 holes (`r5466/segmentation.txt`). Lines 1-6 build Italian sentences (*messere petro cara respondendo ad uno scrito in zifera quando partite me disse che haueua grato potere hauere separato parlamento*); lines 7-8 do not. The key began as a trial key from a Spanish 4-gram anneal (seed 2) in his own workspace and was refitted in Italian context, so no evidence for it comes from outside the text. Review (18 Dec 2026): the replay (`decode.py`) gives 10/10 rows as posted, the count recounts 82/110, and all 32 sample centres cut from our DECODE PDFs land on the labelled signs.
- **R5420** (no. 120, I30436): the submitted 54-label reading is **hypothetical** (22 labels split from context, six x variants among them, with no visible rule; the author withdrew it). Kept as the first-pass transcription (736 slots) and a reverted replay, 73 word slots and 91 holes in 164; not a reading.
- **R5441** (no. 141, I30471): preliminary sign transcription only. Mikael Hammarlind compared it with the image (issue #6008, 1 January 2027): the first and the second sign labelled *et* have different shapes, so they keep two labels and have no value. His own rereading has 428 units and 35 labels; it is not held here.
- Proposals, not checked: R5420 from Pietro da Gallarate and Giovanni Angelo Talenti at Naples, winter 1479-80; R5466 from (or about) Pietro Cara, the Piedmontese diplomat.
- Open (family B): R5466 lines 7-8 as continuous text, the values of ttg, nn and nt, the `+` null - blocker: workable; a fresh R5420 sign inventory without the contextual splits - blocker: workable; the other four records (R5434, R5438, R5454 and R5441 beyond its transcription) unread - blocker: workable. R5450, R5455 and R5458 were read in part on 30 Dec 2026, see the last section.
- DECODE: the R5466 and R5420 transcriptions are held until he agrees (asked on #2688).

## 30 Dec 2026: R5450, R5455 and R5458 read in part (PR #5430)
roiponn, files in `outside_roiponn_2026-12-30/`. Keys recovered from the ciphertext alone. Counts as strict exact words: R5450 104 of 110 (94.5%), R5455 131 of 149 (87.9%), R5458 49 of 70 (70.0%). R5455 and R5458 share one key; no other letter of the box is known to use it. In the summary of R5458, "in disguise", "trumpeter" and "Valdesturlo" rest on words counted as holes. The scans were not compared by the reviewer; no person has checked the readings.

## 2 Jan 2027: R5461 (catalogue 2405), key tests by Mikael Hammarlind, no reading (issues #5439 and #6020)

His reports, not checked on the image (DECODE needs a login) and with no transcription posted:
- Two transcriptions that do not agree: 150 signs in 51 forms (Muse, 30-31 Dec 2026) and 133 groups in 55 forms (30 Dec 2026, SHA-256
  `487c29c85d516bc328508006f5f6fcb1dc6d25c4a13dcf7c5add3637bd1242bb`; not a blind reading).
- The same four signs in a row stand at l. 2, signs 8-11, and l. 3, signs 22-25 (loop-y, triangle, barred h, crossed A). Five repeated
  three-sign groups; 2,000 shuffles within the lines gave three at most (p = 1/2001). So the repeats are not chance. No value follows.
- The Gazo key of 13 January 1461 does not read it (19 of 150 signs have a value). The Gradi key of 22 November 1458 (R2853 P97, the key
  of R5460) gives 21 of 133 groups by shape and no text.
- By eye no other record of catalogue 2405 has the four-sign group. That does not exclude a shared key.
Next: one agreed sign list, posted as a file, then the key sheets of Albertoni 97 with geometric signs.

## 2 Jan 2027: R5446 and R5452 (catalogue 2405), tests by Mikael Hammarlind, no reading (issues #6074 and #6114)

His reports (work by Muse, Meta AI), not checked on the image (DECODE needs a login) and with no transcription posted:
- **R5446** (no. 146, clear text and cipher mixed; verso with the address only). He describes it as a letter of Bianca Maria Visconti to Francesco
  Sforza; DECODE gives no names and the ground is not stated. Transcription of 1,095 signs in 51 forms, 3 illegible, SHA-256
  `a598e7d8e474ce252421d4efc82302a6e8f14d495f1826290554b9d7ce22549e`.
- R5436 (no. 136, clear, headed "da cifra") is not its plain text: none of 16 clear segments of three words or more occurs in it, and the matter differs.
- Six keys of Albertoni 97 (DECODE R2853), matched by the shape of the signs, give no text: P25 left ("Cum Ill.ma dna Blanchamaria Vicecomite"; value for
  79.6% of the signs), P27 right (Francesco Sforza, 26.6%), P99 left (31 January 1459, 63.9%), P71 right (1460, 46.9%), and the two keys of P107 right
  (King Ferdinand, 51.3% and 27.7%). In each test a shuffled key does better. Between 19 and 38 of the 51 forms had no partner on the sheet, so
  these tests are strong evidence against the keys only as far as the two sign lists were matched rightly. P107 left is the key of `targets/forlivio1459`.
- A homophonic solver that read a made-up text of the same size (47 of 51 signs) found nothing: 14.4% of the signs in words. He suggests that the common signs are words or names.
- **R5452** (no. 152): only 24 cipher groups (107 characters, 21 different, 89 of them figures or +) in lines 2, 4 and 5 of a clear page of 261 words, which begins
  and ends in mid-sentence. SHA-256 `1fa74c2b84db7eb905255336c6d5326ca4e9baac3d51f62f3df667f46ab04123`. The words between the lines are the writer's own additions,
  not a decipherment. One group (2e) occurs twice. The Sarzana key he calls B2 (cart. 1598) gives values to 9 of 21 signs and no text.
- None of the 24 groups occurs in R5473 (5,965 signs): that letter uses cursive letters, no figures. So R5452 and R5472-R5474 do not share a sign set, which is a reason to
  separate R5452 from the "letters-and-numerals" group; a common key is not excluded.
- In his labels for R5473, kz and k3 are one sign (159 places).
Next: the two transcriptions posted as files; for R5446 a solver that allows signs for whole words.
