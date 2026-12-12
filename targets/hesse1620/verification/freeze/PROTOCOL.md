# Frozen test plan: does the key on HStAM 4 d Nr. 1219, image 0030 read the number lines on the same sheet?

Written 12 Dec 2026 (about 04:40 UTC) by an AI agent (Claude Opus 5.5) for Andrew Beling's Historical Ciphers project, before the number lines were decoded with the key. Local only.

## Material
- Hessisches Staatsarchiv Marburg, Best. 4 d (Kanzlei- und Geheimeratskorrespondenz) Nr. 1219 ("Chiffernschlüssel aus der Zeit des Landgrafen Moritz"), image 0030; Historic Ciphers Portal (HCPortal) cryptogram 519, "Not solved", created by Eugen Antal. Images: HCPortal original (2722 x 4130, used for reading) and Arcinsys digital copy hstam_4_d_nr_1219_0030.jpg (2307 x 3500).
- The sheet: heading line in German script, two short number lines top right (T1, T2), the clear address "Daniel Brier jubilier zu Franckfurt" with a partial letter gloss "D a a i e l" (two a's struck) over the first number line, four number lines (C1-C4), then a ruled line and the key "Ciffer so mit Herr Philipps ... gehalten werden soll": an alphabet of three two-digit homophones per letter, ch and ph, nulls 10-90, and 41 signs for names (Caracteres).
- Key read twice: reading A by this agent (`inputs/key_A.tsv`) and reading B by a blind helper (Claude Opus 5.5, `inputs/key_B.tsv`; proof of loading in its image_detail.txt). The 27 alphabet and syllable rows and the nulls row agree exactly. Settled key: `key_settled.tsv`.
- Number lines read by two blind helpers one after the other (L1, L2; Claude Opus 5.5; each saw only the strips): `inputs/transcription_L1.txt`, `inputs/transcription_L2.txt`. Differences settled on enlarged crops by this agent into `settled.txt` (settlements listed in its header; one group left unsettled as a hole).

## Exposure before the freeze (stated honestly)
- This agent read the key and settled the transcription, so the settlement was not blind to the key's shapes; no decoding with the real key was run or looked at.
- The gloss "D a a i e l" over C1 and the clear address above it were seen: C1 probably enciphers that address. This is a crib on the leaf; C1 is therefore reported separately from C2-C4 in the result.
- Run before the freeze, without the real key: shuffled-key calibration and positive controls (`calibration.txt`).

## Fixed decoding rules (`decode.py`)
- Groups decoded by the settled key; 71 = c (rule fixed in key_settled.tsv); nulls 10-90 dropped inside words; signs ([S:...]) and holes (??, groups not in the key) end a run. T1+T2 form one stream, C1-C4 another (line ends do not end a run). A trailing ! (doubtful) does not change the value.

## Measurement (`measure.py`, run once: `python3 -I measure.py key_settled.tsv lex_de.txt 1000 settled.txt`)
- Coverage = share of spelled letters covered by non-overlapping words of at least 4 letters from `lex_de.txt` (127,365 words: the repository's German lexicon `lang/lexicons/de.json.gz`, words with count >= 3, umlauts folded, i/j and u/v merged), maximised by dynamic programming.
- Null: 1,000 keys made by shuffling the letter values among the 81 letter groups (seeds 1-1000); nulls keep their role.
- **Pass mark, fixed now: coverage at least 0.40 AND above all 1,000 shuffled keys.** Calibration: shuffled keys mean 0.053, max 0.250 (200 keys); positive controls 0.84-0.88 clean, 0.47-0.65 with 10% token noise.
- Secondary, not part of the pass mark: whether C2-C4 read as German of the period. Fluent nonsense counts as a miss. The strict word count is made afterwards by hand by the repository's rule (cipher words only, holes and doubtful groups as holes).
