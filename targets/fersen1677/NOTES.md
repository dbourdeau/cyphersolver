# Fabian von Fersen to Karl XI from Malmö, 4 and 9 June 1677: German letter cipher on a cyclic 3x8 grid (catalogue 5786 and 5787)

Stockholm, Riksarkivet, *Kollegiers m.fl., landshövdingars, hovrätters och konsistoriers skrivelser till Kungl. Maj:t,
Skåne, Halland och Blekinge*, SE/RA/1134/12/1/7 (image series R0003389, Public Domain Mark):

| catalogue | images | date | cipher groups (measured) |
|---|---|---|---|
| 5786 | 00369R, 00370, 00371L | Malmö, 4 June 1677 | 1,333 |
| 5787 | 00367R-00368L | Malmö, 9 June 1677 | 383 |

Both entries were vetted and promoted on 8 Dec 2026 (batch 5 of scan-backed ciphers) as open: no key, no gloss, no clear
copy. Fabian von Fersen, governor of Malmö, writes to the king during the Scanian War, days before the Danish siege of
Malmö. The letters are partly in clear German; the secret passages are in dot-separated numbers.

**Solution contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1566, 9 Dec 2026**, with a Zenodo
deposit: 10.5281/zenodo.25002800 (downloaded 9 Dec 2026, SHA256SUMS checked; the PDF report is not copied here). The
deposit also covers three cipher systems of Göran Sperling (Malmö 1677-1679, catalogue 5665, 5666, 5704, 5517-5519,
5871-5873, 5891, 5973, 5974): different keys, not part of issue #1566 and not filed or reviewed here.

## The system (his reconstruction, checked here)

- Two-digit groups 12-99, columns 2-9 of three blocks (12-39, 42-69, 72-99), three rows each: a 3x8 grid of 24 letters
  (triplets QRS GHI XYZ NOP DEF TUW KLM ABC by column), the same grid in every block shifted cyclically by five columns.
  Every letter has three homophones (e.g. e = 26, 59, 84).
- Nulls: 7, 8, 9 and every two-digit group ending in 0 or 1 (21 in all); they stand mostly between words.
- Three-digit groups 100-389: a German word nomenclator, 47 codes used, 8 graded probable by him; 323 is sure since 23 Dec 2026, and the other seven are holes in the readings; homophones for
  *undt* (115, 365), *zu* (108, 389). Six codes were corrected on 22-23 Dec 2026 (sections below).
- `key.tsv` is his key in one file (letters, nulls, codes with his grade).

## Checked here (round 28, 9 Dec 2026)

- **Key replay.** `key.tsv` on the transcription (`fersen_replay` logic, now `mk_validation.py` and `replay.py`)
  reproduces his mechanical decryption on all 94 lines: 1,716 groups, none without a value. `decryption_5786.txt`,
  `decryption_5787.txt` are that output, unedited.
- **docs/_replay.py**: two letters his reading changed without a mark: `regiements` (the key's output, kept as written
  in the reading) and `abgnpresset` (read `abg[e]presset`, now marked). After that: reproduces, every difference marked.
- **Statistical test** (`docs/_validate.py`, model de-modern; de-1640s could not be built here, its corpus host is
  blocked): reading -2.328 per letter, random keys -6.000 (z 14.9), shuffled refit -4.054 (max -4.016): pass.
- **Image spot check**: lines 367R L01-L04 and 369R L01-L04 (first four cipher lines of each letter) against the IIIF
  images at full size: every group agrees (98.66.15.74.42.7.32 / 59.23.88.50.41.65.17.44.22.64.76.8.19.48.80.31 / ...).
- **Recount by the read bar** (probable words, supplied and corrected letters are holes): 5786, 263 cipher words,
  253 read, read share 0.962; 5787, 93 cipher words, 90 read, 0.968 (23 Dec 2026, with 323 sure; 22 Dec 2026, after the first code corrections, 89 read, 0.957; before them 252 and 90, 0.958 and 0.968, `research/reading_audit/v10_relabel.py`). His own counts were 257
  sure + 7 probable of 264 and 92 + 1 of 93, with the supplied letters counted as read. Both letters stay above 95%.
- **Held-out claim.** He built the key by annealing on 5786 alone and scored the frozen key on 5787 (z = +17.21 raw,
  +30.33 after regularising the grid). Nothing was frozen in this repository before the measurement, so the order
  rests on his record (README Conventions, 27 Nov 2026); the reading does not depend on it. The regular grid structure
  that came out of the annealer, and the German prose on both letters, are the evidence.

Outcome: **key recovered from ciphertext-only**, class read (both letters), key recovered, codes open 0 (7 probable).

## Prior art

None known. The catalogue vetting of 8 Dec 2026 searched the repository, DECODE and the obvious queries and found no key
or decipherment; a published letter from the king to von Fersen of 2 Dec 1676 carries an interlinear reading, but no key
table for the incoming German letters. No printed edition of these two letters was searched here (the Scanian War
correspondence in *Handlingar rörande Skandinaviens historia* or similar has not been checked). The key was recovered
the day after the entries were published.

## Codes corrected (22 Dec 2026, issue #3202, Gustav Fagerlind)

Other Fersen letters of 1676-77 in the same key carry a decipherment of the time between the lines. They give 112 = auch (was uns),
123 = durch (was ent, probable), 193 = Flotte (was ferner). Seen here by an AI agent on the images R0003389_00113, 00116 and 00118.
Two more follow from the text of 5787: 118 = uns (was so), which the contributor also reports from the letter of 11 July (not checked here on the image),
and 372 = Wasser (was uns), probable only: *uns zu Wasser einzusperren* fits, and 372 stands in the alphabetical order of the
codes after 367 Volck and 370 Wacht. The rest of the key is Viktor Kvant's and unchanged.

