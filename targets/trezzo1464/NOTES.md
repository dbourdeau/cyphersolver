# trezzo1464: Antonio da Trezzo's cipher slip of 8 Sept 1464 (BnF italien 1590, f. 392; catalogue 1320)

Status: read in part, open avenues. 136 of 150 cipher words of f. 392 (90.7%).
Key state: recovered; four values rest on this letter alone.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 26 December 2026: f. 392 in sentences (issue #4041, Davide Caniatti)

Davide Caniatti (AndreottiVIII), with Claude Opus 5.6, read the signs again from the scan before opening the key, told apart shapes that had one label here, and took the values from two leaves of the same writer
in the same volume: f. 283r with its translation of the time (ff. 281r-282r), and f. 285, where the values stand above the signs. All 13 lines now make Italian sentences.

[Signs](caniatti_f392/transcription.txt) · [first, blind pass](caniatti_f392/transcription_blind.txt) · [19 changes](caniatti_f392/corrections.tsv) · [key](caniatti_f392/key.tsv) · [script](caniatti_f392/decode.py) · [key output](caniatti_f392/decryption.txt) · [Italian](caniatti_f392/reading.md) · [English](caniatti_f392/translation.md)

**What it says.** The King has ordered the Duke of Amalfi in the open to give back Castel Sant'Angelo, but has told him apart to put it off politely until the mind of the new pope (Paul II) is known. He wants to
hear if Sforza is pleased with the election. He fears not: the pope is a Venetian, and the Venetians are in secret little friends of Sforza.

**What was checked.** The key gives the contributor's 13 lines from the 401 signs, sign by sign. The letters of the reading are those of the key, but for *mai*, *vui*, *medesma* (marked). The review also marks *quali* and *molto*, because
one sign in each has no other evidence; the contributor agrees. So 14 words are not counted. The review looked at the leaf but did not compare the signs one by one, and did not check the evidence on ff. 283 and 285.
Two of the 19 changes made after the blind pass lean on the sense (*contentarsene*, *poriano*); both words are marked. No person has checked the signs or the reading.

The reading agrees with the summary by Emilia Di Maio (below), which the contributor knew. The likeness test (-1.61 for this reading, best of 2,000 random trials -2.58) is the contributor's and was not repeated.

The sections below are the record of the work before this reading.

Catalogue **1320**. BnF, italien 1590 (Archivio Sforzesco), f. 392: an enclosed slip from Antonio da Trezzo, Milanese
ambassador with King Ferrante, to Francesco Sforza (or Cicco Simonetta): clear "Signore.", 13 lines of sign cipher, clear
foot "dat(um) ut in l(itte)ris. 8 Sept. / Idem servus Antonius". The covering clear letter of the same day is f. 393
("1464. 8 7bris"). Gallica microfilm btv1b10037390v, view 393; images through openapi.bnf.fr IIIF (Gallica itself
answers 403 to scripts): `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10037390v/f<view>/full/max/0/default.jpg`.
No images are committed.

The catalogue brief pointed this work at `targets/sforza1597/`, which is a different target (the ASMi cart. 1597 key
sheets and letters); this folder is the one-target folder for catalogue 1320.

## Prior art (14 Nov 2026)

As in the catalogue vetting of 11 Nov 2026: no DECODE record for italien 1590 or Trezzo; nothing in Tomokiyo or Lasry;
*Dispacci sforzeschi da Napoli* has no volume for 1464 to mid-1465 in print. No folder, PR or issue in this repository
covers italien 1590. No printed decipherment of f. 392 is known.

## Key material in the volume

- **ff. 283r-284r**: a cipher letter of Trezzo, "ex felicibus castris regiis prope Penam die xvj July 1464", in the same
  sign system, with clear passages at its end ("alla quale me racomando. Jo so stato presente alla [cipher] come V. Ex.
  intendera da miss. Antonio Cicinello").
- **ff. 281r-282r**: its contemporary translation, headed in a later hand "1464 16 Juillet, traduction des chiffres",
  ending "... alaquale per debito mio ho voluto advisare del tucto, e alaquale me reco(mando). Io so stato presente alla
  deposicione ha facta el canc(elliere) de miss. [?] Caldora, come V. Ex. intenderà da d. Antonio Cicinello. Ex campo
  regio apud Pienaz die xvj ...". Both texts start and end together: the key can be rebuilt from this pair.
- **f. 285**: a 6-line Trezzo slip with a word-level interlinear gloss ("questa novella e stata cazata da Brochardo ...
  tagliato la testa ... suspicione"), loosely placed; not used.
- **DECODE**: one of the ASMi Sforzesco cart. 1597 key sheets R5329-R5344 is "Antonio da Trezzo" (targets/sforza1597);
  those sheets are 19th-century reconstructions of 1450s Naples ciphers. Record pages need a DECODE login; not tested.
  The user's DECODE search listed R5329, R5333, R5344 (one page each), without images.
- **Cerioni, La diplomazia sforzesca (1970)** prints a reconstructed Trezzo cipher table (catalogue vetting); not online,
  not opened.

## The system (as far as seen)

Continuous signs, no word division, about 1.7 clear letters per sign: some signs stand for a letter, many for a
syllable or common word (the aligner gives qa = et, t = che, h' = non, Lu = per, 4π = er, 4e = es, ar = en, 8 = al,
δπ = in, z = ad, hr = ell, L^a = sua, L^u = la S.V.). Vowel-like strokes are written after or above a base sign
(L^a, L^u, Lo; δa, δu, δo; 4e, 4o, 4a). Heavy dots, vertical strokes and the opening triangle are left out as marks.
The labels in the transcriptions describe shapes; one label can cover more than one sign of the key (the label `p`,
167 tokens, aligns with t, r and p alike), which is the main weakness of this pass.

## Files

| file | what it is |
|---|---|
| `c392.txt` | f. 392, 13 lines, 398 sign tokens, one pass (before any key) |
| `c283.txt`, `c284.txt` | the 16 July 1464 letter: f. 283r (40 lines), f. 283v (39), f. 284r (11, with clear passages); one pass |
| `c_full_aligned.txt` | 283r-284r.10 joined, to the clear "alla quale" (2,792 tokens): the cipher side of the alignment |
| `t281_full.txt` | ff. 281r-282r, the contemporary translation, expanded, to "del tucto" (4,677 letters); `t281_part.txt` lines 1-22 |
| `lines.py` | cuts a (deskewed) page into line strips |
| `align.py` | wraps the soft-EM aligner `targets/duben1764/fb.py` (unchanged) |
| `control.py` | synthetic syllabic-code controls of the same plaintext |
| `key_full_v1.json` | the aligner's key: up to 3 values per sign with expected counts |
| `refine.py` | chooses one value per sign for a text by it-cinquecento score plus the key prior |
| `decode392_keytop.txt`, `decode392_refined.txt`, `refine_choice_l3.json` | f. 392 decoded with the key's top values / refined (lambda 3) |

## Results (14 Nov 2026)

- Aligner on the whole 16 July letter (cipher 283r-284r against translation 281r-282r, both ends fixed): top-share
  **0.589** after 25 iterations. Controls, same plaintext in a synthetic 70-sign syllabic code at the same length:
  20 % misread signs 0.787, 40 % misread signs 0.611. The real alignment is at the 40 %-noise level: the key holds for
  the frequent signs and is unreliable for the rest.
- On part of the letter only (lines 1-26 against translation lines 1-22) the aligner fails (0.33): with one end loose
  it cannot recover even a 20 %-noise control (0.30). Recorded in WORKLOG.
- **f. 392 decoded with this key (not used to build it)**: fragments of Italian that fit the context, e.g. "...amente",
  "restitutione", "quali hanno effecto", "desiderio essere", "alcuno che", "la S.V.", "amici", "nella"; but no
  sentence holds. State: **decoded, not read**. Method: key recovered based on adjacent plaintext (the sibling letter of
  16 July 1464 and its contemporary translation in the same volume). No reading is claimed; no strict count is made.

## Transcription doubts

By the contributor (issue #4041); the review looked at the leaf, not at each sign. All 19 changes after the blind pass are in `caniatti_f392/corrections.tsv`.

- *Re* (line 2) - read: fo; checked: image, decode; the sign is certain, the sense wants *Papa* (`f-`), open
- *Papa* (line 5) - read: f-, first fo-; checked: image, decode; the o is covered in ink, the same sign as in line 7
- *contentarsene* (line 9) - read: p2, first p7; checked: image, decode; the tail is unclear, t by the sense
- *poriano* (line 12) - read: d-^m, first d-; checked: image, decode; a faded zigzag under a blot, by the sense
- *mai* (line 12) - read: o^m o-. (mii); checked: image, decode; perhaps a dot too many, open
- *vui* (line 13) - read: viui; checked: image, decode; open
- *medesma* (line 13) - read: o-. (i) at the edge; checked: image, decode; open

## Remaining gaps

- *Papa* (twice), *che* (twice), *qui* and the l of *quali*: signs that stand only in this letter - blocker: workable (the key sheet of 1460, Albertoni 97 f. 101v, DECODE R9981, on a better image; other letters by Trezzo)
- *Re* in line 2, where the sense wants *Papa* - blocker: no-key-material (perhaps a slip of the scribe)
- *cie, contentarsene, poriano, mai, vui, medesma, molto*: slips or unclear signs - blocker: workable (compare with the original or a better image)

## Open avenues

- The cipher letter of 16 July 1464 (ff. 283r-284r) could be read again with the new sign table and compared with its translation: a full test of the key.
- The key sheet of 1460 has not been compared with the new table.
- *Dispacci sforzeschi da Napoli* VI, when it is printed.

## Remaining gaps before 26 December 2026 (record)

- f. 392 reads in fragments only - blocker: none outside; workable. The transcription labels lump shapes that the key
  distinguishes (`p`, `q`, `pz`, `o~`), so the key is noisy. Next pass: re-transcribe 283r-284r and 392 with a sign
  inventory drawn from the alignment (where one label aligns with two values, look at the shapes), re-run, re-decode.
  Sign plate 2511 (25 Nov 2026, below) adds two labels to split: delta-u from delta-tilde (39 delta-tilde tokens on
  283r-284r, 5 on f. 392, two of them seen as delta-u), and the "L with a caret" form at 392.10 #14.
- The DECODE Trezzo key sheet (one of R5329-R5344) is untested - blocker: needs a DECODE login (the user's).
- Cerioni 1970's Trezzo table is unopened - blocker: print, not online.
- The short cipher run on 284r.10-11 (translated "deposicione ha facta el cancelliere de miss. [?] Caldora") is not in
  the alignment - workable, minor.
- One reader, one pass for every transcription; nothing checked by a palaeographer or a second reader.

## Escalation

- [x] siblings: f. 283r with its translation and f. 285 with its glosses give the values (issue #4041)
- [x] clear-pages: ff. 281r-282r used
- [x] known-keys: the key rebuilt here and the sheet of 1460 were the start; the sheet itself was not seen again
- [x] print: Di Maio's summary; no printed text of 1464
- [x] key-rebuild: 93 signs, all with a value
- [x] retry: signs read again with finer distinctions (issue #4041)

## Escalation before 26 December 2026 (record)

- [x] siblings: ff. 283r-284r with its contemporary translation 281r-282r used to rebuild the key; f. 285's gloss seen, too loose to use
- [x] clear-pages: f. 393 (the covering clear letter) is not a translation of the slip (catalogue vetting); f. 286 is a clear letter of 17 July
- [ ] known-keys: DECODE R5329-R5344 (Trezzo sheet) and Cerioni 1970 not tested (login / print)
- [x] print: no printed volume of the *Dispacci* for 1464 (vetting of 11 Nov 2026 and this session)
- [x] key-rebuild: soft-EM alignment of the whole sibling letter against its translation (key_full_v1.json)
- [ ] retry: re-transcription with finer sign distinctions, then re-alignment

## Sign plate 2511 (Brice Dudout, 25 Nov 2026, PR #994)

Files: `dudout/` (`READING-2511.md`, `c392-planche-2511.patch`, `sign_check_2511/`, `SHA256SUMS-2511`). No image is
committed. Credit for the key and the transcriptions stays with arya1515 (Arya Sanketbhai Patel, #648).

A blind shape plate made from Gallica view 393 (f. 392), with options cut from view 393 and f. 283r (view 284): for each
boxed sign Brice Dudout chose the closest shape, with no value or reading shown. The ten targets are places where
`c392.txt` and the contributor's own transcription (not in the repository) differ and the shape decides a word, so this
is a diagnostic, not a sample. The rule (`REGLE-SELECTION.md`, English `RULE-2511.md`) and the frames
(`scripts/items.json`) were hashed before the vignettes and the answers (sha256 5e54bd8f..., items e14ddd83...; date
line 25 Nov 2026 22:38 CET, 12 minutes before the answers' export). Rule and answers are in one commit, so the order
rests on the contributor's record and that date line.

- **Controls** 3 of 3 (392.11 #1 t, 392.11 #7 oto, 392.13 #19 qa).
- **As in c392 (7):** p7 at 392.06 #26 and 392.07 #15 (kept apart from pz); hr at 392.10 #27 and 392.13 #21; 4e at
  392.04 #3 and 392.06 #20; long r at 392.10 #20.
- **Corrected (2):** delta-u, not delta-tilde, at 392.07 #10 and 392.09 #14. delta-u aligns with "on", delta-tilde
  with "or", so the delta-tilde label lumps two shapes.
- **Unresolved (1):** 392.10 #14 was answered "none / other shape" with no remark. c392's L^a there is doubtful.
- **Recorded** as `outcome.sign_check` (10 targets, controls 3 of 3) and a solution step of 25 Nov 2026. Model roles not
  stated by the contributor; recorded from the files (the PR is signed "Brice Dudout (with Claude)", so all five roles
  are listed).
- **Not applied:** `c392-planche-2511.patch` (392.07 #10 and 392.09 #14 delta-tilde -> delta-u; 392.10 #14
  L^a -> L^a?). `c392.txt` is arya1515's transcription and is unchanged.
- **Fragments of f. 392:** with the key's top values and h = qu where the next signs spell quest-/quell-, five new
  fragments, all {probable} because they rest on sense: electione, questo, (c)ontent-, quelle, quella. With the 8 of
  "Results" that makes 13, of roughly 120 words. Confirmed: restitucione, desiderio essere, -creto. No sentence holds:
  f. 392 stays **decoded, not read**; class and method unchanged.

Corrections to the contributor's files (made here, not in his files):
1. T10: the description "an L with a caret above" (in `results.tsv`, `READING-2511.md` and the PR text) is the model's
   look at the image, not the reader's: the reader answered "none / other shape" with no remark.
2. The hashed rule numbers places on the contributor's own transcription; `RULE-2511.md` and `READING-2511.md` call them
   c392 places. They agree except on line 13: in `c392.txt` the `hr` asked as T3 is 392.13 #21 (#20 is `h`), and the
   control `qa` is #19, not #18.
3. `READING-2511.md`, "the other δ~ of c392 (5 on f. 392 ...)": c392 has 5 δ~ on f. 392 in all, including the two
   seen as δ^u, so 3 others.

Not checked by the project: the boxed signs against the Gallica views, and the contributor's own transcription.

## 12 Dec 2026: a period key sheet (Andrew Beling, with AI agents; read by three AI readers, two of them blind; no person has checked it)
- Cremona, Biblioteca Statale, ms. Albertoni 97, f. 101v (DECODE R9981): "Zifra novissima cum Antonio de Trezo, sibi missa
  ex castro Neapolim die xxvi augusti 1460". All 24 of its values compared with `key_full_v1.json` are the same syllable or the same value in shorter or longer form (syllables 2 ac,
  7 af, 8 al, 1 am, 4o ar, 4l at, 4ll ep, 4π er, 4e es, 4a et, xδ ic, δπ in; words t che, E como, L qu(a), Lu per(che),
  L^a sua, L^u la S.V.; letters o a, oto o, -o c). Table and caveats in `cremona_key_f101v.md`. The key rebuilt from the
  16 July 1464 letter now has evidence from outside the texts it was built from.
- A wider comparison (cold check, 12 Dec 2026) of the signs whose labels can be matched to the sheet: 59 agree, 15 are
  compatible within the image's resolution or the label's range, 3 differ: `ar` = en (43) in the key, where the sheet has
  `ar` = ug and writes en as a 4-form; `δ` = id (8), where the plain delta on the sheet is ib; `4^` = us (weight 1). Letter
  labels that lump shapes (`p`, `o-`, `o~`) are not comparable. Table in `cremona_key_f101v.md`.
- Not done: the sheet settled on a better image; f. 392 decoded with the full sheet under a test written down first.
  Class and method unchanged.

## 21 Dec 2026: first f. 392 decode with the Cremona 1460 key, paleographic check, and published regesto

Files: `kuba_f392_2112/` (`c392_v2.txt`, `key_cremona_1464.tsv`, `decode.py`, `decryption.txt`, `reading_partial.md`,
`translation_partial_en.md`). Contributed by `kubafracek` with `Gemini Helium High` (orchestrated by `Gemini Neon`).
Existing files (`c392.txt`, `key_full_v1.json`, `dudout/`, `cremona_key_f101v.md`) are unchanged. No Gallica images are
committed (BnF Gallica public-domain / non-commercial reuse terms; scans fetched via `openapi.bnf.fr` IIIF for views 284,
285, 286, 393, 394).

### Prior-art discovery (missed in 11 Nov vetting and earlier passes)
- **Published regesto (summary, not a decipherment):** Emilia Di Maio, *Dispacci Sforzeschi da Napoli, Regesti:
  Inventario 1590* (`https://www.cdlstoria.unina.it/storia/dipartimentostoriaold/sforza/inventario1590.html`), lists
  `BNF, Italien, 1590, 392 p. s. in cifra`, **8 Sept 1464**, *[campo presso Vasto]*, marked *"Da pubblicare in
  Dispacci Sforzeschi, VI"*:
  > *Contrordine segreto del re: Antonio Piccolomini, duca di Amalfi, deve assicurarsi della buona disposizione del nuovo pontefice (Paolo II), prima di cedergli Castel Sant'Angelo. L'elezione di un papa veneziano suscita qualche timore in Ferrante.*
  Found **after** our independent decode below; no word in `kuba_f392_2112/` was supplied from it.
- **Covering clear letter (`f. 393r`, Gallica view 394):** place-date reads `Ex felicibus castris regijs apud castrum amonis die viij Septembris 1464` (**Vasto Aimone / Vasto**, Abruzzo), matching the regesto.

### Visual check on Gallica view 393 (2x-3x zoom; recorded in `kuba_f392_2112/c392_v2.txt`)
Eight corrections to `c392.txt` (plus two scribal strikeouts at `392.05 #6 fo` and `392.05 #11 ff?`):
- `392.04 #1`: `h` -> `y`
- `392.05 #10`: `Lt` -> `t`
- `392.05 #18`: `Lt?` -> `E` (matches `392.07 #4`)
- `392.06 #8`: `to?` -> `đ` (crossed-stem shape)
- `392.07 #5`: `to` -> `đ` (same crossed-stem shape)
- `392.07 #10`: `δ~` -> `δ^u` (independently confirms Dudout plate 2511)
- `392.09 #14`: `δ~` -> `δ^u` (independently confirms Dudout plate 2511)
- `392.10 #14`: `L^a` -> `L^?` (L with caret above; independently confirms Dudout plate 2511)

### Deterministic replay (`kuba_f392_2112/decode.py`) and transcription doubts
First deterministic sign-by-sign replay of f. 392 combining `cremona_key_f101v.md` (Albertoni 97, f. 101v, 26 Aug 1460)
and `key_full_v1.json` (16 July 1464 sibling). No language model, no regesto input.
- Two of the three Cremona/1464 disagreements noted on 12 Dec resolve on f. 392 itself: `ar = en` (not `ug`, confirmed in
  `-atamente` / `onestamente`, lines 1-3) and `δ = id` (not `ib`, confirmed in `desiderio`, line 6). `L^a` updates from
  1460 `la Ex.tia sua` to `la Maesta sua` (15 tokens in `c_full_aligned.txt`, the full letter, vs 14 `maestasua` in `t281_full.txt`); `L^u` = `la S.V.`
  (12 vs 12); `Lu` = `perche` (13 vs 15).
- Tentative assignments flagged in `key_cremona_1464.tsv`: `4f = uc` (`392.01 d[uc]a`), `p- = r` (`392.11 vost[r]i`).
- **Outcome:** no full sentence; 3 mostly clear clauses (`392.06`, `392.07`, `392.13`) and 5 partial clauses (`392.04`, `392.05`,
  `392.08`, `392.10`, `392.11`). `392.11` was first given as a sentence, `che io a la S.V. sono esposte cioe poco vostri amici`; the key gives
  `es t os at e`, not *esposte*, and *io*, *poco* and *vostri* need a letter chosen or supplied (review of PR #2993, 21 Dec 2026). High
  table coverage (377/398 tokens mapped) reflects lumped `kv1` shapes (`p`, `q`, `o~`, `o-`, `pz`), not 95% prose read;
  `outcome.class` **stays `"not read"`**.

## Earlier doubts (record, 21 Dec 2026)
- `392.02 #15-16`: `q-^a? pz?` (unclear strokes in `c[a]s[t]el[lo] s[an]ct[an]g[el]o`).
- `392.05 #6 fo`, `#11 ff?`: scribal strikeouts / overstrikes retained for positional fidelity.
- `392.07 #18 f`: absent from `283r-284r` (`de questo <f>o habia`).
- `392.10 #14 L^?`: L with caret above (unresolved; confirms Dudout plate 2511).
- `392.13` right edge: `δ` at margin (`medes[ima]`); check whether a faint trailing stroke was trimmed.
- Lumped shapes across `c392.txt` and `c283.txt`: `p` (`t`/`r`/`p`), `pz` (`t`/`s`), `q` (`ed`/`an`/`e`), `o~` (`e`/`i`/`n`),
  `o-` (`i`/`a`/`e`), `δ~` (`or`/`ot`/`o`).

## Remaining gaps (updated 21 Dec 2026)
- Full sentence-level reading of f. 392 still blocked by the ~15 unattested signs (`Lo`, `Lo~`, `fo`, `-δ^o`, `-δ^u`,
  `q-^a`, `ct`, `r^a`, `f`, `4'`, `pπ`, `go`, `4p`, `o~^u`, `L^?`) and lumped shapes listed above.
- High-resolution scan of Cremona, Biblioteca Statale, ms. Albertoni 97, f. 101v (DECODE R9981) still needed (login-gated;
  only ~880 px image read on 12 Dec 2026).
- *Dispacci Sforzeschi da Napoli*, vol. VI (1464) remains unpublished.
- Cerioni (1970) Trezzo table still unopened (print only).

## Escalation (updated 21 Dec 2026)
- [x] siblings: ff. 283r-284r + translation ff. 281r-282r aligned and cross-checked against f. 392 rare signs
- [x] clear-pages: f. 393r place-date verified (`apud castrum amonis`, Vasto Aimone, 8 Sept 1464)
- [x] print/online prior art: Emilia Di Maio's regesto (`cdlstoria.unina.it`) found; full text still unpublished (`Dispacci`, VI)
- [x] Cremona 1460 key test: first deterministic replay of f. 392 run (`kuba_f392_2112/decode.py`)
- [ ] known-keys: high-res DECODE R9981 (Albertoni 97 f. 101v) / R5329-R5344 (login) and Cerioni 1970 (print)
- [ ] retry: full re-transcription of ff. 283r-284r and f. 392 splitting `p`, `q`, `o~`, `o-`, `pz`, `δ~`
