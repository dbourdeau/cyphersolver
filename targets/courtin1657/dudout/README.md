# courtin1657/dudout: frozen files, the single measure, the reading, the sign plate

Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents, 1-2 Dec 2026. Text files only: **no image, crop or
derivative of the Riksarkivet images is in this folder.** Cite "Riksarkivet SE/RA/2105/I/A/11/14 (R0003500), images
068-070"; IIIF: `https://lbiiif.riksarkivet.se/arkis!R0003500_00069/full/max/0/default.jpg` (and `_00068`, `_00070`).

The frozen files are committed byte for byte as hashed, so the pre-registration, the transcription headers, the plate
files and `FICHE-LECTURE.md` stay in French; this README is the English account. `frozen.sha256` lists them
(`shasum -a 256 -c frozen.sha256`: 24 OK).

## Files
- `transcription/T-A.txt`, `T-B.txt`: two blind passes (agents with no key and no hypothesis).
- `transcription/T-C1657.txt` (SHA-256 `ebe64839...f1ff`): reconciled transcription, 551 units, frozen before the key
  was built. `PORTION-A-v068-v069.txt` (images 068-069, 449 units: key building) and `PORTION-B-v070g-RESERVEE.txt`
  (image 070, 102 units: the held-out portion).
- `transcription/T-C1657-v2.txt`: T-C1657 with the two corrections of the sign plate (v069d.L8 `86` -> `86:`, v070g.L9
  `7:` -> `7"`). T-C1657.txt and the key are left as frozen.
- `measure/KEY-A-1657.json` (SHA-256 `3113f2a2...357b`): the key built on portion A only (78 valued units).
- `measure/PREREG-C1657.md` (SHA-256 `8b35e501e4ceedabb14c20dbaf0bfc90bde9c3bb41bf1f2efc59808ac5c25758`): the
  pre-registration, written before any unit of portion B was decoded. `PREREG-C1657.md.tsq` / `.tsr`: RFC 3161 query and
  reply from freetsa.org, time **2026-12-02 00:06:39 GMT** (only the hash was sent). Check with
  `openssl ts -reply -in measure/PREREG-C1657.md.tsr -text` (message imprint = the SHA-256 above).
