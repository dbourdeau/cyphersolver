# Ludwig Camerarius to Axel Oxenstierna, The Hague, February-August 1625: the number-spelled words in fifteen unglossed copies (Uppsala UB E 379 G), read with the copyist's own table

Status: in progress. Not written up (site items and the reading review are the maintainers'). Read in part with a known key: 157 of 321 number runs spell their reading exactly (0.489); 282 (0.879) have some reading, but 100 of those still carry `?` or `#` holes, so 0.879 is not the extent read; by `docs/_replay.py` (the repository's measure) 212 of 321 words are exact or marked (66%) and 109 are unread. That is below the 80% open-avenues tier, so the target stays in progress; 39 runs not read.
Key state: the nineteenth-century table on DECODE R5037 f. 1r, transcribed by us, frozen and applied unchanged; nothing added or corrected.

## What did not go to plan (read first)
- **These are copies, not originals.** Uppsala UB E 379 G (DECODE R5037-R5136, catalogue 332, set aside 22 Sept 2026) turns out to be a nineteenth-century compiler's working file: copies of Camerarius's letters to Oxenstierna of 1625-1627 in one hand (each headed "L. Camerar. t. A. Oxenstj., Haag ..."), the compiler's own key tables (R5037, R5038), a worksheet (R5039) and a list of cover names (R5040). In 53 of the 72 copies a later hand writes the meaning over the number runs and cover names; the 15 copies here carry no such gloss. The originals (Riksarkivet, Oxenstierna collection) were not seen.
- **Only part of each copy.** Each letter is clear Latin with cover names in clear (Cyprus, Ptolomaeus, Menelaus ...) and single words spelled in numbers. Only the number runs and the clear words around them are transcribed; the clear Latin of the letters is not.
- **Copying slips.** Many runs have one number that gives a neighbouring letter (81 for 80, 53 for 51, 67 for 68). Over the read runs these slips are scattered (no number shows a second value more than twice), so they are taken as slips of the copy, not as a different key; each is listed in `runs.tsv` (note column) and marked in the reading.
- **Not every page could be fetched.** DECODE lists image names for the first pages of each record; for later pages of the long records (R5050 pp. 7-9, R5052-R5062 several, R5062 pp. 11-18) it returned an error page. Runs on those pages are not here.
- **The test is a consistency check, not held out.** The table and the glosses on the other copies are very probably the same compiler's work.

## Documents
Uppsala University Library, E 379 G; DECODE records (all "CR_E379G_nn", holder Uppsala University Library Carolina Rediviva, dated 1625-30 by DECODE; "Inline Plaintext: No" for these fifteen).

