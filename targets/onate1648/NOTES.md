# Count of Oñate to Cardinal Albornoz, Naples, 29 August 1648 (catalogue 4136)

Read: 65 of 68 cipher words (95.6%; three rest on series values seen in no gloss, counted as holes), key recovered
from the contemporary marginal decipherments of other dispatches in the same archival unit. From issue #1477 by Craig Vander Galien (CraigVG), 8 Dec 2026; filed and reviewed here the
same day. Edition: https://github.com/CraigVG/onate-1648-4136-cipher (Zenodo 10.5281/zenodo.24965253, CC BY 4.0).

Also in this key, one folder: **catalogue 4137** (Oñate to Philip IV, 29 Sept 1648), read from the decipherment of the
time, its clear folio on frames 220-221 (365 of 368 words; Charles Bartenbach V, issue #1504 and PR #1535, reviewed
8 Dec 2026); and **catalogue 4135** (Oñate to Coloma, 7 July 1648), key v8 and a fuller reading sent in issue #1551,
read in part (521 of 588 words by this review's count, recounted 9 Dec 2026 after PR #1630) and in progress (see the 4135 section). A held-out test of the contributor's key
on a glossed letter (frames 40-42; tested on 41-42), frozen on issue #1023, passed.

## Document

Archivo Histórico de la Nobleza (Toledo), OSUNA,CT.8,D.5(1-91), old item 44, PARES unit 3939460: docket frame 151,
letter frames 152-153 (seven cipher lines on 152, two on 153). Íñigo Vélez de Guevara, Count of Oñate, viceroy of
Naples, to Cardinal Gil de Albornoz, Spanish ambassador in Rome; signed "El Conde de Oñate", Naples, 29 August 1648.
PARES: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939460 (images: catalogo/show/3939460).
Catalogue 4136, from the PARES Osuna sweep of 6 Dec 2026 (`research/sweep_2026-12-06_pares_osuna/`).

The clear opening thanks Albornoz for his letter of the 27th and regrets his ill health; the cipher passage
(4136.1-9) is on Orbetello; the clear continuation sends a copy of Colonel [?Vilconde]'s letter about Pontecorvo and
offers to raze the place, "tierra del Rey no de la Iglesia".

## Files

| file | what |
|---|---|
| `contributor_vandergalien/` | the contributor's edition as sent (transcription, unedited decryption, key with witnesses, word ledger, Spanish reading, English translation, doubts, sources; CC BY 4.0) |
| `ciphertext.txt` | the nine cipher lines with the clear prose removed (derived here; used for the measured length) |
| `key.tsv` | flat copy of `contributor_vandergalien/key.json` (sign, value) for the checkers |
| `replay.py`, `replay.tsv`, `replay.json` | key replay (`docs/_replay.py`) |
| `mk_validation.py`, `validation.tsv` | pairs for the statistical test (`docs/_validate.py`) |
| `contributor_bartenbach/` | Charles Bartenbach V's files as sent in PR #1535 (cherry-picked with the contributor's authorship): 4135 transcription, key, decryption, reading, translation, notes; 4137 cipher transcription, decryption, provisional collation of the clear folio, notes; `heldout_f041-042/`, the held-out test frozen on #1023 (manifest, key v7, two blind transcriptions, result, three decoder files); `4135_v8/`, key v8 and the fuller 4135 reading from issue #1551 (supersedes the `4135_*` files); `glossed_transcriptions/`, the two blind readings (cipher and margin) of each of the 37 glossed frames behind key v8 (PR #1555); CC BY 4.0; code MIT |
| `ciphertext_4137.txt` | 4137 cipher lines without headers (derived here from `4137_cipher_transcription.txt`; used for the measured length) |
| `clear_4137_f220-221.txt` | 4137's clear folio collated on the PARES image in the review (eight corrections to the provisional collation, listed in the file) |
| `translation_4137_en.txt` | English translation of the 4137 passage (review, 8 Dec 2026) |

The PARES images are not in the folder (they may not be republished); the page crop is cut from frame 152.

## The cipher and the key

A syllabic cipher with a small nomenclator: two-letter groups for syllables in series, usually with the consonant
changed and the vowel kept (ab ta, eb te, ib ti, ob to, ub tu), numbers for letters, syllables and words (11 n, 28 11 con,
65 que, 111 forma, 122 inconveniente, 153 orden, 168 qual), single letters, and drawn signs (joined rings armada,
underlined H Vuestra Eminencia, crossed m y, tailed 182 socorre, tailed 204 trata). An opening mark C+ and a
closing o-dash frame the passage and read as nothing.

It is **not** Brice Dudout's K2 of the Albornoz embassy (`targets/albornoz1648`), which reads the 20 October 1648
letter of the same correspondence (old item 83, catalogue 4139, now in that folder): here 11 = n and 65 = que, there 2 = n and
55 = que.

