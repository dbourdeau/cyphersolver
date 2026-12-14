# Plan: BNE MSS/20212/61/5 (Juan Manuel to Charles V, Rome, 13 Aug 1521), tests of existing keys, written 17 Nov 2026 about 10:45 EST

Written by the AI worker BEFORE any helper transcribed anything and BEFORE any decode of this letter. The worker has
looked at the page images (to cut the line crops and read the date and clear lines) and has noticed that several Latin
groups seen at a glance (`sal`, `mab`, `pex`, `pof`, `tob`, `tut`) are in Kolosova's Ko.2 vocabulary; nothing has been
decoded. One run of `scripts/tests5.py`; every result reported, misses included.

## Material

- Line crops `crops5/` (60 lines: A01-A27 = f. 16r, B01-B27 = f. 16v, C01-C06 = f. 17r; SHA256SUMS there), cut from
  `sources/raw/juanmanuel1521_2026-11-17/carta5_jpg/`.
- Sign sheet `signsheet/signsheet_K.png`: 42 tiles cut from Kolosova 2017 p. 158 (PDF p. 162), IDs only. Hidden legend
  `key/ko2_alphabet_tiles.tsv` (tile -> Kolosova's value). Values are Kolosova's, not adjusted.
- Code list `key/ko2_codes.tsv`: Kolosova's vocabulary pp. 184-188 as read by the worker before any decode (83 sure,
  77 doubtful; `~` marks a second value read for the same-looking group).

## Transcription

Two blind readers, G and H, each split into two fresh helper agents (G1/H1: A01-A27; G2/H2: B01-C06), Opus at medium
effort, `helper_instructions.md`. They see crops and sign sheet only. Outputs hashed on arrival.
Alignment: per line, tokens aligned by edit distance (`scripts/align5.py`); an agreed position = same token; a
position where they differ, or either wrote `?`, `…` or a `?A/B` choice, is a HOLE. Codes compare after lower-casing
and treating k = r. `{M}` and clear text in braces are dropped before decoding (markers and clear text are not
cipher). Opening marker: in A01, tokens before the first `[sal]` are dropped. Also dropped as marker material: `[taf]`,
`[ta]`, `[db]`, `[b]`, `[tafdb]` when directly next to `{M}` or at the start of A01.

## Decoding rule (mechanical)

Tile -> Kolosova value. Code group `[xyz]` -> Kolosova value if in `ko2_codes.tsv` (k = r); `sure` codes give a word,
`doubt` codes and codes not in the list are code-holes. Letters joined in a run until a hole, a code or a line end.

## Tests (one run; key UNCHANGED)

T1 (Kolosova alphabet, no word division): letter-trigram score per letter (bits) of the decoded runs (signs only;
codes, holes and line ends break runs). Model: Quijote + first half of Villa, Memorias (repository corpora, as in
verification 2). Controls: (a) 1,000 tables made by permuting Kolosova's values among the 42 tiles (seed 20261117);
(b) 1,000 samples of held-out period Spanish (second half of the Memorias) cut to the same run lengths.
**Mark: real above every permuted table AND at or above the 5th percentile of (b).** Otherwise MISS.

T2 (word share, mark by rule): share of decoded sign positions (letters + sign holes) covered by lexicon words
(length >= 2, seen >= 3 times in the training text) by a best cover of each run. **Mark M = 5th percentile of the same
measure on 1,000 held-out Spanish samples with the same run lengths and the same hole share punched at random.**
Pass: real >= M and real > 99th percentile of the 1,000 permuted tables. Otherwise MISS.

T3 (Kolosova's code values in context): over the agreed text with every `sure` code replaced by its value (letters
and code values concatenated, no word division, holes break), trigram score per letter **of the code-value letters
and their two neighbours on each side** vs 1,000 tables permuting the `sure` values among the code types that occur.
**Pass: real above the 99th percentile of permuted.** Otherwise MISS.

Other keys (same agreed text, one run each):
- Tomokiyo's Juan Manuel 1522 table (cryptiana AlonsoSanchez.htm, parsed to `key/tomokiyo_jm1522.tsv`); upstream
  code tables: `targets/lopehurtado1520/key_K4.tsv` (Ko.4), `targets/adrian1520/key_K7.json`, `targets/nino1522/key.tsv`,
  `targets/sanchez1522/key_codes.tsv`, `targets/lopehurtado/key_codes.tsv`, `targets/bizozola1520/codes.txt`;
  Galende 1994 docs. 3 and 4 code lists. Measure for each: share of the letter's code tokens (agreed) found in that
  table, and T3 with that table's values. Pass as T3. These tables have no tile alphabet, so T1/T2 do not apply.
- Galende's two Juan Manuel alphabets (docs. 3, 4) and Lasry's no. 95 key: they are written in other sign sets; they
  are compared by shape inventory only (stated as a comparison, not a test).

## Reading (only if T1 and T2 pass)

Diplomatic text with holes; every departure from the mechanical decode marked; normalised text; English translation
(AI agent's). Read share the repository's way: cipher words only (clear lines excluded), a word is read when all its
letters come from agreed signs or a `sure` code and it is a Spanish word in context; codes outside the list or
`doubt` codes are not read. Holes may be closed only on the image and are marked as such.

## Letter 7

No helper transcription is planned before the system is identified. First: docket, date, sign inventory and a
comparison with Lasry's no. 95, Galende's alphabets (docs. 1, 3, 4) and Ko.2 by shape. If no key fits, diagnose the
system (counts, repeats, index of coincidence on a worker sample) and say whether an attack without a key is feasible.
