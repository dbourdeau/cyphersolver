# 33/9 decoding plan (written before any decoding of the settled transcription; 25-26 Dec 2026)

Input: `blind/ADJ/settled.tsv`, frozen (SHA-256 in `blind/frozen/ADJ.sha256`) before this plan is run.
Dictionary: RAE headword list `sources/raw/screen_rebels_2026-12-25/lexicon/rae_allwords.txt` (93,937 lines), accents
removed, simple plural and feminine forms (`solve.py`).

Runs:
1. **Cipher alone (no clerk key):** every sign open; hill-climb (`solve.py climb`, 40 restarts) to maximise entries whose
   first group is a dictionary word. Record which letter each sign gets.
2. **With the clerk's key** (frame 1051; only values legible there: a, b, c, d, e, f, g, h, l, m, n, o, sign codes as the
   frozen transcription names them), other signs open; same climb.
3. **Independent check not used by the climb:** share of entries whose decoded first letter equals the column heading
   letter (regions R01-R05, R12-R18, R22-R26 per regions.tsv; Y = i).
4. **Controls:** (a) 200 random permutations of the final key, same scorer (`solve.py shuffle`); (b) planted lists:
   done before the real run (180 clean words: 8/8 open letters recovered; 60 words with 10% sign errors: 7/8).

Pass marks (set now):
- The run-1 key agrees with the clerk's legible values on at least 10 of 12 letters (shows the solve from the cipher alone).
- Final key: at least 95% of stroke-script entries read (first group a dictionary word, or a dictionary word after a
  correction already present as an alternative in the settled transcription); column-initial agreement at least 95%.
- Shuffled keys: maximum below 10% of entries.
Anything short of these is reported as short, with every unread entry listed.

## Addendum, 26 Dec 2026 (before the third reading is run)
Measured on the settled transcription with the key from runs 1-3: 140/212 exact, 15 more with the writer's spelling
variants (73.1%). Short of the mark. A third blind transcriber (T3) re-copies only the unread lines (`blind/T3/lines.tsv`),
seeing no earlier reading. Merge rule, fixed now: per line, align T3 with the settled reading; at each sign where they
differ, T3's sign is taken only if T1 or T2 had that same sign at that place (majority of three blind readers);
otherwise the settled sign stays. Then recount once with the same key file (`run3_key.json`) and scorers. No key change
after seeing the merged readings.

## Addendum 2, 26 Dec 2026 (before the second image pass; after the cold check)
Baseline (cold-checked): 145 of 211 entries exact headwords (68.7%); variant tier withdrawn.
Second pass, all blind to readings and to the key:
- Two fresh readers (T4, T5) re-copy the 66 unread lines (`blind/P2/lines.tsv`) with three notation additions: `~` after a
  sign with an overline or tilde above it; `^` before a sign written above the line; `{u}` only for two strokes joined at
  the foot, `II` only for two strokes standing apart.
- One shape judge (CL) decides, from all occurrences and with no letters given: is `{r}` a separate sign or `{T}` with a
  faint cap; is `{L}` a separate sign or the tall stroke `{l}`.
Merge rule, fixed now: start from `blind/frozen/merged.tsv`. In each listed line, a differing segment is replaced only where
T4 and T5 agree with each other on it (two fresh blind readers against one settled reading). A `~` mark is added where T4 and
T5 both record it. CL's class decisions are applied as code merges (e.g. `{r}` -> `{T}`) only if CL decides "same sign".
Recount once with `run3_key.json` unchanged (plus `~` on Ib read as ñ, which the key allows as n), exact headwords only,
denominator 211. Shuffle control rerun. Pass mark unchanged (95%).
