# Catalogue #647 (`schleswigholstein1939`) -- Four 55-letter telegrams from battleship Schleswig-Holstein to the Dabis family in Kiel (1939)

Status: no write-up (already solved by Ilia Slovesnyi, 26 Oct 2026; nothing added here but a replay). Earlier wording: already solved (independent replay & verification of Ilia Slovesnyi's 26 Oct 2026 solution; 216/220 exact letters + 4 marked transmission slips = 0.0% unmarked diff, `result: reproduces`, 5,000-trial control 0/5000, z=12.22)

## 1. Archival Identification & Replay Verification
- **Primary Sources**: Four 55-letter family telegrams sent by Gunther Dabis from *Schleswig-Holstein* to Kathe Dabis in Kiel (5 Jan, 11 Jan, 16 Feb, 13 Mar 1939), published by Klaus Schmeh (2017, 2021) and solved by Ilia Slovesnyi (26 Oct 2026). All source URLs and SHA-256 hashes are recorded in `sources.tsv`.
- **Cipher System**: 10-row triangular transposition (55 cells) keyed by a 10-digit permutation (`0..9`): columns are read in digit order `0->9` and rows within each column in left-to-right key digit order.
- **Replay Result**: Independent implementation in `replay.py` reproduces 216/220 letters exactly (TG1: 55/55; TG2: 53/55; TG3: 54/55; TG4: 54/55) with 0.0% unmarked diff once the 4 documented transmission errors are marked.

- **Period decryptions**: Kathe Dabis's handwritten plaintexts of telegrams 2, 3 and 4 survive on the forms, according to Slovesnyi's README; for telegram 1 there is none, and it was first read by Slovesnyi. We did not see the forms.
- **Words**: the four plaintexts have 50 groups between spaces (12, 14, 11 and 13); without the separator `X` and the final `M X` of telegram 1 they are 47 words.
- `replay.py` reads the key, the telegrams and the plaintexts from `key.tsv`, `transcription.txt` and `decryption.txt` since the review of PR #3571 (Brice Dudout); before, they were written in the script. The result is the same. `SHA256SUMS.txt` is the contributor's list and was not changed; `NOTES.md`, `profile.json`, `replay.py` and `translation.md` were edited after it.

## 2. Control Test
- `control.py` (5,000 random 10-digit key permutations across all 4 telegrams): `5000-trial random permutation control: real=60.83, mean=18.41, sd=3.47, beats=0/5000, z=12.22`.

## Transcription doubts
- TG1 group 4 (`NLLUI`): second letter is faint on the scan (`L` gives `HALS`, whereas `E` would give `HAES`).
- TG2 positions 42-43: sent `IK` vs key `KI` (adjacent transposition).
- TG3 position 49: sent `H` vs key `N` (single-letter teleprinter garble).
- TG4 position 36: sent `I` vs key `L` (single-letter teleprinter garble).

## Remaining gaps
- None; all four 55-letter telegrams are completely read and mechanically verified.

## Escalation
- [x] Checked Klaus Schmeh's 2017, 2021, and 26 Oct 2026 Cipherbrain posts (`klausschmeh.net/schleswig-holstein-telegrams-another-crypto-mystery-solved/`).
- [x] Verified Ilia Slovesnyi's public repository (`slovesnij-wq/schleswig-holstein-telegrams`) and recorded SHA-256 hashes in `sources.tsv`.
- [x] Executed independent mechanical replay (`replay.py`: 0.0% unmarked diff, `result: reproduces`) and 5,000-trial random permutation control (`control.py`: 0/5000).
- [ ] Catalogue housekeeping: close #647 as `already solved` crediting Ilia Slovesnyi (26 Oct 2026).