- `measure/MEASURE-C1657.txt`: the result of the single run.
- `measure/fr_corpus.txt.gz`: the French corpus the metric reads (gunzipped SHA-256 `fe99b93e...6d47`, as hashed in the
  pre-registration). It is the French lines of two public-domain 19th-century editions on the Internet Archive
  (`bub_gb_ZcwBAAAAYAAJ`, `fiedler2_bub_gb_yATr0ClU0ccC`, Fiedler's Rákóczi documents), normalised (j=i, v=u, y=i).
- `tools/`: `common.py`, `measure.py`, `measure_final.py` (the metric, hashed in the pre-registration); `solve2.py`,
  `solve3.py`, `solve_letters.py` (the homophonic solver tried and abandoned), `show.py`, `to_digits.py`. They carry the
  author's local paths and are kept unchanged because their hashes are frozen; to re-run, point `CORPUS` in `common.py`
  at the gunzipped corpus and `sys.path` at this folder. The re-run on 2 Dec 2026 gives the same numbers.
- `decryption.txt`: unedited output of the key, unit by unit. `reading_29jun1657.md`: the reading with an English
  translation and the justifications. `FICHE-LECTURE.md`: the French reading sheet (same reading, with the plate section).
- `plate-0312/`: the blind sign plate (see below).

## The key
French nomenclator: numbers of one or two figures with or without a mark above (bar, diaeresis, circumflex, once a
double stroke); number + mark = one unit. Units stand for letters (8 = e, 8̄ = r, 4̄ = n, 4̈ = t, 9̄ = s, 3 = i),
syllables (69̈ = si, 68̈ = se, 58̈ = ra, 77̄ = me, 54 = des) and words (59 = du, 56 = de, 52 = dans, 84 = France,
27̈ = pour, 45̈ = qui). 89 distinct units in the letter. There are no cipher/clear pairs in the volume. A plain homophonic
solver did not converge (it did on a synthetic control), as expected for a syllabic table. The key was built by hand on
portion A from cribs given by the clear text around the cipher: "sieur", "en course", "en louer", "vaisseaux",
"armeroit", "par stratagesme et par surprise", "Duquesne", "Dannemarc", "Danois", "le Sund", "l'Elbe".

## The measure (one only)
- No gloss exists, so character agreement is impossible. The metric, calibrated on portion A before the pre-registration:
  **S1** = graded lexical cover of the decode (optimal segmentation; word lists from the frozen corpus with frequency
  floors by length, plus the proper names of the clear text) and **S2** = cover by words of 5 letters or more. Controls:
  200 random permutations of the key's values among its units, seed 20261202. A unit not in the key is never covered.
- Rule, fixed before: **PASS = S1 >= 0.85 and S2 >= best control + 0.30.**
- Expected power, written into the pre-registration: on portion A itself the key gave S1 0.906 and S2 0.584 against
  controls max 0.304, a margin of +0.280. **The right key already failed, narrowly, on its own training text.** A FAIL was
  likely; a PASS would have been significant.
- **Result: S1 = 0.8138; S2 = 0.4069; controls max 0.3745, mean 0.1031; margin +0.032. FAIL.** 8 of the 102 units of
  portion B are not in the key. Portion B is now spent.
- Decoded with the frozen key after the measure, portion B reads as French that fits the clear around it: "de mer
  dependent", "si la {rupture} survient entre les deux {Roys}", "cette entreprise", "d'icy en Prusse ou en Pomeranie les
  Danois ne prissent ombrage de luy qu'ils connoissent", "le coup qui", "secret et de l'a[d]resse".

## Deviations from the protocol, declared
1. The metric is lexical cover with two thresholds, not character agreement, because there is no gloss.
2. During calibration on portion A, a first metric (unfiltered word list; controls reached 0.94) was dropped; this was
   before the pre-registration was written.
3. Two units read on portion A, 37̈ = po and 11̂ = vo, were added to the key before the final hash.
4. `tools/holdout/` was not used: the order of events rests on the RFC 3161 stamp, which hashes the transcription, both
   portions, the key, the metric and the corpus.

## Blind sign plate courtin-0312 (2 Dec 2026)
Brice Dudout chose to have a sign plate before this pull request. The rule (`plate-0312/REGLE-SELECTION.md`, v2,
SHA-256 `5e306fde...f851`, hashed 07:39:41 CET with `spec-v2.json` and the scripts in `REGLE-SELECTION-v2.sha256`, before
any answer) picks every unit where the blind passes disagree on a figure or a mark, where a pass marked a doubt, or that
carries a doubtful or probable word of the reading: 19 target signs (4 figures 1/7, 11 marks above, 4 line-end strokes
against the binding) and 3 hidden controls. Options were thumbnails of the same hand (3 examples each) plus "none / other
shape", "cannot tell", "illegible", "not a sign" and a free remark; no value, reading or place was shown. Thumbnails were
served on the local network only and are not committed.

- Answers: `plate-0312/reponses-courtin-0312.json` (export 2026-12-02 08:54 UTC, 22 answers). Correspondence answer ->
  code: `plate-0312/key-courtin-0312.json` (kept out of the page until the answers were exported; it holds pixel boxes,
  no image).
- **Controls 3/3.** 17 target signs as transcribed; **2 corrections**: v069d.L8 `86` -> `86:` (a diaeresis; the word
  stays unresolved because 78̄ occurs only once) and v070g.L9 `7:` -> `7"` ("two oblique strokes": a distinct unit; the
  [d] of "a[d]resse" stays supplied). Line-end strokes E1-E4: Brice remarked that they are the same shape as the bar,
  only at the page fold; left as bars (rule v2).
- **No word changes category: 213/216 = 98.6 % read by sense, unchanged.** The key stays not validated. Full
  write-up: `plate-0312/DEPOUILLEMENT.md` (French).

## What this shows and what it does not
The letter decodes as continuous French, every cipher stretch fitting the clear around it, with one hand-built key, and
the held-out image decodes with that key unchanged into French that fits its context. The pre-registered statistical
test did not confirm the key: it was underpowered and failed. **Read, key not validated.** A real validation needs a fresh
portion in the same cipher, such as the intercepted Schlippenbach and Courtin papers of 1655-56 at AGAD
(10/300/0/22/300), or the key "Chifferklaver låda II 82" (Riksarkivet, 1657; DECODE record 4201, not checked).
