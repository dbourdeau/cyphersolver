# a001: Carl Bonde to Bengt Oxenstierna, Paris 28 Jul/7 Aug 1676 (Riksarkivet, Allmänna Fredskongresser vol 31), read with KEY_v10

Status: read (12 of 12 word units, strict), short. **Prior art: RISK on content** (Wimarson II pp.176 and 305 summarise the envoys' July-August 1676 talks; see `PRIOR_ART.md`). No decipherment of these figures found. No claim of a first reading of the letter's substance.

By AI agents for the contributor (Malcolm McBratney). **No person has checked the transcription, the key values used or the reading by hand.**

## The letter
- Riksarkivet, Allmänna Fredskongresser vol 31 (letters from Carl Bonde to the Swedish ambassadors at Nijmegen, 1676-1678), scan supplied by Riksarkivet to the contributor (order RA-FF 2026/099360, 10 Dec 2026), PDF file vol_31_01, page 1. Not online; the crops in `second_transcription/` are rendered locally from that PDF (sha256 in `IMAGE_HASHES.txt`). Reuse terms of the scan not separately confirmed.
- Carl Bonde (Swedish envoy, Paris) to Bengt Oxenstierna (Swedish ambassador, Nijmegen), dated 28 Jul/7 Aug 1676. Swedish. Four cipher lines inside clear text; no gloss on the page.
- Same number table as the despatches in `../despatches/` (Swedish values). One key, one entry: filed here as a sister letter.

## Figures (this letter only; nothing pooled)
| item | figure | file |
|---|---|---|
| cipher numbers | 23 + 22 + 23 + 14 = 82 (54 distinct) | `transcription/a001_V31-01.txt`, `key_used_a001.tsv` |
| key | KEY_v10, md5 f780c0f3, frozen 12 Nov 2026, unchanged; this letter first seen 10 Dec 2026 | `../despatches/keys/KEY_v10.tsv` |
| freeze of transcription | md5 9d3fdb3b1adea06d3061d616bc099d6d, 2026-12-10T12:38:06Z, Sectigo token | `transcription/FREEZE_a001.txt`, `timestamps/freeze_tx_*` |
| first pass (figure of record) | S 12 + E 0 + N 0 = 12; strict 12/12 = 100.00%; our 65% line: 0.65 x 12 = 7.80, need 8 | `ledger/ledger_a001.tsv` |
| '?' rule | first reader's doubts in units 1, 4, 7, 11 -> 8/12 = 66.67%; blind reader's '?' in units 1, 7, 8, 11 -> 8/12 = 66.67% | `doubts.md` |
| key values used, by occurrence | gloss tiers A 49 + B 3 = 52; context tiers F 17 + P 9 + Q 4 = 30; no word code (H) | `key_used_a001.tsv` |
| read units using at least one context value | 11 of 12 | ledger |
| shuffled keys (5,000 a seed) | seed 20261112: 0 of 5,000 >= true; seed 7: 0 of 5,000 | `controls/controls_a001.txt` |
| shuffled ciphertext (5,000 a seed) | seed 20261112: true rank 1 of 5,001; seed 7: rank 1 of 5,001 | `controls/controls_a001.txt` |
| blind second transcription | 82 of 82 numbers identical (R1 23/23, R2 22/22, R3 23/23, R4 14/14) | `second_transcription/COMPARE.txt` |

Holes: none. Emendations: none. Supplied letters: none.

## Method and caveats
- Not a ciphertext-only break. The key is KEY_v10 as filed in `../despatches/` (gloss values from R0003797 and context values from the 1676-1678 despatches). This letter is a held-out test of that key: it was transcribed and frozen before any decode, and decoded once.
- **Short.** 12 word units, 82 numbers, one sentence. A test this short says little on its own. The shuffled-ciphertext control (rank 1 of 5,001 at both seeds) and the shuffled-key control (0 of 5,000) are the stronger evidence, but both use the same 4-gram model over a short text.
- **Context values carry weight.** 30 of the 82 numbers have values read from context (tiers F, P, Q), not from a gloss, and 11 of the 12 read units use at least one.
- **Doubtful figures.** Six figures were doubted by one reader or the other. Under the '?' rule the letter is 8 of 12 = 66.67%, just over our 65% line. Each doubtful figure was looked at again on the crops after the decode; each looks as first read (`doubts.md`). The first pass stands.
- Clear text was transcribed only next to the cipher and is approximate; it is not scored.
- One correction to our own record: the stamped prior-art file says the letter has "81 figures"; the count by script is 82.
- No word-layer control was needed: no word code occurs in the cipher.
- The blind reader was an isolated agent given images and a brief only (`second_transcription/READING_BRIEF.txt`); its model id and effort were not recorded.
- No person has checked any of this by hand. HUMAN_CHECK.md: not done.

## Files
- `transcription/`: the frozen transcription and its freeze record (byte-identical to the stamped files).
- `key_used_a001.tsv`: every number of this letter with its KEY_v10 value, tier and count (made by script from the key).
- `scripts/decode_a001.py`: decode and ledger with `../despatches/scripts/build.py` unchanged; prints both and says whether they equal the filed files. `scripts/controls_a001.py CORPUS_DIR`: the two controls (corpus as `../despatches/controls/CORPUS.txt`, not in git). Standard library, `python3 -I`.
- `decryption/`, `segmentation/`, `ledger/`, `controls/`: as stamped.
- `reading_a001.md`, `translation_a001.md` (AI-made), `doubts.md`.
- `second_transcription/`: brief, crops and hashes given to the blind reader, its reading, and the comparison.
- `PRIOR_ART.md`; `RUN_LOG_a001.md`; `timestamps/` (tokens and a map of manifest names to files, `timestamps/README.md`).
