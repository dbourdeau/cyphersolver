# Rio Branco's cipher telegrams to Rui Barbosa, 11–12 June 1907

**Status: read in part, open avenues.** The five-letter Vigenère key `IPOSB` reads all the sampled messages. Restart the key at every transmitted group. Of 317 cipher groups, 268 agree with the comparison text without a marked repair. The remaining 49 include doubtful characters, probable transmission slips, spelling differences and two groups carrying a word absent from the draft. No. 2 has 32 of 35 (after four glyphs were re-read from the image on 15 Dec 2026), no. 3 has 175 of 215, and no. 5 has 61 of 67. The strict group count is separate from the edit-similarity results and excludes routing and clear words. Published plaintext predates this dossier. [Group counts](COUNTS.tsv) · [Marks](group-doubts.tsv)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The original telegraph forms are held by the Fundação Casa de Rui Barbosa in the Arquivo Rui Barbosa. Rio Branco's office wrote and enciphered them. The Centro de História e Documentação Diplomática, with editorial coordination by Maria do Carmo Strozzi Coutinho, published the clear drafts through Fundação Alexandre de Gusmão in 2014. The editors compared Itamaraty drafts with the Fundação Casa de Rui Barbosa holdings. Some of those housed copies were in clear. Andrew Beling directed the present research. OpenAI Sol at high effort transcribed the wire strips, recovered the key and checked the received forms against the edition. A separate Sol session at high effort transcribed no. 5 before seeing the key, earlier transcript or reference text. [Editorial introduction](https://funag.gov.br/loja/download/II-conferencia-da-paz-daia-1907.pdf#page=5) · [Clear edition, pp. 35–39](https://funag.gov.br/loja/download/II-conferencia-da-paz-daia-1907.pdf#page=35)

## Witnesses

