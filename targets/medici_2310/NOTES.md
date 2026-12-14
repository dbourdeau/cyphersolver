# medici_2310 (Catalogue #2310) — Notes

## Transcription doubts

- **Human check status:** Both independent blind transcriptions of `doc. 214r` (`d214_blind_passA.txt`, `d214_blind_passB.txt`; `825 / 846 = 97.52%` raw exact match, `SM = 0.9758`), the transcription of `doc. 213r`, and all zoom relabel checks (`relabel_checks.md`) were performed by AI vision sessions (`Gemini / Antigravity`). **No person has yet compared individual cipher signs directly against the ASF MAP LXXII scans.**
- **Water-stained margin on `doc. 213r`:** The right margin of `doc. 213r` (L06–L11) carries heavy water damage and ink fade, accounting for most of the 20 open `H` holes on that leaf.
- **Secondary value of null digits:** Digit `9` functions primarily as a Florentine null (*nulla*, 40+ occurrences) but appears 5 times where Renaissance Latin/Italian requires `x` (`examinare`, `Alexandri`, `maxime`, `uxore`, `dixisse`); digit `1` appears 3 times in positions suggesting `d`. Both remain empty nulls in deterministic 1-to-1 replay (`key.tsv`) and are graded `W_typo` rather than strict `W`.
- **Open family name on `doc. 214r`:** The surname after *Raffaello, son of Alessandro de ...* decodes as `Puis` / `[?Puccis]` and remains open (`H`), so the historical identification of the household (*Francesco del Giocondo* / *Lisa uxore* / *Piero*) and the c. 1512–1519 date are **inferences** from the decoded text rather than archive-confirmed facts.
- **RFC 3161 scope:** `verification/MANIFEST_v1.sha256.tsr` (`2026-12-13T13:10:05Z`) proves that the frozen files were not altered after `13:10:05 GMT`. It does **not** prove that `key_v1.tsv` was fitted without seeing `doc. 214r`, that the two AI readers were isolated, or that a person checked the ASF images (those execution logs are not recorded in the repository).

## Remaining gaps

- **29 open holes (`H` in `reading_words.tsv`: 20 on `doc. 213r`, 9 on `doc. 214r`) — blocker: `workable` (partly `damaged` on `213r` right margin).** Strict `W` stands at `150 / 231` (`64.9%`); `W + W_typo` stands at `202 / 231` (`87.4%`). Short open stretches include `213r` L01 opening, L06–L11 right margin, and `214r` L08–L09 (`atdistime`/`deinmine`, `qpsicie ^x iso`) and L11 (`cechi qnltdo`).
- **3 open / rare glyph types (16 tokens) — blocker: `workable`.** Listed in `profile.json` (`outcome.codes_open`).
- **Secondary `9 = x` / `1 = d` polyphonic behavior — blocker: `workable`.** Needs a third sibling letter or key table in ASF MAP / Dieci di Balìa to confirm whether `9` was dual-assigned in the original table or improvised for Latin `x`.
- **Independent human sign check — blocker: `workable`.** No human has yet verified individual signs against the ASF MAP LXXII 213r/214r scans (`outcome.human_check` not yet populated).

## Escalation

1. **Human visual check on ASF scans:** When ASF MAP LXXII 213r and 214r are accessible to a human reviewer, spot-check `relabel_checks.md`, the `213r` water-stained margin, and the surname `[?Puis/Puccis]` on `214r` to record `outcome.human_check`.
2. **Sibling key / archival cross-check:** Search ASF *Mediceo avanti il Principato* (filze LXXII and adjacent 1512–1519 Medici dossiers) and *Otto di Guardia* criminal registers (1512–1519) for Ludovico Corsini's homicide summons and any sibling slip using this exact 45-sign Florentine table to close the 29 open holes and verify the date and Giocondo inference.
