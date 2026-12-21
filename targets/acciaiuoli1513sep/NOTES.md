# acciaiuoli1513sep: Roberto Acciaiuoli to Niccolò Capponi, Amiens, 10 September 1513 (lead 11296)

Status: read, written up (`docs/acciaiuoli1513sep.html`). **Read with the known key** (Gabbrielli no. 120): 995 of 1,042 words (95.5%) are the unedited key output, counted by `check_aligned.py`; four places are unread. See "Second transcription and reading (21 Dec 2026)" at the end, which supersedes the figures, the gaps and the "not read" state in the sections before it. Those sections are kept as the record of PRs #2791 and #2994.

## The document

Florence, Biblioteca nazionale centrale, Ginori Conti 29.79, cc. 1r-2v (Manus record 612681; BNCF inv. 3421656). Images: the library's public viewer, [BNCF0003831109](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003831109) (825 px wide; no image is included here). Signed *Robertus Acciaiolus*, dated in clear *Ex Amiens die x Septemb. M.D.XIII*. c. 1r is clear (Pandolfini's despatch from Rome, Acciaiuoli's wish to be recalled); c. 1v has four clear lines (he has read the relevant chapter to Robertet), then about 22 cipher lines in three blocks with clear sentences between them; c. 2r is cipher throughout (about 31 lines); c. 2v has about 17 cipher lines, a clear paragraph and two more cipher lines before the close. No interlinear decipherment.

## System and key

The Florentine syllabary of `targets/acciaiuoli1513` and `targets/pandolfini1514`: a consonant sign with the vowel as a superscript figure (1-5 = u, o, i, e, a), bare letter signs, doubled consonants, word signs. `decode.py` uses `../acciaiuoli1513/key.tsv` unchanged and adds `key-hand.tsv`, the shapes of this hand that the letter of 23 October does not name (sigma, reversed c, the looped delta, the R-like e, phi, the gallows h and a few barred signs), each with its source: all but one come from Gabbrielli's alphabet as transcribed in `../acciaiuoli1513/gabbrielli-120.md`; the gallows = h rests on this letter (*et ha ragione*, *così havendo*).

`literal.txt` is the unedited output on `transcription.txt`.

## What the decode gives

Phrases the key gives (holes and doubtful words in brackets; `literal.txt` has every line):

- 1v L01: [?Sua Maestà] desidera [?spedire] questo concilio et ha ragione et Sua Maestà lo desidera [... 3] et non [...] et non ne tien conto
- 1v L02: et [?voglia] che fussi a casa el diavolo et quando se li ricorda [... 10]
- 2r L05: pensi di preservare el re [...] nel [?grado] che merita
- 2r L07: vuole el concilio [...] vi si mandi prelati e se ne manderà
- 2r L08: se vuol procedere contro e cardinali
- 2r L21: dicendo che noi siamo rebelli et inimici [della chiesa]
- 2v L01: [?voluto dare] el castello di [?Milano] [... 3] saremo con loro [... 5]
- 2v L03: [... 4] che darra loro et così havendo [... 4] mi [?prego]

The council (*concilio*, the cardinals, "rebels and enemies of the Church") fits the end of the Pisa-Lyon schism in autumn 1513, and *el castello di Milano* the French garrison still holding the castle; neither is used as evidence for the key.

## How it was checked