| Telegram | Original | Scope and comparator |
| --- | --- | --- |
| No. 2, sent 11 June | [RB CH 2/2-28](https://app.docvirt.com/arquivoruibarbosa/pageid/47510) | Enciphered runs on the first image. The reverse has the address. The clear text is in the CH 8/2 notebook and FUNAG p. 35. |
| No. 3, sent 11 June | [RB CH 2/2-30](https://app.docvirt.com/arquivoruibarbosa/pageid/47513) | Four sheets through the cipher portion of point 11. Compare FUNAG p. 36. |
| No. 5, sent 12 June | [RB CH 2/2-31](https://app.docvirt.com/arquivoruibarbosa/pageid/47518) | Six runs, all on the first image. The reverse has the address. Compare FUNAG p. 37. |

The forms were delivered to Rui Barbosa at the Hôtel Regina in Paris on his way to the Hague conference. Where the edition gives a dispatch time and the recipient's stamp gives a later time, the two refer to different events. The manuscript register RB CH 8/2 is a clear comparator. The ciphertext used here comes from the received strips in RB CH 2/2. [Archive source map](SOURCES.tsv)

No. 2 begins after the clear telegram number and date. Its two enciphered runs are separated by the clear date 30 May and the word `ASSUMPTOS`. The first sheet of no. 3 gives the opening in clear and prints `PONTO 5` before the first cipher run, where the corresponding passage is paragraph 1 in the edition. The next printed figures are 2 and 3. For no. 5, the independent transcription records all numbered, signed and routing text as well as the six cipher runs. [No. 5 strips](evidence/cold/cold-strip-transcription.txt)

## Key recovery and checks

The same seven-position difference `IPOSBIP` occurs independently in `UTFSEWH / MERADOS`, `XPFSRCT / PARAQUE`, and `VDGHPAH / NOSPOSS` in the end of no. 2. Subtract `IPOSB` cyclically over A–Z with A = 0 and start again at every printed group. One group may contain part of a word or several words. In his reply Rio Branco said nos. 2–4 used a new key and suggested transmission mistakes if Aguiar could not read them. The correspondence records that Barbosa, and then Aguiar, reported problems reading the telegrams they had received. Neither reply identifies no. 5 as using that key. The unchanged replay places no. 5 in the same group. [Key](key.txt) · [Training freeze](evidence/initial/FREEZE_NOTE.md) · [Correspondence, pp. 38–39](https://funag.gov.br/loja/download/II-conferencia-da-paz-daia-1907.pdf#page=38)

| Comparison | Edits and denominator | Similarity | Best of 119 other permutations |
| --- | --- | --- | --- |
| No. 3, frozen first sheet | 15/234 | 93.59% | 65.38% |
| No. 3, corrected sheet boundary | 5/224 | 97.77% | 68.30% |
| No. 5, frozen first comparison | 17/310 | 94.52% | 70.32% |
| No. 5, independent transcript and checked reference | 12/310 | 96.13% | 71.61% |
| No. 5, remove the complete group that shares the crib prefix | 12/302 | 96.03% | 71.52% |

Similarity is one minus sectionwise letter edit distance divided by the sum of the longer text lengths. The locally recorded comparison requires that similarity exceed every alternate permutation and reach 80%. The key and inputs were fixed by local file hashes before each initial measurement. The published comparison text was already known. The corrected reference and masking checks are retrospective. No. 3's frozen reference extends one word past the sheet. No. 5's earlier reference substituted `ARBITRAMENTO` for the printed `ARBITRAGEM`. The independent image reading also corrected `KSSV` to `KGSV`. Independent replay with a continuous phase, addition and reversed subtraction failed to produce the connected Portuguese of the group-reset reading. The full table preserves the postmark alternative and both crossed comparisons without replacing the frozen scores. [Comparison results](SCORES.tsv) · [Independent image notes](evidence/cold/cold-image-notes.md) · [No. 5 collation](evidence/cold/disputed-readings.tsv)

`python3 -I replay.py --check` verifies the exact group strings, the three training pairs, mechanical outputs, all eight score comparisons and the group counts. Square brackets in the Portuguese reading files mark reconstructed text. Restored spacing, punctuation and case are editorial. The complete received reading strings produced by the key are in the corresponding decryption files.

## Transcription doubts

- **No. 2, four glyphs.** read: W in `VDHWM` (was `VDHNM`), M in `MVFSN` (was `NVFSN`), M in `MGBG` (was `NGBG`), W in `BTZW` (was `BTZN`). checked: image enlarged without overlay, decode, FUNAG parallel (15 Dec 2026, on the full image of page 47510). Each glyph matches the W or M printed elsewhere on the same strips, and the groups now give `NOTEL EGRAM MA`, `ERNO` and `TELE`. The frozen training file `evidence/initial/no2-cipher.tsv` is unchanged; the corrected transcription is `evidence/writeup/no2-cipher.tsv`. None of the four groups was used to recover the key.
- **No. 2, rest.** read: supplied `Vão`; `UB` kept. checked: image, decode and FUNAG parallel. `VAMNU` stands behind `Vão`. In `UB` the second glyph carries an ink blot and could be a D, which would give the expected `MO` of *resumo*; it stays B and the group stays marked.
- **No. 3 first sheet.** read: points 1–3 with five group repairs. checked: image, decode and FUNAG parallel. The sequence `CONCE NIENCIA` requires a restoration for `conveniencia`. Four further groups require marks. The apparent opening figure 5 is preserved in this note apart from the cipher-only data. The broken-off paragraph continues on the next sheet.
- **No. 5.** read: ZIQ and KGSV, with ZTQ as a supplied alternative. checked: enlarged image, decode and independent transcription. The stamp crosses the middle and end of run 1 group 3. The cold transcript keeps `ZIQ → RTC`. The plausible supplied `ZTQ → REC` and earlier `ZTR → RED` stay alternatives. In run 3 the second glyph of `KGSV` has G's inward bar and lower curl. It gives `CRED` next to `ITOS`. In run 6 `ADOVMQ → SOADLI` and `QDFVP → IORDO` are retained, with their contextual readings marked. `COMMUNICACAO`, `DESPEZAS`, `QUESTOENS`, `ADHESAO` and `HAYA` preserve wire spelling. [Marked groups](group-doubts.tsv) · [Independent readings](evidence/cold/disputed-readings.tsv)

- No. 3 sheets 2–4 - read: tribunal arbitral permanente, [sujeito], [regras] and variants; checked: image, decode, transcription; The two reliable groups in ARBITRAL have no counterpart in the draft. The circled repeated group and two obscured letters have separate image notes. All 35 further group differences are marked in the [group table](group-doubts.tsv).

## Full collation of no. 3

A separate Sol session at high effort transcribed the three remaining cipher sheets and compared the complete received wire to the authorial draft. The continuation is part of this dossier. The first-sheet comparison remains the original key test. All four sheets contribute to the reading count. Over all four cipher-bearing sheets there are **215 groups, 1,034 positions and 175 exactly aligned groups**. Two letters in a single cipher group are pierced by a hole. The alignment reports 983 exact cipher letters, 28 substitutions, 21 wire-only and four draft-only letters, and two obscured positions. These are comparisons between witnesses. [Sheet counts](evidence/no3-complete/SHEETS.tsv) · [Collation](evidence/no3-complete/GROUPS.tsv) · [Reading](evidence/no3-complete/READING.md)

The cipher directly gives **TRIBUNAL ARBITRAL PERMANENTE** where the draft has only *tribunal permanente*. Elsewhere the wire repeats `NXEMF`. A reader circled the second occurrence and added what looks like `MXHGB` in the margin. The fourth glyph could be `6` or `G`. Reading it as `G` gives *fique sujeito a*. The draft gives *fique sujeito aprovação* without the separate *a*. The handwriting's date and author are unknown. In the punched group the residual print `O??K` still replays as `G??S`. The draft supports a conjectural restoration, kept outside the certain count. The received document also differs from the draft's indicated cipher boundaries in sections 10 and 11. [Wire and draft variants](evidence/no3-complete/VARIANTS.tsv) · [Frozen image marks](evidence/no3-complete/ORIGINAL_MARKS.tsv)

## Remaining gaps

- No. 2, three groups (`UB`, `DPGAOA`, `DPAFV`) - blocker: workable. Look for a repeated received copy or retransmission.
- No. 3 anomalous groups (40 marked) - blocker: workable. Check repeated received copies or retransmissions before attributing a specific discrepancy to encoding or the wire.
- No. 3 scan 3, two letters of `O??K` - blocker: illegible. A punched hole covers them.
- No. 5 run 1 group 3 - blocker: illegible. The stamp crosses the disputed positions and the higher-contrast inspection could not distinguish them securely.
- No. 5 other anomalous groups - blocker: workable. A second received copy could discriminate between wire and office variants for the groups marked in the diplomatic reading.

## Escalation

- [x] siblings. Tested two distinct wires against the key from no. 2. Identified the catalogue lead for the adjacent no. 4 in RB CH 2/2-32. It stays outside the counted sample.
- [x] clear-pages. Checked the clear edition and the CH 8 register context. Distinguished the address on the wrapper from the received body.
- [x] known-keys. Replayed the fixed key and 119 alternative orders. No separately identified key for this specific June 1907 wire subset surfaced in the comparison records.
- [x] print. Checked the edition's editorial rules and nos. 2, 3 and 5. Preserved both the original and corrected alignment scores.
- [x] key-rebuild. Three seven-position cribs establish the five shifts, including two positions beyond the first cycle.
- [x] retry. The independent no. 5 transcript and alternate transcriptions were replayed; the received anomalies and uncertain repairs are marked. On 15 Dec 2026 the no. 2 image was re-read where the decode failed (four glyphs corrected); the no. 3 groups `WKOUBU` and `KGS` and the no. 5 group `ADOVMQ` were looked at again and left as transcribed.
