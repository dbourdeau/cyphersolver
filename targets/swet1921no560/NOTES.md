# Notes — `swet1921no560` (Cat. #6629)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: in progress. Read in part: 60 of 80 words come out whole (75%, counted on 25 Dec 2026 from `decryption.txt` against `reading.md`). Decoded under frozen SWET Order `018` (`targets/swet1921/pool.tsv`) and frozen dinome table (`targets/swet1921/key.tsv`), selected directly by the wire's own early and late indicators (`a=018, b=018, c=814, e=814`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Mechanism & Verification
- **Source**: CAW-WBH, NDWP Division II, `I.301.8.660`, part 5, PDF p. 71 (WBH f. 630, middle typed dispatch), Soviet radiogram no. 560 of 23 June 1921, Lutovinov (Berlin) to Chicherin (Moscow).
- **Indicators**: Early 3rd-digit stream `9223899064` decodes via frozen `decimal.txt` to `a=018, c=814`; late indicator groups `90484 85948` decode to `e=814, b=018`. Both ends independently specify **Order `018`** (width 30) and exact payload length **814 digits** (`815` unwrapped digits minus `fill=1` trailing zero from final group `14150`).
- **Decoded yield**: 398/407 dinomes (97.8%) have a value in the table (539 characters; this is not the share of words read); the remaining 9 `?` tokens come exclusively from 3 missing single digits on the scan (`-5354`, `-5077`, `8819.`), 1 blank 5-digit group on line 13 (`13600 [blank] 91147`), and 1 unassigned pair `61` from the 1921 telegraph garble `67054`.
- **Statistical control (`control.py`)**: 5,000 uniformly random width-30 column permutations of the exact same 814-digit stream using strictly external frozen `key.tsv` `train_N` log-priors and standard Russian orthographic bigrams:
  - Combined score: `z = +13.24`, `0/5,000` random permutations >= observed (`p < 0.0002`).
  - Frozen dinome log-prior alone: `z = +13.62`, `0/5,000`.
  - Russian orthographic bigrams alone: `z = +2.78`, `22/5,000` (expectedly softer because SWET dinomes emit common Russian syllable pairs even under wrong permutations).

## Transcription doubts
- **Opener `465028`**: Typed with 6 digits (starts with even digit `4`, matching the SWET even-opener rule); not part of the transposition payload.
- **Line 5 counter `00020`**: Typed `00020` where the 25-group counter `00050` belongs (exact 25-group interval between `00025` and `00075`); stripped as a service counter in `replay.py`.
- **Line 8 `36845/64007`**: Typed with a slash instead of a space between two valid 5-digit groups (verified by the 25-group count between `00075` and `00100`).
- **Line 13 `17180c34463`**: Stray letter `c` typed instead of a space between two valid 5-digit groups.
- **Line 13 `058632`**: Typed with 6 digits; dropping the stray leading `0` (`58632`) simultaneously resolves four unrelated Russian words across the message (`профсоюзов`, `представите[ле]и`, `люксенбургскии`, `находящихся`).
- **Line 11 `80163`**: Final digit is overtyped (`3`/`5`); `3` yields `23 = н` in `люксенбурских` (confirmed).

## Remaining gaps
- 20 of 80 words with a wrong, missing or restored letter - blocker: illegible; the digits are absent or wrong on the only copy, as listed here:
- **3 single-digit lacunae** (`-5354`, `-5077`, `8819.`) and **1 blank 5-digit group** (`13600 [blank] 91147`) are physically absent from the Polish intercept typescript; all are transparently marked `?` in `ciphertext.txt` and `decryption.txt` and restored only in brackets in `reading.md`.
- **Minor 1921 source telegraph garbles** (most notably `67054` for `06764` on line 12, affecting 4 dinomes, plus ~8 single-digit corruptions in personal names/numerals) are preserved literally in `ciphertext.txt` without silent alteration.
- **`буманои` -> `бума[ги]` ("monotype [paper]") is an editorial guess**: the ciphertext decodes literally as `монотипнои буманои` (`71 53 25 01`, where `25 = но`), which is not a Russian word. Restoring *бумаги* (`71 53 45 01`, where `45 = г`) requires a single-digit slip (`2` for `4` in `25` vs `45`) and fits the standard printing collocation *катушек монотипной бумаги* ("spools of monotype paper" — perforated paper ribbons for Monotype typesetting machines, though possibly also a cover designation here). Because `45` does not appear on the intercept sheet, *бумаги* remains a contextual guess rather than a direct reading.
- Delegate surname `"[П/Г]реису"` (`148.4` blank) could be either **Preis** (`Прейс`) or **Greis** (`Грейс`).

## Escalation
- [x] Verify against all existing PRs and `targets/swet1921` (`wires.json`, `held.json`, `reserve.json`, `novel.json`) — confirmed zero collision for Cat. #6629 / wire 560.
- [x] Verify `docs/_check_profile.py` and `docs/_replay.py --check`.
- [ ] Optional archival cross-check against RGASPI Profintern / Comintern delegate lists (June–July 1921) to confirm the exact spelling of `Preis`/`Greis` and the `monotype paper` cover designation.
