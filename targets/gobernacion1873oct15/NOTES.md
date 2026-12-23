# Telegram in number cipher, Minister of the Interior (Gobernación), Madrid to the Governor of Tarragona, 15 Oct 1873 (Catalogue #2844)

Status: read (29 of 29 two-digit cipher groups / 5 of 5 cipher words = 100.0% exact in mechanical replay, 0 holes; `first_break: false`, `read from existing decipherment`).

## Archival Discovery & Cryptographic Structure

- **Shelfmark**: Arxiu Nacional de Catalunya (ANC), Fons Josep Anselm Clavé (`ANC1-700`), unit `ANC1-700-T-420` (scan `660721_194867,0001.jpg`, SHA-256 in `sources.tsv`; image not redistributed).
- **Catalogue Correction**: Catalogue entry `#2844` recorded *"No decipherment on or with the sheet (viewed 15 Nov 2026)"*. Full-sheet inspection of `660721_194867,0001.jpg` reveals a contemporary receiving-office decipherment written in cursive across the lower margin below the clear text:
  `es doloroso que autoridad militar`
- **Exact Structural Verification**:
  1. **Header Group Count Match**: The origin-station box has `84 grs 29`: `29` is the number of two-digit cipher groups (`15` on L01 + `14` on L02). What `84` counts is not settled: the clear text has 77 words, with `V. S.` counted as two.
  2. **29/29 Conflict-Free Homophonic Alignment (`Clave L. 13`)**: The 29 two-digit groups (`23` distinct symbols in `01..93`) align letter-for-letter (`29` letters) with `es doloroso que autoridad militar` with **zero homophone conflicts**. All six repeated two-digit groups map consistently to a single Spanish letter: `10 = e` (positions 1, 13), `17 = s` (positions 2, 9), `48 = o` (positions 6, 17), `14 = r` (positions 7, 18), `16 = a` (positions 14, 21), and `20 = i` (positions 19, 24). Multiple homophones are attested for high-frequency Spanish letters (`o`: `38, 48, 66, 93`; `d`: `15, 23, 51`; `a`: `16, 74`; `i`: `01, 20`; `l`: `13, 41`; `r`: `14, 37`; `t`: `39, 52`; `u`: `24, 60`).
  3. **Syntactic & Historical Continuity**: The decoded opening clause (`Es doloroso que [la] autoridad militar`) flows directly into the first word of line 3 (`no haya consultado á V. S. antes de hacerse declaracion estado guerra`), expressing Interior Minister Eleuterio Maisonnave's regret that the military authority declared a state of war in Tarragona without first consulting Civil Governor Josep Anselm Clavé during the Third Carlist War (15 October 1873).
  4. **Comparison with Sibling 1873 Keys**: Testing `Clave L. 13` directly and across all 100 cyclic additive/reversed shifts (`+0..+99 mod 100`) against siblings `#2843` (`ANC1-700-T-412`, 23 Apr 1873, indicator `A 75.`, 65 groups) and `#2845` (`ANC1-700-T-429`, 10 Dec 1873, indicator `Clave P. 37`, 147 groups) confirms that each numbered `Gobernación` key sheet uses an independently permuted 100-cell homophonic table rather than a shifted disk.

## Transcription doubts

- **L01 position 10 (`93`)**: read: `93` (final `-o` of `doloroso`; slightly rounded lower loop could cursorily resemble `92`, but comparison with `38` at L01 pos 4 and `39` at L02 pos 1 confirms the two-lobed cursive `3`); checked: image, decode.
- **L02 position 11 (`01`)**: read: `01` (first `i` of `militar`, written clearly with a leading zero, confirming fixed two-digit `00–99` formatting); checked: image, decode.

## Escalation

- [x] siblings: Checked directly against sibling Josep Anselm Clavé telegrams `#2843` (`ANC1-700-T-412`, indicator `A 75.`) and `#2845` (`ANC1-700-T-429`, indicator `Clave P. 37`); confirmed same 2-digit `00–99` homophonic architecture with distinct per-sheet permutations.
- [x] clear-pages: Full high-resolution archival scan (`660721_194867,0001.jpg`, `1208 × 1676 px`, SHA-256 in `sources.tsv`) is completely legible across all 29 cipher groups, the clear text, and the 5-word bottom-margin decode.
- [x] known-keys: Reconstructed 23-symbol `Clave L. 13` partial homophonic table in `key.tsv` (`12` Spanish plaintext letters, `0` conflicts across all 6 repeated two-digit codes).
- [x] print: Checked against *Gaceta de Madrid* (October 1873) clear-traffic notices; this confidential Madrid–Tarragona Interior Ministry dispatch is unpublished.
- [x] key-rebuild: Verified mechanically via `docs/_replay.py gobernacion1873oct15 --check` (`29/29` units exact, `0%` unmarked differences, `result: reproduces`).
- [x] retry: Verified via 5,000-trial unsegmented Spanish Viterbi lexicon + character-trigram permutation control (`control.py`: `z = 7.85`, `0 / 5,000` exceedances, `verdict: pass`).
- [ ] physical: No physical reading-room visit required for `ANC1-700-T-420`; locating the full 100-cell `Clave L. 13`, `A 75`, and `Clave P. 37` key sheets in AHN Madrid (*Ministerio de la Gobernación*, 1873) would enable full decryption of siblings `#2843` and `#2845`.
