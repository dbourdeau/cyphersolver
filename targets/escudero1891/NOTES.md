# Ignacio M. Escudero to Gen. Bernardo Reyes, 1891–92 · Clave Nº 1

Status: **in progress**. The outcome so far is a reading in part of one short telegram (8 words: 3 secure, 4 probable, 1 restored). The key is a partial table, rebuilt from one telegram that has a translation written on it. No blind check was found. Avenues not yet tried are listed under [Remaining gaps](#remaining-gaps) and [Escalation](#escalation); the status stays "in progress" until they are tried.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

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

Thirty-two distinct groups occur in 6053. Thirty get one value. Two are left open (`?`): 27 stands for m in "mayor" and for i in "Ruiz"; 85 gives y in "mayor" and i in "sustituirlo". Each letter keeps one units digit across its homophones: a = 32, 42, 62; e = 33, 43, 63; o = 19, 29, 59; and so on. The exceptions are 27 and the doubtful group 87 in R7 pos 19, where r is expected. 27 is in column 7, and i is in column 5. The values 32 = a, 35 = l and 29 = o had been seen in the pair before; 6053 alone confirms them. No group not seen in 6053 got a value. No value was added after the test. The values suggested by the reading (g, the c of 6047, n = 11, and others) stay outside the table.

`targets/reyes1890` (Reyes's own letterbook, 1890–91) uses the same general shape: two figures, with the units digit fixing the letter. Its alphabet differs: there 15 = a and 13 = o. Clave Nº 1 is a different table.

## Test (one measurement, 18 Dec 2026)

The protocol and scripts were hashed (SHA-256) before 6053 was transcribed. The table was frozen before the measurement (`key_frozen.tsv`, sha256 `a929108de4a7feb81dcd131ca84dd9822ee53030d67fc9b2f0ba021c4b7a35d6`). The hashed protocol, the scripts and their results are in [verification/](verification/README.md). The manifests were kept locally. They were not posted or timestamped before the measurement, so the holdout convention of PR #1014 is not met.

- Coverage before decoding: 6043, 33 of 39 groups; 6047, 25 of 32; together 58 of 71 (81.7%). The two doubtful groups of 6043 (pos 3 = 89, pos 32 = 38) are counted as not covered. The gate was set at 60%.
- Score: mean log-probability per letter under a Spanish 4-gram model, on letters in covered runs of four or more (41 letters, 26 four-grams). The real score was −1.5793. The pass level set before the test was −2.7692.
- W1, 2,000 tables of the same shape (values permuted among the 30 groups that have a value: 10, 19, 20, 21, 22, 23, 25, 28, 29, 32, 33, 35, 36, 37, 38, 39, 42, 43, 49, 59, 62, 63, 65, 78, 80, 87, 88, 89, 90, 97; 27 and 85 stay open; seed 6053): mean −6.390 ± 1.274, best −2.917. The margin was +1.338, rank 1 of 2,001, z 3.78.
- W2, the frozen table on 2,000 texts with group positions shuffled (clear words in place): mean −4.981 ± 0.844, best −2.792. The margin was +1.213, rank 1 of 2,001, z 4.03.
- The criterion was a margin of at least 0.30 over the best of W1 and the best of W2, and the pass level. All were met.
- Replay: `python3 -I targets/escudero1891/verification/replay_measure.py CORPUS OUT_DIR` runs the hashed scripts again. It gives the coverage above and the figures −1.5793, −2.917 and −2.792 (`mesure.json` byte for byte). It needs the 4.76-million-letter Spanish corpus (public-domain books), which is not in the repository; its sha256 is in `verification/lm-es1900/SHA256.txt`. See [verification/README.md](verification/README.md).

The repository check, `docs/_validate.py` on [validation.tsv](validation.tsv), gave reading −1.723 per letter and the verdict **too short**. It used the 58 read tokens of 6043/6047 with frozen values only. `docs/_replay.py` reproduces the reading, with every difference marked ([replay.tsv](replay.tsv)).

## Transcription doubts

"Image" below means the CEHM viewer image, enlarged: each telegram was transcribed twice from full-resolution crops and the passes were reconciled at the image. For 6043 the maintainers' review of PR #2676 also compared all 39 groups with the CEHM image and found them in agreement. "Transcription" means an independent copy: 6047 repeats the text of 6043.

- 25 (6053 R7 pos 15) - read: 25 (i of "sustituirlo"); checked: image, decode; the first figure is almost faded ("2?"), the 5 is clear; 25 = i is fixed by other, clear occurrences in 6053, and the decode gives the translation's i there. Settled.
- 87 (6053 R7 pos 19) - read: 87 (88 possible); checked: image, decode; an 8 with an oblique stroke; the only disagreement between passes A and B; the translation expects r, which 87 (t elsewhere) does not give and 88 (r) would. Not used for any value. Open.
- 89 (6043 pos 3) - read: 89 (84 less likely); checked: image, decode, transcription; a stray stroke crosses the 9; the decode gives q of "que"; 6047 has 89 clear at the same place. Settled for the transcription; the word stays probable.
- 38 (6043 pos 32) - read: 38 (35 ruled out); checked: image, decode, transcription; two closed loops; the decode gives z of "Lorenzo"; 6047 has 38 at the same place. Settled.
- 11 and 14 (6047 R3 pos 3 and pos 6) - read: 11 (or 14) and 14 (or 10); checked: image, decode, transcription; neither reading is in the table, so the decode leaves both open (n and g of "Lorenzo García" expected); 6043 has 20 (n) and 14 (g) at the same places, which supports 14 at pos 6 and does not settle pos 3. Open; not used for any value.

## Prior art

Checked by script on 18 Dec 2026 against the clone at `e4f5a91a07` and the seven later commits on `main` up to `8f319eb79b`. Checked: `catalogue.json`, `research/leads.json`, `targets/*`, `research/*`, the 37 open pull requests, and a search of PRs and issues for "Escudero" and "6047".

- Catalogue 1460 lists the Escudero telegrams "DLI.31.6043.1-6066.1 (Escudero 1891-92)" in its shelfmark range. No target, lead or open PR transcribes or decodes 6043, 6047 or 6053.
- PR #2588 (Feng-Yi (Hamilton) Wang, merged 17 Dec 2026) applied the diaz1886 table to 25 telegrams of 1889–1909. It moved four telegrams in other systems to [research/issue_leads_2026-12-17_diaz1886_altkeys](../../research/issue_leads_2026-12-17_diaz1886_altkeys/README.md): DLI.25.4925.1, 28.5406.1, 34.6603.1 and 34.6727.1, transcribed but not decoded. None of the three telegrams here is among them.
- `research/latam_mexico/cehm_sintraduccion.json` holds the CEHM records of 6043 and 6047. The record of 6047 gives the content (above). The project's notes say the summaries of 6043/6047 were not consulted before the reading. The same record was, however, in a local list of neighbouring cipher records made before the test (05:38 UTC; protocol hashed 05:45 UTC). Exposure cannot be excluded.
- On 6047 itself, Reyes's pencil reply draft on the second image has "… respecto al Gral. …" in clear. This draft was not transcribed.
- No earlier decipherment of these cipher groups was found in the repository. Narváez 2019 and DECODE have **not** been searched for these shelfmarks yet (see Remaining gaps).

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

## Remaining gaps

- Unread groups of 6043 (93 in "sepa", 24 and 45 in "general", 14 in "García") and of 6047 (12, 14, 11, 98, 15) - blocker: no-key-material; DLI.31.6053.1 is the only known plaintext in Clave Nº 1 and none of these groups occurs in it. The holes stay probable or restored words; they are not filled from the CEHM summary. Untried sources of key material are listed below.
- Table Nº 1, groups 27 and 85 (left "?") - blocker: no-key-material; 6053 gives each two values that the units-digit rule cannot both hold (27: m and i; 85: y and i). A second translated Clave Nº 1 telegram would settle them; none was found at CEHM.
- Blind confirmation of the table - blocker: no-key-material; DLI.12.2293.1 could not be tested (coverage 18 of 32 groups, 56.25%, under the 60% gate, and 0 of 18 letters agree with its own translation: another table); DLI.13.2452.1 has no "Clave Nº" heading; 2381 and 2490 are in other tables or have no heading.
- DLI.31.6066.1 (Escudero, 15 January 1892; one cipher run of 9 groups, the name of a cadet, in a telegram otherwise in clear) - blocker: workable; transcribed locally (two passes, 9 of 9 agree) but not added to this folder. On 18 Dec 2026, after this PR was opened, the frozen table was applied mechanically to that transcription, without a protocol hashed beforehand: `35 33 29 20 88 43 85 63 80` gives `l e o n r e ? e s` (8 of 9 groups in the table; 85 is one of the two open groups, y or i). With 85 = y this reads "Leon Reyes". This is an observation, not a measurement. On 24 Dec 2026 Tarruck Wheeler (issue #3567) pointed to the back of the telegram ([image 2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/31/6066/1/DLI.31.6066.1.0002.jpg)): Reyes's pencil draft of the answer has *mi hijo León*, my son León, underlined. We opened the image and it does. So the cadet is Reyes's son León Reyes, and 85 is y in this word. To do: add the transcription and decryption here.
- Reyes's pencil reply drafts (6047 image 2: "... respecto al Gral. ... estimado ..."; 6043 image 1, under the signature) - blocker: not-attempted; very pale, in clear, not transcribed. They could confirm the person asked about (the probable words "Lorenzo García") but give no cipher values.
- Prior decipherments in print and in DECODE (Narváez 2019; DECODE records for DLI.31.6043.1, 6047.1, 6053.1, 6066.1) - blocker: not-attempted; not searched.

## Escalation

- [ ] siblings: CEHM neighbouring records were opened (±3 records around 45 untranslated telegrams of catalogue 1460, 291 records) and the Escudero telegrams of 1890-92 checked (2285, 2293, 2381, 2452, 2490, 6066); DLI.31.6066.1 is decoded only mechanically, outside a protocol, and is not yet in this folder.
- [ ] clear-pages: the clear parts of 6043, 6047 and 6053 are transcribed; Reyes's pencil reply drafts on 6043 and 6047 are not.
- [x] known-keys: the frozen keys of targets/reyes1886 and targets/reyes1890 give no sense on 6043/6047 (recorded in the project's local files); Escudero's Key No. 11 (1895) failed on 4925 and 6727 (Failures, 1); the Clave del Sr. Presidente of targets/diaz1886 is another system (3-4 figure groups).
- [ ] print: Narváez 2019 not searched; DECODE not searched; the repository, open PRs and the CEHM catalogue records were checked (Prior art).
- [ ] key-rebuild: the table was built from 6053 and frozen before the test; values suggested by the reading (g, c, n = 11, ...) were deliberately kept out. No extension has been made since.
- [ ] retry: the unread groups have not been retried, since the table has not been extended.

## How to check

From the repository root:

- `python3 docs/_replay.py escudero1891 --check` applies `key_frozen.tsv` to the two transcriptions.
- `python3 docs/_validate.py escudero1891` runs the statistical check (verdict: too short).
- `decryption_6053.txt` shows the table on its own source: every run gives the translation, except the open 27/85 and the doubtful 87.
- `sha256sum -c SHA256SUMS.txt` checks the files.

## Credit and records

The images are from CEHM-Carso (Centro de Estudios de Historia de México, Fundación Carlos Slim), Fondo DLI, Archivo del General Bernardo Reyes. They are viewable in the CEHM viewer and are not reproduced here. The transcriptions give each shelfmark and image link. Credit to Feng-Yi (Hamilton) Wang for PR #2588: the split of the other-key telegrams and the transcriptions of 4925 and 6727 used in failure 1.

**AI disclosure.** Brice Dudout directed the work. Claude agents (Anthropic) read the images and transcribed the groups. They also built and froze the table, ran the measurement and wrote these files. No hand correction is recorded. The `reading_review` on the 6043/6047 entry of `profile.json` is the maintainers' review of PR #2676 (an AI agent working for the maintainers), copied as given; it is not ours.
