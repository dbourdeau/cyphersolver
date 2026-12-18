# Ignacio M. Escudero to Gen. Bernardo Reyes, 1891–92 · Clave Nº 1

Status: **read in part** (one short telegram, 8 words: 3 secure, 4 probable, 1 restored). The key is a partial table, rebuilt from one telegram that has a translation written on it. No blind check was found.

## Summary

Ignacio M. Escudero wrote to General Bernardo Reyes, governor of Nuevo León, from Mexico City. Three of his telegrams of December 1891 – January 1892 are in the Reyes papers at CEHM-Carso (Fondo DLI). They are part of catalogue 1460, whose shelfmark list includes "DLI.31.6043.1-6066.1 (Escudero 1891-92)". They are not in the Clave del Sr. Presidente of `targets/diaz1886`, so under the one-key rule they get their own folder.

- [DLI.31.6053.1](transcription_6053.txt) (6 January 1892) is headed "Clave Nº 1. Como Gobernador". A clerk wrote its translation in ink after the cipher. Aligning the 84 groups with that translation gives one group per letter in all seven cipher runs. The table in [`key_frozen.tsv`](key_frozen.tsv) comes from this telegram alone ([translation_6053.md](translation_6053.md)). This telegram is not a new reading.
- [DLI.31.6043.1](transcription_6043.txt) (31 December 1891) and [DLI.31.6047.1](transcription_6047.txt) (1 January 1892, "Repito telegrama de ayer en clave nº 1") carry the same text. The archive marks both "sin traducción". The frozen table reads 6043 in part:

> Sírvase informar por esta vía **lo {que} {sepa} respecto al [general] {Lorenzo} {García}.**
>
> Please report by this channel **what you know about [General] Lorenzo García.**

Bold = cipher; {x} probable; [x] restored, not counted. The table, the word classes and the English are in [reading_6043.md](reading_6043.md) and [translation_6043.md](translation_6043.md).

**This content was already known.** The CEHM catalogue record of 6047 (archive no. 137614) summarises it: "Pide informe lo que sepa respecto al General Lorenzo García". The record is in [`research/latam_mexico/cehm_sintraduccion.json`](../../research/latam_mexico/cehm_sintraduccion.json). The decryption agrees with that summary word for word. The new part is the table and the decryption of the cipher groups, not the message.

## Texts and extent

| DLI | Date | Groups | Use | Words | State |
|---|---|---:|---|---|---|
| DLI.31.6053.1 | 6 Jan 1892 | 84 | source of the table (contemporary translation) | — | existing translation |
| DLI.31.6043.1 | 31 Dec 1891 | 39 | tested | 3 secure, 4 probable, 1 restored of 8 | read in part |
| DLI.31.6047.1 | 1 Jan 1892 | 32 + "al", "lo" in clear | tested with 6043 (same text) | agrees with 6043 | read in part |

Rates for 6043: secure words only, 3 of 8 (37.5%). Secure and probable, 7 of 8 (87.5%). The text is 41 letters long (letters in runs of four or more covered groups, the unit of the test).

## The table

Thirty-three distinct groups occur in 6053. Thirty-one get one value. Two are left open (`?`): 27 stands for m in "mayor" and for i in "Ruiz"; 85 gives y in "mayor" and i in "sustituirlo". Each letter keeps one units digit across its homophones: a = 32, 42, 62; e = 33, 43, 63; o = 19, 29, 59; and so on. The exceptions are 27 and the doubtful group 87 in R7 pos 19, where r is expected. 27 is in column 7, and i is in column 5. The values 32 = a, 35 = l and 29 = o had been seen in the pair before; 6053 alone confirms them. No group not seen in 6053 got a value. No value was added after the test. The values suggested by the reading (g, the c of 6047, n = 11, and others) stay outside the table.

