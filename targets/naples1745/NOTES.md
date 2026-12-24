# Valenti Gonzaga to Gualterio, Rome to Naples, 1745-1753: two cipher systems, keys recovered from the ciphertext (BL Add MS 20620; DECODE R8090-R8145; Cyphersolver lead 11326)

Status: in progress. Keys partly recovered from the ciphertext; all 56 documents decoded, not read (24 Dec 2026: no document yet reads as coherent sentences with an English translation; `docs/_check_reading.py` last line below). Filed with the keys on Malcolm McBratney's decision (23 Dec 2026: file the full package with keys once every letter had a blind reader; done 24 Dec 2026). Not finished under the read bar: some gaps are workable (Remaining gaps), so no site page yet.

Zenodo deposit: https://doi.org/10.5281/zenodo.25585652 (CC BY-NC 4.0, 24 Dec 2026).

Licence of the files in this repository: CC BY 4.0 for text and MIT for code (Malcolm McBratney, 24 Dec 2026). The Zenodo copy stays CC BY-NC 4.0.

Prepared 24 Dec 2026 (FILE-NAPLES-PREP) from the stamped package PKG-NAPLES (23 Dec 2026, manifest ea3a6732...2536ede). This is a lead, not a find. Every figure here comes from a stamped file in `work/`, by the rule stated beside it.

Contributed by Malcolm McBratney (Brisbane), working with AI agents (Anthropic Claude). AI tools: Anthropic Claude agents transcribed the DECODE images, built the keys, wrote and ran the decoders, scorers and controls, and made the blind second readings; OpenAI ChatGPT made one independent (non-Anthropic) publication search. No person has transcribed, decoded or checked any reading by hand. Verified and tentative are kept apart: figures marked [measured] come from scripts; key values marked tentative in `keys/` and every name or historical identification in the gists are [unverified].

Cite as: DECODE records 8090-8145 (de-crypt.org); British Library, Add MS 20620. DECODE images are not reproduced here: this folder is text only (transcriptions, keys, decodes, scripts, ledgers); the stamp proofs are in the Zenodo deposit.

## What the documents are

1. [sourced] BL catalogue 040-002090951: "LETTERS in cipher, and decipherings of letters, of Card. Valenti to the Archbishop of Myra, while Papal Nuncio at Naples; 1 Jan. 1744-4 Sept. 1753. Ital. Paper. Quarto." Part of the Gualterio papers, Add MS 20584 to 20686.
2. [measured] DECODE holds 56 records, R8090 to R8145 (8145 - 8090 + 1 = 56), 101 images. Every page seen is headed "Roma" with a date; most are endorsed "Mons. Nunzio / Napoli".
3. Writer: the Secretariat of State, Cardinal Silvio Valenti Gonzaga. Recipient: Luigi (Lodovico) Gualterio, Archbishop of Myra, nuncio at Naples. Language: Italian. [derived] The writer says "il Papa ne io" (R8115), so he is not the Pope.
4. [measured] Dates as read run from 29 Jan 1745 (R8090) to 4 Sep 1753 (R8145). Dates of R8103, R8104 and R8107 are triage dates; several days are unsure (profile.json documents[].date).
5. [measured] 15 records carry clear Italian words inside the cipher (DECODE "Inline Cleartext: Yes", signed-in check, DEC_S2_ATT). S2_01 PRIOR_ART had 16 from an earlier metadata file: the difference is not resolved.
6. [measured] No image shows a decipherment, gloss or key leaf. The decipherings named by the BL were not seen and not used.

## The two systems

1. System A, 48 records (general despatches). A continuous digit string. One digit only ends words and never starts a group. Between terminators the digits pair off into two-digit groups for letters, syllables and short words. Four-digit groups with one leading digit are a nomenclator (stems, titles, names) and can take a letter ending. Lone digits before a terminator are marks (full stop and others). [derived] For eight letters the digit-reversed pair of a group is a second group for the same letter (the "mirror rule"). The nomenclator runs in alphabetical order over much of its range.
2. System B/C, 8 records (one file of business: the joint commission on the border, Norcia first, and the abolition of the "patenti" of foreign ministers). Hands B and C are one system [measured: same terminator, same six commonest groups, same repeated words; work/S2_BC/A1_structure]. A different terminator digit; one leading digit marks a four-digit group. [measured] Not a digit relabelling of A: best cosine 0.72 over all 362,880 relabellings that carry A's terminator to B/C's (struct3.txt). Vowels and common consonants have two or three groups each.
3. [measured] Key A applied to B/C gives no sense: rank 301 to 4,359 of 5,001 against key shuffles (work/S2_BC/D1_test_keyA).
4. Same family as the papal ciphers in print (two-digit syllabary plus numbered nomenclator). [measured] Not the 1736 Spain key (nunzio1736, different values) and not the Furietti key (DECODE R8371: 26 shared codes, 0 same value).

