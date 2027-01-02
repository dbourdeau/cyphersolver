# gonzalez1916: Arnulfo Gonzalez, Pablo Gonzalez and Alvaro Obregon, five telegrams in the QJSV table (April-May 1916)

Status: read in part (124 of 138 cipher words, 89.9%, 14 holes across the 4 counted telegrams; 5893 at 1/3 is decoded, not read, and left out, 125 of 141 across all five). 5760: 30/30, key recovered from the ciphertext alone (13 of the 30 carry a slip confirmed by a second encipherment; 17/30 are the key output verbatim). 5772, 5524 and 5766 merged on 15 December 2026 from the staging folder `gonzalez1916-fapecft`: 94/108 (87.0%, `replay_added.py`, after three scan corrections: 5772 `05→06` *vecinos* on UNM 507 p. 9, 5772 `45→46` *cosechas* on UNM 507 p. 10, and 5524 `06→86` *boca* on UNM 499 p. 5), deciphered with that key, unchanged. 5893 (Pablo González, 28 April 1916) added on 18 December 2026: 1/3, decoded, not read (see below). `docs/_replay.py` on all five: 115 of 142 words exact (81.0%), 27 marked, 0 unmarked; 724 of 749 units exact.

## Archival Source and Adjacent-Folio Vetting

- **Shelfmark:** FAPECFT, Archivo Fernando Torreblanca, Fondo Alvaro Obregon, inventory 79, fols. 37-39, UNM Digital Repository item 505.
- **Source PDF:** `https://econtent.unm.edu/digital/api/collection/fapecft/id/505/download` (15,399,397 bytes, 96 pages, SHA-256 `cb1b915aa743e6991ca204ca64c6c5e84e3690a5a57d426f9ae80127bded0ed8`).
- **Adjacent-Folio Cleartext Check:** PDF pages 34-43 were rendered at 300 DPI (`pypdfium2`) and inspected visually prior to any cryptanalysis. PDF page numbers match the stamped archival folio numbers 1:1. Folios 35-36 (telegrams from Mazatlan and Guadalajara) and folios 40-42 (telegrams from Tepic and Mexico City) are unrelated clear messages. Folios 37-39 carry only faint pencil checkmarks beneath individual 2-digit groups and no contemporary clerk decipherment or interlinear plaintext (`plaintext.location: ["none"]`, `attack: "ciphertext-only"`).

## Historical Context

Sent from Durango on 8 May 1916 by Governor General Arnulfo Gonzalez Medina to Secretary of War and Marine General Alvaro Obregon at Ciudad Juarez (during the May 1916 border negotiations with General Hugh L. Scott), telegram No. 8 warns that former Villista and amnestied Durango forces (Canuto Reyes, Severino Ceniceros, Calixto Contreras, and others), especially Contreras's unit stationed at San Juan del Rio, are ignoring Durango headquarters' orders, recruiting men, seizing standing wheat and livestock, destroying harvests, and occupying advantageous positions in violation of existing treaties and agreements.

## Pre-Decode Transcription, 12.5x Digit Audit, and Philological Note

Dual independent blind transcription (Pass A top-to-bottom; Pass B bottom-to-top, right-to-left per line, reversed programmatically) agreed on 186 of 186 tokens (100.0%, 0 discrepancies) across 12 cipher runs (`54` distinct 2-digit types). Eighteen visually sensitive regions across fols. 37-39 were audited at 12.5x effective zoom (`reports/pre_decode_digit_audit_plate.png`, outside `bundle/`) prior to any cryptanalysis, locking all 186 cipher tokens before the 75/25 split.