The key was rebuilt from the contemporary marginal decipherments of the July-August dispatches in the same unit,
including the glossed Coloma copy. The word signs and doubtful letters are tied to glossed occurrences in
`contributor_vandergalien/KEY_EVIDENCE.tsv` (47 rows): frame 68 *a Orbitelo no veo forma de podersele embiar*
(13, 1, 111), frame 76 *socorrer* (tailed 182 + crossed r), frame 108 *avisando* (72~ 11 ot) and *al Príncipe* (55
hoc), frame 84 *muchas* (dul~ 18), frame 101 *se puede hazer* (rol) and *como V.Em.a* (95 H_), frame 83 *inconv.tes*
(122 18), frames 68 and 45 *hecho* (looped ril), frame 10 *Don Juan y sin* (crossed m = y). Values not supported by a
witness were removed from the contributor's broader table (10, 60, 73, 107-, 144, 196, 198, rin, xil). The syllable
series (ab eb ib ob ub, at et it ot, ax ex ix ox, ap ep ip, al el ol il, ed id ad od, uc oc, em, and the numbers 25-54
in blocks of five) rest on the glossed examples cited in `key.json`, not on rows of the witness table. Four values
used have no glossed example: 47 = pi (marked "EXTRAPOLATED from the block pattern, not seen in the gloss"; the other
extrapolated numbers 32, 33, 36, 37, 39, 44 are not used), and ux = nu, up = vu, op = vo, which follow their series but
are not among its cited examples.

The target letter has no gloss and no clear copy, so the key was not fitted to the text it reads; but no test was
registered in advance either. The contributor's masked comparison with frame 77 was made after its
thumbnail had been seen, and values 61 and 184 were added afterwards; no blind accuracy is claimed and none is given
here.

## Reading

`contributor_vandergalien/reading_es.md` (cipher text in bold), `translation_en.md`. 68 cipher words, 65 read from
glossed values and three (capitan, nuestra, vuelvo) from series values seen in no gloss; the reading only joins the key's syllables into words (V.Em.a written for the key's *Vuestra Eminencia*,
counted as one word each time). Clear prose is not counted (README, 16 Nov 2026).

> Mientras no viniere nuestra armada, yo no veo forma de poder socorrer a Orvitelo; lo que en el interin se puede
> hazer es prevenir los inconvenientes que pueden suceder, como V.Em.a con su mucha prudencia lo ha hecho, avisando
> a Pedro de la Puente del tratado con aquel capitan, al qual espero habrá preso con la orden de V.Em.a. Y sin
> envargo yo se lo vuelvo a ordenar.

The clear prose is the contributor's provisional collation; [?Vilconde], [?vinamos] and the autograph valediction
are marked as doubtful there and do not enter the count.

## Two letters from Genoa, 26 March 1647 (`briceno1647/`, issue #5967, 1 Jan 2027)

Carlos Ortega (coforfe), with Claude; CC BY 4.0. Antonio Briceño Ronquillo, interim ambassador in Genoa, to Philip IV. Each cipher duplicate has a clear copy of the time in the same bundle of Simancas.

| | cipher | clear copy | words | key of this folder alone | with the contributor's values |
|---|---|---|---|---|---|
| Venice asks Genoa for its galleys | EST,LEG,3602,52 ([PARES 3685417](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3685417)) | 3602,51 | 223 | at least 147 (65.9%) | 205 (91.9%) |
| news of France | EST,LEG,3602,84 ([PARES 3686097](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3686097)) | 3602,83 | 230 | at least 150 (65.2%) | 213 (92.6%) |