## The keys and how they were obtained

1. Key A v1.0, 57 groups (43 two-digit, 14 four-digit; 12 marked tentative). Built by hand from repeated words and the clerk's clear words in four late letters, R8142 to R8145 (1752-53), with no gloss and no key leaf. Training transcription frozen 22 Dec 2026 12:37:10 UTC; key frozen 12:38:34 UTC (SHA-256 a7ba600e...1cc3b21).
2. Key A v1.1, 96 groups (54 two-digit, 42 four-digit): v1.0 unchanged plus 39 values proposed from the S2-02 decode, the mirror rule and the lone-digit marks. Frozen 13:25:04 UTC (24779a62...28251003) before any of the letters it was later tested on was transcribed. Adopted as the figure-of-record key for letters transcribed after it (LEAD-STATE 462). Letters scored earlier keep their v1.0 figures.
3. Key B/C v1.0, 110 groups (61 two-digit, 49 four-digit; 29 tentative). Single letters from solver pass 2 (annealing, language model plus a letter-frequency penalty) on five training records (R8093 pp.1 and 3, R8097, R8100, R8106, R8112); syllables, short words and 49 nomenclator values from repeats in context. Solver output stamped 15:37:45 UTC; key frozen 15:42:47 UTC (552b06a6...868284e0). Three true-text solver seeds agree with the frozen key on 98.2%, 97.0% and 98.9% of single-letter uses.
4. Key B/C v1.1 proposal (five changed and 18 new values) and key A v1.2 leads (S2-03c, S2-04) are NOT applied to any figure.
5. [measured] Counts are from the key files by script (`keys/*.tsv`, 24 Dec 2026). The keys, with evidence per value, are in `keys/` (see `keys/README.md`, which also shows they match the 23 Dec hash commitment).
6. Key state: partial. Nomenclator groups stay open in every letter (Remaining gaps).

## Order of events (all stamped; times UTC, 22 Dec 2026 unless said)

| Step | Folder in work/ | Stamp time |
|---|---|---|
| A training transcription frozen | S2_01/T1_train_transcription | 12:37:10 |
| Key A v1.0 frozen | S2_01/K1_key | 12:38:34 |
| A held-out transcription frozen (R8140, R8137, R8130, 2 lines of R8102) | S2_01/T2_heldout_transcription | 12:42:17 |
| First-pass decode, count, controls | S2_01/D1_decode | 12:45:15 |
| Blind second transcription (images only), then comparison | S2_BLIND, S2_BLINDCMP, S2_SENSE_B | 13:02:01, 13:03:14, 13:05:59 |
| S2-02 transcription frozen, then decode | S2_02/T1_transcription, D1_decode | 13:20:28, 13:20:54 |
| Key A v1.1 proposal frozen | S2_02/K2_key_v1.1_proposal | 13:25:04 |
| S2-03a transcription frozen, decode v1.0, held-out v1.1 | S2_03a | 13:45:18 to 13:50:46 |
| S2-03b transcription frozen, decode v1.0, held-out v1.1 | S2_03b | 14:02:24 to 14:06:40 |
| S2-03c transcriptions frozen, decode v1.1 | S2_03c | 14:28:11, 14:32:37, 14:33:07 |
| S2-04 transcriptions frozen, decode v1.1 | S2_04 | 15:01:08 to 15:09:52 |
| B/C transcription frozen | S2_BC/T1_transcription | 15:06:48 |
| B/C solver pass 2, key frozen, held-out decode | S2_BC/K1_key_build, K2_key_frozen, D2_decode | 15:37:45, 15:42:47, 15:43:13 |

All 62 stamp logs, with manifest hashes and service counts, are listed in `timestamps/STAMP_MANIFESTS_v1.0.md`. Every one shows 4 of 4 RFC 3161 tokens verified [measured by script].

## Figures (per letter; first pass is the figure of record)

Unit = one cipher group. Terminators, marks and clear words are not units. S = group in the frozen key, inside a word that reads as Italian. E = the word reads only if one group is taken differently. N = group not in the key, any group of a word that gives no sense, or an ending on an unread stem. Whole-word S counts every group of a word holding any E or N as not-S. Full table: `ledger_per_letter_v1.0.tsv`, parsed by script from the stamped score files; nothing typed. Pooled figures are not given.

