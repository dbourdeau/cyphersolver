# Hamel Bruyninx to Johan de Witt, Vienna, 14 February 1672, and two letters in the same cipher (Nationaal Archief 3.01.17 and 3.01.18)

**Status: read in part.** Key taken from words deciphered at the time in other letters of the same volume, frozen, and tested once on a held-out page: 65 of 77 (0.844); the best of 200 shuffled alphabets gives 0.351. In the letter of 14 February 14 of 26 cipher words are sure, 6 probable, 6 holes. The images we have are 900 pixels wide for two pages, too small for certainty on every figure. No person has checked the numbers or the reading.

**Not checked: whether a clear copy exists.** No decipherment is visible on the views we opened: inv. 1611 views 0024-0030 (the letter, its neighbours and the next letters of 11 and 21 February); inv. 2036 views 0004-0007 (view 0004 ends another letter of Van Haren of the same day, to the States General, in clear: the register copy of that letter was not looked for); inv. 208 views 0021, 0026, 0027. A clear copy could be elsewhere in these volumes, in the registers of the States General or in print. We do not say that there is none.

## Documents

| | where | what |
|---|---|---|
| 1 | Nationaal Archief, The Hague, 3.01.17 (Johan de Witt), inv. 1611, views 0026-0027 | Hamel Bruyninx, Vienna, 14 February 1672, signed; cipher on the right page of 0026 and at the head of 0027 |
| 2 | 3.01.17, inv. 2036, view 0005 (end on 0006) | Willem van Haren, Stockholm, 6/16 January 1672, signed; seven code words and three runs of letters |
| 3 | 3.01.18 (Gaspar Fagel), inv. 208, views 0021 and 0026 | Rumpf, Paris, 25 November 1672; one run in the letter, one in an extract in French |
| key | 3.01.17, inv. 1611, views 0028-0029, 0074-0076, 0078 | letters of Bruyninx, February and May 1672, with the decipherment written over the numbers at the time |
| test | 3.01.17, inv. 1611, view 0092 | the same, held out |

## How the cipher works

- **The first number of a passage, 1 to 24, is a setting.** It names a letter of the 24-letter alphabet (i = j, u = v; 1 = a ... 24 = z).
- **The numbers 28 to 99 are letters, in blocks of three.** 28-30 is the setting letter itself, 31-33 the next letter, and so on round the alphabet. So every letter has three numbers, and they change with the setting.
- The setting holds until another number from 1 to 24 comes. Words are often closed with "./.".
- **Numbers above 99 are words**, in alphabetical order (719 alliantie, 741 Baron, 1154 trouppes, 1166 van).

| cipher | 4 | 28 | 31 | 94 | 31 | 70 | 97 | 40 |
|---|---|---|---|---|---|---|---|---|
| | d is the setting | d | e | b | e | s | c | h |

It is the principle of [crommon1672](../crommon1672/NOTES.md) (Andrew Beling), where the setting is a capital letter and the numbers run singly from 25. The table here is a different one: Beling's rule applied to these passages gives no words. It is not the cipher of [heemskerck1675](../heemskerck1675/NOTES.md), which Bruyninx used in 1675.

## The test

The [protocol](verification/protocol_fr.md) and its [addendum](verification/protocol_addendum_fr.md), in French, were written and hashed before view 0092 was opened. One AI reader copied the numbers of view 0092, another the glosses; the units were paired by order only, and units with an unreadable gloss were left out. The measure was run once.

| | correct |
|---|---|
| frozen key | 65 of 77 (0.844) |
| 200 shuffled alphabets | mean 0.214, best 0.351 |
| letters only, code words left out | 60 of 69 (0.870); best shuffled 0.319 |

The bar was 0.80 and 0.30 above the best shuffled key. It was met.

**Limits of the test.** The glosses stand on the same page as the numbers, so the reader of the numbers could see them; that reader had no key. The letter of 14 February had been seen, and its first words worked out, before the rule was frozen. The hashes were made on our machine only.

## The Stockholm and Paris letters

The key was not made from these letters. On Van Haren's letter the setting 9 gives *geassisteert van Seno Bielke* letter for letter, and the letter O as setting gives *Curk*. The sign before the third run looks like a capital M, which gives nothing; of the 24 settings only l gives a name, *guldestern*. Sten Bielke, Gyldenstierna and Kurck are names of Swedish noble houses; which councillors are meant was not looked up. The printed Secrete Resolutien of Holland write "Steno Bielke".

In Rumpf's letter the setting was also found by trying all 24: m gives *fransnhe hof*, for *Fransche hof*. The run in the French extract (view 0021) is too small to read.

## What the letter says

France attacked the Republic in the spring of 1672. In February Bruyninx tells De Witt that guarding the Rhine matters as much to the Republic as guarding the Spanish Netherlands, that an alliance with the Empire is needed, and that one prince, code 222, should be assured against a sudden attack; his mind can be sounded through the Baron van Schonborn, then in Vienna. The glosses of 222 begin with "Chur"; the second word could not be read. Rumpf's letter calls Schonborn the envoy of the Elector of Mainz, so 222 is perhaps that Elector. This is our guess and is not used in the counts.

## Who read it before

- **Period:** the glosses on the other letters of inv. 1611 show that De Witt's office could read this cipher.
- **This repository** (origin/main e90beef2, 23 Dec 2026): nothing on Bruyninx 1672, inv. 1611 or inv. 2036 in catalogue, leads, targets, pull requests or issues. `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`: no line for 3.01.17 with these inventory numbers. Rumpf: PR #3322 and issue #3244 are letters from Stockholm, 1674-1675, in another volume.
- **DECODE**, public list, 23 Dec 2026: "Bruyninx" gives only R2802 (1721); "Bruynincx", "Haren" and "Meerman" nothing; "Rumpf" only keys of 1574 and 1743. A search by "3.01.17" and "3.01.18" returns records that do not match, so it settles nothing.
- **Print,** searched in the machine-read text on archive.org for the envoy's name, Schonborn and Van Haren: Krämer, *De Nederlandsch-Spaansche diplomatie* (1892), names Bruyninx twice, not this letter; *Archives de la maison d'Orange-Nassau*, 2nd series, vol. V; *Brieven van Johan de Witt* (1919, a selection); Mignet, *Négociations*, vol. III: not found.
- **Not searched:** Mignet vol. IV, which covers 1672 (the site was out of service); the *Brieven aan Johan de Witt* edited by Fruin and Japikse, the most likely place for a clear text; Wicquefort; Cryptiana; HCPortal.

## Gaps

- **Codes 213, 222, 432, 435, 437, 852, 1148:** no gloss, or a gloss we could not read.
- **Figures:** view 0026 lines 7, 8, 12, 25 and 27 and view 0027 lines 5-7 need a larger image.
- **View 0021 of inv. 208:** needs a larger image.

## Provenance and licence

Images: Nationaal Archief, The Hague, not included. Transcription, key, reading and notes: Brice Dudout, with AI agents (Claude Opus), 23 December 2026. Files: [key.tsv](key.tsv), [transcription.txt](transcription.txt), [words.tsv](words.tsv), [decryption.txt](decryption.txt) and [COUNTS.json](COUNTS.json) (from scripts/decode.py), [reading_nl.md](reading_nl.md), [translation_en.md](translation_en.md), [verification/](verification/).
