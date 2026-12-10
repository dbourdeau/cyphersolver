# Emil Üchtritz’s Diary Entry of 28 May 1805 (`#5301`)

Submitted by **Viktor Kvant** (ORCID `0009-0005-3886-6007`, **Tydverk**).

## Target
- **Catalogue ID:** `#5301` (Class A, German, 28 May 1805)
- **Witness:** Slovenský národný archív (SNA), Bratislava, Amade–Üchtritz family archive, box 150, diary of Emil von Üchtritz (Oct 1804–Aug 1805), entry *Den 28ten May.* (reproduced in Antal et al., *HistoCrypt 2023*, p. 4, Fig. 10; Antal & Marák, *TMMP 82*, 2022, p. 74, Fig. 9).
- **Proposed State:** **`read`** (short-text floor: **7 / 9 = 77.8%** whole cipher words read purely from the 16-entry alphabetical table + **2** single-occurrence nomenclator holes `77`, `68` kept strictly out of `key.tsv`).

## Plaintext Reading
> *Den 28ten May.*
> Alles ist nun wieder auf dem alten Fuß; ich bin jetzt wieder **`{ihr}` unzertrennlicher Satellit** und der **General ladet** **mich `{zu}` allen ihren** Parthien ein. Heute haben wir eine sehr angenehme nach Braß gemacht.

English: *"28 May. Everything is now back on the old footing; I am once again `{her}` inseparable satellite, and the General invites me `{to}` all their outings. Today we made a very pleasant [excursion] to Braß."*

## System & Verification
- **Cipher System:** Small German homophonic nomenclator (matching Antal et al. 2023, §2.2 & fn. 9):
  - **15 primary letter codes (`13–57`) in strict monotonic alphabetical order** ($p = 1/15! = 7.65 	imes 10^{-13}$).
  - **1 vowel homophone (`79 = e`)**, attested in two distinct German words (`unzertrennlich[79]r` and `Gen[79]ral`), sitting `+60` above primary `19 = e`.
  - **1 single-digit parity-breaking null (`8 = NULL`)**, inserted between `15` (`c`) and `25` (`h`) inside `unzertrennlic[8]her`.
  - **2 single-occurrence nomenclator codes (`77`, `68`)**, kept strictly out of `key.tsv` as unwitnessed holes (`{ihr}`, `{zu}`).
- **Independent Blind Two-Reader Transcription:** `blind_pass1_reader_b.txt` matches the final verified 105-digit transcription on **105 / 105 digits (`100.0%`)** with **zero relabeled digits** (`blind_pass1_reader_a.txt` matched 104 / 105, differing only by an extra `1` in `8257[1]9`, resolved on 10× zoom; full audit in `relabel_checks.md`).
- **Ciphertext-Only Disclosure (No External Holdout Available):** The matching diary key sheet and remaining 26 encrypted diary pages in SNA Bratislava box 150 are not digitized online, so no held-out `tools/holdout` run is claimed. Statistical verification is provided directly by `python3 targets/uchtritz1805/verify_replay.py`:
  - **Mechanical replay:** 17 `key.tsv` entries (0 context-inferred nomenclator entries), 53 tokens (105 digits), **0 mismatches** against `decryption.txt` and `reading.tsv`.
  - **German lexicon control (`lang/lexicons/de.json.gz`, len ≥ 4, 50 alphabetical characters):** **`0.9200`** vs. 1,000 shuffled controls (`mean = 0.1571 ± 0.1172`, `best = 0.6800`, **`0 / 1000`**, **`z = 6.51`**).
  - **Alphabetical monotonicity (15 primary codes `13..57`):** exact ascending order, **$p = 7.65 	imes 10^{-13}$**.

## Files
- `README.md` — summary, reading, verification statistics
- `SOURCES.md` — archival shelfmark and open-access facsimile URLs
- `KEY.md` — structural analysis of the monotonic alphabet, vowel homophone `79=e`, null `8`, and excluded holes
- `key.tsv` — 17-row key table (15 primary letters + `79=e` + `8=NULL`; zero context-inferred nomenclator entries)
- `transcription.txt` — raw 105-digit runs and tokenized cipher runs
- `blind_pass1_reader_a.txt`, `blind_pass1_reader_b.txt` — independent key-free blind digit passes
- `relabel_checks.md` — audit of all visually checked glyphs and clear-text `und der`
- `decryption.txt` — exact mechanical replay from `key.tsv`
- `reading.tsv` — whole-word accounting (7/9 `C` + 2 `HOLE`)
- `reading.md` — diplomatic German text, English translation, and historical notes
- `verify_replay.py` — standalone zero-dependency verifier and German lexicon permutation control