1. [measured] System A, 44 scored letters (R8102 counted once, as its full page): per-unit S from 52.2% (R8092) to 94.8% (R8090); 43 of 44 at or above our 65% line. Whole-word S from 15.7% to 91.4%; 12 of 44 at or above 65%.
2. [measured] The held-out test of the original key A v1.0 (S2-01): R8140 150/163 = 92.0%; R8137 129/145 = 89.0%; R8130 225/248 = 90.7%; R8102 fragment 20/22 = 90.9%. Whole-word 91.4%, 75.9%, 70.2%, 72.7%.
3. [measured] The 14 letters of Sep to Dec 1745 (S2-03b) under v1.0 all fail 65% whole-word (15.7% to 38.9%). Under v1.1, tested once as a held-out key, 6 of 14 pass (35.7% to 71.3%); that is not the figure of record.
4. [measured] System B/C, 3 held-out letters: R8121 328/353 = 92.9%; R8141 490/526 = 93.2%; R8126 336/357 = 94.1%. Whole-word 85.8%, 75.7%, 79.0%.
5. [measured] Training letters carry no figure (circular): A 1,201 groups in R8142 to R8145 by the S2-01 parser (90, 172, 503, 436); S2_01 RESULT says 1,205. The difference of 4 is not explained (likely the bare "?" groups). B/C 2,941 groups (1,076 + 348 + 353 + 305 + 859).
6. Read bar (README Conventions, 95%): no letter meets it. Class: not read; every `outcome.texts` entry is "decoded, not read" (24 Dec 2026). The per-unit figures above measure the key, not a reading: the readings in `readings/` still have holes in most sentences, and `translations/summaries_en_v1.0.md` holds English gists, not translations.
7. [measured] `python docs/_check_reading.py naples1745`, run 24 Dec 2026 before the pull request, last line after the re-marking: `target: clean share 0.207, worst R8094 0.017, shapes {'reading': 56}, translated 0/56, plus 56 decoded, not read` (before it the line ended "plus 1 decoded, not read"). The best files are the readings of S2-01 (0.693) and B/C (0.653), both "marginal"; every raw decode is "not a reading" (0.0 to 0.191).

## Controls

1. [measured] For every scored letter of record the true key ranks 1 of 5,001 against 5,000 key shuffles at seed 20261112 and at seed 7, and the true ciphertext order ranks 1 of 2,001 against ciphertext shuffles. One exception: the 22-unit R8102 fragment ranks 2 at seed 7. Table: `controls_summary_v1.0.md` (67 rows, built by script from the controls JSON).
2. [measured] System B/C: the same solver on shuffled training text (7 seeds) scored -3.61 to -3.68 per character against -2.84 to -2.86 on the true text (3 seeds). Seven runs is a small sample: it shows the solver does not make Italian out of noise, not a p-value.
3. Not done for system A: a solver run on shuffled ciphertext. Key A was built by hand, so there is no solver to re-run.
4. Held-out tests: key A was built on 1752-53 letters and read letters of 1745 to 1750; key B/C was built on five records of 1745 and read both hands and a letter of 1750.

## Blind second reading (every record)

1. [measured] Every one of the 56 records now has a blind second reader: an isolated agent given only the DECODE images, stamped before any comparison. Five readers: N1 (R8090 to R8107 less R8102), N2 (R8108 to R8125), N3 (R8126 to R8145 less R8130, R8137, R8140), N4 (R8130, R8137, R8140), N5 (R8102). Comparisons: `work/BLIND_CMP/NAP_CMP_23`, `NAP_CMP_24`, `NAP_CMP_25` (each with its RESULT_v1.0.md). The blind transcriptions are in `work/BLIND_CMP/BLIND_N1` to `BLIND_N5`.
2. [measured] Aligned figure columns: 54,259 of 56,939 agree = 95.29% over 56 records (56,939 = 35,952 + 18,898 + 1,366 + 723). The total is not the headline: per record below (table made by script from `work/BLIND_CMP/NAP_CMP_25/S5_combined/combined_v1.1.tsv`).
3. [measured] Decoded once with each record's frozen key, the blind transcription ranks the true key 1 of 5,001 against 5,000 class-preserving key shuffles at seed 20261112 and again at seed 7 on every record (and on the blind-only page R8092 P1).
4. [measured] Six records are under 90%: R8092 83.77% (our P2 only; heavy show-through), R8105 87.23% (85 of 129 DIFFER columns are our 7 against blind 3; 95.15% if they agree), R8107 85.86% (smeared lines 1 to 6), and three by sign convention: R8130 87.25% and R8140 85.29% (blind r-shaped sign against our 2; 99.34% and 99.26% if r = 2), R8138 89.50% (blind open a-sign against our 2; 92.57% if a = 2).
5. Every slip verdict in the comparisons is by rule, with no image opened: provisional. The earlier S2-BLIND reading of R8130, R8137, R8140 and two R8102 lines (99.02% of 1,426 columns; both-readers S in `work/S2_SENSE_B`) is kept and was not reused by NAP-CMP.