| record | letter (from the copy's heading and date line) | runs | strict | with a reading |
|---|---|---|---|---|
| R5048 | The Hague, February 1625 | 10 | 5 | 9 |
| R5050 | March 1625 (two letters, one of 5 March n.st.) | 8 | 4 | 8 |
| R5052 | 17/27 March 1625 | 25 | 8 | 22 |
| R5053 | 18/28 March 1625 (with a glossed extract "Ex Fabii litteris 6 Martii", not counted) | 38 | 19 | 34 |
| R5055 | 4 April 1625 n.st. | 26 | 16 | 22 |
| R5056 | 11 April 1625 | 26 | 6 | 16 |
| R5057 | 8/18 April 1625 | 28 | 14 | 27 |
| R5058 | 10/20 April 1625, and the opening of 15/25 April | 16 | 6 | 16 |
| R5059 | 15/25 April 1625 | 19 | 11 | 18 |
| R5060 | 2 May 1625 n.st. | 26 | 14 | 23 |
| R5061 | 9 May 1625 n.st. | 9 | 3 | 6 |
| R5062 | 6/16 and 18/28 May 1625 | 35 | 21 | 32 |
| R5068 | 17/27 June 1625 | 35 | 18 | 32 |
| R5069 | 1/11 July 1625 | 13 | 9 | 12 |
| R5085 | 19/29 August 1625 | 7 | 3 | 5 |
| total | | 321 | 157 | 282 |

Four more unglossed records hold no runs on the pages fetched: R5063 (19/29 May 1625), R5088 (8/18 September 1625, signed "Josephus"), and R5123, R5124, which are not to Oxenstierna but to Gustav II Adolf (16/26 August 1626, received at the camp near Mewe) and to Johan Adler Salvius (25 August/4 September and 1/11 September 1626); R5123 says the more secret matters cannot safely be written "sine notis et numeris".

## Cipher and key
- System: Latin clear text; cover names in clear; single words spelled in numbers 1-120. Each of 18 consonants (b c d f g h k l m n p q r s t v x z) has four numbers (rows 1-18, 60-43, 61-78, 120-103); each of the vowels a e i o u y has eight (rows 19-24, 30-25, 31-36, 42-37, 79-84, 90-85, 91-96, 102-97, alternately forwards and backwards). No code groups occur in these runs. Endings may follow in clear ("13que" = uterque).
- Key: `key.tsv`, the table headed "Chiffer för Camerarii brefvexling m. A. Oxenstj. 1623 o.ff." on R5037 f. 1r, in the compiler's nineteenth-century Swedish hand (the same sheet holds his table for Rusdorff's letter to Frederick V of 1625; R5038 holds his tables for the Rutgers and Rusdorff correspondence). Transcribed from the image before any bare run was decoded.
- Cover names: R5040, "Ludvig Camerarii Ziffer mit dem Reichs-Cantzler in Schweden", copied from "Mannheimska Saml. i Hof-Bibl. i München No 382"; e.g. Josephus or Mansuetus = Camerarius, Varro or Gellius = Rutgers, Gedeon = King of Sweden, Ulysses = King of Denmark, Menelaus = King of England, Ptolomaeus = King of France, Cyprus/Sicilia = England, Tuscia = Denmark. Not used to decode anything here.

