# Toulon to Van Hogendorp, 30 July 1803 — DECODE R2034

Status: in progress. Read in part since 29 Dec 2026: `62 / 94` text groups sure (`0.660`), `56 / 84` words (`0.667`), see the section "Groups 70 to 103 are text" (issue #4900). Below 80% with one deciphered dispatch not yet aligned (Buys No. 10), so it stays in progress. The counts of 67 groups in the older sections took `763~` (group 69) as the end sign. Reconstructed from St Petersburg Legation dispatches paired with contemporary Foreign Ministry decipherments in Nationaal Archief `2.01.08` inv. `317` (1801) and `318` (1802–1803), including `DECODE R1942` (5 July 1803, exhibited at The Hague 28 July 1803 — two days before Toulon wrote `R2034`). Etienne Bourdeaux's 1801 Berlin dispatches (`R1944–R1946`) are proved to use a different Croiset codebook (`13 / 14` = `92.9%` of shared marked codes disagree), superseding the three words tentatively carried on 22 September 2026.

## Source

- Ciphertext: DECODE R2034, Nationaal Archief, The Hague, 1.02.13 (Legatie Rusland), inventory 208.
- The authenticated DECODE image was acquired as `IMG_R2034_I14728_P1.png`; `R2034_upright.png` is the lossless upright rotation.
- Clear text: “Den Haag 30 July 1803”, “Burger Minister!”, and the closing “Heil en Hoogachting! L. van Toulon”.
- The numerical body is transcribed in `ciphertext.txt` (110 groups).

## Key identification

The exact key survives. Nationaal Archief 2.21.227, item 335, describes a *Correspondentiecijffer* annotated:

> eerst voor den minister van Grasveld in anno 1799, nu in anno 1801 voor den Minister van Dedem, met de Ministers der Bataafse Republiek te Parijs en in Spanje … voor den Minister van Hogendorp te Petersburg 1803

The same object is described in the Croiset family archive, Nationaal Archief 2.21.045, inventory 34313 (old number 5187): a ten-page booklet with six written pages, instructions, and six loose sheets of code notes. The physical original was deposited with the Nederlands Postmuseum / Museum voor Communicatie (registration B1 392); the Nationaal Archief holds a photocopy. The catalogue currently marks it **PHYSICAL**, with no online scans.

The six written codebook pages explain the six series in the letter: unmarked numbers and numbers marked by a wave, caret, double stroke, overbar, or plus. Values range from 1 to 992. This is therefore an ordered dictionary code: the mark identifies the codebook page/series and the number identifies an entry.

## Same-key traffic (provisional notes of 20 Sept 2026; Berlin R1944–R1946 hypothesis refuted 29 Nov 2026 below)

DECODE R1942 is a two-page dispatch from Dirk van Hogendorp in St Petersburg to Maarten van der Goes, 5 July 1803 (NA 2.01.08, inventory 318). Its numerical groups use the identical six marks and range, so it is almost certainly traffic under item 34313. Its scans and prepared crops are in `../R1942/`. It supplies several hundred additional tokens for joint analysis.

DECODE R1944 (Etienne Bourdeaux, Berlin, 31 January 1801) is another strong candidate: its date and correspondents match the 1801 Dedem/Paris/Spain phase of item 34313, and DECODE notes that its nomenclator was probably devised by S. E. Croiset. Its two authenticated scans use the same six superposed marks as R2034.

In addition, the immediately following Bourdeaux dispatches R1945 (3 February 1801) and R1946 (7 February 1801) are marked **decrypted** and include contemporary plaintext solution sheets. Their authenticated scans are now downloaded and rotated. In the 20 Sept 2026 working hypothesis (refuted 29 Nov 2026 below: 13/14 shared marked codes disagree), they were treated as candidate same-key ciphertext/plaintext pairs for reconstructing item 34313. R1946 is now aligned across all 158 plaintext words, and R1944's misplaced solution is also aligned far enough to recover exact target entries. See `related_plaintext_pairs.md`.

The meaningful part of R2034 ends at group 69, `763~ = Einde des briefs`; groups 70–110 are deliberate random padding.  Directly verified target readings (provisional note of 20 Sept 2026; superseded 22 Sept and 29 Nov 2026 below):

`51~ = van` (groups 10, 39, and 62), `279 = en` (24),
`153 = Paul` (30), `222= = niet` (52), `43~ = zyne`
(53), `304~ = wegens` (58), and `380~ = de` (59).

These readings account for the start control which precedes the plaintext in
R1944–R1946.  Omitting that control shifts every apparent mapping by one and
produces false readings such as `51~ = men` and the impossible target sequence
“het Heer”; those provisional values have been withdrawn.

The target transcription was also corrected from `120` to `120~` after
reinspection of the authenticated image.

## Related but different key

DECODE R1891 is Croiset's small (under 500 entries) codebook for R. J.
Schimmelpenninck, Museum voor Communicatie inventory 34312. Its catalogue note
mentions later temporary reuse, but the photographed table cannot be R2034's
1–999, six-mark key. It remains a constructional analogue, not the target
table. R1925 is a decrypted 1799 letter using that related codebook; the
separate contemporary solution survives.

DECODE R1035, Nationaal Archief 1.02.13 inventory 228, is also **not** the target key. It is the much larger, seven-series codebook signed at The Hague on 5 August 1803, six days after R2034. Direct manuscript lookup was tested rather than inferred from metadata. It turns the opening groups into the disconnected sequence `ing | beh | hoe | voor | plus | ...`, and the following groups remain random Dutch/French dictionary entries. Several spot checks are unambiguous in the photographed number columns (for example `430~ = ing`, `336~ = beh`, `501 = hoe`, `1+ = voor`). This is a decisive negative control, not a partial reading. The apparent match `763~ = Einde des briefs` is a retained conventional control group shared by the related system; it does not make the vocabulary tables identical.

The R1035 instructions explain the random material before a `Begin des briefs` control and after an `Einde des briefs` control, but none of its six start controls (`404~`, `27"`, `847"`, `713^`, `325`, `17+`) occurs in R2034. That independently rules out R1035 for this letter.

## Prior-art checks

- Exact-name and exact-date web searches found no published decipherment.
- Searches of Satoshi Tomokiyo's Cryptiana index/domain found no Toulon, Hogendorp, or Batavian match.
- The printed 1943 *Correspondentie van Dirk van Hogendorp met zijn broeder Gijsbert Karel* concerns his brother and does not surface this official letter.
- J. A. Sillem's 1890 biography identifies several numbered ciphered dispatches by Hogendorp, but contains no 30 July letter from Toulon and no decipherment of R2034.
- Florentijn van Kampen's HistoCrypt 2026 reconstruction and repository concern the later inventory-228 codebook and its 1806-1810 traffic. They were checked in full and provide the decisive ruled-out comparison above, not the plaintext of R2034.

## Present result and next attack

R2034 is now securely transcribed and its key is identified archivally, but the plaintext is **not yet read**. A claimed plaintext based on R1035 would be false. The physical key remains offline, but the discovery of R1945 and R1946 provides a new recovery route from same-key known plaintext.

DECODE's authenticated record API adds a useful subject constraint: its
cataloguer notes that a private letter sent by the cipher clerk in his own
name is highly unusual and that the short message "can only pertain to matters
of encryption."  This also fits the replacement St Petersburg nomenclator
dated 5 August 1803, six days after this letter, but it is not itself a
plaintext recovery.

### Ruled-out digitized-key candidates

- DECODE's catalogue contains only three plausibly relevant Dutch key records for this period: R1891 (the much smaller 1798 Schimmelpenninck key), R1035 (the replacement St Petersburg nomenclator signed 5 August 1803), and R1038 (a 1765 St Petersburg nomenclator). There is no separate hidden catalogue entry for Croiset item 34313 / old number 5187. DECODE R5187 is an unrelated 1640--1669 Uppsala key.
- The complete downloadable R1038 transcription was tested against the seven secure R2034 anchors. It is not a reused assignment table: no R1038 variant of numeric base `51` means *van*, whereas the 1801 same-key solution fixes `51~ = van`. Other anchors also disagree (for example R1038's base-380 variants include *van* and *de Keizer*, not the exact target assignment `380~ = de`). R1038 is therefore useful only as a structural analogue, not as a decoding source.
- Web searches for the old inventory number `5187`, current Croiset inventory `34313`, the title *Correspondentie Cijffer*, and museum loan number `B1 392` found only the two official Nationaal Archief descriptions. Neither surviving copy has online scans.
- DECODE R1891 is indeed the immediately preceding museum item 34312, but its four image IDs are followed directly by the two images of unrelated R1892; there is no unattached 34313 scan hidden in that upload sequence. DECODE record R5187 is likewise unrelated (a 1640--1669 Uppsala key).
- DECODE R1943 (Valckenaer, 1799) has a surviving French plaintext and was
  tested as another possible known-plaintext source.  It is a different
  assignment table: repetition in its solution independently fixes its
  `907^` group as *sera*, whereas the exact 1803 R1942 quotation fixes the
  target table's `907^` as *zoo*.  Numerical and mark similarity therefore
  reflects the shared Croiset construction, not reuse of the same key.

### Additional same-key quotation recovery

Sillem's biography explicitly cites R1942, dispatch no. 12 of 5 July 1803, for the passage in which Hogendorp calls Vorontsov's attitude *zoo wonderlijk*. The R1942 ciphertext contains the unique adjacent pair `907^ 934"` at that point. This gives high-confidence (not clerk-solution-level) assignments `907^ = zoo` and `934" = wonderlijk`. They fill R2034 plaintext words 50 and 18 respectively.

1. Transcribe and align the contemporary plaintext/ciphertext pairs R1945 and R1946, then apply every recovered group directly to R2034.
2. Finish and independently verify transcriptions of R1942 and R1944 for additional repeated groups.
3. Test all 720 possible orders of the six marked pages under the assumption that the vocabulary is alphabetically ordered.
4. Solve the resulting monotone word-substitution problem jointly across the messages with an early-19th-century Dutch word/phrase language model.
5. If known plaintext and statistics still leave gaps, request digitization of NA 2.21.045/34313 (or 2.21.227/335 / Museum B1 392); the surviving key would make the reading mechanical.

## Files produced in this pass

- `transcription.txt`: 110 code groups with all six superscript marks and the one grammatical trailing dash.
- `R2034_upright.png` and `cipher_crop_2x.png`: inspection derivatives of the authenticated DECODE image.
- `decode_r2034.py` / `decoded_tokens.json`: partial-codebook comparison harness and output.
- `extract_key_cells.py` / `key_context_line*.jpg`: reproducible manuscript lookups used to reject R1035.
- `prepare_related_images.py` / `R1944_*`, `R1945_*`, and `R1946_*`: upright derivatives of authenticated same-key traffic and plaintext sheets.
- `related_plaintext_pairs.md`: provisional transcription and group alignment from the newly found known-plaintext records.

## Session of 21 September 2026: same-key known plaintext exhausted

- **R1945 read in full** (`R1945_transcription.txt`): 187 groups against a 152-word contemporary solution. The opening
  is `871` (start control) `914+ Caraman`, `803+ verzekert`. The earlier table in `related_plaintext_pairs.md`
  (`814+`, `303+`, `719`) misread these. A one-to-one alignment drifts: `273~`, `733~`, `916=` and `977=` each
  recur on different words. So the solution sheet is not a word-for-word match of the cipher (phrase entries,
  omitted words or re-wording). Only one R2034 group recurs with the same mark, `222=`, and it lands near
  "observatie, dat". That is not proof against `222= = niet` (R1946), but the value should be re-checked if
  the key is ever seen. Bases shared with a *different* mark (670, 37, 394, 202, 145, 44, 410, 99) are
  different entries and give nothing.
- **R1946 cipher page 4** (words 1–40) re-read: homophones are in use (Heer = `453=` and `370~`), and none of these
  groups occurs in R2034's meaningful part.
- **The series are not alphabetical** (~ series: 297 Men, 370 Heer, 500 dat, 580 de, 733 zeer, 884 waar), so
  plan items 3–4 (page-order/monotone alphabet solving) cannot work. With 58 of 67 words appearing nowhere in
  the surviving same-key traffic, a language model has nothing to anchor them to.

**Status: in progress. Blocked (offline key).** R2034 stands at 9/67 words. The only way forward is the
physical key, NA 2.21.045 inv. 34313 (duplicate description NA 2.21.227/335, Museum voor Communicatie B1 392):
request a scan.

## Session of 22 September 2026: transcription corrected, 1801 letters re-read, earlier values withdrawn

**R2034 re-transcribed** (`ciphertext.txt`; the 20 Sept version is kept as `ciphertext_2026-09-20.txt`). Ten
groups were misread before: 336~ (not 336^), 897" (894"), 880^ (080^), 859~ (839~), 528- (320-), 145^ (115^),
616+ (666+), 215- (245-), 625- (625"), 188- (180-). The doubtful ones were checked at full zoom. The faint stroke
under 227 is the wave of 909~ in the next line. There are 110 groups, 103 of them distinct. 430~ opens the letter,
763~ closes it at group 69, and the 67 groups between them carry the text.

**R1946 and R1944 transcribed in full and aligned with their solution sheets** (`R1946_transcription.txt`,
`R1946_solution.txt`, `R1946_alignment.tsv`, and the same three files for R1944).
- R1946 (Bourdeaux, Berlin, 7 Feb 1801, no. 20) has 202 groups against a 158-word solution. The alignment is strictly
  one group per word from the start control 357" to word 150. Group 142, 153=, falls on *Paul* and group 151, 222=, on
  *niet*, which confirms it. The groups after "niet" are the end, the end control and 42 padding groups. The
  solution reads "de Heer van **Krudner**", not Lucchesini. Two dots above a figure (e.g. 974 = *De*) are a separate
  mark from the double stroke. The agent merged them into ", which probably explains some of the 13 groups that
  land on two different words.
- R1944 (31 Jan 1801, no. 16; its solution is misfiled as R1946 image 3) has 115 groups against a 77-word solution.
  The subject is a stolen cipher: Rosencrantz's cipher was copied by a servant, the bureau was broken into, and
  Schuez goes to St Petersburg with a new cipher. The alignment is certain only in stretches: 927+ = *Cyffer* (three
  times), 237" = *zyn*, 480^ = *dat*, 335^ = *van*, 453= = *Heer*. Two runs of 13 and 8 groups have no counterpart
  in the solution.
- A spot check of R1946 page 4 line 1 against the image confirms the agent's readings
  (357" 974 453= 444= 429= 81^ 580~ 370~ 957~ 421=).

**The 20-21 Sept anchors do not survive.** Neither full transcription contains 51~, 380~, 43~, 279 or 304~ where
the earlier alignment put them. In R1946, *van* is 444=, 957~, 61~ and others; *de* has many groups; *wegens* is
564~. *Paul* is 153= with a bar, but R2034 has a bare 153 (checked on the image). The earlier table in
`related_plaintext_pairs.md` rested on partial readings that were never saved as transcriptions, and it cannot be
reproduced. Withdrawn: 51~ van, 279 en, 153 Paul, 43~ zyne, 304~ wegens, 380~ de. Sillem's "zo wonderlijk" pair
(907^ 934" in R1942) is kept only as a conjecture. Sillem paraphrases dispatch no. 12, and nothing in the print ties
the phrase to a particular point in the cipher.

**What R2034 now has** (same number and same mark in a solved 1801 letter):

| Group | R2034 position | Value | Source | Grade |
| --- | --- | --- | --- | --- |
| 222- (overbar) | 52 | niet | R1946 word 150, confirmed by the Paul/niet anchors | high |
| 394 | 6 | handen | R1946 word 111 | high |
| 58 | 29 | brengen | R1944, last word of the text | medium |
| 907^, 934" | 51, 19 | zoo, wonderlijk | Sillem paraphrase of R1942 | conjecture |

Groups in R2034's padding also recur: 205- = *gantschelyk* and 458+ = *ook* in R1946, and 239" = *antwoord*. They
confirm that this is the same code, but they add nothing to the text. Same numbers under a different mark are
different entries and give nothing.

**Other leads closed this session**
- R1035 (the 5 Aug 1803 book, Van Kampen's 1,849-entry `Nomenclator.csv`) was tested under all 2,520 assignments of
  R2034's five marks to R1035's seven series (7x6x5x4x3 = 2,520). Coverage is at or below a random-mark baseline (natural mapping 22%, random
  28%). The best mapping's "met Zijne Keizerlijke Majesteit" is one phrase entry (324+) beside two empty cells: an
  artefact. None of the old 1801 values fits any R1035 series either. R1942 is also at chance against R1035
  (25% vs 26%), so its July 1803 dispatch is not in that book.
- DECODE records not yet looked at: R1926 (Schimmelpenninck, London, 28 Feb 1803, decrypted) marks individual
  digits (°, /, ^, bars), so it uses a different key. It is probably of the R1891 kind, 34312. R1947 and R2053 are
  Van Dedem 1789 four-digit letters, and R1033 is Six van Oterleek 1808 in R1035. None is in 34313.
- R1038 (1765 St Petersburg key) was re-tested because its earlier rejection rested on the withdrawn anchors. It
  still fails. Its parsed key (`targets/deswart1782/R1038_key_parsed.tsv`) has no entry for *niet*, *handen* or *brengen*,
  and it marks individual digits rather than whole groups. R2032, R2051 and R2052 are the 1784-86 Rechteren-family
  known pairs (deswart1782), from another key.
- R2034 and R1942 share 51~, 934", 279, 756~, 153, 686+, 907^, 304~, 380~ and 144~, scattered and never in the same
  order. So Toulon is not re-enciphering a passage of Hogendorp's dispatch.

**Why this is closed.** R2034 is 67 words long. Only three of them can be fixed from the surviving same-key
plaintext (R1944-R1946). The code is a word code in six non-alphabetical series (see 21 Sept), homophonic, with
roughly 6,000 cells. A short letter in it cannot be read without the book. The book is NA 2.21.045 inv. 34313 (old
5187; photocopy at the NA, original Museum voor Communicatie B1 392), also described at NA 2.21.227/335. It has not
been digitised. A scan of its six written pages would make the reading mechanical.

## Session of 29 November 2026: St Petersburg item-34313 corpus located in NA 2.01.08; Berlin R1944–R1946 refuted; 27 sure + 10 probable groups decoded

### 1. Archival discovery in Nationaal Archief `2.01.08` inv. `317` and `318`

Although the physical booklet of Croiset's *Correspondentiecijffer* (`NA 2.21.045 inv. 34313` / Museum voor Communicatie `B1 392`) is not digitized, its archival annotation (`voor den Minister van Hogendorp te Petersburg 1803`, and earlier for the Batavian mission in St Petersburg from 1801) pointed directly to the public CC0 IIIF scans of the Batavian Foreign Ministry's incoming Russia files: Nationaal Archief `2.01.08` (*Ministerie van Buitenlandse Zaken 1796–1810*), inventories `317` (St Petersburg 1800–1801) and `318` (St Petersburg 1802–1804).

Sweeping inventories `317` and `318` located **eight St Petersburg ciphered dispatches** written in the six-series marked numerical code of `R2034`, each filed immediately beside its contemporary Foreign Ministry decipherment (`3,713` cipher groups in total):

1. `NL-HaNA_2.01.08_317`, scans `0367–0368` (decipherment `0369–0370`): Willem Buys, No. 24, St Petersburg, 3 July 1801 (`314` groups).
2. `NL-HaNA_2.01.08_317`, scans `0410–0414` (decipherment `0415–0418`): Willem Buys, No. 30, St Petersburg, 4 August 1801 (`654` groups).
3. `NL-HaNA_2.01.08_318`, scans `0251–0255` (decipherment `0256–0260`): Willem Buys, St Petersburg, 1 January 1802 (`823` groups).
4. `NL-HaNA_2.01.08_318`, scans `0176–0180` (decipherment `0177–0178` interleaved): Willem Buys, St Petersburg, 30 March 1802 (`926` groups).
5. `NL-HaNA_2.01.08_318`, scans `0063` (decipherment `0064`): Willem Buys, St Petersburg, 7 September 1802 (`373` groups; **held out** from the 7-dispatch `HIGH` key for blind validation).
6. `NL-HaNA_2.01.08_318`, scans `0368–0369` (decipherment `0370–0371`): Dirk van Hogendorp, No. 12 (`DECODE R1942`), St Petersburg, 5 July 1803, **exhibited at The Hague 28 July 1803** (`287` groups).
7. `NL-HaNA_2.01.08_318`, scan `0447` (decipherment `0448`): Dirk van Hogendorp, No. 33, St Petersburg, 18 October 1803 (`112` groups; Hogendorp continued using item `34313` in October–December 1803 before courier delivery of the 5 August 1803 replacement book `R1035`).
8. `NL-HaNA_2.01.08_318`, scan `0478` (decipherment `0479–0480`): Dirk van Hogendorp, No. 43, St Petersburg, 6 December 1803 (`224` groups).

Other Batavian legation files mentioned in the `34313` archival note were also inspected in `NA 2.01.08` and ruled out as different codebooks: Paris (`inv. 214`, Schimmelpenninck: per-digit marked code `34312`), Madrid (`inv. 328`, Meyners: five-series code lacking `^` and `"`), and Constantinople (`inv. 347`, Dedem 1803: first described here as a seven-series code with double overbars; the pre-registered PREREG-347b test of PR #1575 (Brice Dudout, 9 Dec 2026, pass 0.886) shows it is the five-series marked nomenclator of `dedem1799` (DECODE R1895), extended; see `targets/dedem1799/NOTES.md` section 5). Either way it is not item `34313`.

**One more dispatch with its plain text, not aligned (minimumnz, issue #4122, 26 Dec 2026).** `NL-HaNA_2.01.08_318`, scans `0313` right and `0314`: Willem Buys,
No. 10, St Petersburg, 1 April 1803, about `176` groups, in French, with the plain text beside it. The review opened scan `0313`: number, date and marked groups are as
described; scan `0314` was not opened. Also `inv. 124`, scan `0067` left: the minister's own letter to Hogendorp of 30 July 1803, in clear, which mentions Toulon's enclosed letter (contributor's
note, not checked).

### 2. Refutation of Berlin `R1944–R1946` and Sillem's `R1942` paraphrase conjecture

Four blind alignment passes across the seven St Petersburg training dispatches (`3,340` groups; `stpetersburg_alignments.tsv`, containing zero rows from `R2034` or the September 1802 holdout) yielded `121 / 128` (`94.5%`) stem agreement across multi-dispatch `HIGH` codes; excluding the `7` discordant codes leaves **`457` conflict-free `HIGH` lexical entries** (`100%` internal stem agreement). Comparing those `457` St Petersburg lexical entries against Etienne Bourdeaux's 1801 Berlin alignments (`R1944_alignment.tsv`, `R1946_alignment.tsv`, in their native `=` overbar notation) shows **`13` disagreements out of `14` shared marked codes (`92.9%` mismatch; only `912^ = geen` coincides)**:

- `222-` (`222=`): occurs immediately after `907^ = staat` at `317_N30_Aug1801@600–601` (`Staats Minister`) and inside `l'inscription` (`317_N24_Jul1801@63`), **not** Berlin's `niet`.
- `297~`: `eene` / `een` in St Petersburg (`R1942@260`, `Buys_Sep1802@141, @358`), **not** Berlin's `Men`.
- `337-` (`337=`): `toe` in St Petersburg (`R1942@273`, `Buys_Jan1802@521`), **not** Berlin's `die`.
- `58`: occurs in `Romanzoff` / `Woronzoff` spans (`Buys_Mar1802@50, @658`), **not** Berlin's `brengen`.
- `394`: unattested in St Petersburg; Berlin's `handen` comes from Bourdeaux's separate Berlin codebook and is withdrawn.
- `907^ 934"` in `R1942`: the contemporary decipherment of `R1942` (`318_0370`) reads `Men kan staat maaken, dat` at `R1942@59–63` (`907^ = staat`, `934" = maaken`, the latter confirmed `3x` across `R1942@62` and `Buys_Mar1802@119, @815`); `zo wonderlyk` stands 22 groups later at `R1942@83–85` (`288 954= 772"`).

### 3. Zero-leakage statistical controls on the 7-dispatch `HIGH` key (`verify_item34313.py`)

Because shuffling a word-level codebook permutes real Dutch words (`staat`, `maaken`, `tusschen`) and preserves internal Dutch character 4-grams within each word, character n-gram swap tests (`docs/_validate.py`) are underdetermined on sparse word codes (`tokens_per_type = 1.08`). All statistical controls below evaluate strictly the zero-leakage 7-dispatch conflict-free `HIGH` lexical table (`457` entries; `0` `R2034` tokens, `0` `Sep1802` tokens, `0` manual unlocked-span promotions):

1. **Primary validation — blind held-out dispatch control (`NL-HaNA_2.01.08_318`, scans `0063–0064`, W. Buys, 7 Sept 1802, `373` groups):** Applying the `457`-entry 7-dispatch `HIGH` key cold to the active body (`pos 7–364`, after `pos 1–5` `<pad>` and `pos 6: 506+ = <start>`) yields `89` decoded tokens (`80` distinct types), of which `75 / 89` (`84.3%`) match words in the contemporary Ministry decipherment (`1,000` shuffled keys: `45.88% ± 5.37%`, `z = +7.14`), and **`60 / 89` (`67.4%`) align monotonically left-to-right (`LCS`)** against `18.45 ± 2.06` (`max = 25`, **`z = +20.18`**, `p = 0.0010`).
2. **Target consistency check on `R2034[2..68]` (two segmentations reported):** Scored against a strictly Dutch `13`-file `1782–1801` diplomatic corpus (`564` contiguous non-gap Dutch segments, `6536` words, `5972` within-segment bigrams; `0` English/French headers or framing, `0` `R1944`, `0` St Petersburg `1801–1803`, `0` `R2034`), all `11` adjacent `HIGH` code-group pairs achieve `LL = -60.248` vs `-79.923 ± 7.580` (`z = +2.60`, `p = 0.0030`, leave-one-file-out worst `p = 0.0689`); under compound segmentation—where `R2034@58–59` (`304~ = ik`, `380~ = en`) are syllabic suffixes inside `[?gebruiken]` rather than standalone words—the remaining `9` standalone `HIGH` word pairs score `LL = -52.625` vs `-65.389 ± 6.956` (`z = +1.83`, `p = 0.0370`, leave-one-file-out worst `p = 0.2507`).

### 4. Separation of sure (`HIGH`) tokens, `[?...]` unlocked-span proposals, and `decoded, not read` state

On code-group tokens (`decryption.txt`, `validation.tsv`), **`27` of `67` active cipher groups (`0.403`, `25` distinct codes)** resolve in the conflict-free `HIGH` key. Ten additional active groups of `R2034` (`739 = [?eene]`, `37 = [?wijze]`, `194^ = [?over]`, `751~ = [?geen]`, `324- = [?te]`, `824- = [?voor]`, `222- = [?-s]`, `519~ = [?ge-]`, `924+ = [?-bru-]`, `727"_ = [?Ministers]`) recur in `LOW`/unlocked spans of the St Petersburg dispatches—including the exact consecutive three-group sequence `519~ 924+ 304~` inside the six-word span `voorzichtigheid en bedaardheid gebruik gemaakt van` (`318_Buys_Jan1802@44–46`) and the consecutive two-group sequence `907^ 222=` (`907^ = staat`) at `317_N30_Aug1801@600–601`. In `reading.md` and `translation.md`, joining the two multi-group compounds `51–52` (`[?Staats]`) and `56–59` (`[?gebruiken]`) leaves `24` standalone sure `HIGH` words and `39` holes (`9` `[?...]` doubtful words + `30` `[...]` open groups) = `24 / 63` (`0.381`) sure whole-word slots. Because `30` open groups interrupt every sentence, `R2034` is recorded as `decoded, not read` (`CONTRIBUTING.md`). Also noted: comparing `ciphertext.txt` (`22 Sept 2026`) with `ciphertext_2026-09-20.txt` shows an eleventh change at padding position `82` (`739~` -> `739`) beyond the ten listed in the `ciphertext.txt` header.

## Six more pairs of inv. 318 (23 Dec 2026)

**State: still decoded, not read.** Sure groups go from 27 to **34 of 67** (31 of 63 word slots, 0.492); 9 probable, 24 open. The counts above this section describe 29 Nov 2026 and are left as they were; `decode_r2034.py` and `verify_item34313.py` reproduce that earlier stage.

Material: six dispatches of Hogendorp's legation in NA 2.01.08 inv. 318 that `stpetersburg_alignments.tsv` does not use, each followed by the Ministry's decipherment: nos. 21, 27, 35 and 39 (1803), April 1804, September 1804. Scan numbers: see the table below. Files in `pairs_2026-12-23/` (notes there in French). The key is Croiset's item 34313 as rebuilt on 29 Nov 2026 (work brought by @tttzqw); it is unchanged, and the new values are in `key_additions_2026-12-23.tsv`.

Scans of inv. 318 (viewer number; L and R are the left and right halves of the double page):

| Dispatch | Cipher | Clear |
| --- | --- | --- |
| no. 21, 19 Aug 1803 | 0413 R, 0414 L, 0416 R | 0414 R, 0415, 0416 L |
| no. 27, 27 Sept 1803 | 0429 R, 0430 L | 0430 R, 0431 L |
| no. 35, 25 Oct 1803 | 0453 R, 0454 L | 0454 R, 0455 L |
| no. 39, 15 Nov 1803 | 0465 R, 0466 L | 0466 R, 0467 L |
| April 1804 | 0528 R | 0529, 0530 |
| no. 81, Sept 1804 | 0594 R | 0595 |

1. **Two readers.** Cipher and clear were each transcribed twice from the images, the second time by an agent that had not seen the first. The two cipher readings agree on 83 to 96% of groups; a group counts only where both agree. The two clear readings differ in 23 places, nearly all spelling (`clairs/` and `clairsB_*.txt`).
2. **Same code?** The published key alone, in word order, against 1,000 shuffled keys: z = 33.9 (no. 21), 17.2 (27), 23.8 (35), 29.8 (39), 20.7 (April 1804), 17.3 (Sept 1804), p = 0.001 each. The 1804 dispatches still use this code.
3. **Values.** Five pieces gave 170 values by a rule set in advance: the same word at two places or more, or one place between two known words with equal numbers of groups and words. The protocol was hashed before transcription. Two addenda, written after the training values and the places of the target's codes in the training pieces had been seen, but before no. 39 was aligned, made rule (a) mechanical and rule (b) stricter.
4. **Held-out test, run once on no. 39.** 27 groups carry a new value; **23 fall on the right word (0.852)**; 1,000 permutations of the new values give 1.46 on average, 6 at most, p = 0.001. Thresholds set in advance: at least 10 groups, 0.80, p at most 0.01. Passed. With the second reader's clear text instead (a check made afterwards, not a new test): 21 of 24, p = 0.001, and the same seven values for R2034. Expect about one new value in seven to be wrong.
5. **R2034.** Applied as they stand: `394` Berlyn, `526^` eene, `670` op, `194^` over, `58` zo, `751~` geen, `324-` te. `194^`, `751~` and `324-` confirm proposals of 29 Nov. `394` and `526^` rest on a single place each. `461-` [?stellen] and `326-` [?tegenwoordige] are probable only. `727"_` = Minister also comes out of no. 39 but was never tested, so it stays [?Ministers]. `43~` stays open: the pairs disagree.

After the test no. 39 joined the other pairs and gave the untested STAGE2 values. Eight earlier values were not confirmed at that point and are marked CONFLICT.

**Correction after review (23 Dec 2026, PR #3399).** Our two copies of the cipher were both made from images 1,000 pixels wide per double page. The archive gives these scans at 5,000 pixels. The maintainers compared parts of nos. 21 and 27 with the large scans (0413, 0416, 0430): **where our two copies agree, 21 of 377 groups are different on the image** (5.6%). Agreement between the two copies is therefore not enough: both can make the same mistake.

- The seven values used for R2034 (`394`, `526^`, `670`, `194^`, `58`, `751~`, `324=`) were each seen by the maintainers on the large scans and are right. They are the only ones still marked SURE in `key_additions_2026-12-23.tsv`. All the others are marked "not checked on the large scans"; the tier they had before is kept in the column `tier_first_test`.
- Three codes are corrected in that file from the maintainers' reading: `808^` (nog) is `308^` on scan 0430, which the key of 29 Nov 2026 already has as *noch*; `836=` (heb) is `836~` and `85` (nota) is `85^`, both on scan 0413. We looked again at our own 1,000-pixel images: the first figure of `308^` can be read as a 3 there; the marks over `836` and `85` are too small to decide. We have not seen the large scans ourselves.
- The files in `pairs_2026-12-23/` are unchanged and still hold the uncorrected codes: they are the record of the first test. The 170 values and the score of 23 of 27 on no. 39 belong to that record. The test was not run again.
- The maintainers did not check nos. 35 and 39 or the two dispatches of 1804 on the images. The six dispatches had not been copied again from the large scans when this was written; see the next section.

R2034 stays at 34 of 67 groups at this stage.

## The six dispatches copied again from the 5,000-pixel scans (24 Dec 2026)

**State: still decoded, not read.** R2034 goes from 34 to **35 of 67** sure groups (32 of 63 word slots, 0.508); 9 probable, 23 open. Where this section and the one above differ, this one is right.

1. **Readers.** The eleven scans in the table above were taken at 5,000 pixels. Two agents copied all 2,204 groups, each alone, without key, clear text, earlier copy or purpose. They differ on 3 groups and share 8 doubts; a third agent, who did not know their answers, looked at those enlarged, and two readings out of three were kept (`pairs_2026-12-24/readers/`). The readers are AI agents of one model; no person has checked. The clear texts are those of 23 December.
2. **What was wrong in the first copies.** Our two copies of 23 December agreed on 1,952 of these groups: **132 of them (6.8%) are different on the large scans**. The maintainers had found 21 of 377 (5.6%) on part of them. Their three corrections (`308^`, `836~`, `85^`) come out the same here.
3. **Same rule.** Scripts, rule and thresholds of 23 December, unchanged; protocol hashed before the readers started (`pairs_2026-12-24/PROTOCOLE.md`, French, the whole file as hashed; part A is this folder; no outside time stamp). The published key fits every dispatch better than before (z = 17.6 to 40.0; it was 17.2 to 33.9).
4. **Values.** The five training dispatches give 211 values (170 before): 150 of the old ones with the same word, 61 new, 20 gone, none with another word (`751~` is now spelled *geene*, before *geen*: the clear has both).
5. **No. 39 again: a second run, not blind.** It was already used on 23 December, and we knew its result. 39 groups carry a new value and **35 fall on the right word (0.897)**; 1,000 permutations give 2.17 on average, 7 at most, p = 0.001. The thresholds (10 groups, 0.80, p 0.01) are met. It was 23 of 27. This shows that the rule holds on the corrected copy; it is not a new held-out test.
6. **List.** `key_additions_2026-12-24.tsv` replaces the list of 23 December: 201 SURE, 40 STAGE2 (untested), 7 PROBABLE, 10 CONFLICT. About one SURE value in ten may be wrong.
7. **R2034.** The seven groups added on 23 December stay (`751~` is left as *geen*). New: **`43~` = correspondentie** (position 53). It had stayed open because two places disagreed; at n27@16 (*Courier*) the group is `45~` on the large scan. The value rests on one place (April 1804, group 90: "de correspondentie van den Engelschen Minister"). Seen afterwards: it fits the order of the wave series, `30~` Conferentie, `43~`, `44~` Cour, `45~` Courier, `51~` Cyffer. The maintainers looked at this group on the large scan on 23 December 2026 (0528 R, seventh cipher line, between `373~` and `696=`): it is `43~`.

To run it again: put the scripts and `clairs/` of `pairs_2026-12-23/` beside `pairs_2026-12-24/transcriptions/` in one folder inside this target, then `test_code.py n21 n27 n35 avr04 sep04 n39`, `geler.py`, `test_n39.py`, `geler_e2.py`, `cible.py`.

Not done: W. Buys's dispatch of April 1803 (clear text in French) was not read; inv. 318 was looked through at small size on 26 Dec 2026 by minimumnz (issue #4122) and by Team CIARA (issue #4090, 706 scans): besides Buys's No 10 only a half-sheet on scan 0432 right turned up, 24 groups and the close of a letter by Van Hogendorp, with no decipherment seen; a line or two of cipher inside a clear letter can have been missed; no further place was found for `859~`, `877-`, `585^`, `51` or `897"`; no edition was searched for these six dispatches, and nothing is claimed about their being known.

Prior art checked 23 Dec 2026: DECODE's public list (search "Hogendorp") shows R2034 and R1942 as non-decrypted; no open pull request touches this folder; `na_hits.jsonl` has no line for 2.01.08 inv. 318 or 1.02.13 inv. 208 (line 4108 is 1.02.13 inv. 226).

## Columns of 77 rows (25 Dec 2026)

Team CIARA (issue #3907) noticed that the numbers of words that belong together often lie a multiple of 77 apart under the same mark. Counted again
here from `key_item34313_stpetersburg.tsv` (457 values of class HIGH): of 168 pairs of related values under one mark, 22 lie at a multiple of 77.
The next best spacing gives 11, and 2,000 shuffles of the numbers give 2.8 on average and 10 at most. Between different marks there is nothing to see
(47 of 693). So the code book was very probably written in columns of 77 rows. In number order the series are not alphabetical (see the session of 21 Sept);
inside a column they are (next section). It changes nothing in the reading or the count of R2034.

## Alphabetical order inside the columns (issue #4090, 26 Dec 2026)

Team CIARA found that the words run in alphabetical order down each column of 77 rows, in rows 1 to about 61. The rows below hold short common words. The list starts again at an earlier word at the top of each column, which is why a series looks unordered when it is read by number. This corrects the statement of 21 September that the order cannot be used.

Counted again by the maintainers' AI agent from the 457 values of class HIGH and the 201 SURE values:

- Pairs of words in one column (rows 1-61) that stand in alphabetical order: 0.888 of 1,385 at a length of 77. The next best lengths are 76 (0.781) and 78 (0.755); half would be chance.
- SURE values against the nearest HIGH values above and below them in the column: 61 of 79 lie between the two (77%), against 11% on average and 22% at most in 500 shuffles. With a neighbour on one side only, 59 of 65 are on the right side.

So the order narrows a word but does not prove it: about one in four falls outside. The limit of 61 rows was chosen after looking at the values.

**Five proposals for R2034.** The order and the sense agree. They are written `[?...]` and count as holes; the sure count stays 35 of 67.

| code | column, row | neighbours in the column | proposal |
|---|---|---|---|
| `897"` | 11, 50 | *mogelyk* (40), *naúw* (51) | `[?naar]` |
| `51` | 0, 51 | *zeide* (50), *zelve* (52) | `[?zelden]` (rests on a bare 51; with a wave, `51~`, it would be *van*) |
| `859~` | 11, 12 | *geval* (10), *geweest* (14); column 12, row 12 is *gevonden* | `[?gevonden]` |
| `585^` | 7, 46 | *Raad* (37), *reeds* (47); column 6, row 47 is *reedenen* | `[?reden]` |
| `877-` | 11, 30 | *verspreidt* (28), *voeden* (45); column 10, row 30 is *vertrouw* | `[?vertrouwen]` |

A deciphered dispatch with one of these codes would settle it. Analysis: Team CIARA, with Claude Opus 5.5. No person has checked it.

The four scripts are in `order77/` (Team CIARA, CC BY 4.0, comment of 26 December 2026). The maintainers changed one thing: they read the files of this folder and not the copies on GitHub. Run here on 26 December 2026, `order77_test.py` gives the same 0.888 of 1,385 pairs, 61 of 79 and 59 of 65. Its shuffle test is another one than ours (words exchanged only within one mark): 14.6% on average and 26.6% at most in 2,000 runs.

## Groups 70 to 103 are text (issue #4900, 29 Dec 2026)

minimumnz, with Claude, showed that `763~` (group 69) is not the end of the letter and that groups 70 to 103 go on with it. The "end sign" had been taken over from R1035, which is another code book; no St Petersburg dispatch has `763~`. The table, the reading and the notes are CC BY 4.0.

**Why.** 14 of the 41 groups after `763~` already had a value in our key, among them *vertrek, is, mede, wanneer, goed, gelegenheid, over, van, Nieuw, zijn, worden*, in an order that makes sense. We counted the 14 again. New values from the deciphered dispatches fall into the gaps.

**Checked in review (29 Dec 2026, AI agent).** All 110 codes of the table equal `ciphertext.txt`. The 18 groups with a new sure value (17 codes; *eene* twice), and `239"`, were looked up in our copies of the paired dispatches:

| Code | Word | Place in our files |
|---|---|---|
| `739` | eene | Buys Mar 1802 @818, after `679"` bij: "bij eene gepaste geleegenheid" |
| `37` | wyze | n21 @169 "ten be-wyze daar van" |
| `11` | waartoe | n35 @83 "zal brengen, waar toe ook het" |
| `326-` | tegenwoordig | n21 @223 "in de tegenwoordige omstandigheden" |
| `324-` | te | n21 @601, @630 "zo veel te meer", "te trachten te verkrygen" |
| `461-` | stellen | n21 @180, @660 "voor-stellen" |
| `519~` | ge- | n27 @43 "ge-houden", n39 @27 "ge-grond", n21 @109 |
| `727"_` | Ministers | n39 @277 "een ander Minister van Frankryk" |
| `99~`, `693~` | dien-ende | n21 @48 "dien-aangaande"; Buys Mar 1802 @135 "steun-ende" |
| `123"` | hetwelk | n21 @75 "ingegeven, het welk ten gevolge" |
| `80"` | genomen | n21 @232 "zich voor-genomen had"; Buys Mar 1802 @125, @487 |
| `239"` | ik | n27 @47 "Egter heb ik er weeten"; n21 @598 "vermeene ik zo veel". The value *bereiken* in the key was wrong |
| `188-` | tot | n27 @101 "geene principes tot bases" |
| `811"` | mogt | n21 @306, n39 @305 |
| `977+` | daarvan | n39 @156 "het gelukken daar van"; n21 @198 |
| `461~` | te | n27 @74 "te hebben willen"; n35 @13 |
| `29` | willen | n27 @76 "hebben willen onder-werpen" |

**Count.** Text groups 8-74 and 77-103: 94, of which 62 sure, 23 placed by column and sense (P), 6 guesses (G), 3 open. In words 56 of 84 are sure (0.667); a word with any P, G or open part is a hole.

**Not certain.** *Rusland* and *Berlyn* (groups 5, 6) are now taken as filler before the start sign; `120^` as the start sign rests on one parallel (sep04). `763~` = *by* is a guess. `458+` closes *bekend* only as a guess; the key has *zeer*. `751~` is *geene*, and the sentence wants *geen*.

**The sense.** The letter answers Hogendorp's No. 12 of 5 July 1803 (R1942), who asked for another cipher at a safe opportunity.

**Next.** Buys's dispatch No. 10 of 1 April 1803 (inv. 318, scans 0313 right and 0314, about 176 groups, French decipherment beside it) has not been aligned; it may settle some of the 32 holes.

## Transcription doubts
- `120^` (`ciphertext.txt` line 1, group 7) - read: `120^`; checked: image, decode; enlarged inspection of `R2034` shows a pointed caret `^` distinct from the rounded wave of `120~` (`dus` on `318_0369_L` line 11 group 1), so `120^` is kept open rather than decoded as `dus`
- `528-` (`ciphertext.txt` line 3, group 6) - read: `528-`; checked: image, decode; horizontal overbar confirmed at zoom against `22 Sept 2026` correction (`320-` -> `528-`), matching `528=` = `er` (`318_R1942@264`) in `wanneer er [...] is`
- `145^` (`ciphertext.txt` line 3, group 9) - read: `145^`; checked: image, decode; middle digit `4` and caret `^` confirmed at zoom (`22 Sept 2026`), matching `145^` = `om` (`318_Buys_Jan1802@496`) in `is om in`
- `727"_` (`ciphertext.txt` line 6, group 4) - read: `727"_`; checked: image, decode; double stroke above `727` and trailing inflectional dash after the figure confirmed on the image (`[?Ministers]` after `tusschen eenige`)

## Remaining gaps
- 3 open groups (`459`, `411^`, `31+`) and 29 proposed ones (23 P and 6 G in `r2034_groups_2026-12-29.tsv`) - blocker: workable; align Buys No. 10 of 1 April 1803 (inv. 318, scans 0313-0314); after that only the booklet `NA 2.21.045 inv. 34313` (or `NA 2.21.227 inv. 335` / Museum voor Communicatie `B1 392`) can settle the rest

## Escalation
- [x] siblings: swept all digitized Batavian diplomatic files of the `34313` network (`NA 2.01.08` inv. `214` Paris, `317–318` St Petersburg, `328` Madrid, `347` Constantinople, plus Berlin `R1944–R1946`); aligned 7 St Petersburg training dispatches (`3,340` groups) and tested on held-out 8th dispatch (`373` groups)
- [x] clear-pages: located and transcribed the contemporary Foreign Ministry decipherments bound beside all 8 St Petersburg dispatches in `NA 2.01.08` inv. `317–318` (including `R1942` on `318_0370–0371`); `R2034` itself has only clear date, salutation and signature
- [x] known-keys: tested `DECODE R1035` (`inv. 228`, all `2,520` mark permutations), `R1038` (`1765`), `R1891` (`inv. 34312`), `R1943`, and Berlin `R1944–R1946` (`13/14` mismatch); all ruled out
- [x] print: checked Sillem 1890, Colenbrander *Gedenkstukken* IV, the 1943 *Correspondentie van Dirk van Hogendorp*, Tomokiyo's Cryptiana, and Van Kampen (HistoCrypt 2026); no prior decipherment of `R2034` exists
- [x] key-rebuild: reconstructed `476` entries (`457` conflict-free `HIGH` words, `10` `[?...]` unlocked-span proposals, `9` controls in `key_item34313_stpetersburg.tsv`) from the St Petersburg dispatches; the order inside the columns narrows open cells but does not prove a word (issue #4090)
- [x] retry: re-checked all `110` groups of `R2034` against the full St Petersburg corpus; kept only the `27` conflict-free `HIGH` matches as sure tokens and marked all `10` unlocked-span proposals as `[?...]` holes (`decoded, not read`)