| record | blind set | role | compared | agree | agreement | first pass S | in-key % ours / blind | ranks (20261112, 7) |
|---|---|---|---|---|---|---|---|---|
| R8090 | N1 | held-out | 191 | 189 | 189/191 = 98.95% | 73/77 = 94.8% | 97.4 / 97.4 | 1, 1 |
| R8091 | N1 | held-out | 1480 | 1379 | 1379/1480 = 93.18% | 405/578 = 70.1% | 93.1 / 92.4 | 1, 1 |
| R8092 | N1 | held-out | 536 | 449 | 449/536 = 83.77% | 105/201 = 52.2% | 92.0 / 89.4 | 1, 1 |
| R8093 | N1 | training | 2139 | 2098 | 2098/2139 = 98.08% | training: no figure (circular) | 97.8 / 97.5 | 1, 1 |
| R8094 | N1 | held-out | 1061 | 984 | 984/1061 = 92.74% | 328/445 = 73.7% | 75.3 / 75.9 | 1, 1 |
| R8095 | N1 | held-out | 927 | 843 | 843/927 = 90.94% | 276/395 = 69.9% | 74.9 / 77.9 | 1, 1 |
| R8096 | N1 | held-out | 844 | 766 | 766/844 = 90.76% | 254/357 = 71.1% | 72.5 / 78.9 | 1, 1 |
| R8097 | N1 | training | 760 | 758 | 758/760 = 99.74% | training: no figure (circular) | 98.7 / 98.4 | 1, 1 |
| R8098 | N1 | held-out | 689 | 660 | 660/689 = 95.79% | 226/281 = 80.4% | 81.9 / 79.0 | 1, 1 |
| R8099 | N1 | held-out | 1441 | 1333 | 1333/1441 = 92.51% | 429/602 = 71.3% | 76.4 / 70.6 | 1, 1 |
| R8100 | N1 | training | 860 | 858 | 858/860 = 99.77% | training: no figure (circular) | 97.7 / 97.4 | 1, 1 |
| R8101 | N1 | held-out | 1283 | 1209 | 1209/1283 = 94.23% | 391/531 = 73.6% | 76.6 / 70.2 | 1, 1 |
| R8102 | N5 | held-out | 723 | 699 | 699/723 = 96.68% | 226/300 = 75.3% | 76.3 / 78.2 | 1, 1 |
| R8103 | N1 | held-out | 1082 | 1031 | 1031/1082 = 95.29% | 324/454 = 71.4% | 77.8 / 78.4 | 1, 1 |
| R8104 | N1 | held-out | 1302 | 1192 | 1192/1302 = 91.55% | 399/541 = 73.8% | 76.2 / 74.7 | 1, 1 |
| R8105 | N1 | held-out | 1073 | 936 | 936/1073 = 87.23% | 342/445 = 76.9% | 80.9 / 74.9 | 1, 1 |
| R8106 | N1 | training | 2629 | 2619 | 2619/2629 = 99.62% | training: no figure (circular) | 97.1 / 97.1 | 1, 1 |
| R8107 | N1 | held-out | 601 | 516 | 516/601 = 85.86% | 159/216 = 73.6% | 91.7 / 89.3 | 1, 1 |
| R8108 | N2 | held-out | 1227 | 1168 | 1168/1227 = 95.19% | 394/499 = 79.0% | 80.4 / 80.0 | 1, 1 |
| R8109 | N2 | held-out | 644 | 604 | 604/644 = 93.79% | 192/261 = 73.6% | 74.7 / 78.0 | 1, 1 |
| R8110 | N2 | held-out | 1225 | 1162 | 1162/1225 = 94.86% | 363/497 = 73.0% | 73.8 / 78.3 | 1, 1 |
| R8111 | N2 | held-out | 1441 | 1297 | 1297/1441 = 90.01% | 402/599 = 67.1% | 69.9 / 75.4 | 1, 1 |
| R8112 | N2 | training | 868 | 864 | 864/868 = 99.54% | training: no figure (circular) | 98.3 / 98.0 | 1, 1 |
| R8113 | N2 | held-out | 683 | 641 | 641/683 = 93.85% | 209/272 = 76.8% | 97.4 / 97.7 | 1, 1 |
| R8114 | N2 | held-out | 871 | 843 | 843/871 = 96.79% | 301/361 = 83.4% | 96.4 / 95.5 | 1, 1 |
| R8115 | N2 | held-out | 649 | 620 | 620/649 = 95.53% | 215/250 = 86.0% | 94.0 / 94.0 | 1, 1 |
| R8116 | N2 | held-out | 679 | 660 | 660/679 = 97.20% | 248/273 = 90.8% | 97.8 / 97.8 | 1, 1 |
| R8117 | N2 | held-out | 874 | 837 | 837/874 = 95.77% | 304/344 = 88.4% | 94.5 / 93.9 | 1, 1 |
| R8118 | N2 | held-out | 557 | 532 | 532/557 = 95.51% | 191/228 = 83.8% | 95.2 / 94.2 | 1, 1 |
| R8119 | N2 | held-out | 1996 | 1899 | 1899/1996 = 95.14% | 633/818 = 77.4% | 80.3 / 80.7 | 1, 1 |
| R8120 | N2 | held-out | 1259 | 1169 | 1169/1259 = 92.85% | 413/500 = 82.6% | 95.8 / 95.5 | 1, 1 |
| R8121 | N2 | held-out | 865 | 865 | 865/865 = 100.00% | 328/353 = 92.9% | 97.7 / 97.7 | 1, 1 |
| R8122 | N2 | held-out | 795 | 763 | 763/795 = 95.97% | 316/338 = 93.5% | 99.1 / 98.2 | 1, 1 |
| R8123 | N2 | held-out | 1095 | 1072 | 1072/1095 = 97.90% | 422/475 = 88.8% | 98.1 / 99.1 | 1, 1 |
| R8124 | N2 | held-out | 1114 | 1092 | 1092/1114 = 98.03% | 449/474 = 94.7% | 97.0 / 97.9 | 1, 1 |
| R8125 | N2 | held-out | 1493 | 1469 | 1469/1493 = 98.39% | 552/637 = 86.7% | 89.8 / 90.3 | 1, 1 |
| R8126 | N3 | held-out | 869 | 865 | 865/869 = 99.54% | 336/357 = 94.1% | 97.5 / 97.5 | 1, 1 |
| R8127 | N3 | held-out | 2134 | 2034 | 2034/2134 = 95.31% | 788/909 = 86.7% | 90.0 / 87.0 | 1, 1 |
| R8128 | N3 | held-out | 1453 | 1409 | 1409/1453 = 96.97% | 561/609 = 92.1% | 97.0 / 97.0 | 1, 1 |
| R8129 | N3 | held-out | 2215 | 2149 | 2149/2215 = 97.02% | 825/946 = 87.2% | 91.4 / 87.8 | 1, 1 |
| R8130 | N4 | held-out | 604 | 527 | 527/604 = 87.25% | 225/248 = 90.7% | 92.3 / 92.3 | 1, 1 |
| R8131 | N3 | held-out | 819 | 792 | 792/819 = 96.70% | 291/353 = 82.4% | 88.4 / 85.6 | 1, 1 |
| R8132 | N3 | held-out | 690 | 684 | 684/690 = 99.13% | 263/290 = 90.7% | 91.7 / 91.7 | 1, 1 |
| R8133 | N3 | held-out | 612 | 586 | 586/612 = 95.75% | 200/263 = 76.0% | 86.7 / 87.2 | 1, 1 |
| R8134 | N3 | held-out | 1222 | 1148 | 1148/1222 = 93.94% | 384/519 = 74.0% | 85.9 / 83.6 | 1, 1 |
| R8135 | N3 | held-out | 1016 | 996 | 996/1016 = 98.03% | 406/433 = 93.8% | 95.2 / 91.8 | 1, 1 |
| R8136 | N3 | held-out | 491 | 467 | 467/491 = 95.11% | 146/204 = 71.6% | 88.2 / 82.3 | 1, 1 |
| R8137 | N4 | held-out | 354 | 351 | 351/354 = 99.15% | 129/145 = 89.0% | 92.4 / 92.4 | 1, 1 |
| R8138 | N3 | held-out | 1171 | 1048 | 1048/1171 = 89.50% | 328/463 = 70.8% | 80.3 / 78.3 | 1, 1 |
| R8139 | N3 | held-out | 758 | 719 | 719/758 = 94.85% | 220/310 = 71.0% | 79.0 / 74.9 | 1, 1 |
| R8140 | N4 | held-out | 408 | 348 | 348/408 = 85.29% | 150/163 = 92.0% | 95.7 / 95.7 | 1, 1 |
| R8141 | N3 | held-out | 1277 | 1275 | 1275/1277 = 99.84% | 490/526 = 93.2% | 97.3 / 97.3 | 1, 1 |
| R8142 | N3 | training | 216 | 211 | 211/216 = 97.69% | training: no figure (circular) | 97.8 / 94.5 | 1, 1 |
| R8143 | N3 | training | 425 | 412 | 412/425 = 96.94% | training: no figure (circular) | 96.5 / 94.3 | 1, 1 |
| R8144 | N3 | training | 1208 | 1160 | 1160/1208 = 96.03% | training: no figure (circular) | 98.8 / 89.7 | 1, 1 |
| R8145 | N3 | training | 1041 | 1002 | 1002/1041 = 96.25% | training: no figure (circular) | 99.1 / 93.6 | 1, 1 |
| **TOTAL** | | | 56939 | 54259 | **54259/56939 = 95.29%** | | | |