- **How.** The contributor built a table from 52 and 51, and then saw that 71 of its 74 shared signs have the values of this key. The key is Craig Vander Galien's (#1477); Charles Bartenbach V had used it too (#1535). Before this, the key was known from Naples in 1648.
- **Counts** are the review's, by an alignment with the clear copies. The contributor has 202 of 222 and 204 of 231. 34 values were added after the contributor's test, so the last column is an edition, not a test. The words that miss are holes here (`briceno1647/words.tsv`).
- **The held-out test** of the contributor (84 against 83, table fixed before) gave 0.770, and 0.793 after one sign was corrected, under the 0.80 they had set; 200 shuffled keys give at most 0.307. Not repeated.
- **Values that differ:** `7` is *o* in Genoa and *d* in Naples; `m` is *s* and *c*; `tac` is *haviendo* and *tra*. `17` is *j* in both (the contributor's first table had it wrong). They are recorded as variants in `briceno1647/key_additions.tsv`; `key.tsv` is unchanged. `321` and `240` are not read.
- **Differences between cipher and clear copy** are in `briceno1647/differences.md`: *dé una tasa* against *más casa*, *4 baxeles con gente* against *quatro baxeles con galera*, and slips of the clerk in *intercedería*, *empleando*, *Iustiniano*, *dinero*, *declarada*.
- **More pairs** in the bundle, not read: 3602,56/55 (noted by Brice Dudout in `targets/genes1643/NOTES.md`), 72/71, 74/73, 78/77.
- Images not opened here. That Condé was expected at Tortosa is what the letter says; he besieged Lleida (contributor, from secondary sources).

## Integration review (8 Dec 2026)

- **Replay.** `key.json` applied mechanically to the nine cipher lines gives `decryption.txt` exactly (140 tokens, no
  unassigned sign; own script). `docs/_replay.py onate1648`: 138 of 138 units and 70 of 70 reading words exact (V.Em.a
  expanded), no unmarked difference.
- **Image.** The transcription of lines 4136.1-7 was compared with PARES frame 152 (979 x 1337 px, fetched 8 Dec
  2026): every group agrees as far as that resolution shows (the opening C+, the joined rings, the tailed 182 and 204,
  the underlined H, the looped ril after 30). Frame 153 (lines 8-9) was fetched but not compared group by group.
  The witnesses on the other frames were not re-opened.
- **Count.** 68 cipher words in the bold passage, none marked; `words.tsv` has 68 rows, all `sure`. Recounted after the
  claims review by the 19 Nov 2026 rule (a value inferred only from its series place is a hole): capitan (47),
  nuestra (ux) and vuelvo (up, op) are holes, **65 of 68 = 95.6%**; class read. The contributor counts 68 of 68.
- **Statistics.** `docs/_validate.py`: reading -1.972 per letter, random keys -2.979 (z 9.3), keys annealed onto
  shuffled ciphertext best -1.971 (mean -2.036): **weak**. 140 tokens over 71 types (1.97 tokens per type) is too
  little for the letter model to tell a syllabic nomenclator's reading from a fit; since the key comes from glosses
  in other letters and not from this text, the test's overfitting question does not bear on it, and the evidence is
  the witness table and the sense of the text.
- **Prior art.** Catalogue 4136 vetting (6 Dec 2026): DECODE, Cryptiana, Lasry, literature: nothing. The contributor
  searched the catalogue, issues and PRs on 7-8 Dec 2026. A clear copy elsewhere (Simancas, the Albornoz papers) or a
  printed text is not excluded.
- **Claim overlap.** cmerchant98 announced work on 4135, 4136 and 4137 in issue #1499 (8 Dec 2026, 12:03 UTC), after
  #1477 (05:38 UTC), and dropped 4136 the same day; the claims on 4135 and 4137 were recorded with
  `_check_catalogue.py --claim`.
- **Outcome method.** Key recovered based on adjacent plaintext (glosses of the time in the same file), extent
  complete (65 of 68).

## Catalogue 4137 and 4135 in the same key (issues #1504, #1506; PR #1535 by Charles Bartenbach V)

Charles Bartenbach V (GitHub: @cmerchant98), with Claude, sent on 8 Dec 2026 two results in this cipher (issues #1504
and #1506) and, as the attachments answered 403 here, the files in PR #1535 (cherry-picked with `-x`, the contributor's
authorship kept, into `contributor_bartenbach/`). One key, one folder.

### Check of the first lines (8 Dec 2026, before the files came)

On PARES frames 36, 218 and 220 (public viewer, about 1,050 x 1,350 px): the 4136 key applied by hand to the first two
cipher lines of frame 218 gives "[tac] o y do al go de que con orden de [f] s del señor don Juan so li ci ta va n de s
..." (13 = o, g = y, ot = do, 55 = al, oc = go, et = de, 65 = que, 28 11 = con, 153 = orden, 190 = señor, ot 11 17 15
ad = don Juan, ab = ta, ap = va), and frame 220 opens "Haviendo oydo algo de que con orden de ministros del S.r Don
Juan solicitavan desatenciones, hazia la autor.d de mi govierno". Frame 218 is headed "Copia" with "Haviendo"
written under it, the clerk's cue to the clear text. Frame 36 (4135) has "190 ot 11 17 15 ad 65 ... 28" (señor don
Juan que ... con) in its second line, the same system.

### Catalogue 4137: read from the decipherment of the time (review of 8 Dec 2026)

AHNOB OSUNA,CT.8,D.5, old item 64: cover frame 213 ("Copia de Carta que el Conde de Oñate y Villamediana ... 29 de
Sept.e 1648 ... Para embiar al s.r Car.l Albornoz", by the contributor's reading), cipher on frames 218 (19 lines),
219 (20) and 222 (5), 797 symbols measured (`ciphertext_4137.txt`; the contributor counts 790), and the clear folio
numbered 4 on frames 220-221, which the catalogue described as a separate paragraph.

- **Images.** Frames 218-222 fetched from the PARES viewer's download link (1075 x 1365, 1051 x 1353, 1051 x 1369,
  1035 x 458, 1003 x 458 px; not committed). Frame 218 compared with the transcription line by line: no
  disagreement seen. Frames 219 and 222 looked over, not compared group by group.
- **The clear folio is the plaintext.** It runs from "Haviendo oydo algo" to "del real serv.o de V.Mg.d", the whole
  extent of the cipher, which ends "lo s de l re al seruicio de [340?] ..." (de V.Mg.d). The key's output (key v5,
  built before the folio was compared, but with four values, 190 = señor, 17 = i, 15 = u and iz = li, taken from
  the context of the 4135 and 4137 cipher, as the contributor disclosed on #1504 on 9 Dec 2026) follows it sentence for sentence: "en el
  qual se me han seguido hartos embarazos", "una plenipotencia que le envió el señor don Juan", "el mío es tribunal
  superior", "Doy gracias a Dios que no aya hecho daño", "pues yo no dudo" (the key gives *digo*: 162, one of the
  values the contributor has since corrected to *pues*). The contributor's letter measure (82.1% of the folio's
  letters reproduced, best of 300 shuffled keys 22.3%, `4137_CHECK_CLEAR_FOLIO.md`) uses the contributor's toolkit and a scribe
  map that were not then in the folder (the map is now `4135_v8/scribe_map.json`), and was not repeated here. By the
  contributor's rerun of 9 Dec 2026 (#1504; same script and seed), it is 78.6% without the four context values (best
  control 22.9%) and 67.4% from margin values only (16.1%): the folio is still the plaintext, and the 4137 reading rests
  on the folio, not on the key.
- **Collation.** The contributor's collation of the folio is marked provisional. It was collated again on the image
  (`clear_4137_f220-221.txt`) and corrected in eight places, each agreeing with the cipher: *en el qual* (not *y el
  q.e*); *desta voz, aunque naciesen* (not *desto, aunque no avie[n]*); *he lo desestimado*; *y le dixo*; *y
  escrevid* (not *y esto servid*; the cipher has *y es c ri ui d*); *segura noticia* (not *seguridad*); *avia dado*;
  *de todos esos*. The folio is legible throughout; "porque con esta se-"
  is under a stain but readable.
