# Protocol, written before the measurement (2026-12-23T12:05:36Z)

Question: does the table of MS. Carte 194 ff. 12v-13r (key_carte194.tsv), unchanged, fit the English royalist texts of
1643-1645 that this repository has transcribed and not read?

Primary texts: Trevor to Rupert, April 1645. Maurice to Rupert, 7 July 1645. Digby to Goring, 4 July 1645 (4703).
Digby to Culpeper, 12 August 1645 (4704). SP 106/10 f. 251, September 1645 (R931).
Secondary, outside the dates: Add MS 72438 ff. 9, 10 and 104 (1646).
Controls: Digby to Ormonde, 26 September 1645 and Charles I to Rupert, 25 June 1644 (both printed with their decipherment),
and the two short 1644 passages already in this folder.

Rule: letter groups 1-80 take the table's letter, 81-90 are nulls and are skipped, every other group or clear word ends a run.
Statistic: mean log-probability per letter of the runs under a letter trigram model. Training text: Warburton II, archive.org OCR,
SHA-256 2176527af2d99aeb556cb45a9671c7d4cc81126614993d1de7b90f9b34d18801.
Shuffled keys: 1,000 per text, the 24 letter values dealt at random to the 24 homophone classes, nulls unchanged.
English floor: 5th percentile of 1,000 draws of true English with the same run lengths from Warburton III,
SHA-256 f2439aac87f54cef11910a35500f6e7dba9f0f7f1ec925e9d4816d8bc199da1d.

FITS: above all 1,000 shuffled keys and at or above the English floor.
DOES NOT FIT: below the English floor. INCONCLUSIVE: anything else.
One run, seed fixed in test_key.py. Controls are run together with the texts. If either long control does not come out FITS, the test
is void. Word groups are counted, not tested.

Known before writing this: the letter half of the table is the same as key 118, already in ../keys.py, and this folder and the
Nalson sweep had already recorded that its letters give no English on Trevor, Maurice, f. 9, 4703 and 4704. A negative result
there is expected. R931 had not been tried with key 118 as far as the notes show. The 1644 passages had been read with it.
