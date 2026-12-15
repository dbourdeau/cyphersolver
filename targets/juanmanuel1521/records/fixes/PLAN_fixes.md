# Plan: the verifier's six fixes and a scripted recount, Juan Manuel to Charles V, Rome, 13 Aug 1521 (BNE MSS/20212/61, letter 5)

AI agents, 17 Nov 2026. Written before the two fresh helpers are launched and before any count is run. This is NOT a new
test of Kolosova's key; no test is run here. What the worker has already seen: round one's and round two's notes and
decodes, round two's word table, the verifier's notes and settled code list, and her thesis pages 184-188.

## Inputs (unchanged, hashes checked 13:14 EST)
Round two: helpers R1a-R3b, recon/{A,BC}_align.json and _stretches.json, recon/all_reconciled.txt (sha256 47ac3ff8...),
hidden/sheet_mapping.tsv (65433e8e...), readings/words_input.txt (7d44d5a5...). Verifier: key/code_list_settled.json.

## Fix 1: code list
Start from the verifier's settled list (166 sure, 24 doubtful). Changes, each checked on the page images
(`key/zoom/`): `es` = `soy` (pp. 184 and 186); `mil` = `pbp` or `pop` (the middle letter is a bowl with a short rising
stroke; both typings accepted, as the verifier did for other two-way letters); `me` as the page shows it. Any entry whose
only doubt was a collision removed by these changes is re-marked. k-initial and r-initial groups stay separate series;
no letter is merged with another anywhere. Her printed values are used as printed.

## Fix 2: credit
`pef` = lo, `ru`/`rn` = se, `red` = Vuestra Majestad are hers (sure entries of her list). The only value of ours is the
unlisted sign S31 = c, counted in its own column.

## Fix 3: g/r
A g/r position is any position of the reconciled text transcribed S42 (her g tile), or where the readers split between
S42 and S36 (her r). Main count: a word containing a g/r position is unread. Column "g/r resolved by the dictionary":
all g/r positions of the word are tried as g and as r; if exactly one assignment gives a word of the list, the word is
read with it; if none or more than one, unread.

## Fix 4: closures that depended on k = r
`scripts/revote_strict.py` re-runs round two's vote on round two's own alignment and stretches with the k -> r
normalisation removed. Every position whose result changes is listed (`work/kr_undone.tsv`). Then two fresh blind helpers
(Opus, medium effort; separate folders inside this folder; `helper_pack/INSTRUCTIONS.md`; 3x line crops copied from
round two, sha256 in `helper_pack/SHA256SUMS`; no key, no decode) transcribe every group of ordinary letters on the 27
lines that hold a re-read target. Targets: every position where any round-two reader wrote a group of the kek/pak family
(kek, xex, rer, pak, pax, par, pac) or where the result is one of them, plus the other positions changed by the strict
vote (kon, rok, keg, rik, kap). The helpers are not told which groups are targets. Their group lists are matched to
round two's groups on each line by order (edit distance on the group sequence). At a target, the group closes only
where both helpers' best readings are identical letter for letter (doubt marks ignored); otherwise it is open ('?').
This replaces the earlier result at the target, even where two round-two readers had agreed.

## Fix 6: f. 16r line 26 (round two's line A26, the group round two read `ru`)
The same two helpers' readings of that group are recorded as they give them (u or v). If both read `rv`, the group is
`rv` (her "si"); if both `ru`, `ru` (her "Se"); otherwise open.

## Fix 5: the scripted read share (`scripts/readshare.py`)
- Words: round two's word division, taken over as token spans (`inputs/word_spans.tsv`, made by
  `scripts/word_spans.py`; 506 cipher words; eight spans fixed by hand, listed in the script). Clear text excluded.
- Text: round two's reconciled text after fix 4 and fix 6. "Agreed" = closed in that text (two of three readers, or both
  fresh helpers at a target).
- A word is READ (her key alone) if: every position is closed; every sign has a value in her p. 158 alphabet (round two's
  mapping; S08 and S31 have none; no g/r position); every code group in it is a SURE entry of the corrected list (exact
  form, or one of the typings the settled list accepts); and the mechanical decode (sign values and code meanings run
  together) is a word of the list below or of the names-and-numbers list. A word that is one code group alone (with or
  without a following s) counts as read when the group is sure: its meaning is the word.
- Word list: every word of (a) Hernando del Pulgar, Crónica de los Reyes Católicos (Valencia 1780 edition, Internet
  Archive bub_gb_RB9nAr9N5AkC, OCR text); (b) Jerónimo Zurita, Anales (1580, Internet Archive bub_gb_XgWt5lHz3_MC, OCR
  text), words occurring at least twice; (c) Juan Manuel's own letters of 1496-97 as read in our earlier work
  (`output/juanmanuel_fixes_2026-11-17/final/normalised_*`, bracketed supplements removed).
- Comparison key (applied to both sides): lower case; accents removed; ñ -> n; i/j/y one letter; u/v/b one letter;
  ç, z and c before e or i one letter; ss -> s; h dropped; m -> n before b or p; k -> c; a word whose decode has j is also
  tried with x for j (period dexar / dejar). The count states how many read words need a merge beyond the verifier's
  (i/j/y, u/v, ç/z, k/c).
- Names and numbers list (fixed here): Verona, Mantua, Zurich (Çuriq, Zuriq, Curiq), Innsbruck (Ispruq, Isprug,
  Ispruch), Fucar, Fucares, Juan, Iuan, Mateo, Venecia, veneciano(s), Roma, Trento, Milan, Flandes, Alemania, Papa,
  suizos; numbers uno to diez, veinte, ciento, mil.
- Columns, by page and letter: (1) her key alone (main figure); (2) plus our S31 = c; (3) plus g/r resolved by the
  dictionary (cumulative). Earlier figures beside it with a line on each difference.
- The script is deterministic and standard-library only.

## Outputs
Final transcription (her sign and group names), mechanical decode, diplomatic reading with every hole, g/r place and
departure marked, normalised text, English translation (AI agent's), per-word table, table of all code-group
occurrences with contexts (values only where her list is sure). NOTES_juanmanuel1521_fixes.md.