- **Count.** 368 words in the clear version of the passage. Three have letters lost at the right edge and supplied
  from the cipher (mostra[do], oblig.[on], encomen[do]): holes. **365 of 368 = 99.2%**; the cipher itself has no
  unread stretch the folio does not cover. Doubts: *naciesen* (the letter after *na-* could be *u*; the cipher has
  *ci*) and *he lo* (looped first letter; the cipher has 31 = he).
- **Outcome.** Read from existing decipherment (the clear version of the time in the same unit), extent complete;
  a part of this folder's outcome (`outcome.parts`). Catalogue 4137 described the cipher as surviving "without an
  identified decipherment"; it is removed from the catalogue (CATALOGUE.md, "Read or resolved here, and removed").
- **Content.** Oñate tells the King that Don Juan's people worked to slight the viceroy's authority: Cardinal
  Filomarino showed him a plenipotentiary power from Don Juan and an order to share nothing with Don Melchor de
  Borja; Don Cesare Galluccio (Galucho in the folio), the cardinal's nephew, was told to communicate nothing to Oñate unless Don Juan
  ordered it, and when he objected that Oñate was viceroy, Don Juan answered "el mio es tribunal superior". Oñate
  asks the King to decide what orders to give Don Juan (`translation_4137_en.txt`).

### Held-out test of the contributor's key (frames 40-42, tested on 41-42; frozen on #1023)