## Emendations

1. Training (A): eight changes after decoding, listed in `work/S2_01/K1_key/S2_01 training emendations v1.0 22Dec2026.md`. Training only; no held-out figure uses them.
2. Held-out letters: no frozen transcription was changed after decoding. Likely misreads are counted E in the score scripts.
3. Re-reads made as new versions, not used for figures: R8111 v1.1 (3 digit places; +0.7 points per unit), R8096 v1.1 (no change) (work/S2_04/T2_reread_v1.1). R8101: ten digits after "del Principe di" re-read from the image give "Galles" under key v1.1 unchanged; not blind; the note is `work/S2_04/N1_R8101_name_group/` (withheld until 24 Dec because it states values).
4. Before the freezes: R8117 first group and one extra digit (S2-03c s.2.6); the 2 and 7 glyph rule for the early-1745 hand (S2-04 s.2).

## Contents (leads; all [unverified] against any history)

Gists in `translations/summaries_en_v1.0.md` (one per record, made by script from the readings files). Examples: the Franco-Sardinian treaty reported to Naples through March 1746 ("conchiuso non che avanzato", R8123); the surprise of Asti; Guastalla and Parma; the Stuart prince near Edinburgh in October 1745 (R8101); the 1752 marriage talk with Vienna; the 1753 search for an Archbishop of Naples; the Norcia border commission, 1745 to 1750 (system B/C). Names and identifications are from the model's memory.

