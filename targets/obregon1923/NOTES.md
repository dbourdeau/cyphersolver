# Alvaro Obregon to Francisco R. Serrano, 14 November 1923 (`obregon1923`, Catalogue #5510)

**Status:** Key recovered from ciphertext-only; read in full (139/139 characters, 26/26 words, 0 slips).

## Historical Context

On 14 November 1923, three weeks before the outbreak of the De la Huerta Rebellion (*rebelion delahuertista*, December 1923), President Alvaro Obregon dispatched cipher telegram `S.P. K.601` from Celaya, Guanajuato to Secretary of War and Marine General Francisco R. Serrano in Mexico City. The message reminds Serrano of the resolution that General Cruz not go to Durango on account of incidents that arose with the state government during Cruz's last stay there. A contemporary clerk annotation at the foot of all three archival copies records: `Nota:.-Repetida en clave de Saenz porque no supieron descifrarla en -Do-` ("Repeated in Saenz's key because they were unable to decipher it in -Do-").

## Archival Witnesses & 3-Witness Stemmatic Collation

The telegram is preserved in FAPECFT, Archivo Fernando Torreblanca, Telegramas, inventory 786 (5), fols. 241-243 (UNM item 6699, PDF pp. 43-45, `7,575,123` bytes, SHA-256 `be630d5c87a769e443de00d2443530e787905bdaf82ba2e87154646598ee04b1`). Full-dossier vetting of all 48 PDF pages confirmed `0` contemporary decipherments (`plaintext.location: ["none"]`, `attack: "ciphertext-only"`) and `0` companion 5-letter cipher telegrams.

| Folio | PDF Page | Stamp / Role | Physical State | Inter-Witness Agreement |
|---|---|---|---|---|
| fol. 241 | p. 43 | `(ORIGINAL)` with Presidential seal | Ribbon-ink top copy; sharpest strike | 139/139 (100.0%) |
| fol. 242 | p. 44 | `(MINUTA)` without seal | First carbon copy from same strike | 139/139 (100.0%) |
| fol. 243 | p. 45 | `(ORIGINAL)` with Presidential seal | Second carbon copy from same strike | 139/139 (100.0%) |

All three witnesses share the exact same 28 active cipher groups (`27 x 5 + 1 x 4 = 139` cipher characters, `V = 20` distinct letters), the heavily overstruck initial `j` in group 22 (`jgnvf`), and a solidly cancelled 5-letter typist error between `xtjkp` and `cfjsz`.

## Recovered Cipher Mechanism & Key

Training-only diagnostics on Groups `G01-G21` (`N = 105`, `V = 19`, `IC = 0.06996`, Sukhotin vowel set `{j, v, c, q, t}`) identified a custom 26-letter monoalphabetic substitution cipher. Multi-restart Simulated Annealing + 2-opt under `es-modern` (`o5`/`o6`) recovered all 19 Training letters on the first pass (`105/105` verbatim Spanish). Unmasking the quarantined Holdout (`G22-G28`, 34 chars) yielded `estado surgieron con go[x?]ierno del mismo`, uniquely attesting the single Holdout-only letter `x -> b` (`gobierno`).

- **Cipher -> Plain (`key.tsv`, 20 attested letters):** `a:c, c:o, d:p, f:d, g:s, h:g, i:v, j:e, k:r, n:t, p:n, q:u, r:z, s:l, t:i, u:y, v:a, x:b, y:q, z:m`.
- **Replay parity (`replay.json`):** `26/26` words read (`100.0%`, `0` unread holes); `26/26` words (`100.0%`) and `139/139` characters (`100.0%`) verbatim with `0` marked slips, `0` silent emendations, and `0` dropped units.

## Pre-Registered Holdout & Statistical Validation