Key v7 (the 4135 key of #1506, built from the margins of glossed letters of the file, the syllable grid, Craig Vander Galien's key, values from the 4137 clear folio and context, plus eleven values from the margins of other glossed letters) tested on the letter of
10 July 1648 (frames 40-42, Oñate to Albornoz, glossed at the time, not a catalogue item), with two blind
transcription passes (O and P, Claude Fable, cipher and margin each), scored separately against the margin.

- **Freeze.** Issue #1023 comment 7531625032 by cmerchant98, created 2026-12-08T21:20:54Z and never edited, carries
  the manifest hash `e13d9224...b133`. `sha256sum` of `heldout_f041-042/MANIFEST.md` matches it, and every one of the
  twelve files the manifest names (key, eight transcription files, three decoder files) matches its hash. The
  comment predates the stated run (21:21:17Z, `measured_at.txt`), the commits and the pull request (21:48:53Z), so
  the order rests on a public timestamp, not on git ancestry. The run followed the freeze by 23 seconds.
- **Independence.** Key v7's sources (`key_v7.json` meta and per-value sources) name frames 43-45, 55-60, 67-70,
  74-77, 83-88 and CraigVG's 4136 key, whose witnesses are other frames (10, 33, 45, 68 ... 139); none names 40-42.
- **Result** (as reported in `RESULT.txt`; `tools/holdout/check.py` does not check results in this format, and the
  decoder is only partly included, so the run was not repeated): reader O 0.666, reader P 0.667 letter accuracy;
  best of 1,000 shuffled keys 0.300 and 0.292; bar 0.634 and best control + 0.30: **pass** for both.
- **What it shows.** That the key, built from other letters' glosses, deciphers an unseen glossed letter about
  two-thirds right by letters. It tests the key, not a reading; it does not bear on the five values the contributor
  later withdrew, which are in v7. The earlier test of #1506 (frames 67-70) was registered only in a private
  repository and is replaced by this one.

### Catalogue 4135: key v8 and fuller reading (issue #1551; review of 9 Dec 2026; in progress)

Files from #1506 (`4135_*`, key v6/v7, 545 of 595 words by the contributor's count) are superseded by
`contributor_bartenbach/4135_v8/`, sent on 9 Dec 2026 in issue #1551 by Charles Bartenbach V (GitHub: @cmerchant98),
with Claude, and pushed to the PR #1535 branch after that PR was closed; the two commits (316311ad, 9898e63e) were
cherry-picked with `-x`, the contributor's authorship kept. Contents: `NOTES_4135_v8.md`, `reading_es.md`,
`translation_en.md`, `decryption_lines_v8.txt` (unedited key output), `transcription/page1-3.txt` (as now read),
`key_v8.json` (296 values, most with a source), `IMAGE_CHECKS.md` (26 doubtful signs checked on the images by the
contributor), `REGENT_ID.md`, and two independent model reviews (`REVIEW.md` on v7, `REVIEW2.md` on v8).

AHNOB OSUNA,CT.8,D.5, old item 12, frames 35-38 (cipher on 36-38): Oñate to Secretary Pedro Coloma, Naples,
7 July 1648, a copy for Albornoz. Through Secretary Leguía, Don Juan José's side tells Oñate of a junta on the
privileges to be granted to the towns (Regent Casanate on it, Onofrio de Palma off in favour of Don Gaspar de Soto),
the Golden Fleece for the Prince of la Roca, rewards for others, and a settlement with a regent so that his journey to
Spain might be dispensed with; Oñate answers point by point and warns that Don Juan's ministers must use the
plenipotentiary powers with great moderation (contributor's summary, read against `reading_es.md`).

- **Replay.** The 1,262 tokens of `transcription/` equal the token lines of `decryption_lines_v8.txt` line for line,
  and every printed piece is the `key_v8.json` value of its token (own script), except 17 tokens of *li* printed *ri*:
  *li* has no entry in `key_v8.json`; the decoder applies the looped-l row (la ra, le re, lo ro, lu ru). It is
  supported here by the 4137 clear folio (*au-to-ri-dad*, *Fila-ma-ri-no*, *so-bri-no* at 4137 l3, l7, l12).
- **Corrections to #1506.** lun = junta, 162 = pues, 166 = quando, mal = España, the long crossed f = S. A.: each now
  cites glossed places in other letters of the unit (and the 4137 folio for pues and S. A.). The glossed frames
  (44, 45, 55-60, 67-70, 74-77, 84-88, 10-11, 33) were not re-opened in this review; `REVIEW.md` and `REVIEW2.md`
  (model reviewers) located them in the contributor's blind transcriptions, which are not in this folder.
- **Values fitted to 4135 itself.** Twelve signs (first written "thirteen", a miscount) used in 4135 rest only on 4135's own context or a series place:
  E_ = S. M. (8 uses; "holds at all 8 uses in 4135"), fel = merced (6), rd = hacer (3), nil = gente (3, in
  *regente*), H = m (4), AS = d (3), uu = s (2), HS = null (4), Lle = pri (1), 5 = n (5), ux = nu (1, series only) and
  36 = ye (1, extrapolated, one gloss against: f076 *hi-36* = *hize*). The words they make are holes until a gloss
  supports them. Values taken from the 4137 clear folio (73 assi, 151 obligación, 164 quenta, 192 sobre, ut du, the
  long crossed f and its underlined form S. A., the flat-footed caret aunque, li ri) are counted as read: the folio
  is the decipherment of the time of a sibling letter in the same cipher, and each of these signs stands in the 4137
  cipher at the place where the folio has that word (checked for 73, 151, 164, 192, ut, F and li). Values taken from
  CraigVG's 4136 key (17, 15, 190, 66, ax ...) carry his witnesses.
- **Count.** The reading has 588 cipher words by this count (the clear opening *Al Secretario Leguía vino a decirme*
  left out, S. M. and S. A. one word each; the contributor and `REVIEW2.md` count 573, by a script not in the folder).
  Holes: the contributor's 36 marked words, plus 39 unmarked words that rest on the values above (S. M. x8, merced
  x6, hacer x3, regente x3, comformado, comformaua, cumpliría, autoridad x2, podría, sus, menester, quitar,
  quisiese (p3 l11), quiçá, privilegios, don, con (p1 l13), dispensase, mente, mandando, continuase, creyese):
  **75 holes, 513 of 588 = 87.2%** (on the contributor's base, 498 of 573 = 86.9%). The contributor counts 537 of
  573 (93.7%). Read in part either way.
- **Not a stopping point.** Most of the 75 holes have no outside blocker: the 39 context values are common words
  (S. M., merced, hacer, regente) whose glossed occurrences can be looked for in the 36 glossed frames the
  contributor has transcribed; AS may be the same sign as CraigVG's pointed crossed A (= d, glossed on 33 and 102);
  the eight words "one letter away" and the leaning image answers can be rechecked. Only [87], the signs that occur
  only in 4135, and the n^- / n^' forms look blocked. So 4135 stays in progress: it has no part in this folder's
  outcome and no text entry (the folder is classed read, and a text "read in part" under that class is refused by
  `_texts.reading_problems`), and its catalogue entry stays, claimed by cmerchant98.
- **Held-out test.** The frames 41-42 test (above) is of key v7; v8 has none of its own (the contributor says so).
  The in-sample v7-to-v8 check (nine of ten readings improve) and `_check_reading.py` clean share 0.584 are the
  contributor's and were not repeated.
- **Regent.** "[?Caca]cho" (three times) identified by the contributor as Giovan Camillo Cacace, provided in 1647-48
  to the Neapolitan regent's seat in the Council of Italy, who declined the journey (DBI, Capecelatro *Diario* II
  p. 364, Giannone, Toppi; `REGENT_ID.md`). Not checked here; the name stays marked.
- **Not searched:** the original at Simancas (Secretarías Provinciales, Nápoles).

### Catalogue 4135: the glossed transcriptions (PR #1555 and issue #1551 comment, 9 Dec 2026; review of 9 Dec 2026)

Charles Bartenbach V (GitHub: @cmerchant98), with Claude, sent the blind transcriptions behind key v8 in PR #1555
(25 commits, cherry-picked with `-x`, the contributor's authorship kept) and listed the witnesses in a comment on
#1551 (9 Dec 2026, 06:07Z). `contributor_bartenbach/glossed_transcriptions/`: 37 glossed frames of OSUNA,CT.8,D.5
(10-11, 33, 43-46, 55-60, 67-71, 74-78, 83-88, 101-102, 108, 112-113, 137-139; frames 46, 71 and 78 are clear
ends of letters with no cipher, so 34 carry glossed cipher, and with the held-out frames 41-42 the "36 glossed
frames" of `NOTES_4135_v8.md` is right; the contributor's correction, PR #1630), each read blind by two Claude instances (Opus 5.5 for 43-88, Fable for 10-11, 33
and 101-139) from the PARES images, `fNNN_cipher.txt` and `fNNN_margin.txt` per reader, as the readers wrote them
except for a `# mode: tokens` header line in the cipher files of readers A-L and harmonised sign labels for readers
A and B (corrected READMEs, PR #1630). Tree hash of the
folder as filed: `ed3975e226bb3285fdab9dec52d2251acca79ae8`, equal to the one stated in the PR. No person checked the
lines; the two readings are the check. Frames 10, 11, 33, 101, 102, 108, 112, 113 and 139 are also cited as witnesses
in CraigVG's 4136 key (`contributor_vandergalien/KEY_EVIDENCE.tsv`; 137-138 are mentioned there, not used).

**Witnesses checked here** (own script: each cipher line holding the sign decoded with `key_v8.json` and set beside the
margin lines; the margin is numbered by its own lines, not the cipher's):

- **E_ = S. M.**: f057 cipher l12 *as de q E_ no tiene* beside margin l15 "gracias de q S. Mg.d no tie=" (A, B; A marks
  E_?); f058 cipher l15 *r E_ y o...* beside "por S. Mg.d y ofrecidos" (A, B); f076 cipher l4, l6, l8 (K, L; the 4135
  hand) beside "a S. Mg.d sirvo", "de S. Mg.d y el del bien", "y S. Mg.d mis [faltas]". Holds; the 8 uses in 4135 are read.
- **nil = gente**: f010 cipher l13 *y ser nil* beside "y ser / gente q corre" (Q nil?, R nil); f011 cipher l1 *mas la
  nil* beside "governase mas la gente" (Q nil?, R nil); f076 l12 *a q x la nil* beside "aqui la gente" (K; L *ni?*).
  Holds; *regente* (3 uses) read.
- **5 = n**: f010 cipher l10 *dicta-me-5* beside "contra mi dictamen" (Q, R). Also about 30 places in f074-077
  (reader K; reader L writes `s`, also n, at the same places), all *n* in the margin. Holds; its 5 words in 4135 (don,
  con p1 l13, dispensase, mente, mandando) read.
- **ux = nu**: f011 l8 *conti-ux-aria* "lo continuaria" (Q, R); f057 l11 *me-ux-dencias* (A, B); f044 l7
  *conti-ux-ado* (G, H); f101 l16 *ux-evos* (S, T); also *nunca* on f087 (I, J). Holds; *continuase* read.
- **HS**: after 66 (*qui*) it adds nothing: f059 l20 *qui HS ten* "quiten" (A, B; margin l26), f070 l14 *qui HS sieren* "quisieren" (C, D);
  after 65 (*q*) it supplies *ui*: f056 l5 and f070 l5 *a q HS* "aqui" (B; C, D), f070 l2 *q HS na* "quiza" (C, D),
  f060 l8 *q HS e tud* "quietud" (A, B). So HS is a *qui* sign, null only after 66: right for p2 l16, p3 l17 and p3 l25
  (after 66), and the reading's *quisiese* at p3 l10 (65 HS) is right by the other use, though `key_v8.json` prints
  nothing there. quitar, quisiese (both), quiçá read.
- **fel = merced**: f033 cipher l7 *vol fel em* beside margin l4 "hazer mrdes" (S, T). One place, both readers.
  Holds; the 6 uses read.
- **H = m** (nasal): f011 cipher l2 *ca-H-po* "campo" (R H?, Q h?), and the same sign at f010 l12 *desco-H-fianza*,
  l13 *[co]-H-fia* and l14 *no-H-no-ra* "nombre" (R H?, Q h? at all four). Both readers mark one sign at the same
  places, with different labels and both in doubt; every margin has a nasal there, as at the 4 uses in 4135
  (comformado, nombrar, comformaua, cumpliría). Accepted, with a doubt (Remaining gaps). Other readers use the
  label H for other signs (f033 l5 *pon-H-ra* "pondrá", the pointed crossed A = d; f101 l9 *q H sabe*, V.Em.a).
- **36**: glossed twice, against each other: f085 *a-36-r* "ayer" (I, J; another hand) and f076 l13 *hi-36* "hize"
  (K, L; the 4135 hand). *creyese* (p3 l25) stays a hole, as counted before.
- **rd** (f056 B, f084 J): one reader each, the other reads another sign; not witnesses. **AS**, **Lle**, **uu**: no
  gloss in the 37 frames under those names. AS may be the pointed crossed A (= d) that readers S and T label H at f033
  l5 and T at f102 l19: open, the contributor's next step.

**Recount.** Of the 39 context-only words of the review above, 29 now have glossed witnesses (S. M. x8, merced x6,
regente x3, comformado, comformaua, cumpliría, quitar, quisiese, quiçá, don, con, dispensase, mente, mandando,
continuase); 10 remain holes (hacer x3, autoridad x2, podría, sus, menester, privilegios, creyese). Holes: 36 marked
by the contributor + 10 = 46. **542 of 588 words = 92.2%** (527 of 573 = 92.0% on the contributor's base). Read in
part. Still not a stopping point: rd, AS, uu and Lle may yet be found glossed, and the image rechecks of the review
above stand. 4135 stays in progress, outside this folder's outcome; catalogue entry kept with its claim.

### Catalogue 4135: errata, count script and recount (PR #1630 and issue #1551 comment, 9 Dec 2026; review of 9 Dec 2026)

Charles Bartenbach V (GitHub: @cmerchant98), with Claude, answered the review above in PR #1630 (seven commits,
cherry-picked with `-x`, the contributor's authorship kept) and a comment on #1551 (9 Dec 2026, 17:24Z), from an audit
of the contributor's own posts. Filed: `4135_v8/key_v8.json` with the missing `li` entry (li = zi = RI) and the HS entry
restated as a *qui* sign; `4135_v8/scribe_map.json`, the ten-pair homophone map of this hand that the decoder applied;
`4135_v8/count_reading.py`; `4135_v8/ERRATA.md`; corrected READMEs in `glossed_transcriptions/`.

- **Key.** Every one of the 1,262 tokens of `transcription/` now has a `key_v8.json` entry except 17 signs that the
  reading prints as marked holes (Y, 3, len, 4^T, Fil, ui, 25^4 x3, 197, buc, val, ben, n^-, 87, xw, n^', 2d, f2; own
  script). The `li` remark in the review above is answered.
- **Count script.** `python3 count_reading.py reading_es.md` gives 537 of 573 and `--sm-two-words` 552 of 588
  (re-run here): the 15 words between the two bases are S. M. (8) and S. A. (7), which this review's 588 counts as two
  words each, not one as the review above said. The holes are the same either way; the 588 base is kept for comparison
  with the earlier counts.
- **Line numbers.** The review above cites lines of the files `transcription/page*.txt`, which have six header lines:
  the HS places p2 l16, p3 l10, l17, l25 and *creyese* (p3 l25) are, by cipher lines, p2 l10, p3 l4, l11 and l19, and
  *creyese* p3 l19. "quisiese (p3 l11)" and "p1 l2" are cipher lines.
- **[?quisiese] (cipher p3 l4, 65 65 HS).** The review above found 65 HS = *qui* glossed (f056, f060, f070) but left
  the marked word among the 36 holes. It is read: *que quisiese*.
- **Words on doubtful signs.** The transcription marks 34 signs with `?`. Each was located in `decryption_lines_v8.txt`
  (own listing): 22 of them sit in 21 words the reading leaves unmarked (don, mente, a, fueron, dije, los, ruido,
  concluir (two signs), querer x2, mandando, escrito, Respondíle, cumpliría, sus, menester, tenido, S. M., porque,
  noticia, muchas); the other 12 sit in words already marked or unvalued. None of the 22 was image-checked
  (`IMAGE_CHECKS.md`). A doubtful sign is a probable token, so the 19 not yet counted (sus and menester were) are holes.
- **H.** H = m was accepted above with a doubt; until the image comparison of 4135 p1 l2 with f011 l2 is made, its two
  words not otherwise counted (comformado, comformaua) are holes, as the contributor proposes. (cumpliría is among the
  doubtful-sign words; nom[x]rar is marked.)
- **4137-folio values not checked in the 4137 cipher.** The flat-footed caret (*aunque*) stands in the 4137 cipher at
  both places where the folio has *aunque* (l5 *desta voz, aunque naciesen*, l19 *aunq. lo mandase*; transcribed `l`
  there): read. No sign of the underlined crossed f's form is identified in the 4137 cipher, so *S. A.* at cipher p3 l4
  is a hole.
- **Conflicting glosses disclosed by the contributor.** mal is glossed *España* (8 places), *cuydado* (5) and *Genova*
  (1), none in the 4135 hand; in 4135 only España fits the two places. F = S. A. is glossed at f011 l11, but reader Q
  also writes F for the sign glossed *gra.* on f010; the small f of page 1 is taken as the same sign, unchecked on the
  images. Witnesses not cited before: fol = dicho (f112), T = después (f010), 163 = particular (f084), 162 = pues (13
  places). Not re-checked here; these words stay counted as before.
- **Stale statements, from the contributor.** The clean share of `reading_es.md` is 0.606, not 0.584; v7 to v8 improves
  all ten in-sample readings, not nine; 136 values of `key_v8.json` were learned by the aligner and carry only a
  probability and a count; the tests of #1506 ran on earlier keys, and its "545 of 595" was not computed by a script.
- **Recount.** 46 holes before; [?quisiese] read (-1); 19 doubtful-sign words, the two H words and the underlined S. A.
  added (+22): **67 holes, 521 of 588 words = 88.6%** (506 of 573 = 88.3% on the contributor's base, who gives 507 of
  573 without the underlined S. A.). Read in part. Not a stopping point: the 22 doubtful signs and H can be compared on
  the images, AS against the pointed crossed A, and rd, uu and Lle looked for in more glossed frames. 4135 stays in
  progress, outside this folder's outcome; its catalogue entry is kept with its claim.

### Catalogue 4138 (issue #1552)

Charles Bartenbach V reports (#1552, 9 Dec 2026) that catalogue 4138 (Oñate to Albornoz, 20 Oct 1648, old item 80) is
not in this cipher but in Brice Dudout's K2 of the Albornoz embassy (`targets/albornoz1648`): with K2 and K2b about 79%
of the tokens of two blind transcriptions (f271, f272, f274, f275; 54 lines, 821 tokens) take a value and the text runs
as Spanish, with key v8 58-61% and no Spanish. The work belongs in `targets/albornoz1648/` (one key, one folder).
Claimed for Charles Bartenbach V until 23 Dec 2026. Confirmed by independent work (round 32, 9 Dec 2026): Brice Dudout's
PR #1641 decodes his own two blind transcriptions of the same frames with K2 + K2b unchanged (about 84% of 798 groups
valued, continuous Spanish); filed in `targets/albornoz1648/contributor_dudout_4138/` as work in progress.

## Remaining gaps

- capitan (4136.7), 47 = pi - blocker: no-key-material; extrapolated from the blocks of five, no glossed 47 cited; a
  glossed 47 elsewhere in the file would settle it
- nuestra (4136.1), ux = nu - blocker: no-key-material; series x -> n, cited examples ax ex ix ox only
- vuelvo (4136.8), up = vu and op = vo - blocker: no-key-material; series p -> v, cited examples ap ep ip only; op
  also faint on the image
- The clear prose's doubtful words ([?Vilconde], [?vinamos], the valediction) are outside the cipher count.
- 4137: mostra[do], oblig.[on], encomen[do] - blocker: illegible; letters lost at the edge of the clear folio
  (frame 220), supplied from the cipher
- 4137: 151 (obligación), 154, 202 with a tilde (202~), 73, nal and the other signs the contributor's key leaves unvalued - blocker:
  no-key-material; the folio gives their sense, so they are not holes in the reading
- 4135 (in progress, not counted in this folder's outcome): 10 words on values fitted to 4135's own context (rd
  hacer x3, AS d in autoridad x2 and podría, uu s in sus and menester, Lle pri in privilegios, 36 in creyese) - blocker:
  none yet; AS against the pointed crossed A (f033, f102), rd where one reader saw it (f056, f084); 36 is glossed
  both ye and ze. E_, fel, nil, 5, ux, HS and H were closed from the glossed transcriptions (PR #1555, 9 Dec 2026)
- 4135: H = m (4 uses) rests on the sign readers Q and R label h? and H? on f010-011; that it is the 4135 glyph is not
  checked on the images; comformado and comformaua counted as holes - blocker: none yet; an image comparison of 4135
  p1 l2 with f011 l2
- 4135: 19 words on signs the transcription marks `?` (don, mente, a, fueron, dije, los, ruido, concluir, querer x2,
  mandando, escrito, Respondíle, cumpliría, tenido, S. M., porque, noticia, muchas), not image-checked - blocker: none
  yet; image check of the 22 signs (contributor's next step)
- 4135: S. A. at cipher p3 l4 (underlined crossed f), no sign of that form identified in the 4137 cipher - blocker: none
  yet; a gloss in the unit or an identification in the 4137 cipher
- 4135: [87], [buc]es, [val], [ben]s, [len]nos, [Fil]ego, [197]n, Ob[xw]do, [Y], [4^T] - blocker: no-key-material;
  signs that occur only in 4135 (contributor)
- 4135: the eight words one letter away ([?habría], [?embargo] ...), [?ello], [?he], [?resistía], [ui], [2d]tención
  - blocker: none yet; image recheck and the copyist-slip question
- 4135: [?Caca]cho x3, [?tres] - blocker: no-key-material; rule only
- 4135: [?ministro], [?ministros] - blocker: one sign carries S. A. and ministro

## Escalation

- [x] siblings: the glossed dispatches of the same unit (frames 10-139) are the key source; 4137's clear folio
  found by the contributor (frames 220-221) and collated here
- [x] clear-pages: no clear copy of item 44 in the unit (sweep of 6 Dec 2026)
- [x] known-keys: Dudout's K1, K2, K2b (albornoz1648) do not fit
- [x] print: catalogue vetting and contributor's search, nothing
- [x] key-rebuild: done from the glosses
- [n/a] retry: the three holes need a glossed occurrence of 47, ux, up or op, not a new attempt on this text
- [ ] 4135: glosses for the twelve context-only signs looked up in the 37 glossed frames (PR #1555): seven found
  (E_, nil, 5, ux, HS, fel, H), 36 conflicting; still open: rd, AS, uu, Lle; recheck the leaning image answers; image
  check of the 22 `?` signs and of H (PR #1630 recount); search Simancas for the original

## Transcription doubts


From the contributor's `TRANSCRIPTION_DOUBTS.md` (checked against the image, the decode and an independent Gemini
transcription); the review compared lines 4136.1-7 with frame 152 and found no disagreement.

- C+ (4136.1, opening) - read: delimiter, null; checked: image, decode, transcription; matches the framing marks on 108
- q / 8 (4136.1, between ix and re) - read: q = e; checked: image, decode, transcription; descending q as on 10 and 101
- swash r forms (several lines) - read: ra re ri ro ru; checked: image, decode, transcription; glossed series
- 11 (nine places) - read: n; checked: image, decode, transcription; 28 11 = con in the margins
- joined rings OO (4136.1) - read: armada; checked: image, decode, transcription; same shape glossed on 101 and 69
- 13, 111, tailed 182 (4136.2) - read: o, forma, socorre; checked: image, decode, transcription; frames 68 and 76
- ol / d (4136.2, .5, .8) - read: ol = lo; checked: image, decode, transcription; ol ol = Orvite-lo; lo que
- rol / ril (4136.3, .5) - read: hazer, hecho; checked: image, decode, transcription; 101 for rol; 68 and 45 for ril
- 122 (4136.4) - read: inconveniente (+ 18 = s); checked: image, decode, transcription; frame 83 margin inconv.tes
- 95, underlined H (4136.4, .8) - read: como, V.Em.a; checked: image, decode, transcription; margins of 101 and 102
- dul with wedge (4136.5) - read: mucha; checked: image, decode, transcription; frame 84 muchas
- tailed 72 (4136.5) - read: avisa; checked: image, decode, transcription; 72~ 11 ot = avisando on 108
- pointed crossed A (4136.6) - read: d; checked: image, decode, transcription; pondrá, vecindad on 33 and 102
- tailed 204 (4136.6) - read: trata; checked: image, decode, transcription; tratado on 86 and 102
- 55, 168 (4136.7) - read: al, qual; checked: image, decode, transcription; 108 and 57
- crossed m after H (4136.8) - read: y; checked: image, decode, transcription; frame 10, four places
- op / of (4136.8) - read: op = vo; checked: image, decode, transcription; faint; the series and vu-el-vo support op
- 153, 153~ (4136.8-9) - read: orden; checked: image, decode, transcription; 112 and 139; the trailing stroke on the second has no value shown