## How it was read
1. DECODE metadata for R5037-R5136 read in Andrew Beling's DECODE reader session: 19 copies have "Inline Plaintext: No".
2. Images of those copies and of three glossed ones fetched (first pages only, see above).
3. Plan, key and scripts frozen (`verification/PLAN.md`, `verification/FREEZE.sha256`, DigiCert RFC 3161 token `verification/FREEZE_digicert.tsr`, 14 Dec 2026 06:06:48 GMT).
4. Consistency test (`verification/decode_runs.py test verification/runs_glossed.tsv`): 32 glossed runs (R5039 worksheet p. 1, R5043, R5049), table against the glosses: 200 of 229 letters (0.873); 1,000 shuffled keys max 0.314, p99 0.253, median 0.197; pass mark 0.85 and above all. **Pass.** Deviation from the frozen plan: `verification/PLAN.md` named R5043, R5049 and R5054 as the glossed test copies; R5054 is not used and R5039 (the compiler's own worksheet) is not in the plan, and 26 of the 32 test runs come from R5039, 4 from R5043 and 2 from R5049. The test input `verification/runs_glossed.tsv` was not part of the frozen set (`FREEZE.sha256`). The R5039 worksheet carries most of the misses (its own copying slips), so the pooled 0.873 is mostly the worksheet; the clean evidence is R5043 and R5049, which agree 54 of 56 (96%). It is a consistency check, not a held-out test.
5. Runs transcribed: R5048, R5050, R5052, R5053 by us and blind by a second agent (533 of 568 numbers agree, `verification/blind_compare.txt`; six differences settled on enlarged crops, numbers we had left unread taken from the second transcription and said so, the rest kept as ? digits); the other eleven records once, by two further agents.
6. Every run decoded unchanged (`decryption_R*.txt`, `replay.py`) and read in its Latin context (`reading_R*.md`, `runs.tsv`).

## Counts
`python3 replay.py` recounts from `runs.tsv`: strict = the decode spells the reading (u/v, i/j/y folded); "with a reading" adds runs read with a marked slip or with letters lost at a cut edge. `python3 docs/_replay.py camerarius1625`: words 321, exact 153 (the four ending runs such as uter[que] fall outside "exact"), every difference marked.

## What the runs say (examples; the reading files have every run)
The enciphered words are the names and sensitive terms of Camerarius's reports from The Hague in the spring of 1625: Bellin (Belinius) and his return from France; Sir Robert Anstruther, English envoy to Denmark (Anstruterus); Sir James Spens (Spensius); Tilly (Tillium, Tillius) and his threat to Saxony; the conventus, the congress of the Protestant powers planned at The Hague (Hagae) and the foedus, the common alliance; Breda besieged; Silesia, Moravia, Vienna and Styria named for armies against the Emperor (Severus); the Cossacks; Albert Joachimi, the Dutch envoy to England; Vosbergen; Buckingham as Lord Admiral; Landgrave Maurice of Hesse; the Duke of Weimar (Vinariensis). E.g. R5053: "Asserit firmissime, Ulyssem {syncere} {agere} omnia et causam properatam {conscriptionis} {militum} unam veramque fuisse, tum ut {Tillium} cohiberet, tum ut Ordines vicinae {Saxoniae} ad officium cogeret" (he asserts that the King of Denmark is acting sincerely, and that the only true reason for the hasty levy of soldiers was to hold Tilly in check and to bring the neighbouring estates of Saxony to their duty).

## Who read this before
- The nineteenth-century compiler of E 379 G (not named on the sheets; Swedish hand) rebuilt the table and glossed the runs of 53 copies; he left these 15 unglossed. When and by whom: not established.
- Oxenstierna's chancery presumably read the originals in 1625; whether the originals carry decipherments is not known (originals not seen).
- DECODE (records R5037-R5136; contributors not named on the records) holds the images and the metadata ("Inline Plaintext: No" for these copies).
- This repository: catalogue 332 (Daniel Bourdeau, 22 Sept 2026) listed E 379 G and set it aside pending the images; no target, pull request or issue names these records (checked 14 Dec 2026, upstream main 7cefc444e and the open pull requests). targets/camerarius1630 (Camerarius to Gustav II Adolf, 1626-1630) uses a different system; targets/rusdorff1625 is Rusdorff's 1625 cipher, whose table is on the same R5037 sheet (not compared here).
- Print: no edition of Camerarius's letters to Oxenstierna was found (the Riksarkivet Oxenstierna editions cover Rutgers, Spens, Marinus, Salvius and others, not Camerarius). F. H. Schubert, *Ludwig Camerarius 1573-1651* (1955), which uses this correspondence, was not checked.

## Transcription doubts
- Runs at the cut left edge of single-page photographs and in the gutter of spreads lose their first or last numbers: marked ? in the numbers and [ ] in the reading (e.g. R5048 run 02, R5052 runs 01, 09, 10, 24).
- Differences between the two transcriptions of R5048-R5053 that were not settled on the image keep a ? digit (e.g. R5050 run 04 7?, R5052 run 03 5?, R5053 runs 09, 11, 26); the note gives both readings.
- R5056 p. 3 and parts of R5058 p. 5, R5062 p. 6 and R5068 p. 1 are out of focus; most of the not-read runs are there.
- The eleven records R5055-R5085 have one transcription only (helper agents); their doubtful digits are marked ? and listed in the note column.

## Remaining gaps
- 39 runs not read and 125 read only with a marked slip or gap (needs-physical-access for the originals, which would settle copying slips; workable for a second transcription of R5055-R5085).
- Later pages of R5050, R5052-R5062 and others not fetched from DECODE (workable: another route to the image files, or the originals).
- Clear Latin of the letters not transcribed; English is given for the enciphered words only (workable).
- Prior art: Schubert (1955) not checked; originals not seen (workable / needs-physical-access).

## Escalation
- Siblings: the 53 glossed copies of the same file (R5041-R5136) give the compiler's own readings; checking them against this table would measure the slip rate of the copies.
- Originals: Riksarkivet, Oxenstiernska samlingen, Camerarius's letters to Oxenstierna (volume not identified here); if digitised, they settle every slip.
- Print: Schubert 1955; any AOSB volume that prints Camerarius.

## Sources and credits
- Images and metadata: DECODE (de-crypt.org), records 5037-5136, Uppsala University Library E 379 G; images not included.
- Key, cover names and glosses: the anonymous nineteenth-century compiler of E 379 G (R5037, R5040, glossed copies).
- Catalogue 332: Daniel Bourdeau (22 Sept 2026).
- Work: Andrew Beling (ajbeling), with AI agents: three transcribing agents and the reading session, 14 Dec 2026. No person has checked the transcriptions or the readings.