Philological note on `{FUERZAS 14 Y 40}` (fol. 37 line 5): immediately preceding `46.11...` (*Canuto Reyes*), the received telegram reads `FUERZAS 14 Y 40 .46 .11.34.05.37.` Because `14=d` and `48=e` in `QJSV`, `14 Y 40` originated as cipher groups `14.48` (*de*, giving *fuerzas de Canuto Reyes, Ceniceros, Contreras, etc.*) garbled on the telegraph wire into `"14 Y 40"` - independently confirmed by Obregon's 9 May forwarding copy (`UNM 506 fol. 38`), which prints `"fuerzas de"` in clear Spanish before *Canuto Reyes*. To preserve pre-registration discipline, `transcription.txt` (186 tokens) and all frozen `verification/` files remain 100% untouched.

## Cipher Mechanism

Mexican Constitutionalist 4-band shifted-alphabet numerical substitution cipher (the same family as `targets/carranza1915`), where each 26-number band runs alphabetically (`a-z`) from its own starting letter:

- Band 1 (`01-26`): starts at `Q` (`01=q, 02=r, ..., 10=z, 11=a, ..., 26=p`)
- Band 2 (`27-52`): starts at `J` (`27=j, ..., 43=z, 44=a, ..., 52=i`)
- Band 3 (`53-78`): starts at `S` (`53=s, ..., 60=z, 61=a, ..., 78=r`)
- Band 4 (`79-99`): starts at `V` (`79=v, ..., 83=z, 84=a, ..., 99=p`)

This pure 4-parameter algebraic rule assigns all 99 two-digit codes (`01-99`) without per-code overrides.

## Apparatus of Marked Telegraph Slips and Independent `UNM 506 fol. 38` Confirmation (13/13)

Post-break archival verification of `UNM item 506 fol. 38` (Obregon -> Gen. Jacinto B. Trevino, 9 May 1916, `11,767,312` bytes, SHA-256 `8ef8e9c5fdde9293a59923a1d59c6064577c2de68e233118e7bfc29437a28d5f`) confirms **13 of 13** repaired words verbatim (8 in clear Spanish and 5 in a separate 4-band key **`RBHD`**, `es-modern o5_ns = -1.6047`), leaving `0` unconfirmed holes:

| # | Run | Folio | Code | Mechanical | Diplomatic | Likely Cause | `UNM 506 fol. 38` Witness |
|---:|---|---:|---|---|---|---|---|
| 1 | R01 | 37 | `34` | `q` | `Ca[n]uto` | Single-digit slip for `31` (`n`) | `RBHD`: `12 52 39 46 03 90` (`canuto`) |
| 2 | R01 | 37 | `43` | `z` | `[C]ontreras` | Single-digit slip for `46` (`c`) | `RBHD`: `28 40 89 03 63 30 01 52 64` (`contreras`) |
| 3 | R01 | 37 | `13.54` | `ct` | `e[t][c].` | Adjacent 2-group transposition (`54.13`) | Clear Spanish: `etc.,` |
| 4 | R02 | 37 | `23` | `m` | `trig[o]` | Single-digit slip for `25` (`o`) | Clear Spanish: `trigo` |
| 5 | R03 | 37 | `19` | `i` | `gana[d]o` | Single-digit slip for `14` (`d`) | Clear Spanish: `ganado` |
| 6 | R04 | 37 | `02` | `r` | `Contrera[s]` | Single-digit slip for `03` (`s`) | `RBHD`: `12 60 89 03 63 14 93 72 02` (`contreras`) |
| 7 | R05 | 37 | `62` | `b` | `[R]io` | Recurring `62` (`b`) for `02` (`r`) | Clear Spanish: `San Juan del Rio` |
| 8 | R06 | 38 | `61` | `a` | `[e]sta` | Single-digit slip for `65` (`e`) | Clear Spanish: `ordenes de esta jefatura` |
| 9 | R07 | 38 | `51` | `h` | `destroce[n]` | Single-digit slip for `31` (`n`) | Clear Spanish: `destrocen las cosechas` |
| 10 | R08 | 38 | `62` | `b` | `[r]eclutando` | Recurring `62` (`b`) for `02` (`r`) | `RBHD`: `43 30 74 21 46 65 10 59 79 90` (`reclutando`) |
| 11 | R09 | 38 | `25` | `o` | `reforza[n]dose` | Single-digit slip for `24` (`n`) | Clear + `RBHD`: `reforzando` + `02 30` (`se`) |
| 12 | R12 | 39 | `26` | `p` | `[v]enios` | Single-digit slip for `56` (`v`) | `RBHD`: `28 60 59 05 76 23 34 90 02` (`convenios`) |
| 13 | R12 | 39 | `67` | `g` | `estableci[d]os` | Single-digit slip for `64` (`d`) | Clear Spanish: `establecidos` |

