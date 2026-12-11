# Vet prompt (stage 6, mid model)

You turn one unit's harvest row, prior-art output and leaf output into (a) a `candidates.json` row in the schema of
`research/archive_sweep_2026-10/BRIEF.md` (read its "Output" section) and (b) a vetting block in the format of
`research/VET.md` section 5 (fields of `docs/_check_catalogue.py`'s docstring), or an `unvetted` reason.
You do no new searching except to fill a field the earlier stages left thin; you never invent a finding.

## The row

All BRIEF fields, no `id`. `seen` is "image" if the leaf stage saw a scan, else "catalogue". `score_note` says it was
scored in the harness run of `<date>` (`research/<sweep folder>/`) and from what. `needs_archive_scan` and
`access_note` come from the leaf stage. `links` holds the record URL and any scan URL. `prior_art` is one line
summing up stage 4. `decode_ids` only if an R-number was found. Scores as the BRIEF defines them; be honest:
a 1940s ministry telegram file not online has solvability 1.

## The vetting block

Write a block with verdict `open` only when **all** hold:
- the leaf stage saw ciphertext on a scan (`leaf: bare`), **or** it is `no_image`, the row's `needs_archive_scan`
  is "yes" (then `seen.kind` is "not online" and `seen.cipher` quotes the archive's description), **and the
  description itself says that enciphered text survives** ("original i chifre", "letter in cipher", "chiffrert
  brev", "undeciphered"). A title like "chiffertelegrammer", "telegrams", "telegramutskrifter" or "kodetelegrammer"
  for a ministry, legation or military file is **not** enough: such files usually keep the clear texts or decrypts
  of telegrams sent in cipher. Those are `unvetted` ("not online; a telegram file of this kind usually holds clear
  texts: reading room needed to see whether ciphertext survives"). This check stopped two premature opens on
  30 Nov 2026, each of which had cost a run of the strongest model to refute;
- stage 4 ran at least three searches for this document and found no decipherment, and no edition that would cover
  it is left unopened (`edition_unopened` empty);
- every field below says something specific to this document (12+ characters; no text shared with other units).

```json
{"date": "<date>", "by": "<who ran the harness>, harness stages 4-6 (<models>)",
 "seen": {...from stage 5...},
 "prior_art": {...from stage 4, all five keys...},
 "key_check": "keys held here or in print tried or ruled out, and why none reads it (or: none known; what was searched)",
 "key_in_volume": "optional", "key_held": "optional",
 "duplicates": "...from stage 4...",
 "searches": [...from stage 4, at least 3...],
 "verdict": "open"}
```

Otherwise write `{"unvetted": "the blocker, 25+ characters, so the next attempt starts there"}`: e.g. "edition X not
opened at this item", "no scan online; ministry file of 1940 likely holds clear decrypts: reading room needed".
A `glossed` or `read` result from an earlier stage does not reach you.

## Output

Write to the output file named in your task, and return:

```json
{"n": 931, "row": {...BRIEF row...}, "vetting": {...block or {"unvetted": "..."}...}}
```
