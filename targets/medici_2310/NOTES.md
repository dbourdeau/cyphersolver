# medici_2310 (Catalogue #2310) — Notes

Status: in progress (strict read 64.9%, below the open-avenues floor of 80%; siblings, clear pages, known keys and print not yet searched)

## Transcription doubts

- **Human check status:** Both independent blind transcriptions of `doc. 214r` (`d214_blind_passA.txt`, `d214_blind_passB.txt`; `825 / 846 = 97.52%` raw exact match, `SM = 0.9758`), the transcription of `doc. 213r`, and all zoom relabel checks (`relabel_checks.md`) were performed by AI vision sessions (`Gemini / Antigravity`). **No person has yet compared individual cipher signs directly against the ASF MAP LXXII scans.**
- **Water-stained margin on `doc. 213r`:** The right margin of `doc. 213r` (L06–L11) carries heavy water damage and ink fade, accounting for most of the 20 open `H` holes on that leaf.
- **Secondary value of null digits:** Digit `9` functions primarily as a Florentine null (*nulla*, 40+ occurrences) but appears 5 times where Renaissance Latin/Italian requires `x` (`examinare`, `Alexandri`, `maxime`, `uxore`, `dixisse`); digit `1` appears 3 times in positions suggesting `d`. Both remain empty nulls in deterministic 1-to-1 replay (`key.tsv`) and are graded `W_typo` rather than strict `W`.
- **Open family name on `doc. 214r`:** The surname after *Raffaello, son of Alessandro de ...* decodes as `Puis` / `[?Puccis]` and remains open (`H`), so the historical identification of the household (*Francesco del Giocondo* / *Lisa uxore* / *Piero*) and the c. 1512–1519 date are **inferences** from the decoded text rather than archive-confirmed facts.
- **RFC 3161 scope:** `verification/MANIFEST_v1.sha256.tsr` (`2026-12-13T13:10:05Z`) proves that the frozen files were not altered after `13:10:05 GMT`. It does **not** prove that `key_v1.tsv` was fitted without seeing `doc. 214r`, that the two AI readers were isolated, or that a person checked the ASF images (those execution logs are not recorded in the repository).

## Remaining gaps

- Water-stained right margin of doc. 213r (L06-L11) and the 213r L01 opening, 20 open H holes - blocker: illegible; heavy water damage and ink fade, no better image seen (ASF scans only). Strict W stands at 150 / 231 (64.9%); W + W_typo at 202 / 231 (87.4%).
- Short open stretches on doc. 214r, 9 open H holes (L08-L09 atdistime/deinmine, qpsicie ^x iso, L11 cechi qnltdo) - blocker: too-short; the stretches are a few signs each, with too little context to fix the values.
- 3 open or rare glyph types, 16 tokens (profile.json outcome.codes_open) - blocker: too-short; too few occurrences to settle a value.
- Secondary 9 = x and 1 = d behaviour - blocker: needs-physical-access; a third sibling slip or a key table in ASF MAP / Dieci di Balia is needed to say whether 9 was dual-assigned in the original table or improvised for Latin x.
- Independent human sign check against the ASF MAP LXXII 213r/214r scans (outcome.human_check not yet populated) - blocker: needs-physical-access; no person has compared individual signs with the scans.

## Escalation

- [ ] siblings: not done; search ASF Mediceo avanti il Principato (filze LXXII and adjacent 1512-1519 Medici dossiers) and the Otto di Guardia registers (1512-1519) for Ludovico Corsini's homicide summons and any sibling slip with this 45-sign table.
- [ ] clear-pages: not done; no clear or postscript page next to the slips has been checked.
- [ ] known-keys: not done; other Florentine keys of the decade not tried.
- [ ] print: not done; the identification (Francesco del Giocondo, c. 1512-1519) is an inference, no edition searched.
- [ ] key-rebuild: the key was extended from 40 to 45 attested entries after decoding doc. 214r; further extension waits for the open holes.
- [ ] retry: not done.