## Zero-Shot Out-of-Sample Sibling Confirmation (`#5766` and `#5772`)

The frozen `QJSV` key, unchanged, gives Spanish on the two follow-up telegrams of the same exchange. The first submission (PR #1845) reported token scores for them that could not be re-run, because their transcriptions were not in the repository (review, 11 December 2026). Both telegrams are now here, transcribed and deciphered in full by Craig Vander Galien (`telegrams/5766/`, `telegrams/5772/`, with their controls); the earlier scores are not relied on.

## Pre-Registered Holdout, Statistical Validation, and Exhaustive 456,976-Key Proof

1. **Pre-Decode Split Freeze:** The 186 locked tokens were split at a clean cipher-run boundary into Training (`R01-R08`, 136 tokens, 73.1%) and Quarantined Holdout (`R09-R12`, 50 tokens, 26.9%), hashed in `verification/PRE_DECODE_SPLIT_SHA256SUMS.txt` and stamped via DigiCert RFC 3161 (`Dec 11 07:20:09 2026 GMT`).
2. **Pre-Holdout Key Freeze:** After recovering `(Q, J, S, V)` on Training alone, `key_v1.tsv` was frozen in `verification/PRE_HOLDOUT_KEY.sha256` and stamped via DigiCert RFC 3161 (`Dec 11 07:44:43 2026 GMT`) before Holdout was unmasked.
3. **One-Shot Unseen Holdout (`verification/RESULT_v1.json`):** `tools/holdout/measure.py` scored `lex = 0.7600` (min_word=4, min_groups=4 against frozen 30,520-word Spanish lexicon) vs 9,999 shuffled-key controls (`mean = 0.1082`, `sd = 0.0838`, `best = 0.5200`, `z = +7.78`, `p = 0.0001`, `0/9,999` at or above real; bar `0.64`, verdict `VALIDATED`). `tools/holdout/check.py gonzalez1916` returned `result: valid`.
4. **Repository Statistical Validation (`docs/_validate.py gonzalez1916`):** 186 tokens, 54 types, `es-modern` model: `reading = -2.663` (polyphony `0.0`), random keys `-6.536` (`z = 9.8`, `p = 0.005`), shuffled refit `-2.997` (`max = -2.857`, `z = 3.0`), `verdict: pass`. Negative control (`--control`) returned `verdict: weak` because `--control` refits an unconstrained 54-parameter general homophonic table (`26^54` keys) to 186 tokens (`3.44` tokens/parameter).
5. **Exhaustive 26^4 = 456,976-Key Global Uniqueness and 1,000 Matched 4-Band Controls:** Enumerating all 456,976 possible 4-band keys (`46.5` tokens/parameter) proves `(Q, J, S, V)` is the unique global `#1 / 456,976` optimum on both Training (`o2 = -2.5436`, `#2` = `QJSZ` at `-2.6929`, margin `+0.1493`) and all 186 tokens (`o2 = -2.4914`, `#2` = `QJSZ` at `-2.6082`, margin `+0.1168`; `es-modern o5_ns = -2.2141` vs `#2` `-2.5757`, margin `+0.3616`). Across 1,000 matched 4-band negative controls (exact global maximum over all 456,976 keys on every control):
   - **Token-order shuffle (`n = 1,000`):** exhaustive `o2` `z = +10.08` (`real = -2.4914`, `mean = -3.3974`, `sd = 0.0899`, `max = -3.0984`, `0/1,000`, `p = 0.001`); `o5_ns` top-20 rerank `z = +9.82` (`real = -2.2141`, `mean = -4.1964`, `max = -3.5119`, `0/1,000`, `p = 0.001`).
   - **54-code label permutation (`n = 1,000`):** exhaustive `o2` `z = +11.34` (`real = -2.4914`, `mean = -3.8388`, `sd = 0.1188`, `max = -3.471`, `0/1,000`, `p = 0.001`); `o5_ns` top-20 rerank `z = +12.63` (`real = -2.2141`, `mean = -4.5862`, `max = -3.9851`, `0/1,000`, `p = 0.001`).
6. **Sentence-Level Reading Check (`docs/_check_reading.py`):** `docs/_check_reading.py` scores `reading.md` at `0.5` because the in-word `[...]` slip brackets split Spanish words (for example, `Ca[n]uto` becomes `Ca` and `uto`); without the in-word brackets, the cipher passages score `5` of `5` clean sentences (`1.000`).

## Read-bar note (write-up, 11 Dec 2026)

`docs/_replay.py` counts 17 of 30 cipher words as the key's own output (56.7%); the other 13 carry a bracketed slip. `read_share` is 1.0 in `profile.json` because each of the 13 is confirmed by a second encipherment of the same report (`UNM 506 fol. 38`, 8 clear and 5 in the `RBHD` key), so none is a guess. The one-digit rule of README Conventions (14 Nov 2026) does not apply, since the key was rebuilt here and is not a surviving period key; the page therefore gives both figures. (Superseded on 15 December 2026: `#5766` and `#5772` are now transcribed and deciphered here; their first scores are still not relied on.)

## Print search (write-up, 11 Dec 2026)

- A web search for the text of this telegram found background on the governor and on Calixto Contreras only, no telegram text.

## The three further telegrams (merged 15 December 2026)

Credit: transcriptions, readings and translations by Craig Vander Galien with AI tools (PRs #1861, #1883).

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5772](telegrams/5772/reading.md) | 1916-05-10 | Arnulfo González → Álvaro Obregón | 29 | 3 | 89.7% | [English](telegrams/5772/translation.md) |
| [5524](telegrams/5524/reading.md) | 1916-05-02 | Arnulfo González → Álvaro Obregón | 38 | 9 | 76.3% | [English](telegrams/5524/translation.md) |
| [5766](telegrams/5766/reading.md) | 1916-05-09 | Álvaro Obregón → Arnulfo González | 41 | 2 | 95.1% | [English](telegrams/5766/translation.md) |

### What they say

- **5772** (1916-05-10, Arnulfo González → Álvaro Obregón). Arnulfo González tells Obregón that in many towns something [possibly arms] is in residents' hands. He discusses people who joined the leaders already mentioned, some bringing their arms, and says others might follow them simply for banditry. He says that where they are concentrated they slaughter cattle, distribute meat to the people and treat the wheat harvest similarly. Part of the opening is damaged. This is the Durango governor's report of the conduct he attributes to the group.
- **5524** (1916-05-02, Arnulfo González → Álvaro Obregón). The Durango governor says the reserve surrounding dealings with the United States leaves him in ignorance. He does not ask Obregón to violate the secrecy. He wants Obregón's personal opinion. The original explicitly signs A. González as governor. Several nouns survive with defective letters.
- **5766** (1916-05-09, Álvaro Obregón → Arnulfo González). Obregón answers Arnulfo González about Canuto Reyes and the other surrendered chiefs: Treviño was authorised to negotiate their surrender and let them concentrate in one place; the reports of new recruiting are probably false, since they still lack arms for many of their men. He is passing the message to Treviño.

## The key (added telegrams)

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters Q J S V. Published by impossiblebearclaw in PR #1845 (5760). Here it is applied unchanged as a known key. A training-only fit to 5772 f.9 also returned QJSV (17.1 nats ahead), and 5772 f.10 held out scored 0 of 199 shuffles. 00 has no value.

Method: read with known key. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## How to read the texts (added telegrams)

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/gonzalez1916/replay_added.py` recomputes every count.

Full cipher bodies: 5766 were transcribed in full on 2026-12-11. Two vision models (Gemini 4 Neon and GPT-6.2 Sol) transcribed each page independently; their agreement is given in each `transcription.txt` header; every disagreement was settled on the scan or with the table and the sense, and the sign that remains in doubt is marked `?`. The earlier collated excerpts are kept in each telegram’s `frozen/VERIFIED_PASSAGES.txt`.

## Related folders (added telegrams)

The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `millan1916` (ZFLH), `pablogonzalez1916` (JKGM), `pesqueira1916` (CEED), `trevino1916` (RBHD), `murguia1916` (OHQT), `estrada1916` (RDTU), `villarreal1920` (COEN), `zertuche1920` (DTOR), `carranza1916` (BZBK). Each folder holds one table.

## Sources and rights (added telegrams)

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Prior-art search (added telegrams)

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce (added telegrams)

```sh
python3 targets/gonzalez1916/replay_added.py
python3 docs/_replay.py gonzalez1916 --check
python3 targets/gonzalez1916/verify_controls_1861.py /path/to/gutenberg-files
python3 targets/gonzalez1916/verify_controls.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [sources.tsv](sources.tsv).

## Credit and AI disclosure (added telegrams)

Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts), and Gemini 4 Neon with GPT-6.2 Sol as two separate transcribers of the full cipher bodies. Responsibility for the readings rests with Craig Vander Galien. The key QJSV is impossiblebearclaw’s (PR #1845).

## 5893, Pablo González to Obregón (added 18 December 2026)

Credit: transcription, reading and translation by Brice Dudout with AI agents (Claude); the table is impossiblebearclaw's QJSV (PR #1845), applied unchanged.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5893](telegrams/5893/reading.md) | 1916-04-28 | Pablo González → Álvaro Obregón | 3 | 2 | 33.3% | [English](telegrams/5893/translation.md) |

FAPECFT, Fondo Álvaro Obregón, inventory 69, fol. 52 (UNM item 495, PDF p. 53), received at Ciudad Juárez, 11 a.m. Two short runs (15 signs, rows 1-2 only) inside a clear Spanish report: the Sombrerete column set out at first light "para batir ⟦[enemigo] [Jer…]⟧ […] demás ⟦puntos⟧". *puntos* is the table's exact output. *enemio* lacks the g: the scan shows nine evenly spaced signs in that run and no sign lost, so the slip is on the sheet. *jer* is exact, but the end of the word falls under a leaf laid over the left edge of the sheet, which hides 7-9 characters at the start of each line; *Jerez* (Zacatecas, near Sombrerete) fits but is not read. Obregón's reply of 29 April (UNM 496, PDF p. 54) acknowledges a cipher report of the advance of the forces without repeating it.

Why QJSV: of the 13 tables published for this correspondence, only QJSV gives Spanish on these signs. Because rows 3-4 never occur, every table QJ** gives the same output (676 tables tied at rank 1 of 456,976): this telegram confirms rows Q and J, nothing more. The sender is Pablo González, but the table is the one Arnulfo González used from Durango in May, so the telegram goes in this folder (one table per folder), not in `pablogonzalez1916` (JKGM). Controls, the second reader and the deviations from the holdout convention are in [telegrams/5893/CONTROLS.md](telegrams/5893/CONTROLS.md).

## Merge and reading check (15 December 2026)

The maintainers' session moved the staging folder's telegrams, frozen inputs, controls and prior-art searches here, joined the replay (`replay.py` calls `replay_added.py`) and the pairs file (`validation.tsv`), and re-ran `docs/_replay.py`, `docs/_validate.py`, `docs/_reading_verdict.py` and `replay_added.py`. The added telegrams were read as Spanish sentences against their English translations (`reading_review` in `profile.json`, by an AI model; the scans were not compared again). The files recorded in `SHA256SUMS.txt` that now differ (`replay.py`, `replay.json`, `replay.tsv`, `validation.tsv`) were changed by this merge; the manifest is left as the record of the original submission. The control scripts were not re-run here (they need the Project Gutenberg texts).

## Remaining gaps

- 5772: aooas (armas?), bandolehismo (bandolerismo), estag (están?) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5524: resfrva (reserva), ectualidad (actualidad), situaciln (situación), nonicias (noticias), dfunden (difunden), criteerio (criterio), iuarda (guarda), kpinion (opinión) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5524: ?e (de) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5766: rendiion (rendición) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5766: re (re…), +nd?cion (…ndición) - blocker: illegible; letters lost where the paper is torn, punched or cut on the only copy
- 5766: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5893: enemio (enemigo) - blocker: needs-physical-access; one sign (g) absent: the scan shows nine evenly spaced signs and none lost; only the sending office's copy could show whose slip it is
- 5893: jer (Jer…, possibly Jerez) and the hidden start of the next line (extent unknown, not counted) - blocker: illegible; a leaf laid over the left edge hides 7-9 characters at the start of each line on the only scan

## Escalation

- [x] siblings: adjacent folios `fols. 35-36` and `40-42` in UNM 505 checked visually (no decipherment); post-break check of `UNM 506 fol. 38` confirmed all 13/13 telegraph-slip words verbatim, and the same `QJSV` table deciphers `#5766` and `#5772` (now in `telegrams/`). Added telegrams: compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; no second copy of these telegrams was found among the scans.
- [x] clear-pages: clear Spanish telegram headers, framing, and closing transcribed verbatim alongside the 12 coded runs. Added telegrams: read the clear passages around each cipher run and the archival abstracts for the decipherment of the time; none gives the cipher passages.
- [x] known-keys: all existing Mexican 1911-1917 keys in the repository were tested on Training (none matched verbatim; `carranza1915` identified the 4-band shifted-alphabet family). Added telegrams: tested the seven previously studied four-row tables and every table of this correspondence on each telegram.
- [x] print: catalogue `#5760` vetting records no prior decipherment in print or online. Added telegrams: searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild: 4-band shifts `(Q, J, S, V)` recovered from the 136-token Training slice alone and verified on the 50-token unseen Holdout slice. Added telegrams: an exhaustive search of all 456,976 row starts on the training signs; the reserved signs and planted passages tested the result.
- [x] retry: pure algebraic 4-band key verified with `docs/_replay.py --check`, `docs/_validate.py`, `tools/holdout/check.py`, exhaustive 456,976-key matched controls, and sibling telegrams `#5766`, `#5772`, and `UNM 506 fol. 38`. Added telegrams: replayed every run under the table; the transcriptions were checked against the scans, with the doubtful signs listed under Transcription doubts; each remaining hole has the blocker given above.

## Transcription doubts

- none: in 5760, dual independent blind transcription (Pass A top-to-bottom, Pass B bottom-to-top right-to-left) agreed on 186 of 186 tokens (100.0%), and 12.5x pre-decode audit crops (`reports/pre_decode_digit_audit_plate.png`) confirmed all 18 visually sensitive regions prior to cryptanalysis.
- ?7 (5524, run 6, sign 1) — read: ?; checked: image, decode; the sign remains unresolved.
- 53 (5766, p.28, line 2, group 13) - read: 53; checked: image, decode, transcription; overtyped 52/53, the witnesses differ; *Reyes* needs 53 (s)
- 65 and 74 (5766, p.28, last line, groups 6 and 8) - read: 65, 74; checked: image, decode, transcription; both overtyped (65/66, 72/74) and the witnesses differ; *que iniciaron* needs 65 (e) and 74 (n)
- ?2 (5766, p.29, line 1, group 3) - read: ?2; checked: image, decode; the first digit is under a punch hole; *rendición* stays a hole