1. **Layer-1 & Layer-2 DigiCert RFC 3161 freezes:** `PRE_DECODE_SPLIT_SHA256SUMS.txt.tsr` and `PRE_HOLDOUT_KEY.sha256.tsr` both verify `Verification: OK` via `openssl ts -verify` prior to unmasking Holdout.
2. **Official `tools/holdout/measure.py`:** `PROTOCOL_v1.json` contained a parameter typo (`min_groups: 30` instead of `4`, exceeding `measure.py`'s hardcoded `max_groups=8`), producing `0.0000` for real and all 9,999 controls; `v1` is preserved untouched per `tools/holdout/README.md`. `PROTOCOL_v2.json` (`min_word=4, min_groups=4`, same untouched 19-letter `key_v1.tsv` and 34-char `holdout_v1.txt`, 9,999 controls) scored `lex = 0.5152` vs `ctrl_mean = 0.1012` (`best_ctrl = 0.5455`, `z = +4.02`, `p = 0.0011`, `10/9,999`), limited by `max_groups=8` excluding 9-letter `surgieron` and splitting `gobierno` at unmapped `x`. `tools/holdout/check.py obregon1923` returns `result: valid` (`2 result(s) checked.`). Both results read **`verdict: NOT VALIDATED`**: in v1 every score is 0, and in v2 the best control (`0.5455`) is above the real score (`0.5152`), so the official measure does not validate the key on its own; the 34-character holdout is too short for the lexical metric. The key rests on the plaintext itself (one complete Spanish sentence, no slips), `docs/_validate.py` (`pass`) and the supplementary test below. (Added in review, 11 Dec 2026.)
3. **Supplementary 9,999-control `es-modern` `o5_ns` unseen-Holdout test:** On the exact same untouched `key_v1.tsv` and `holdout_v1.txt`, `real = -1.6236` vs `ctrl_mean = -5.9506` (`sd = 0.8080`, `best = -3.2505`), `z = +5.36`, `0/9,999` (`p = 0.0001`).
4. **Official `docs/_validate.py` (`es-modern`, 139 tokens, 20 types, 6.95 tokens/type):** `reading = -1.991` (polyphony `0.0`), random keys `-7.300` (`z = 7.0`, `p = 0.005`), shuffled refit `-3.791` (`z = 15.8`), annealer power `-2.732`, **`verdict: pass`**. Negative control (`--control`) returned `verdict: underdetermined` (`z = 0.1`).

## Transcription doubts

- Group 22 (`jgnvf`, line 3, char 1): heavily overstruck letter across all three carbon copies; read: `j` (`e` in `Estado`); checked: image, decode, transcription (12x zoomed 3-witness audit plate on `fol. 241` shows clear `j` hook and dot, confirmed by independent Pass A/B transcription and mechanical decode).
- Pound-like mark (issue 2221, 14 Dec 2026): a mark like a pound sign stands after "Serrano" and below "Afectuosamente" on fol. 241 (PDF p. 43). It lies outside the cipher stream and is not in the 28 groups; the transcription has no sign for it. Seen on the scan here, meaning not known.
- Craig Vander Galien's check (issue 2221; with Gemini and OpenAI Codex as tools, all internal): the 28 groups and 139 letters agree with the transcription; the overstruck first letter of group 22 is j (nothing legible underneath); five characters are struck out between groups 26 and 27, as recorded; all 20 key values fit his reading. The six cipher letters with no occurrence in the text (b, e, l, m, o, w by his count) are not covered by any of this. The three copies are impressions of one typing, so the check adds no independent witness. No key or reading change.

## Escalation

- Full-dossier scan (PDF pp. 1-48) for cleartext or companion 5-letter telegrams: done (none found).
- 3-witness independent Pass A/B transcription and 12x audit plate: done (139/139 agreement).
- Training-only monoalphabetic cryptanalysis and unseen Holdout + `_validate.py` verification: done (100.0% verbatim read, 0 remaining gaps).

## Independent verification (31 December 2026)

(Maintainers' note: this section is the contributor's account. The file `blind_transcription.txt` was not submitted. In the review the 28 groups of fol. 241 were compared with the same PDF, not blind: all agree.)

Performed an independent blind verification (kubafracek, with Google Gemini in Antigravity) against the UNM Digital Repository PDF for FAPECFT item 6699 (`7,575,123` bytes, 48 pages, SHA-256 `be630d5c87a769e443de00d2443530e787905bdaf82ba2e87154646598ee04b1`), rendering fols. 241–243 (PDF pp. 43–45) at 300 DPI.

- **Blind transcription freeze & collation:** Transcribed all 28 active cipher groups on fol. 241 (checked against carbon siblings fols. 242–243) before opening `transcription.txt`, `key.tsv`, or `reading.md` (`blind_transcription.txt` SHA-256 `deb2d088cb9c83c216c49326248d1145aa7831121282fe9c1511015d98d9163c`). Comparison confirmed **28/28 groups and 139/139 cipher letters (100.0%)** verbatim against `transcription.txt` and `cipher_chars.txt`. No change to transcription, key, or reading.
- **Palaeographic observations on the scans (300 DPI + 4x crops):**
  - **Group 22 (`jgnvf`, line 3, char 1):** Heavily overstruck initial letter on all three copies; reads `j` (`e` in `Estado`), with the underlying glyph illegible. A faint reddish ink speck appears at the bottom hook of `j` on `fol. 241` (PDF p. 43) only, absent on carbons `fols. 242–243`.
  - **Cancelled 5-character block (between G26 `xtjkp` and G27 `cfjsz`):** Solidly obliterated across all three copies by repeated vertical-bar/rectangular strikeover (resembling `H`/`M`/`=`, rather than diagonal `X`s as worded in `reading.md`); underlying letters illegible.
  - **Typewriter `£` glyph outside the cipher stream:** Confirmed in **two** places on **all three carbon witnesses (`fols. 241–243`)**: immediately after `Gra. F.R. Serrano` (`Gra. F.R. Serrano£`, where `transcription.txt` normalizes to a period) and directly below `Afectuosamente.`. Because both marks replicate identically across the two carbon copies, they came from the original single typing strike; meaning unknown.
  - **Other cleartext details:** Extra space inside `Afectuo samente.` across all three witnesses; `Nota:.-Repetida en clave de Saenz porque no supieron desci` ends line 1 with an underlined `i` (line-break mark) continuing `frarla en -Do-` (`-Do-` = Durango).
- **Key, coverage, and statistical replay:**
  - `key.tsv` is a 20-letter bijection covering all 20 attested cipher types (`IC = 0.06944`, 4 singletons `i->v, r->z, u->y, x->b`, 1 doubleton `d->p`). Six cipher letters (`b, e, l, m, o, w`) and six plaintext letters (`f, h, j, k, w, x`) are unattested.
  - Mechanical decode matches `decryption.txt` (139/139) and the `⟦...⟧` span in `reading.md` (26/26 words, 139/139 letters after accent/case/punctuation folding).
  - `holdout_v1.txt` (34 chars) decoded with the 19-letter `key_v1.tsv` yields `estadosurgieroncongo[x?]iernodelmismo`, uniquely attesting `x->b` in Holdout (`gobierno`).
  - `docs/_replay.py obregon1923` passed: `26/26` words (`100.0%`), `139/139` units (`100.0%`), `0` marked, `0` unmarked, `0` dropped, `0` unread (`reproduces (every difference marked)`).
  - `docs/_validate.py obregon1923` reproduced **`verdict: pass`**: `139` read tokens (`20` types, `6.95` tokens/type, `136` letters, model `es-modern`), reading `-1.991` (polyphony `0.0`), random keys `-7.300` (`sd 0.758`, `max -4.563`, `z 7.0`, `p 0.005`, `n=200`), shuffled refit `-3.791` (`sd 0.114`, `max -3.681`, `z 15.8`, `p 0.1429`, `n=6`), annealer power `-2.732`.
  - Integrity checks (LF-normalized): `SHA256SUMS.txt` verified `32/32` files; `verification/MANIFEST_v1.sha256` (`4/4`) and `MANIFEST_v2.sha256` (`4/4`) verified; `RESULT_v2.json` frozen file hashes confirmed (`verdict: NOT VALIDATED` stands because best control `0.5455` > real `0.5152`). Note: `verify_5510.py` stops at its CRLF check on this Windows checkout (`core.autocrlf`), `tools/holdout/check.py` is excluded from this sparse worktree, and `openssl` is unavailable here to re-verify the `.tsr` timestamps.
