# Frozen test plan: does Gabbrielli's key 8 ("Alderotti Tommaso", filza 8), as frozen for alderotti1431, fit Tommaso Alderotti's letter of 30 August 1430, Dieci di Balìa, Responsive 8, no. 127 (old 115; DECODE R3766)?

Written 12 Dec 2026 by an AI agent (Claude Opus 5.5) for Andrew Beling's Historical Ciphers project, after the transcription was settled and before any decoding. Local only.

## Material
- Key: Gabbrielli's key 8 exactly as settled and frozen on 11 Dec 2026 for alderotti1431 (`key8_settled.tsv`, sha256 bb2cb7a6...; read twice there, all 57 values agree; DECODE R5694). Unchanged.
- Letter: R3766, one page, Italian; clear opening (lines 1-5), cipher blocks in lines 5-8 and 13-29, short runs elsewhere; clear close "al Guasto ... 1430". A period decipherment of this letter exists as a separate sheet in the same filza (no. 111, old 102, DECODE R3765, endorsed in a later hand "Decifrato della lettera al n. 115"). Gabbrielli probably built key 8 from this pair. So this test is a consistency check of the frozen key on the letter it was probably built from, not a held-out test.
- Two complete blind transcriptions by two fresh AI helpers, B (`blind_B8/R3766_B.txt`) and C (`blind_C8/R3766_C.txt`), neither seeing the other nor R3765: 707 of 737 aligned cipher signs identical (0.959). Settled on crops (`settle8/SETTLEMENT.txt`) into `r3766/R3766_S.txt` (C as base) before this plan.

## Exposure before the freeze (stated honestly)
- This agent looked at R3765 (the decipherment) at preview size on 12 Dec 2026 before the transcriptions were made (to identify it), and read a few words of it in passing (the opening "Magnifici ... io mi credetti avendo scritto ... della buona dispositione", the date "xxx d'agosto 1430"). It did not decode any sign of R3766 against the key. It looked at five crops of R3766 to settle differences. The helpers decoded nothing and did not see R3765.

## Fixed decoding rules (`decode.py`, the alderotti1431 decoder with one change)
- As frozen for alderotti1431: sign names looked up in the key; nulls dropped; `name?` read as name; marks above the line ignored; `NEW:` signs, `[?]` and names not in the key are unknown and end a segment; clear text ends a run. Change for this letter: C's isolated `NEW:dot` and `NEW:comma` are ignored (no value), like single dots elsewhere.

## Measurement (`measure.py`, the alderotti1431 script unchanged, run once on `r3766/R3766_S.txt`)
- Coverage = share of decoded letters covered by words of at least 4 letters from `lex_italian.txt` (7,207 words), after normalisation; null = 1,000 keys with values shuffled among signs (seeds 1-1000).
- **Pass mark, fixed now: coverage at least 0.35 AND above all 1,000 shuffled keys.** Calibration (`calibration.txt`): shuffled keys on B's and C's transcriptions mean 0.038, max 0.110 (200); positive control (700 letters of clear Italian of 1430 from another letter, enciphered with key 8) 0.558.
- After the run, not part of the pass mark: the decryption is read against the period decipherment R3765, and words are counted strictly. Words read under the period decipherment are "read from existing decipherment"; the key's agreement with the period decipherment is reported word by word where they differ.
