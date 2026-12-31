# Two raw wire-transmitted Cipher Book No. 2 telegrams of 1865 (30 December 2026)

Andrew Beling, with AI agents. Existing files in `targets/eckertdana1864/` are unchanged.

Method: **read with known key** (Union Cipher Book No. 2, Huntington Library `mssEC 47`, `../work/key_book2_mssEC47.tsv`), extending the key with the ciphertext-recovered 7x9 **`Bashful`** route transposition.

## Summary

| Subfolder / ID | Date | Sender and recipient | Archive | Route indicator (grid) | Cipher words | Code words | Read count | Status |
|---|---|---|---|---|---:|---:|---|---|
| `beckwith/` (`657765546`) | 3 Feb 1865 | S. H. Beckwith (for Grant, City Point) to A. H. Caldwell (HQ Army of the Potomac) | NARA RG 94, P2282 roll 0121, Fold3 images 657765545-657765546 | `Bashful` (7x9, route recovered from ciphertext: `down 1, down 6, up 7, down 2, up 5, down 3, up 4`) | 70 (63 grid + 7 underlined blinds) | 13 | **68 of 70 (97.1%)**, 2 holes (`exton`, `fry`) | `read` (edited clear text already printed in *OR* I/46/2 p. 361) |
| `gilmore/` (`362-0964`) | 16 Jun 1865 | E. D. Townsend (War Dept., Washington) to Maj. Gen. Q. A. Gillmore (Hilton Head) | NARA RG 107, M504 roll 362 (`NAID 295631158`), frame 0964; sending ledger Huntington `mssEC 19`, p. 357 (item `9251`) | `Volunteers` + `plenty` (8x8, `mssEC 47` pp. 7-8: `up 6, down 7, up 2, down 1, up 8, down 5, up 3, down 4`) | 71 (64 grid - 1 cancelled + 1 paired `&` + 7 blinds) | 18 | **71 of 71 (100.0%)**, 0 holes with `mssEC 19` p. 357 (**67 of 71 = 94.4%** on M504 alone) | `read` (sending copy already noted under *Not taken* in `eckertsent1864`; not called a new cipher) |

## 1. Beckwith Hampton Roads telegram (`beckwith/`, 3 February 1865)

- **New part of the Book No. 2 key (`Bashful` route):** `../work/key_book2_mssEC47.tsv` transcribed only the arbitrary code vocabulary of Book No. 2 (`bashful` appeared solely as an unexplained pencil note in telegram D15). Here `python3 targets/eckertdana1864/addition_2026-12-30/beckwith/derive_key.py --check` runs exact Held-Karp dynamic programming over all `7! x 2^7 = 645,120` candidate 7-column routes on `lang/corpora/en-gutenberg.txt` and recovers **`down 1, down 6, up 7, down 2, up 5, down 3, up 4`** at rank #1 of 645,120 both on raw ciphertext alone and with Book No. 2 (`control.py`: word-bigram `z = 4.65`, `0/1000` random routes higher).
- **Content and variants:** Grant's 3 p.m. 3 February 1865 wire to Meade on the morning of the Hampton Roads Peace Conference (*River Queen*), reporting that Alexander H. Stephens and the Confederate peace commissioners will return through the Union lines via Petersburg and directing Meade to notify the Rebel Commander. Edited clear text is printed in *OR* Ser. I Vol. 46 Pt. 2 p. 361; the raw cipher sheet preserves four manuscript variants (`(Rebel Commander)` in Book No. 2 `Turtle` parentheses where *OR* prints `of the enemy`, `Mr. Stephens`, `as they come`, and no `U. S. GRANT` signature).
- **Counts and blind check:** Two visual transcriptions (`beckwith/work/readers.tsv`, second blind). **68 of 70 cipher words (97.1%)** read verbatim without slip normalization; two verbatim ink slips (`exton` for `Sexton` = Rebel, `fry` for `fy` in `Note I fry` = notify) are counted as holes (`holes: 2`). `python3 targets/eckertdana1864/addition_2026-12-30/beckwith/decode.py --check` reproduces `beckwith/decryption/657765546.txt`.

## 2. Townsend to Gillmore telegram (`gilmore/`, 16 June 1865)

- **Two witnesses (`M504 362-0964` + `mssEC 19` p. 357):** NARA M504 roll 362 frame 0964 (`NAID 295631158`) preserves the raw wire-transmitted 8x8 route-cipher form (`Volunteers` + `plenty`, Book No. 2 pp. 7-8). Its sending-office ledger copy stands in Huntington Library `mssEC 19`, p. 357 (item `9251`, <https://hdl.huntington.org/digital/collection/p16003coll11/id/9251>), which was already noted under *Not taken* in `targets/eckertsent1864/NOTES.md`; accordingly this cipher is **not** called new.
- **Counts settled from `mssEC 19`, p. 357:** On the received M504 wire alone, four tokens carry telegraphic transmission typos (`confirmed` for *confined*, `D. W.` for *O N* in *I-R-O-N-S*, and `is` for *its*), which would give **67 of 71 (94.4%, 4 holes)**. Direct inspection of the Huntington IIIF scan of `mssEC 19`, p. 357 (`gilmore/mssEC19_p357_collation.md`) confirms that the sending ledger writes **`confined`**, **`I r o / n s`**, and **`its`** in clear ink (along with `Mc Culloch` for M504 phonetic `mack cloak`, `Hannah` for `handah`, `repeat` at the cancelled M504 cell R7 C1, and `go it` for `govia ot`). With all four words given in clear ink by the sending ledger, the two-witness count is **71 of 71 (100.0%, 0 holes, `read`)** (blind first-choice shapes on M504 alone before Book No. 2 disambiguation: 68/71 = 95.8%). `python3 targets/eckertdana1864/addition_2026-12-30/gilmore/decode.py --check` reproduces `gilmore/decryption/362-0964.txt`.
- **Content:** Assistant Adjutant General E. D. Townsend orders Maj. Gen. Q. A. Gillmore at 1 p.m. on 16 June 1865 that Thomas A. Harris and Richard S. McCulloh, confined at Fort Taylor (Key West), be sent to Washington in irons by direction of President Johnson.

## Remaining gaps

- **Beckwith two verbatim clerk slips (`exton` for `Sexton`, `fry` for `fy` in `657765546`)** (blocker: `needs-physical-access`): confirmed in ink by both readers; the original sending draft or receiving office fair copy (not filed on P2282 roll 0121) would show whether they entered during wire transmission or copying.
- **Human verification:** No person has yet compared the transcriptions against the Fold3, NARA M504, or Huntington `mssEC 19` p. 357 scans (`blocker: needs-human-review`).