## Prior art

See PRIOR_ART.md. NOT FOUND as far as checked, including the filing-day re-check of 24 Dec 2026 (fresh Cyphersolver clone, GitHub, DECODE), a non-Anthropic check (ChatGPT, X-GPT-PA-01 v1.0 and v2.0) and a full reading of Lasry, Megyesi and Kopal (2021), whose corpus has no Naples nunciature and nothing from 1744 to 1753. Zenodo re-checked on filing day in Malcolm's Chrome (Gualterio: 3 unrelated hits; "Valenti Gonzaga" 0; nuncio AND Naples AND cipher 0).

## Remaining gaps

- Unread nomenclator groups in every letter - blocker: open-codes; S2-03b alone leaves 152 nomenclator units over 75 distinct four-digit groups unread under v1.1; B/C training has 48 of 97 distinct four-digit groups with no value.
- R8092, most of the recto and all of the verso - blocker: illegible; soft focus, bleed and gutter curve; recto 52.2% per unit; blind agreement on our P2 83.77% (flagged).
- R8093 page 2 (f.124v) - blocker: illegible; 1 to 4 digits lost per line in the gutter. Kept out of training and of every figure.
- R8107 lines 1 to 6 - blocker: illegible; ink bleed; per-digit crops, a halo-suppressed cut and the mirrored verso did not recover them; blind agreement 85.86% (flagged).
- R8105 3/7 doubt (85 of 129 DIFFER columns) - blocker: not-attempted; a look at the image settles it (95.15% agreement if they agree).
- R8138 'a'-shaped sign, R8130 and R8140 'r'-shaped sign (36, 73 and 57 columns) - blocker: not-attempted; read as 2 by us, kept as letters by the blind readers; a look at the image settles the convention.
- Whole-word S under 65% in 32 of 47 scored letters - blocker: not-attempted; mostly transcription slips (miscounted runs, 1 and 7, 2 and 7 alike), not key gaps; next: re-read from the disagreement lists, then key A v1.2.
- [measured] The 2,362 disagreeing columns of the blind comparisons (2,680 non-agreeing columns less 318 unread or sign columns: 96 + 39 + 53 + 130 = 318) - blocker: not-attempted; judged by rule only: our slip 283 (147 + 128 + 3 + 5), blind slip 449 (303 + 140 + 2 + 4), can't tell 1,630 (853 + 757 + 5 + 15); 283 + 449 + 1,630 = 2,362. None settled from the image.
- The decipherings in the volume and the sister series Add MS 20591-20619, 20628-20635 - blocker: needs-physical-access; BL folio list, imaging or the reading room.
- Key B/C v1.1 - blocker: too-short; all 8 records of the system are used (5 training, 3 held out); only new B/C letters, if any survive elsewhere, would test it.
- Dates of records untranscribed at triage, folios of multi-page records, the year of R8090 - blocker: not-attempted; want a second look.