**23 Dec 2026 (PR #3324, Gustav Fagerlind, five letters of July 1676 in `targets/fersen1676/`).** The letter of 13 July 1676 has a
decipherment of the time that settles two more codes:
- **323 = Resolution**, now sure: the decipherment has "resolution" there (118R L10-L11). One hole less in 5787.
- **105 = den** (also for *denn*), was dann: "bey den trouppen" (119L L17) and "in den brunnen" (119L L24). The second place was also seen by an AI
  agent for the project on image 00119. In 5786 it stands twice: 370 L14 *als den nicht wurden montiret seyn* (alsdann) and
  371 L02 *als dieser es machet, den mann hatt* (denn). Both were words read before, so no count changes. The statistical test was run again
  with the new values: -2.321 per letter, random keys -5.934, shuffled refit -4.073: pass, as before (the page keeps the figures of 9 December).

## Remaining gaps

- 7 probable nomenclator values (372 Wasser, 135 Braunschweig, 164 Dessein, 173 Express, 255 Lüneburg, 259 Major,
  381 wohl), each seen once or twice; all seven are holes in the readings (six in 5786, one in 5787) - blocker:
  open-codes; the 1676-77 letters with interlinear decipherments (below) do not settle these seven so far
- Six letters the writer left out or miswrote (s[o], h[o]ffen, [ge]fochten, abg[e]presset, [m]eine, woll[e]) - blocker:
  illegible; read as written on the manuscript, counted as holes

## Escalation

- [ ] siblings: the neighbouring leaves of R0003389 were not opened here; Sperling's later letters in R0003390-1 use
  other keys (his deposit).
- [n/a] clear-pages: the clear passages of both letters are used as context only; no decipherment exists.
- [n/a] known-keys: no key of von Fersen's is known; the king's letter of 2 Dec 1676 has an interlinear reading in another
  system (vetting note).
- [ ] print: Scanian War editions not searched.
- [x] key-rebuild: the grid is complete (72 cells, every letter three homophones); the nomenclator holds the 47 codes used.
- [x] retry: every probable code re-read in context by him; no new value found here.

## Transcription doubts

- 75 (368L L13) - read: 75 (t in *sturtze*); checked: image (his enlarged crop), decode; his record, not re-checked here
- 35 (367R L06) - read: 35 (p), as written; checked: image (his crop), decode; the sense wants m (*meine*): a writer's slip, a hole
- 28 (370 L07), 64 (370 L54), 54 (368L L02) - read: as written; checked: image (his crops), decode; slips for *so*, *hoffen*, *wolle*, holes
- three A/B one-token differences (369R-370) - read: as adjudicated; checked: image (his crops), decode (the replayed words read), transcription (two readers)
- 367R L01-L04, 369R L01-L04 - read: as transcribed; checked: image (IIIF full size, here), decode (schwanwedel als er am mitwoche; sindt sehr starck an infanterie); all groups agree

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of five pages, ciphertext-only key recovery, nomenclator, readings
and English translations. Catalogue 5786 and 5787 were found and vetted by the project (dbourdeau, 8 Dec 2026).

## Sources

- Riksarkivet R0003389, images 00367-00371: `https://lbiiif.riksarkivet.se/arkis!R0003389_00369/full/max/0/default.jpg`
  (and _00367, _00368, _00370, _00371); manifest `https://lbiiif.riksarkivet.se/arkis!R0003389/manifest`.
- Viktor Kvant, *Four Swedish Chancery Cipher Systems from Besieged Malmö during the Scanian War (1677-1679)*, Zenodo,
  9 Dec 2026, doi:10.5281/zenodo.25002800 (files in `contributor_kvant/`).
- Issue #1566: https://github.com/dbourdeau/cyphersolver/issues/1566

## Independent verification (22 Dec 2026, Jakub Frąckiewicz)

AI-assisted blind verification from the raw Riksarkivet IIIF scans (`R0003389_00367`, `_00368`, `_00371`), using `Gemini Helium High` (orchestrated by `Gemini Neon`); no human palaeographer check. Frozen blind transcriptions and SHA-256 digests were recorded before opening any file in `targets/fersen1677/` (note: the hashes are first published with this PR, so the blind order rests on our own record). Full report and stdlib comparison script in [`verification_kubafracek/`](verification_kubafracek/report.md).

- **5787 (full, 367R L01–368L L14):** 379 / 383 (98.96%) exact aligned match; all 4 mismatches (`367R L03` tok 5, `367R L06` tok 13, `367R L09` tok 17, `368L L13` tok 5) resolved unambiguously in favour of the existing transcription on 4×/8× raw-ink crops.
- **5786 (folio 00371L, 371 L01–L09):** 182 / 183 (99.45%) exact aligned match; the single mismatch (`371 L05` tok 16: blind `98?` vs repo `48`) resolved unambiguously in favour of `48`.
- **Combined:** **561 / 566 (99.12%)** exact aligned match; **0 errors found** in the checked repository transcriptions. Folios `00369R` and `00370` of `5786` were not transcribed in this pass.
- **Doubts independently confirmed on raw 8× ink:** `367R L06` tok 13 genuinely reads **`35`** (writer's slip for *meine*, properly a hole); `368L L13` tok 5 (previously noted above as not re-checked here) genuinely reads **`75`** (*t* in *sturtze*); `367R L08` tok 4 (`84`) is heavily overwritten/blotted but confirms `84`. No existing transcription, key, reading, or score was altered.