- Protocol written and hashed (SHA-256 036d6eb0...) before the images were fetched; three amendments, each hashed before the measurement (scope cut to 10 lines because of the 825 px images; lexicon enlarged; the score counts only words of four letters or more, since short words cover any syllable string). The criterion was changed before the measurement and the change is stated.
- Not reproducible from this folder (review of PR #2791, 20 Dec 2026): the protocol and its three amendments, the frozen held-out transcription of 2v L01-L05, the lexicon, the scoring script and the raw outputs of both measurements are not filed here, nor the per-line hand counts behind 495 / 171 / 65%. The two S values and the shares below are as reported; `decode.py` and `literal.txt` do reproduce.
- Held-out portion: c. 2v cipher lines 1-5, transcribed shape by shape and frozen (SHA-256 9bf42c01...) before any decoding. One measurement on 19 Dec 2026: share of decoded letters covered by Italian words of four letters or more, S = 0.413; 200 keys with the values shuffled within each sign class (seed 20261219): best 0.357, median 0.200. S is above every control but under the bar set beforehand (S at least 0.55 and 0.20 above the best control), so the key is **not validated** on this letter by the measure. The same measure gives 0.638 against 0.354 on the transcription of `acciaiuoli1513` (positive control). Those lines are spent and will not be measured again.
- Review plate AC1 (19 Dec 2026): 30 signs of 1v lines 1-4 and 2v lines 6-10 shown as crops with shape classes, answered by Brice Dudout; the three control signs were named right. It confirmed 13 readings, corrected 5 (a single double-barred z where two signs had been read in *voglia*; the round d = r in *ricorda*; the superscript over the first T is 5, not the m of Sua Maestà; a 5 over a z; the looped sign after *desidera* is a struck 0, not *per*) and gave superscripts for two more.
- The other 59 lines: transcribed by Claude Fable 5.2 (API, one request) from the page images and line strips, with five calibration lines and an inventory of shapes but no key values. Agreement with Opus on the seven lines both did: 0.84 on shapes, 0.71 on shapes with superscripts. Decoded with the key unchanged; a second measurement, planned and hashed before scoring, on those 59 lines (3,391 letters): S = 0.429 against 200 shuffled keys (best 0.390, median 0.243), again above every control and under the bar: not validated. The raw decode had been seen before the plan was written; neither key nor transcription was changed after.
- Review plate AC2 (19 Dec 2026): 37 signs (three controls) of Fable's lines, one crop per shape class, answered by Brice Dudout. Two controls right; the third (S against a flat 5, already named S on plate AC1) was missed, so the four S-or-5 questions are not counted. Two questions were badly framed and two unanswered. Confirmed: *cose*, *quello* (2r L8), *cardinali*, *conosciamo*, *della*, *preservare*, *procedere*, *manderà*, *facto*. Brice saw at four places a "barred 6 or barred b" that the plate never offered: it is the b-like sign with a flagged top that Gabbrielli lists under I and key.tsv names W (= i); Fable had written it 6. With it *l'intentione*, *in mano*, *noi* and *noi siamo* are the key's output. The sign before r in *nostro*, *nostra*, *nostri* was seen as a phi (four times), not the dash-and-loop t of the key, so those words stay probable. A D with a raised 3, in no key, stands where *del* fits (2r L7).

## Remaining gaps as of 19 Dec 2026 (superseded)

- About 358 unread words (of about 1,024) - blocker: illegible (superscript 3, 4 and 5 and the tilde are not told apart at 825 px; sigma, small circle and reversed c; looped delta and round d; z with a hooked tail against 9)
- About 171 words one sign or superscript off (among them nostro, nostra, nostri, questo, questi) - blocker: illegible (phi against the circle with a stroke; S against a flat 5 not told apart even on a review plate)
- The word signs M with a raised 1, T with a raised 5 and D with a raised 3 (proposed *del*) - blocker: open-codes (not in Gabbrielli's key no. 120 or in key.tsv)
- Shapes Fable could not name ([~°], [Cu], [&], barred p) - blocker: illegible
- No reading file yet (sentences with holes marked, translation) - blocker: workable

## Escalation as of 19 Dec 2026 (superseded)

- [x] siblings: `acciaiuoli1513` (23 Oct 1513, same writer and place) and `pandolfini1514` share the system; key.tsv of acciaiuoli1513 applied unchanged
- [x] clear-pages: cc. 1r, 1v and 2v clear passages read for context; c. 3r of the folder fetched, it is another letter
- [x] known-keys: Gabbrielli no. 120 (through key.tsv and gabbrielli-120.md); Dudout's machiavelli-1510 key (Dieci, VI/82) is a letter cipher without superscripts and does not apply
- [x] print: Desjardins-Canestrini vol. II prints Acciaiuoli's letters of 26 Sept and 20 Nov 1513 only (vetting of lead 11296); this letter is to a private correspondent
- [ ] key-rebuild: n/a, the key is known; what is missing is a legible transcription
- [x] retry: doubtful signs put to a second reader on two plates (AC1, AC2), corrections applied; the missing barred-b sign identified as key.tsv W
- [ ] better images: a request to the BNCF for reproductions of cc. 1v-2v is the next step (not sent)

## Transcription doubts

Second transcription (21 Dec 2026), signs of `aligned.txt`:

- hole of about a dozen signs (1v L21, torn edge) - read: not read; checked: image, decode, transcription; the paper is lost, and the two signs after it (saa in the key) make no word
- square L (1v L10, before *un simile acto*) - read: not read; checked: image, decode, transcription; p in the key gives no word
- joined sign (1v L11, after *imporre*) - read: not read; checked: image, decode, transcription; s in the key gives no word
- g (2r L07, between *quanti* and *e' vorrà*) - read: not read; checked: image, decode, transcription; a in the key gives no sense there
- bare 6 (2v L18, after *di Salerno a*) - read: 6 = Inghilterra, as the key gives it; checked: image, decode, transcription; the same hand writes 4 = Cristianissimo without a comma too (1v L07, L09), and its p always has a vowel figure
- J against r^3 (2r L24) - read: r^3, so *posiamo* and no hole; checked: image, decode; found by the reading review
- the 2-like sign, b or c (15 words) - read: b; checked: image, decode, transcription; the two shapes of Gabbrielli's key are not told apart here, so the words count as holes
- T^t, T^s against T^5 (*Sua Santità*) - read: T with a raised letter; checked: image, decode, transcription; the blind readers wrote 5 or s, the sense fixes it
- S against flat 5, r against δ and Γ - read: as in `aligned.txt`; checked: image, decode, transcription; look-alike shapes, counted as one in `compare_transcriptions.py`

First transcription (19 Dec 2026), signs of `transcription.txt`, kept as the record:

- superscript figures 3 / 4 / 5 / tilde throughout (e.g. 1v L01 t in *spedire*, 2v L01 the vowels of *Milano*) - read: as transcribed; checked: image, decode; plate AC1 settled eight of them; the others stay holes
- sigma / six / small circle (1v L01, L03, L04; 2v L04) - read: sigma = s, six = p with a vowel; checked: image, decode, plate AC1 (S1-S3: six)
- bare б, the b-like sign with a barred top (89 places; 2r L01, L10, L13, L21 on plate AC2) - read: W = i (key.tsv, Gabbrielli's I); checked: image, decode, plate AC2 (remarks "barred 6 or barred b" at all four)
- circle with a stroke before r (2r L10, L11, L15, L16) - read: phi as transcribed (e), t wanted by the sense (nostro); checked: image, decode, plate AC2 (phi four times); words left probable
- D with a raised 3 (2r L7, L9; 2v L7) - read: D^3, no value; checked: image, decode, plate AC2; *del* proposed at 2r L7
- looped delta (d) / round d (r) (1v L01 *spedire*, L02 *ricorda*, L04 *trovar*) - read: delta at L01, round d at L02 and L04; checked: image, decode, plate AC1
- z with two bars (1v L02 *voglia*) - read: gg (key.tsv g#); checked: image, decode, plate AC1-11; *voggia* for *voglia*, left as a proposal
- gallows sign (1v L01, 2v L03) - read: h; checked: image, decode, plate AC1-08 (not an F)
- 5 against S (2v L05 *[?questa] cosa*) - read: 5; checked: image, decode; the sense wants S with 4
- phi and barred phi (2v L04-05) - read: e and x; checked: image, decode; no word results at the end of 2v L04

## Prior art

Lead 11296 (Dan Bourdeau, vetting of 18 Dec 2026): Desjardins-Canestrini vol. II has Acciaiuoli's letters of 26 Sept and 20 Nov 1513, not this one; known.py on the shelfmark no hit. Searches of the repository's issues and pull requests (19 Dec 2026) for 11296, Acciaiuoli and Ginori found only the vetting PR and the work on the letter of 23 October. DECODE was searched in the vetting of 18 Dec 2026 (catalogue entry 11296: Acciaiuoli, Capponi, Amiens, Ginori Conti): the letter is not there.

## Tools

Claude (Anthropic, Claude Opus 5.5) as an agent for Brice Dudout: download of the viewer images, transcription of 12 lines, decoding, measurements and this folder; Claude Fable 5.2 through the Anthropic API for the transcription of the other 59 lines (one request); further Claude agents built the two review plates. Brice Dudout answered the plates. Python 3 (`decode.py`), macOS sips for crops (not kept).

## Update: visually verified glyph pass, reading, and reproducible control (21 Dec 2026)

This pass keeps `../acciaiuoli1513/key.tsv` unchanged (Gabbrielli no. 120, DECODE R5807) and upgrades `targets/acciaiuoli1513sep` in place ("one key, one entry") rather than opening a duplicate folder for `#11296`. It adds:

- `corrections.tsv` — **61 visually verified token corrections** on `transcription.txt` (every line/index programmatically checked), plus dropping the non-cipher comment row `2vL20` (**70 cipher lines**, 2,594 symbol tokens excluding `‹…›` markers, 142 distinct tokens).
- `key-hand.tsv` — **5 G120 / `key.tsv`-documented shapes** added after visual verification on 2x–4x enhanced crops of the 825 px BNCF scans: bare `g = a` (G120 tall long-tailed A; 25/25 clean Italian contexts), bare `Ø = t`, bare `t# = tt`, bare `p# = pp` (`2rL30` *sappiamo*, previously `[p barré]`), and word `Q^u = più` (`2rL20`, `2rL24`, `2vL09`, previously `[Cu]`). Open signs `T^5` (10), `M^1` (1), `D^3` (2 remaining), `[~°]` (3), `[&]` (1), `0^2` (1), `0^5` (1), `σ^2` (5), `σ^5` (2), and `h^3`/`h^4`/`n^2`/`n^3`/`Γ^5`/`ϖ^4` remain honestly unmapped (respecting review plate AC1 for `T^5`).
- `score_control.py` — reproducible 200-key matched shuffled control against `lang/lexicons/it.json.gz`.
- `reading.md` and `translation_en.md` — first full partial Italian reading and matching English translation of all 70 cipher lines with clear framing italicized.
- `WORKLOG.md` — dated step-by-step log.

### Image resolution check

All four leaves (`BNCF0003831110`–`BNCF0003831113`, 825×1105 to 836×1118 px) were re-downloaded from BNCF Teca (`azione=showImg&sequence=N&mode=1`). Query parameters `&reduce=1&height=3000`, `&reduce=0&height=4000`, and `&reduce=0.5&height=2234` all returned identical 825×1117 (237,404-byte) JPEGs, confirming ~825 px is the public viewer ceiling.

*Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro.*

### Changes verified in `corrections.tsv` (61 tokens)

- `ϕ` → `Ø` (24 places): *contro, altre, nostra/nostri/nostro, altri, rimet[tere], altrui, mostrere, vostro, altro, mostra, mostrassi* (circle cut by slanting stroke = G120 T, not phi).
- `5^4` → `S^4` (15 places) and `5^5` → `S^5` (1 place, `2rL11` *quattro*): *questi, quello, quella, questo, questa*.
- `g#` → `t#` (10 places): *tutti, tutto, quattro, sotto* (two barred `t`s, G120 TT).
- `[Cu]` → `Q^u` (3 places: `2rL20`, `2rL24`, `2vL09`): *più*.
- `D^3` → `D^n` (2 places: `2rL07` *concilio*, `2rL09` *convengo*); `D^2` → `D^e` (`2vL10` *come adviene*); `D^n` → `D^e` (`2vL14` *come si possa*).
- `t` → `Γ` (2 places: `2rL20` idx 1, `2rL22` idx 4, *chiesa*).
- `6#` → `g#` (`1vL14`, *di già*).
- `[p barré]` → `p#` (`2rL30` idx 23, *sappiamo*).
- Non-cipher comment row `2vL20` (*la bande ne contient aucun signe chiffré...*) removed from `transcription.txt`.

### Reproducible matched control (`score_control.py`)

Measured with `lang/lexicons/it.json.gz` (18,464 words of length ≥ 4, corpus count ≥ 20), DP maximum non-overlapping character coverage, 200 shuffled keys per sign class (seed `20261221`):

| Text | Letters | S (lexicon coverage) | Shuffled median | Shuffled p95 | Shuffled max | Margin vs max | Beat controls |
|---|---:|---:|---:|---:|---:|---:|---:|
| PR #2791 baseline (70 lines) | 4,255 | 0.5420 (2,306/4,255) | — | — | — | — | — |
| **Updated (70 lines)** | **4,320** | **0.5741 (2,480/4,320)** | **0.3217** | **0.4014** | **0.4315** | **+0.1425** | **200/200** |
| Updated `2vL01–L05` subset | 307 | 0.5407 (166/307) | — | — | — | — | — |

The updated transcription + `key-hand.tsv` improves reproducible lexicon coverage by **+3.21 percentage points** over PR #2791 and beats **200/200** matched shuffled controls by **+0.1425** above the strongest control. (Note: PR #2791's original S = 0.413 / 0.429 used an unfiled lexicon and script; `score_control.py` uses the repo's committed `lang/lexicons/it.json.gz` so the test is fully reproducible.)

### Reading and honesty audit

Exact cipher-word breakdown of `reading.md` (excluding clear framing, headers, metadata, and summary):

- Plain key output: **749 / 990 (75.7%)**
- Open code / word signs `[...]`: **8 / 990 (0.8%)**
- Plain + code: **757 / 990 (76.5%)**
- Marked proposals `[?...]`: **138 / 990 (13.9%)** → plain + code + proposed: **895 / 990 (90.4%)**
- Unread gaps `[...]`: **95 / 990 (9.6%)**

Exact substring audit of unbracketed words (len ≥ 3) in `reading.md` against the folded `literal.txt` stream: **499 / 543 (91.9%)** exact substrings, **10 (1.8%)** `ff`/`ss` key equivalence, and **34 (6.3%)** orthographic variants (`i`/`j` in *Giulio*, `d`/`h` in *adversa/adversità/adviene*, `ch`/`c` in *alcuno*, `ns` in *mostra/mostrassi*, etc.) or minor single-letter normalizations.

Validator scores (`PYTHONUTF8=1`):
- `docs/_check_reading.py --file targets/acciaiuoli1513sep/reading.md`: `lang: it`, `coverage: 0.814`, `shape: reading`, `sentences: 128`, `clean: 32`, `clean_share: 0.25`, `words: 1759`, `hole_rate: 0.244` (`read_share = 0.756`).
- `docs/_check_reading.py --file targets/acciaiuoli1513sep/translation_en.md`: `lang: en`, `coverage: 0.975`, `shape: reading`, `sentences: 110`, `clean: 58`, `clean_share: 0.527`, `words: 1303`, `hole_rate: 0.131`.

Because `clean_share` on `reading.md` is `0.25` (below the ~`0.60` hint for `read in part`, owing to conservative bracketing of `[?word]` and `[...]` at 825 px) and `reading_review` is deliberately omitted for maintainers, `profile.json` conservatively keeps `outcome.class: "not read"` (`state: "decoded, not read"`). Maintainers may grade and promote the entry to `"read in part"` if they judge the coherent prose and 76.5% unedited key output (90.4% with proposals) sufficient.

### Updated remaining gaps

- Residual 825 px ambiguity on superscripts `3`/`4`/`5`/tilde, `r`/`t`, `z`/`2`, `c`/`0`, `h`/`n`, `n`/`p`, and left end of `1vL21` (`‹?×12›`) — blocker: `illegible` (higher-resolution BNCF reproductions needed).
- Unmapped word/hand signs `T^5` (10), `M^1` (1), `D^3` (2 remaining), `[~°]` (3), `[&]` (1), `0^2` (1), `0^5` (1), `σ^2` (5), `σ^5` (2) — blocker: `open-codes`.
- Postscript `2vL18–19` (*arcivescovo [?di Salerno]* / *Genova*) and `2rL26` `c`/`b` confusions — blocker: `illegible` / `workable`.

### Transcription doubts (added 21 Dec 2026)

- `bare g` (25+ places) — read: `a` (G120 tall long-tailed A); checked: 2x–4x crops, 25/25 clean Italian contexts (`altri`, `altro`, `adversa`, `adversità`, `adviene`, `aiutare`, `a proposito`, `all'onore`, `a me`, `a lei`, `accio`).
- `bare Ø` vs `ϕ` (24 places corrected) — read: `t` (`Ø`, circle with slanting stroke); checked: zoomed crops + Italian contexts (*contro*, *nostro/a/i*, *altri/e/o*, *vostro*, *mostra/mostrassi*).
- `bare t#` vs `g#` (10 places corrected) — read: `tt` (two barred `t`s, G120 TT); checked: zoomed crops + *tutti, tutto, quattro, sotto*.
- `S^4`/`S^5` vs `5^4`/`5^5` (16 places corrected) — read: `qu-` (*questi, quello, quella, questo, questa, quattro*); checked: zoomed crops.
- `c` (`z`) / `b` (`2`) on `2rL26` and `2rL01`/`2rL11–12`/`2rL24` (*Giulio* / *Papa Giulio*) — left marked `[?b]`, `[?ce]`, `[?Papa]` in `reading.md` rather than silently altering `transcription.txt`.
- `1vL21` left end (`‹?×12›`) — faint on enhanced crop; left marked unread rather than guessed.

### Escalation status

- [x] one-key-one-entry check: confirmed `#11296` is already `targets/acciaiuoli1513sep` (PR #2791); checked GitHub API for open PRs on `#11296`, `acciaiuoli1513sep`, and `29.79` (none open).
- [x] viewer resolution check: tested `reduce`/`height` parameters on BNCF Teca (`825 px` max public).
- [x] reproducible matched control: `score_control.py` committed using `lang/lexicons/it.json.gz` (200 shuffled keys, seed `20261221`).
- [x] reading and translation: `reading.md` and `translation_en.md` drafted honestly with full MiC/BNCF credit line.
- [ ] better images: high-resolution BNCF reproduction request for cc. 1v–2v remains the main external blocker.

### Prior art checked

Checked `targets/acciaiuoli1513/` and `targets/acciaiuoli1513sep/` on `upstream/main` (PR #2791, 19 Dec 2026; PR #841), `cyphersolver.com/solve/11296.html`, and GitHub PR search (no open PRs on `#11296`, `acciaiuoli1513sep`, or `29.79`; only closed/merged PRs #2791, #2759, #2789, #2752).

### Tools and disclosure

`Gemini Helium High` orchestrated by `Gemini Neon` with `KubaFracek` (PR #10): BNCF Teca download and resolution check, 2x–4x crop generation (Python/Pillow), visual glyph audit (`corrections.tsv`, `key-hand.tsv`), reproducible matched control (`score_control.py`, Python 3 + `lang/lexicons/it.json.gz`), `reading.md`, `translation_en.md`, `WORKLOG.md`, and documentation/schema updates. Prior PR #2791 work by Brice Dudout (`Claude Opus 5.5` and `Claude Fable 5.2`) and `key.tsv` by Andrew Aymeloglu (PR #841, Gabbrielli no. 120) are preserved and credited.

## Second transcription and reading (21 Dec 2026, Claude Opus 5.6 for Daniel Bourdeau)

Built on PR #2994 (KubaFracek), whose 61 corrections and first reading were the starting point. The 825 px images are the largest served, but 4x line crops of them do separate the superscripts.

**Files.** `aligned.txt` (all signs again from the images, divided into words), `key-11296.tsv` (values added), `check_aligned.py` (decodes it, writes `literal2.txt`, counts), `reading.md`, `translation_en.md`, `blind_check.txt` and `compare_transcriptions.py` (blind second transcription), `score_aligned.py` (control).

**What was wrong before.** 6 (p) had been read 8 (t); G (g) and δ (d) were merged; the tildes of 1v were missed; the word signs E^t *fare*, crossed Q *per*, plain Q *perché*, P *ogni*, V^0 *tempo*, Q^0 *però* are in Gabbrielli's key but had not been applied; the code numbers 2 *Papa*, 4 *Cristianissimo* and 20 *Svizzeri* were read as letters. One sign is new here: π = m (campo, tempi, temporalibus, quoniam, tempus, enim, autem). The double-barred b-like sign is taken as Gabbrielli's barred b = bb (habbi, debba); its shape here was matched by sense.

**Two hands.** 1v L01 to L16 (*passate*) and 2v L18-19 are in the hand of the clear text, darker, with ß, ϖ, a tall h and a different G; from *Voi havete* in 1v L16 the cipher is in a second, paler hand. The letter says so itself: *parte el secretario et parte io l'habbiamo conducta a fine*. That the second hand is Acciaiuoli's own follows from that sentence; no autograph was compared.

**Count** (`check_aligned.py`): 1,042 words. 995 key output; 15 where the 2-like sign is read b (Gabbrielli has two such signs, 2 = b and a z-like 2 = c; the shapes differ in places, as in *subito*, but were not told apart throughout); 5 on a word sign proposed here (T = *sempre*, four places; F^e = *essere*, one); 22 corrected; 5 unread. One more word, [essere] on c. 2r, is supplied with no sign behind it and is outside the count. The strict share, everything but the first group a hole, is 95.5%. The hole at the torn edge of 1v L21 is counted as one word though perhaps a dozen signs are gone; counted as four words the share is 95.2%. The first count (994 of 1,043) was made before the reading review and included one null as a word.

**Checks.**
- Blind transcription: four separate agents were given the line crops and a list of shape names, without key, language, text or repository. After corrections 2,516 of 2,577 signs agreed (97.6%), counting the pairs in `EQ` of `compare_transcriptions.py` (S and flat 5, r and δ and Γ, T^s and T^5, and so on) as one shape. The comparison changed the reading: *del desiderio suo* (I had written *a cedere [el] suo*), *non faremo noi* (*[m]ai*), *et noi lo sappiamo* (*[?sempre]*), and *fructuo[s]a*, *har[à]*, *c[o]se*, *sp[i]ditione* are now marked as corrected. The agents are the same model as the transcriber, so a shared misreading of a shape would not show.
- Control: `score_aligned.py`, the measure of `score_control.py`: S = 0.752 against 200 shuffled keys (best 0.447, median 0.348). The word signs added by sense are in the key when it is scored, but T and F^e are 5 signs of 2,572.
- Two Latin tags come out (weak evidence: π = m was fixed by sense partly on their words): *quoniam nunc est tempus acceptabile* (cf. 2 Cor. 6:2) and *ille enim equitatu, hi autem peditatu valent*.
- Key replay (`replay.py`, `docs/_replay.py`): 1,016 of 1,042 words of `reading.md` are what the key files give, 22 differ and are marked, none differs without a mark. The rate is higher than the strict count because the b words and the two proposed word signs are values in the key files.
- Reading review by a separate agent (Claude Opus 5.6, 21 Dec 2026) that had not made the reading: grade A. It checked three sentences sign by sign on the images and found errors, all checked again on the images and corrected: *subito* (I had *su[s]citò ... [che]*), *posiamo* (I had *poss[i]amo [...]*), *si giudica resti* (*si giudicaresti*), 6 = *Inghilterra* in 2v L18, *questo ragionamento*, *condocta* and *Lorentio* in the clear text, and four passages of the translation.
- No person has checked the reading against the images.

**Content.** Louis XII, through Robertet, wants the council of Pisa ended but not by an act that confesses error; he offers the Pope a blank sheet; he objects to four cardinals of Julius II's making as judges; he blames Leo X for uniting the Swiss, *già in Borgogna a danni nostri*, who wear the keys on the breast; he will not give up the castle of Milan. Acciaiuoli argues for helping the French, since only France with the Swiss could resist the Turk. The Robertet attribution of the long speech rests on the clear opening of 1v (*mi è parso leggierlo a Robertet ... replicherò quello ne respose*). The date agrees with the Swiss siege of Dijon (September 1513, from general knowledge, not looked up here).

## Remaining gaps

- 1v L21, torn lower edge, about a dozen signs and the two after them - blocker: illegible (paper lost)
- 1v L10, one sign before *un simile acto* (square L, p in the key) - blocker: too-short
- 1v L11, one joined sign between *imporre* and *[u]na* - blocker: illegible
- 2r L07, the g between *quanti* and *e' vorrà* (a in the key) - blocker: too-short
- word signs T (four places, *sempre* proposed) and F^e (*essere* proposed) - blocker: open-codes (not in Gabbrielli's key)

## Escalation

- [x] siblings: the key of `acciaiuoli1513`; T, F^e not found there
- [x] clear-pages: clear passages of cc. 1v and 2v read; cc. 3r-9v of the folder looked at, all clear, no key
- [x] known-keys: Gabbrielli no. 120, now with its word signs and code numbers
- [x] print: as under Prior art; one web search on 21 Dec 2026 found no print of this letter; Desjardins not reopened
- [x] key-rebuild: two sign values and three word signs added (`key-11296.tsv`)
- [x] retry: second transcription, blind transcription, retry of every open place on zooms
