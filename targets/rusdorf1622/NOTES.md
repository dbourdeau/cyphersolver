# rusdorf1622: three letters of May-July 1622, probably by Johann Joachim von Rusdorf (BSB Clm 10421, scans 73-77)

Status: decoded, not read. Counted with sure words only and every code as a hole, 21 of 133 cipher words are read (15.8%). With probable words added it is 65 of 133 (48.9%). Only if the 59 codes are left out does the share reach 65 of 74 spelled words (87.8%: 21 sure, 44 probable, 9 open). No human has read the manuscript.

Prepared with Claude agents, for Brice Dudout (22 Dec 2026). The working files are in French; this page is the English account.

## Documents

Munich, Bayerische Staatsbibliothek, Clm 10421 (Collectio Camerariana), digitised microfilm [bsb00116469](https://www.digitale-sammlungen.de/en/view/bsb00116469?page=73), Public Domain Mark 1.0. No image is in this folder. The BSB describes the volume as letters of Rusdorf, vol. III, 1620-1626, mostly autograph drafts, the rest copies.

| id | scans | date on the leaf | recipient |
|---|---|---|---|
| L1 | 73-74 (f. 36) | 26 June / 6 July 1622 | "Al cancelliere de Heidelberg" |
| L2 | 75-76 (f. 37) | 5/15 June 1622 | not named |
| L3 | 77 (f. 38) | 8/18 May 1622 | not named |

- **Author: probably Rusdorf**, from the volume and from what is known of his stay in Vienna. The leaves carry no signature. "rusdorf" is spelled in cipher on scan 75 and spoken of in the third person, which is a point against.
- **Place: not established.** None is written on the leaves; Vienna is likely.
- **Recipient: established for L1 only.**

The letters are in Italian, with a German passage and some Latin words. Clear text is mixed with numbers.

## The cipher

- Numbers up to 77 stand for single letters; up to three numbers are known for one letter (for example 13, 19, 22 = e).
- Larger numbers stand for words, names and titles. There are 59 of them on scans 73-77.

`key.tsv` holds 40 letter numbers and 29 codes. All come from the interlinear glosses of the time on another letter in the same volume, scans 497-503 (French, "Madame", 31 July / 10 August 1623).

## Order of the work (all 22 Dec 2026)

1. **First transcription** of scans 73-77 from 800 px copies, with no key (`A-v73-77/`).
2. **Glossed pairs** of scans 497-503 re-read at full size (`B-mesure-cle/paires-relues.tsv`; `A-v498-501/paires.tsv` is the earlier pass).
3. **Key measured on the glosses** (`B-mesure-cle/PREREG.md`). Two thirds of the spelled words taught the key; the rest tested it: 25 of 25 covered letters right (30 positions), best of 5,000 shuffled keys 0.40. The operator had already seen all the pairs, so this shows that the glosses are consistent with each other. It is not a blind prediction.
4. **Key frozen** with all the glossed words (`cle-etendue.json`), before the transcription of scans 73-77 was opened for decoding.
5. **Second transcription**, blind, from full-size images (1251 px wide; `A-v73-77-HD/`). The two agree on 385 of 440 positions (87.5%).
6. **Two tests, both failed** (`C-lecture/PREREG-C.md`, `resultat-tests.json`):
   - **T1, is 15 = a?** The model ranks *a* first by a wide margin (12.9), but the same procedure finds only 13 of 24 known letters again (0.54; 0.80 was required). So 15 stays out of the key, and every word containing it is at most probable.
   - **T2, is the text Italian?** The real key scores above all 5,000 shuffled keys, but z = 4.45 and 5 was required. As a side result, French gives 4.53 and Latin 5.35, so this test does not single out Italian.
7. **Two text readers** (AI agents, different models) worked separately from the key output alone, without the clear text, shelfmark, date or language. A word is *sure* when both give it, both transcriptions agree and every letter is in the key; *probable* when both give it but one of these conditions fails; otherwise *open*.
8. **Codes** (`C-lecture/CODES-ET-ANTERIORITE.md`): from the glosses of this volume, 6 of the 59 are probable, 53 open, none sure.
9. **Third reading of the disputed numbers**, blind (`D-departage/`). It was decided after the first count was known; its rule was hashed before the third reader was called.

| | sure | probable | open | strict, sure only | strict, sure + probable | codes left out |
|---|---|---|---|---|---|---|
| before the third reading | 18 | 46 | 11 | 18/134 = 13.4% | 64/134 = 47.8% | 64/75 = 85.3% |
| after | 21 | 44 | 9 | **21/133 = 15.8%** | 65/133 = 48.9% | 65/74 = 87.8% |

By letter positions: 256 sure, 67 probable, 52 open of 375 before; 277, 58, 38 of 373 after. `counts.tsv` gives the figures for each letter.

The hashes were made on one machine, with no outside timestamp.

## What can be said

Nothing here is a continuous reading. Several clear passages can be followed without the cipher:

- L1: delayed letters, "the great defeat of Duke Christian" and the joy it caused at court, the Hungarian diet.
- L2: the negotiation of the Danish ambassador, who left Vienna in June; Cossacks marching through Bohemia towards the Palatinate; a rising of peasants in Moravia.
- L3: asks whether the roads are free again after "the victory" won by 1684 on his "miraculous return"; the writer hopes for a promotion.

Words spelled in cipher include *netersol* (Nethersole), *edinburg / edinbourg* (from the context Ödenburg, now Sopron, seat of the diet), *budiani*, *bosch* and *rusdorf*. The identifications of persons and places are separate from the count.

## The camerarius1621 code: a lead, transfer refused

The code list of [camerarius1621](../camerarius1621/NOTES.md) looks related. Four codes have a gloss in both sources: 1503, 1686 and 1684 agree in sense, 1683 does not ("Conseil ..." here, "König in Dennemarck" there). That is 3 of 4, under the 0.80 fixed beforehand, so **no value was taken from it**. The gloss of 1684 here is struck out and was re-read knowing the expected value. Values it would suggest (1160, 2117, 1928, 108) are listed as hypotheses in `CODES-ET-ANTERIORITE.md` and are not in the key.

## Prior work

**No earlier publication found.**

Searched (by OCR, so a miss does not prove absence):
- Rusdorf, *Consilia et negotia politica*, ed. Loen, 1725 ([bsb11056958](https://www.digitale-sammlungen.de/de/view/bsb11056958));
- Cuhn, *Mémoires et négociations secrètes de Mr. de Rusdorf*, 1789, vol. I ([bsb10717032](https://www.digitale-sammlungen.de/de/view/bsb10717032)) and vol. II ([bsb10717033](https://www.digitale-sammlungen.de/de/view/bsb10717033));
- the pamphlet *Nachtrab Anhaltischer Cantzley*, 1624 ([bsb10514675](https://www.digitale-sammlungen.de/de/view/bsb10514675?page=33), second copy [bsb11395346](https://www.digitale-sammlungen.de/de/view/bsb11395346)). Loen says that letters of Rusdorf from Vienna to the Palatine chancellor had been printed in a pamphlet. This one prints two, dated 12/22 and 19/29 September 1621 (scans 33-45), and says they were partly in cipher and deciphered in the Heidelberg chancery. **They are letters of 1621, not these.**
- DECODE, by keyword (10421, Rusdorf, Rustorf, Camerarius), Tomokiyo's list, and `catalogue.json`, `research/leads.json` and the targets here: no entry for Clm 10421. The volume is only named in passing in the vetting of lead 3980 (Clm 10420).

Not opened: VD17; Tübingen Fo XII a 413 (no answer from the server; perhaps the "Bericht" on 1621 cited by Kröger 1876); Halle. The 1727 issue of Loen was not searched. Prior publication of the glossed letter of scans 497-503 was not searched.

## Transcription doubts

- the 1 with a hook looks like a 2 (15/25, 13/23) - read: as in `A-v73-77-HD/transcription-B.txt`; checked: image, two blind transcriptions and a third reading of the disputed places
- numbers still followed by `?` in `decryption.txt` - read: the second transcription or the adjudicated value; checked: image; the three readings do not settle them

## Remaining gaps

- 53 codes with no value and 6 only probable - blocker: open-codes. More glossed letters of this volume (scans 111, 121-122, 169, 299, 493 and others) have not been transcribed.
- 9 open and 44 probable spelled words - blocker: workable. Most probable words wait on 15 = a, which failed its test.
- clear text of scan 77 and a few line ends not fully transcribed - blocker: workable.
- no human reader - blocker: not-attempted.

## Files

| file | content |
|---|---|
| `key.tsv`, `decryption.txt`, `counts.tsv` | key, unedited key output, counts; rebuilt by `tools/export.py` (`--check` compares) |
| `A-v73-77/`, `A-v73-77-HD/` | the two transcriptions and their comparison |
| `A-v498-501/`, `A-v497-503-HD/` | first pass on the glosses; hashes of the images used |
| `B-mesure-cle/` | glossed pairs, protocol, frozen key, measure |
| `C-lecture/` | protocol, T1 and T2, the two text readers, codes |
| `D-departage/` | protocol, third reading, final count |

The scripts are kept as hashed, so five of them still carry the folder path of the machine they ran on. `tools/export.py` replaces it when it reruns the rule of step 9. `C-lecture/tests.py` needs five Project Gutenberg texts that are not included. `C-lecture/test-10424.*` is a side test on another volume (Clm 10424), without result. Listed in the hash files but not included: the images, and an OCR extract of Cuhn II that concerns `rusdorff1625`.

## Credits

- The glosses of scans 497-503 are the work of an unknown hand of the time; the key comes from them.
- camerarius1621 (WAINUT) was used as a lead and as a check; no value was taken.
