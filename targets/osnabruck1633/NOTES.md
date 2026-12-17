# osnabruck1633 (Catalogue #2184) — Notes

## Transcription doubts

Each line: the sign, what it was read as, and what settled it. The two readers were AI vision sessions (`Gemini / Antigravity`); the "image" check below is their 6x zoom of MDZ `bsb00116463_00329`, not a person's.

- L02 word 3: `20353e1d` (Reader A) vs `20357e1d` (Reader B) - read: `3` (`ciuitas`); checked: image, decode
- L06 word 5: `102g7P560` (Reader A) vs `102g70P560` (Reader B) - read: `7` without trailing `0` (`Berghum`); checked: image, decode
- L09 word 6: `604g3` (Reader A) vs `d04g3` (Reader B) - read: `60` (`mori`); checked: image, decode
- L15 word 4: `15d560` (Reader A) vs `15d5d0` (Reader B) - read: `60` (`ausum` / `usum`); checked: image, decode
- L19 word 2: `303da270d1e47` (Reader A) vs `303da270d1e4g` (Reader B) - read: `7` as written (Reader A, and a third reader, an AI, 15 Dec 2026, issue 2427; Reader B had `g`), a writer's slip for `g`, the intended word being `dispensator`; checked: image, decode (the 6x zoom of the first adjudication chose `g`; a 3x crop of MDZ `bsb00116463_00329` at the AI review of 16 Dec 2026 shows a flat top bar with a straight diagonal, unlike the cup-and-tail `g` that ends `inueniatur` two words on in L19). The frozen `transcription.txt` and `decryption.txt` keep `g`; see "Errata after verification".
- L19 word 4: `u2e4` (Reader A) vs `u224` (Reader B) - read: `e` (`peto`); checked: image, decode
- L05 (`35g1g2 15e d54 60170301e4 4102303g2`), light horizontal strike-through line noted by Reader A - read: kept, as the line is syntactically continuous with L04 and L06 (*"dubitare [si] illi iurare aut suo mandato obedire constricti sint"*); checked: image, decode
- L17 and L19, variant glyph `u` (`p`) in `u2e4`, `u2g` - read: as transcribed; checked: image, decode

## Provenance

- **Human check status:** Both independent blind transcriptions (`blind_reader_A.txt`, `blind_reader_B.txt`) and the 6x zoom adjudication were performed by AI vision sessions. **No person has yet compared individual cipher signs directly against the MDZ scan (`bsb00116463_00329`).**
- **Raw dual-reader agreement:** `1,001 / 1,011` characters (`99.01%`), `135 / 135` words aligned; the 6 single-glyph discrepancies are the first six lines under "Transcription doubts".
- **RFC 3161 scope:** `verification/MANIFEST_v1.sha256.tsr` (`2026-12-13T19:23:22Z`) proves that the frozen L01-L13 key and L14-L27 holdout files existed unchanged prior to running `measure.py`; it does not prove human visual verification of the scan.
- **Sources not checked:** the page range for Stüve, *Geschichte des Hochstifts Osnabrück* vol. 3, quoted in `reading_en.md`, has not been checked against the volume.

## Errata after verification (issue 2429, 15 Dec 2026)

minimumnz, with Gemini 4 Neon (Medium) as an AI tool, made a blind transcription and decode of L01-L20 (104 words) from the MDZ scan and re-checked the six discrepancies listed above at 4x. Five agree with the adopted reading (L02 word 3 `3`, L06 word 5 `7` without trailing `0`, L09 word 6 `60`, L15 word 4 `60`, L19 word 4 `e`); nine initial differences at 2x all resolved for `transcription.txt` at 4x. The sixth, the last glyph of L19 word 2 (`dispensator`), is read as `7` (a flat bar with a straight diagonal; key `7` = g, `g` = r), so the writer's `dispensato-g` is a scribal slip for `dispensator`, not a change of reading. The files under the RFC 3161 manifest and the held-out lines L14-L27 are not edited: `transcription.txt` keeps `g`, `decryption.txt` is unchanged, and the slip is recorded here and in the slips list of `reading_en.md` (now 15, from 14). One word moves from sure to slip; the read share stays far above 95% and `outcome.texts[].read_share` is not changed. `verify_replay.py` was rerun here on main: 778/785 tokens decoded mechanically (the issue reports 785/785 replayed), same frozen hashes. No person checked the scans; "Human check status" below is unchanged.

## Remaining gaps

- **4 standalone code groups (`110`, `120`, `170`, `250100`) — blocker: `workable`.** Exact lexical forms are not mechanically proved from this single leaf:
  - `110` (L22, once): grammatically an ablative preposition before `hoste` (*ab* / *a*).
  - `120` (L07, L18, L25, three times): coordinating conjunction (*et* / *ac* / *vel*).
  - `170` (L22, once): interrogative/conditional conjunction before `sit licitum` (*an* / *si*).
  - `250100` (L03, L11, twice): name/title code for the harsh new imperial commandant in Osnabrück. Identifying `250100` as **Colonel Du Mont St. Eloy** is a **historical conjecture** based on the August 1633 garrison conflict, not proved by the cipher alone.
- **Identity of signatory `C. L.` — blocker: `workable`.** The initials at the foot of the letter remain unidentified.
- **Independent human sign check — blocker: `workable`.** A human check of individual cipher glyphs against MDZ `bsb00116463_00329` (especially the 6 AI-adjudicated positions and the 15 minor scribal slips listed in `reading_en.md`) has not yet been performed.

## Escalation

1. **Human paleographic spot-check:** Have a human reviewer compare the 6 Reader A/B discrepancy glyphs and the scribal-slip positions directly against MDZ `bsb00116463_00329` to record `outcome.human_check`.
2. **Sibling letters & archival identification:** Inspect Prince-Bishop Franz Wilhelm von Wartenberg's 1633 Osnabrück correspondence (e.g., Niedersächsisches Landesarchiv, Abteilung Osnabrück, `Rep 100 Abschnitt 1 Nr. 43`, and K. Bierther, *Briefe und Akten zur Geschichte des Dreißigjährigen Krieges*, N.F. II/8) for other letters signed `C. L.` or sharing this cipher, which would confirm `C. L.` and test the conjecture `250100 = Du Mont St. Eloy`.