`targets/reyes1890` (Reyes's own letterbook, 1890–91) uses the same general shape: two figures, with the units digit fixing the letter. Its alphabet differs: there 15 = a and 13 = o. Clave Nº 1 is a different table.

## Test (one measurement, 18 Dec 2026)

The protocol and scripts were hashed (SHA-256) before 6053 was transcribed. The table was frozen before the measurement (`key_frozen.tsv`, sha256 `a929108de4a7feb81dcd131ca84dd9822ee53030d67fc9b2f0ba021c4b7a35d6`). The manifests are local. They were not posted or timestamped before the measurement, so the holdout convention of PR #1014 is not met.

- Coverage before decoding: 6043, 33 of 39 groups; 6047, 25 of 32; together 58 of 71 (81.7%). The two doubtful groups of 6043 (pos 3 = 89, pos 32 = 38) are counted as not covered. The gate was set at 60%.
- Score: mean log-probability per letter under a Spanish 4-gram model, on letters in covered runs of four or more (41 letters, 26 four-grams). The real score was −1.5793. The pass level set before the test was −2.7692.
- W1, 2,000 tables of the same shape (values permuted among the 31 groups): mean −6.390 ± 1.274, best −2.917. The margin was +1.338, rank 1 of 2,001, z 3.78.
- W2, the frozen table on 2,000 texts with group positions shuffled (clear words in place): mean −4.981 ± 0.844, best −2.792. The margin was +1.213, rank 1 of 2,001, z 4.03.
- The criterion was a margin of at least 0.30 over the best of W1 and the best of W2, and the pass level. All were met.

The repository check, `docs/_validate.py` on [validation.tsv](validation.tsv), gave reading −1.723 per letter and the verdict **too short**. It used the 58 read tokens of 6043/6047 with frozen values only. `docs/_replay.py` reproduces the reading, with every difference marked ([replay.tsv](replay.tsv)).

## Transcription doubts

- 6053 R7 pos 15 (`25`): the first figure is almost faded ("2?"); 25 = i is fixed by other, clear occurrences.
- 6053 R7 pos 19 (`87`): an 8 with an oblique stroke. 87 is read; 88 is possible, and r is expected there. This was the only disagreement between the two passes. It is not used for any value.
- 6043 pos 3 (`89`): a stray stroke crosses the 9; 84 is less likely. It is the q of "que"; 6047 has the same group clear.
- 6043 pos 32 (`38`): two closed loops; 35 is ruled out. It is the z of "Lorenzo".
- 6047 R3 pos 3 (`11`, or 14) and R3 pos 6 (`14`, or 10): neither is in the table.

## Prior art

Checked by script on 18 Dec 2026 against the clone at `e4f5a91a07` and the seven later commits on `main` up to `8f319eb79b`. Checked: `catalogue.json`, `research/leads.json`, `targets/*`, `research/*`, the 37 open pull requests, and a search of PRs and issues for "Escudero" and "6047".

- Catalogue 1460 lists the Escudero telegrams "DLI.31.6043.1-6066.1 (Escudero 1891-92)" in its shelfmark range. No target, lead or open PR transcribes or decodes 6043, 6047 or 6053.
- PR #2588 (Feng-Yi (Hamilton) Wang, merged 17 Dec 2026) applied the diaz1886 table to 25 telegrams of 1889–1909. It moved four telegrams in other systems to [research/issue_leads_2026-12-17_diaz1886_altkeys](../../research/issue_leads_2026-12-17_diaz1886_altkeys/README.md): DLI.25.4925.1, 28.5406.1, 34.6603.1 and 34.6727.1, transcribed but not decoded. None of the three telegrams here is among them.
- `research/latam_mexico/cehm_sintraduccion.json` holds the CEHM records of 6043 and 6047. The record of 6047 gives the content (above). The project's notes say the summaries of 6043/6047 were not consulted before the reading. The same record was, however, in a local list of neighbouring cipher records made before the test (05:38 UTC; protocol hashed 05:45 UTC). Exposure cannot be excluded.
- On 6047 itself, Reyes's pencil reply draft on the second image has "… respecto al Gral. …" in clear. This draft was not transcribed.
- No earlier decipherment of these cipher groups was found. Narváez 2019 and DECODE were not searched for these shelfmarks.

## Failures, each measured once (18 Dec 2026)

1. **Key No. 11 on 4925 and 6727.** Escudero's 1895 key sheet "Número 11" (DLI.24.4648.2, a 6 × 10 grid) was read from the CEHM images, frozen, and applied as a direct table to Wang's transcriptions of DLI.25.4925.1 and DLI.34.6727.1 (PR #2588, not checked against the scans).
   - 4925: −7.789 against controls −7.766 ± 0.708 (best −5.625; rank 1,029 of 2,001).
   - 6727: −6.891 against best −5.526 (rank 99 of 2,001, z 1.7).
   - Both failed. On the back of 4925 a note, read with some doubt, says it could not be translated for lack of the key and was asked to be repeated with "la nº 11 del Gral. Reyes". So 4925 was not in No. 11. On 6727, "Núm. 11" is the message number, not a key. Both telegrams are spent for No. 11. The repetition of 4925 was not found among the neighbouring CEHM records 117103–117183. Garvía (targets/limantour1909) had described the 1895 sheet without seeing it.
2. **Language-only solver on the pair 6043/6047**, before the translated telegram was used. Alignment of the pair: 17 identical groups. Eleven differing pairs all keep the units digit (p = 0.0005 against 2,000 shuffled 6047). The solver output beat the shuffled-stream controls only by −0.50 (best control −1.954, rank 239 of 2,001), so the test failed. Thirty-nine letters for 15 free classes are too few. Its output is not a reading.
3. **DLI.12.2293.1 as a blind check.** The number in its key heading is uncertain: the first reader read "9" (probable), a second blind reader "1" (medium confidence). Coverage by the frozen table was 18 of 32 groups (56.25%), under the 60% gate, so the check stopped. In a later training-only gate, 0 of 18 covered letters agree with 2293's own translation (threshold 70%). So 2293 is not in Clave Nº 1. Its translated text uses another table (78 = a, 28 = i, 32 and 42 = r). The frozen table was not changed.

No other blind check was available. DLI.13.2452.1 has no key heading. DLI.12.2381.1 and 13.2490.1 have translations but no "Clave Nº 1" heading, and 2490 uses another table (l = 82/92, a = 71). No other Escudero cipher of 1890–92 without a translation turned up at CEHM besides 2285, 6043, 6047 and 6066. DLI.12.2285.1 is headed "Clave nº 2".

## Limits

- 6053 had one reader, who made two passes. There was no second blind reader of the reading.
- The pair 6043/6047 had been looked at and measured before this test (failure 2). Its structure (units digit = column; 32 = a, 35 = l, 29 = o) was known. 6053 had been seen at low resolution and its CEHM summary read before it was transcribed.
- The reading covers 41 letters. It is read in part, not read.
- No blind check was obtained (2452 has no key heading, 2293 is in another key, and no further candidates were found).
- The protocols were hashed before the measurement, but the manifests stayed local. The PR #1014 convention (freeze manifest posted before measuring) is not met.
- The content of 6043 is already in the CEHM summary of 6047.

## How to check

From the repository root:

- `python3 docs/_replay.py escudero1891 --check` applies `key_frozen.tsv` to the two transcriptions.
- `python3 docs/_validate.py escudero1891` runs the statistical check (verdict: too short).
- `decryption_6053.txt` shows the table on its own source: every run gives the translation, except the open 27/85 and the doubtful 87.
- `sha256sum -c SHA256SUMS.txt` checks the files.

## Credit and records

The images are from CEHM-Carso (Centro de Estudios de Historia de México, Fundación Carlos Slim), Fondo DLI, Archivo del General Bernardo Reyes. They are viewable in the CEHM viewer and are not reproduced here. The transcriptions give each shelfmark and image link. Credit to Feng-Yi (Hamilton) Wang for PR #2588: the split of the other-key telegrams and the transcriptions of 4925 and 6727 used in failure 1.

**AI disclosure.** Brice Dudout directed the work. Claude agents (Anthropic) read the images and transcribed the groups. They also built and froze the table, ran the measurement and wrote these files. No hand correction is recorded. No reading review has been made yet.