Stamp note: the stamp folders (tokens and inner manifests) are not held in this folder; they are in the Zenodo deposit (https://doi.org/10.5281/zenodo.25585652). `timestamps/STAMP_MANIFESTS_v1.0.md` lists them. The S2_03c folder-level stamp (14:40:32 UTC) predates the re-stamps of its D1 and D2 subfolders after a bytecode cache was removed.

## Escalation

- [ ] siblings: DECODE neighbours and the Gualterio papers on DECODE were opened (Add MS 20681, Furietti to Gualterio, DECODE R8371 and R8374-R8382: a third system, our keys rank 749 to 4,847 of 5,001 on it); the BL sibling volumes (despatches Add MS 20591-20614, nuncio drafts 20634-20635) are not imaged: not reached.
- [ ] clear-pages: all 101 DECODE images were checked; none is a decipherment, gloss or key leaf. The decipherings named by the BL catalogue are not among them: not reached.
- [x] known-keys: the 1736 Spain nunciature key (Cyphersolver nunzio1736) and the Furietti key (DECODE R8371) were compared; neither is this key (Furietti: 26 shared codes, 0 same value).
- [ ] print: Lasry, Megyesi and Kopal (2021) read in full (not covered); BL catalogue, Pastor vol. 35 (cites Add MS 20615, not 20620); Benedict XIV's letters, the Naples nunciature literature and the HathiTrust phrases (PRIOR_ART s.7) not done.
- [ ] key-rebuild: key A v1.1 was applied once to 35 letters it was not built from (6 + 14 + 11 + 4 = 35); key A v1.2 and B/C v1.1 proposals exist and need fresh held-out text.
- [ ] retry: blind readers are done for all 56 records. Next: settle the flagged records (R8092, R8105, R8107, and the a/r sign on R8130, R8138, R8140) from the images, then re-read the weakest transcriptions from the disagreement lists before any new key.

## Transcription doubts

No person has checked any image. Every transcription, both first and blind, was made by AI agents from the DECODE images, and every doubt below was weighed by AI agents and by script only. "image" below means an AI agent looked at the DECODE image, not a person. The evidence for each doubt is the blind comparison in `work/BLIND_CMP/` (`NAP_CMP_23/S4_flags/flags_v1.0.tsv`, `NAP_CMP_24/S4_flags/flags_v1.1.tsv`, `NAP_CMP_24/S4_flags/flags_N4_v1.0.tsv`, `NAP_CMP_25/S4_flags/flags_N5_v1.0.tsv`; per-column lists in each `S2_disagree/`) and the decode of each reading with the frozen key (in-key share ours / blind, from the blind-reading table above). Nothing below has been settled from an enlarged image without overlay; every item stays open and keeps its mark in the transcriptions.

- R8092 page 2, lines 1 to 5 (our P2; heavy show-through) - read: as in the frozen transcription, with [?] marks; checked: image (AI agents), decode, independent transcription (blind reader N1); agreement 449/536 = 83.77% (flagged), 78 disagreeing columns, most on P2 L1 to L5 (14, 12, 9, 8, 7), pairs 2>1, 7>2, 5>3, 7>1; in-key share 92.0 / 89.4; per-unit S 52.2%. Open: illegible in the DECODE images; the letter is decoded, not read.
- R8107 page 1, lines 1 to 6 (ink bleed) - read: as in the frozen transcription, with [?] marks; checked: image (AI agents: per-digit crops, a halo-suppressed cut, the mirrored verso), decode, independent transcription (N1); agreement 516/601 = 85.86% (flagged), 78 disagreeing columns, most on P1 L1 to L6, top pair 7>1 (9); in-key share 91.7 / 89.3. Open: illegible in the DECODE images.
- 3 against 7 (R8105, 85 of 129 DIFFER columns) - read: 7; checked: decode, independent transcription (N1 read 3; 0 columns the other way round); agreement 936/1073 = 87.23% (flagged), 1021/1073 = 95.15% if the two readings agree; in-key share ours 80.9 / blind 74.9, which favours 7 but does not settle it. Open: needs the sign looked at enlarged, without overlay, by a person.
- 'a'-shaped sign (R8138, 36 columns) - read: 2; checked: decode, independent transcription (N3 kept it as "a"); agreement 1048/1171 = 89.50% (flagged), 1084/1171 = 92.57% if a = 2; in-key share 80.3 / 78.3. Open: a sign convention, not settled from the image.
- 'r'-shaped sign (R8130 73 columns, R8140 57 columns) - read: 2; checked: decode, independent transcription (N4 kept it as "r"); agreement R8130 527/604 = 87.25% (600/604 = 99.34% if r = 2), R8140 348/408 = 85.29% (405/408 = 99.26% if r = 2); in-key share 92.3 / 92.3 and 95.7 / 95.7. Open: a sign convention, not settled from the image.
- ')'-shaped short stroke (R8102, 5 DIFFER and 3 ONLY_OURS columns) - read: 1; checked: decode, independent transcription (N5 read 7); agreement 699/723 = 96.68%. Open.
- R8093 page 2 (f.124v; 1 to 4 digits lost per line in the gutter) - read: digits marked lost; checked: image (AI agents), independent transcription (N1, 2098/2139 = 98.08% over the record); kept out of training and of every figure. Open: illegible.
- 1 and 7, 2 and 7 in the early-1745 hand (all system A letters of 1745) - read: by the glyph rule frozen before decoding (S2-04 s.2); checked: decode, independent transcription (N1, N2); per-column lists in `work/BLIND_CMP/NAP_CMP_2*/S2_disagree/`. Open.
- The other disagreeing columns (2,362 in all, Remaining gaps) - judged by rule only (our slip 283, blind slip 449, can't tell 1,630); none settled from the image. Open.

Tools: Anthropic Claude agents (transcription from the images, keys, decoders, scorers, controls, blind second readings, these comparisons); OpenAI ChatGPT (one publication search); the project's `docs/_check_reading.py`, `docs/_check_profile.py`, `docs/_check_terms.py`, `docs/_validate.py`. No person read the images or the decodes.

## Files

1. `profile.json`: the fixed-field record (`python docs/_check_profile.py naples1745`).
2. `keys/`: the three keys as TSV with evidence per value, and `keys/README.md` (commitment check, how to reproduce a decode). `KEY_COMMITMENT_v1.0_original.md`: the 23 Dec hash commitment, text unchanged (its section 4 was the choice now made: keys disclosed).
3. `ledger_per_letter_v1.0.tsv`: S, E, N per letter, from the stamped score files. `controls_summary_v1.0.md`: every control, from the stamped JSON.
4. `readings/`: the readings files with unread holes marked; two of them omit key-proposal sections, which are in full in `work/S2_*/READINGS_INTERNAL_v1.0.md`. `translations/summaries_en_v1.0.md`: English gists.
5. `PRIOR_ART.md`. `timestamps/STAMP_MANIFESTS_v1.0.md`. `readings/S2_01_RAW_KEY_OUTPUT_v1.0.txt`: unedited output of frozen key A v1.0 on R8142-R8145 (training letters).
6. `work/`: copies of the stage folders (frozen transcriptions, tokenisers, decoders, first-pass decodes, score scripts with their word lists, controls and shuffle outputs, solver logs, blind transcriptions and comparisons, stage RESULT files, prior-art files). Changed from the stamped copies after filing, for review: paths in the scripts are now relative to this folder, the working notes were trimmed, and the saved third-party pages are replaced by links (`work/PA_S2/PRIOR_ART_S2_v1.0.md` s.7). Stamp folders and the generated `columns_*.json` and `word_reads_flags*.json` files are left out; the align and decode scripts in `work/BLIND_CMP/` write the latter again. The stamped originals are in the Zenodo deposit. `work/BLIND_CMP/` holds the five blind readers and the three comparisons; `work/PRIOR_ART_2026-12-24/` holds the ChatGPT returns and our read of Lasry, Megyesi and Kopal (2021). No images are included.

AI-checked; no person has checked this by hand.
