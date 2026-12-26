# Limantour to Ventura Barrera, Chihuahua, 18 January 1894: letter-cipher telegram on the bandits (catalogue 11955; contributed)

Status: read (13 of 13 words, 100.0%); key recovered from ciphertext-only.

CEHM Carso, CDLIV.Copiadores.Ministro-I.2.Libro6.166. CEHM page scan (address in issue #3487); the text is that of the catalogue entry.

Mexico's finance minister asks Ventura Barrera in Chihuahua to keep him informed by telegraph about the "bandoleros", in the weeks of the border raids of January 1894.

## The key

Simple substitution, 18 letters with one sign each; e, f, m, n, t and u stand for themselves. The nine groups do not follow the words. The table is `key.tsv`. 62 letters and a one-to-one key give one correct Spanish sentence with nothing left over.

## How it was found

A solver scored letter swaps against Spanish text with the group breaks removed; three of the seven letters that occur once (i, v, f) were settled by the words sírvase and telégrafo.

## Files

`transcription.txt` (cipher text), `key.tsv`, `decryption.txt` (the output of the key, not corrected), `reading.md`, `translation.md`, `decode.py` (`--check` makes the decryption again and compares the reading with it).

## Transcription doubts

- none: every letter is clear on the copy

## Remaining gaps

None in the coded text.

## Escalation

Not needed: read.

## Prior art

No earlier reading found by the contributor in web searches and in this repository, nor in the AI Decipherment Register (HCPortal, our copy). The CEHM catalogue card gives no reading. A key was agreed with Barrera in August 1893 according to the catalogue entry; the key itself was not found. Printed editions of Limantour's papers were not checked.

## Images checked

The scan was opened: the nine groups agree letter by letter.

Second copy (issue #4208, 26 December 2026): Andrew Sabo, with Claude, copied the whole text from the scan before opening our transcription. 62 of 62 letters agree, and the key gives the same reading. The identity of Barrera and the events were not checked. No person has looked at the scan.

## Provenance and licence

Transcription, key, reading, notes and translation by Luca Di Santo (GitHub: Zelozzzz), with Claude (Claude Code), CC BY 4.0, stated in issue #3487. Filed by the maintainers. No person is recorded as having compared the text with the image.

## Independent verification (26 December 2026)

Jakub Frąckiewicz with Gemini (Antigravity) performed an independent blind transcription and verification from the full-resolution CEHM Carso scan (`CDLIV.Copiadores.Ministro-I.2.Libro6.166.0001.jpg`) before opening the repository transcription or key files.

- **Transcription:** Blind reading agreed on 61 / 62 letters on the first pass (initially misreading the 5th letter of group 9 `ápjeqpo` as `g`); re-inspection of the descender confirms straight-stem `q` (matching `q` in `bopgq` and `qbfpáejp`, distinct from looped `g` in `bopgq` and `ejpogbn`), giving **62 / 62 exact agreement** across all nine groups, including the tilde on `ñ` in group 1 and the acute accents on `á` in groups 5 and 9.
- **Header and signature:** Scan confirms `18 Enero — 94. / Telegrama. / Sr. D. Ventura Barrera. / Chihuahua.` and signature `Limantour`.
- **Key and decryption:** Independently re-run via `python decode.py --check`: reproduces `decryption.txt` (13 / 13 words, 0 holes, `1.000`). Existing transcription, key, reading, and translation files left unchanged.

