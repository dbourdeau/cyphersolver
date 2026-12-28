# Hamel Bruyninx to Johan de Witt, Vienna, 14 February 1672, and three letters in the same cipher (Nationaal Archief 3.01.17 and 3.01.18)

Status: in progress (25 December 2026: 125 of 176 cipher words are sure, 71.0%, and two gaps can still be worked on).

**Letter 1 read (25 of 26 cipher words sure; short-text floor); letter 2 decoded, not read (7 of 14); letter 3 has four cipher words, all sure; letter 4, added on 25 December 2026 (issue #3865), read in part (89 of 132).** Letters 1 and 2 were completed with issue #3863. Key taken from words deciphered at the time in other letters of the same volume, frozen, and tested once on a held-out page: 65 of 77 (0.844); the best of 200 shuffled alphabets gives 0.351. The numbers were then copied again by a new reader from larger images ([second copy](verification/second_copy/NOTE.md)). A letter of October 1672 with its decipherment, found afterwards, agrees with the key and gives one more word ([below](#a-second-volume-with-the-same-key-inv-274)). No person has checked the numbers or the reading.

| | sure | probable | holes |
|---|---|---|---|
| 1. Bruyninx, 26 words | 25 (18 before issue #3863; first copy: 14) | 0 | 1 |
| 2. Van Haren, 14 words | 7 (5 before issue #3863; first copy: 4) | 2 | 5 |
| 3. Rumpf, November, 4 words | 4 (0 of 3) | 0 (2) | 0 (1) |
| 4. Rumpf, April, 132 words | 89 | 12 | 31 |

A word is sure when every figure is clear in the second copy and the frozen rule gives it letter for letter, or when its code was glossed at the time.

**Not checked: whether a clear copy exists.** No decipherment is visible on the views we opened: inv. 1611 views 0024-0030 (the letter, its neighbours and the next letters of 11 and 21 February); inv. 2036 views 0004-0007 (view 0004 ends another letter of Van Haren of the same day, to the States General, in clear: the register copy of that letter was not looked for); inv. 208 views 0021, 0026, 0027. A clear copy could be elsewhere in these volumes, in the registers of the States General or in print. We do not say that there is none.

## Documents

| | where | what |
|---|---|---|
| 1 | Nationaal Archief, The Hague, 3.01.17 (Johan de Witt), inv. 1611, views 0026-0027 | Hamel Bruyninx, Vienna, 14 February 1672, signed; cipher on the right page of 0026 and at the head of 0027 |
| 2 | 3.01.17, inv. 2036, view 0005 (end on 0006) | Willem van Haren, Stockholm, 6/16 January 1672, signed; seven code words and three runs of letters |
| 3 | 3.01.18 (Gaspar Fagel), inv. 208, views 0021 and 0026 | Rumpf, Paris, 25 November 1672; one run in the letter, one in an extract in French |
| 4 | 3.01.17, inv. 1861, scans 0011R-0012R | Rumpf, Paris, 29 April 1672, to De Witt, headed "Duplicata"; clear and cipher mixed throughout |
| key | 3.01.17, inv. 1611, views 0028-0029, 0074-0076, 0078 | letters of Bruyninx, February and May 1672, with the decipherment written over the numbers at the time |
| test | 3.01.17, inv. 1611, view 0092 | the same, held out |
| check | 3.01.18 (Gaspar Fagel), inv. 274, views 0019-0020 | Hamel Bruyninx, Vienna, 27 October 1672, signed, with the decipherment written over the numbers; **already known in clear**, not counted as a letter read here |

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

**Second pass, not blind.** With the second copy the same page gives 69 of 77 (0.896). The reader saw the glosses on the page, and the protocol allowed one measure: the test stays 65 of 77.

**Limits of the test.** The glosses stand on the same page as the numbers, so the reader of the numbers could see them; that reader had no key. The letter of 14 February had been seen, and its first words worked out, before the rule was frozen. The hashes were made on our machine only.

## A second volume with the same key: inv. 274

Bruyninx's letter of 27 October 1672 is in the papers of Gaspar Fagel (3.01.18 inv. 274, views 0019-0020), with a decipherment of the time between the lines. It played no part in making the key.

**This check is not blind.** The agent that wrote the [rule](verification/inv274/protocol_inv274_fr.md) had seen numbers and glosses together and had worked out one word and several codes. The rule was hashed before the copies and the score. Two readers copied the numbers with the glosses masked, two others the glosses and the clear text; where the numbers differed the image decided ([list](verification/inv274/h274_adjudication.md)).

| | |
|---|---|
| letters, frozen key | 94 of 106 (0.887) |
| 200 shuffled alphabets | mean 0.186, best 0.311 |
| codes already in the key | all 18 occurrences with a readable gloss agree |

Eight of the twelve misses are the word *huywelyck*, which our reader wrote *huijwelijck*. With ij counted as y, a choice made after the score, it is 102 of 106.

**New values.** Ten codes are sure and five probable; they are at the end of [key.tsv](key.tsv). Only one fills a hole in the letters above: **213, the Emperor**, on view 0026. (The key once had 252 *keyser* from inv. 1611 too; that was a misreading of 213, issue #3863.) Codes 222, 432, 435, 437, 791, 852 and 1148 do not occur here. 974 stands here without a gloss.

**What it says.** The secret conditions of the Duke of York's marriage are said to include leaving the party of France for that of Spain and the House of Austria, or at least great hope is given that England can be brought to it once the marriage is concluded. The Emperor's ratification of the treaty made in The Hague is to be expected soon, and a good number of soldiers, foot and horse, will be sent into the Empire. The full text as two readers copied it is in [page_C.txt](verification/inv274/page_C.txt) and [page_D.txt](verification/inv274/page_D.txt). Whether it is in print was not searched.

The notes of [heemskerck1675](../heemskerck1675/NOTES.md) say that the cipher passages of inv. 274, seen in reduced images, look like other ciphers. That holds for its own key: this letter is in the key of the present folder. The other cipher letters of inv. 274 were not compared.

## The Stockholm and Paris letters

The key was not made from these letters. On Van Haren's letter the setting 9 gives *geassisteert van Seno Bielke* letter for letter, and the letter O as setting gives *Curk*. The sign before the third run looks like a capital M, which gives nothing; of the 24 settings only l gives a name, *guldestern*. Sten Bielke, Gyldenstierna and Kurck are names of Swedish noble houses; which councillors are meant was not looked up. The printed Secrete Resolutien of Holland write "Steno Bielke".

In Rumpf's letters the larger image shows the opening numbers. 12 (m) gives *Fransche hof*; in the French extract 6 (f) gives *fides gallica*, Latin for "French faith", said in irony. Both come out letter for letter with nothing tried.

## What the letter says

France attacked the Republic in the spring of 1672. In February Bruyninx tells De Witt that guarding the Rhine matters as much to the Republic as guarding the Spanish Netherlands, that an alliance with the Empire is needed, and that the Elector of Mainz (222) should be assured against a sudden attack; the States should make an offer to him and to the Emperor (213); his mind can be sounded through the Baron van Schonborn, then in Vienna. 222 is glossed "Chur: Ments" six times in Bruyninx's next letter, of 21 February 1672 (inv. 1611, 0028R and 0029L), which begins by summing up this one; the Elector was then Johann Philipp von Schönborn. 852 is glossed *een* in six places in inv. 1611, 1865 and 1867. Both were found by Jacob Houtrouw (issue #3863); before, they stood here as guesses outside the count.

Rumpf writes that he knows the character and the intrigues of the French court well enough to make use of them. The extract from Strasbourg, 16 November 1672, complains of the night attack that burned part of the town's bridge over the Rhine.

## Letter 4: Rumpf, Paris, 29 April 1672 (issue #3865)

Christiaan Constantijn Rumpf, secretary of the embassy, was alone in Paris after the ambassador had left. The sheet is headed "Duplicata"; the first copy is not in the volume. Found and read with this key by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, on 24 December 2026. No decipherment stands on it.

- **Key.** The writer sets 14 once at the start and 24 in line 11R15; nothing else is assumed. Thirteen of the 35 code numbers have a value from glosses on other letters of De Witt's papers (`key.tsv`).
- **Count.** 566 numbers. 89 of 132 cipher words are sure (67.4%); 12 more have a slip of the writer (a letter left out or wrong), 101 of 132 with them (76.5%); 31 are 22 codes without a value. The spelled words are read to the end; most sentences on the fleet have a code open.
- **What it says.** Rumpf had sent someone in secret to the ports and passes on letters from La Rochelle: the French ships are ready but short of sailors, and the crews are afraid that they will not get on with the English. A squadron under Chasteaurenaut is to cruise off Spain, one under De la Barre to guard the coast. Eighteen thousand copies of the French King's placard have been printed in Dutch. The army is more than sixty thousand men. The postscript says that the blow is not meant for Maastricht but for Wesel or a post on the IJssel.
- **Guesses, not counted.** The book is alphabetical, so the sense and the neighbours suggest 1087 *schepen van oorlogh*, 815 *custen*, 863 *esquadre*, 765 *branders*, 769 *canael*. They stay open.
- **Checks.** The copy was made twice by the same reader, who knew the rule. The review recomputed every word from the rule (all 132 divide as the reading does) and looked at three places on the scans (the lines of 11R, the glosses of 851 and 1191). No person has checked it.
- **Not found in print or in clear:** *Brieven aan Johan de Witt* II (1922) and the register of secret letters of 1672 (1.01.02 inv. 11670), by the contributor.

## Who read it before

- **Period:** the glosses on the other letters of inv. 1611 show that De Witt's office could read this cipher.
- **This repository** (origin/main e90beef2, 23 Dec 2026): nothing on Bruyninx 1672, inv. 1611 or inv. 2036 in catalogue, leads, targets, pull requests or issues. `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`: no line for these numbers. Neighbouring lines in 3.01.18 (Fagel): line 4073, inv. 364, letters of Willem van Haren from Sweden, "Een missive uit 1672 gedeeltelijk in cijfercode"; line 4075, inv. 274-278, letters of Hamel Bruyninx: one of these, in inv. 274, is used above. Inv. 364 was opened afterwards: its cipher letter of 21/31 August 1672 is in another system, that of [wolfsen1673](../wolfsen1673/NOTES.md), and gives no value for the words left open in letter 2. Rumpf: PR #3322 and issue #3244 are letters from Stockholm, 1674-1675, in another volume.
- **DECODE**, public list, 23 Dec 2026: "Bruyninx" and "Hamel" give only R2802 (1721) for this family; "Bruynincx", "Haren" and "Meerman" nothing; "Rumpf" only keys of 1574 and 1743. A search by "3.01.17" and "3.01.18" returns records that do not match, so it settles nothing.
- **Print,** searched in the machine-read text on archive.org for the envoy's name, Schonborn and Van Haren: Krämer, *De Nederlandsch-Spaansche diplomatie* (1892), names Bruyninx twice, not this letter; *Archives de la maison d'Orange-Nassau*, 2nd series, vol. V; *Brieven van Johan de Witt* (1919, a selection); Mignet, *Négociations*, vol. III: not found.
- ***Brieven aan Johan de Witt*, vol. II**, ed. Fruin and Japikse (1922): read in the page text at Delpher for issue #3863; it has none of the letters. The register of secret letters received in 1672 (1.01.02 inv. 11670) has other letters of Bruyninx of the same day, one with the words "door het aenwesen vanden Baron van Schonborn alhier aent hoff" in clear (scan 0184L).
- ***Weensche gezantschapsberichten van 1670 tot 1720*, vol. I** (1929), ed. G. von Antal and J. C. H. de Pater, the printed edition of the Dutch envoys' reports from Vienna: read on 27 Dec 2026 in the Huygens Institute's online copy. It does not print or cite the letter to De Witt of 14 February; see the dated section below.
- **HCPortal AI register:** searched at the review of #3410, no record of Bruyninx, Van Haren or Rumpf.
- **Mignet,** *Négociations*, vol. III (archive.org `ngociationsrel03mignuoft`, machine-read text, 27 Dec 2026): Bruyninx is not named under any spelling; the only matches for "bruy" are the word *bruyant*. That file holds vol. III only (it ends with the table of the third volume).
- **Not searched:** Mignet vol. IV, which covers 1672; Wicquefort; Cryptiana.

## The edition of the reports from Vienna (27 December 2026)

*Weensche gezantschapsberichten van 1670 tot 1720*, vol. I (1929), read in the page text of the Huygens Institute's online copy
(https://resources.huygens.knaw.nl/retroboeken/wenen, volume 1, printed pp. 31-35, the opening of 1672).

- **The letter to De Witt of 14 February 1672 is not printed and not cited.** For these weeks the edition prints Bruyninx's
  letter to the States General of 31 January (p. 31, note "S. G. 6071") and his letter to Amerongen of 24 March (pp. 33-35,
  note "Leg. 88"), and summarises the others.
- **It summarises his letter to the States General of the same day** (p. 32, note 2: "S. G. 7177"): with Schönborn in
  Vienna he advised promoting "de acte van neutraliteit" again, now that England's attitude had stopped the Emperor's plan
  to join the Triple Alliance. The editors add that in these weeks he kept urging that Mainz be won over. This is the
  subject of the cipher passage of letter 1 (an offer to the Emperor and to the Elector of Mainz, Mainz assured against a
  sudden attack, Schönborn's presence in Vienna). It is a summary of another letter, not a clear copy, and gives no word
  for the hole.
- **The letter to Amerongen of 24 March** (p. 34) argues in clear for "onse banden vast te leggen met het Rijck ende de
  Switserse Cantons, tot conservatie ende maintien van den Rhijnstroom". This fits *een alliantie [...] Ryck* and *de
  bescherminghe vanden Rhyn* in letter 1. It does not decide the passage 5 28 30 81 51.
- **Where the States General letter is now.** The edition's "S. G." numbers are those of 1929. In the present inventory
  of the States General (1.01.02), the ordinary letters received from Germany for January-April 1672 are inv. 6127
  ("Liassen Hoogduytschlandt"). The Nationaal Archief lists it as physical, with no scans. That inv. 6127 is the edition's
  "S. G. 7177" is inferred from the series and the dates; no concordance was checked. The secret letters from Germany of
  1672 (inv. 12584.143) are also physical only, and the inventory describes no letter of Bruyninx among them.
- The editors cite a letter to the Raadpensionaris of 11 March 1672 as "Holland 2787". It was not traced in the present
  inventories and was not looked at.

Checked by Nithin Nagarajan (GitHub nithinnagarajan), with Claude (Claude Opus 5.5, Claude Code). Nothing in the
counts changes.

## Remaining gaps

- **Clear copy** - blocker: needs-physical-access; the edition of the reports from Vienna (1929) does not print it (checked 27 Dec 2026). Bruyninx's letter of the same day to the States General (probably 1.01.02 inv. 6127) and his own register of outgoing letters 1670-1672 (1.02.02 inv. 5) are not scanned.
- **Codes 432, 435, 437, 791, 1148 (letter 2)** - blocker: open-codes; no gloss found.
- **22 codes of letter 4 (31 words)**: 274, 529, 582, 700, 738, 765, 769, 799, 815, 862, 863, 907, 908, 999, 1011, 1087, 1094, 1117, 1157, 1158, 1160, 1186 - blocker: open-codes; no gloss in the volumes of De Witt's and Fagel's papers that have glosses in this cipher (3.01.17 inv. 1611, 1861, 1865-1867; 3.01.18 inv. 274). The contributor looked through some 60 volumes at small size.
- **12 words of letter 4 with a slip of the writer** - blocker: no-key-material; the letter meant is in [ ].
- **View 0026, passage 5 28 30 81 51** - blocker: workable; the figures are clear, the rule gives *eexm*. *met* would need setting 12 and one number less. Issue #3863 adds that the 0 of 30 is written over another figure, and that Bruyninx writes *met* as 12 28 79 49 and 12 79 50 elsewhere; still a hole.
- **View 0005:** the sign before *guldestern* is a capital M; only setting l gives a name.

## Escalation

- [x] siblings: glossed letters of inv. 1611 and one of inv. 274 give the key; the other cipher letters of inv. 274 were not compared
- [x] clear-pages: neighbouring views of the three letters opened, no decipherment seen
- [x] known-keys: crommon1672, heemskerck1675 and wolfsen1673 are other tables
- [ ] print: the edition of the reports from Vienna (1929) and Mignet III searched on 27 Dec 2026, no copy of letter 1 (section of that date); Mignet IV not yet searched
- [ ] key-rebuild: more glossed letters gave 222 and 852 (issue #3863); the codes of letters 2 and 4 are still open
- [x] retry: 213, found in inv. 274, was applied to letter 1

## Provenance and licence

Images: Nationaal Archief, The Hague, not included. Transcription, key, reading and notes: Brice Dudout, with AI agents (Claude Opus), 23 December 2026. Letter 4, the completion of letter 1 and the corrections and additions to the key: Jacob Houtrouw (TheLightningCount, writing as Jake Tschakka), with Claude Opus 5.6, 24 December 2026 (issues #3863 and #3865, CC BY 4.0). Files: [key.tsv](key.tsv), [transcription.txt](transcription.txt), [words.tsv](words.tsv), [decryption.txt](decryption.txt) and [COUNTS.json](COUNTS.json) (from scripts/decode.py), [reading_nl.md](reading_nl.md), [translation_en.md](translation_en.md), [verification/](verification/), with hashes in [SHA256SUMS](verification/SHA256SUMS).
