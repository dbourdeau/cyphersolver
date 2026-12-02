# landsberg1677: Dietrich von Landsberg to the Westphalian envoys at Vienna, January-March 1677 (lead 1696)

Status: read in part. Key lookup: the key is in the same volume (image 133). It was applied unchanged to every cipher passage in the volume. This is not a held-out test of anything; the key is the writer's own and no value was rebuilt. 80 of 85 cipher words read (0.941), under the 95% bar: 39 words in letter cipher (3 holes) and 46 code numbers (2 holes, both the code 111, whose key word is not settled).

AI agents did all of this work on Wednesday 2 Dec 2026, from about 17:54 to 18:55 Eastern time. No person has checked any of it: not the transcriptions, the key, the reading or the counts.
- A lead agent (Claude Opus 5.5) settled the differences on the images, applied the key, read the passages and wrote this folder.
- Four helper agents (Claude Opus 5.5):
  - helper 1 transcribed the key on image 133 without seeing any other file about the volume;
  - helpers 2 and 3 transcribed the figures of every cipher passage without the key and without each other, and swept images 001-067 and 068-132 for further passages;
  - helper 4 transcribed the clear German of the sentences around the passages, after the decryption was made.
- An independent AI reviewer of ours (Claude Opus 5.5, which did none of the work; 2 Dec, about 18:45-18:52 EST) checked the key, 22 runs and 30 code numbers against the images and reran `scripts/decrypt.py`. Everything it checked on the images matched. It found six faults in the files, all corrected before this version:
  - wrong agreement counts for the codes on 125 R and for the key wording;
  - the R11 mark;
  - editorial words in square brackets;
  - a wrong "used" flag for X in `key.tsv`;
  - a verb added in the translation of 111 R 21-23.

  It also found the summary of the passages wider than the German; the summary was rewritten.
- An earlier survey helper (Claude Opus 5.5, same day, 16:55-18:05 EST) had made the first transcription of the key (`reader_A` in `key.tsv`) and had listed the cipher pages.

## The volume

- **Holder and shelfmark.** Landesarchiv Nordrhein-Westfalen, Abteilung Westfalen (Münster), W 004 (Manuskripte VI) Nr. 119, "Urkunden und Nachrichten zur Geschichte des Herzogtums Westfalen", Bd. 11. Archive description: https://www.archivportal-d.de/item/YJK5OEKXRL2FKG7HBBUATGIAMESBDZRX
- **Images.** 134 double-page images, free online without sign-in: https://www.landesarchiv-nrw.de/data01/Abt_Westfalen/Msc_VI/00119/MSC_VI_00119_001.jpg to `_134.jpg` (METS: https://www.landesarchiv-nrw.de/digitalisate/Abt_Westfalen/Msc_VI/00119/mets.xml). Image numbers below are those of the file names. No image is in this folder.
- **Contents.** Letters of Dietrich von Landsberg, Landdrost of the Duchy of Westphalia, from Arnsberg to the envoys of the Westphalian estates at the imperial court (Johann Adolf von Fürstenberg and Johann Heinrich Schmidtman), with copies, memorials and the envoys' reports in clear.
- **The cipher.** Cipher was found only in Landsberg's own letters, on images 021-023, 027, 052-053, 111, 113 and 125. The sweeps of the other images were made at 0.4-0.6 of full size, with closer looks at Landsberg's letters, so a stray code number elsewhere could have been missed. The cipher is short runs of two-figure letter numbers and single code numbers set inside the German sentences. The envoys' ciphered replies are not in this volume. On 079 Landsberg writes that he has received "den Ziffer". On 110 he says the envoys' letters of 7 and 11 Feb came partly in cipher.

| Letter | Images | Signed | Cipher items |
|---|---|---|---|
| 5 Jan 1677 | 020-023 | "arensberg den 5 ianuarii 677", D. Landsberg | runs R01-R05, codes C01-C21 |
| the 7th, no month (filed between 5 and 19 Jan) | 026-028 | "Arensb. den 7 ... 677", D. Landsberg | codes C22-C23 |
| 19 Jan 1677 | 050-053 | "arensb. den 19 ianuarii 677", D. Landsberg | runs R06-R17, codes C24-C30 |
| 23 Feb 1677 | 110-113 | "arensb. den 23 feb.", D. Landtsbergh | runs R18-R26, codes C31-C41 |
| postscript, 5 Mar 1677 | 125 | "Arensberg 5 martij 1677", D. Landtsbergh | runs R27-R28, codes C42-C46 |

That the letter of 23 Feb runs from 110 R to 113 R is inferred (no new heading was seen between them).

The images relied on are these:
- https://www.landesarchiv-nrw.de/data01/Abt_Westfalen/Msc_VI/00119/MSC_VI_00119_021.jpg
- the same with `_022`, `_023`, `_027`, `_052`, `_053`, `_111`, `_113` and `_125` (the cipher);
- `_133` (the key).

## The key (image 133)

- **Alphabet.** One number for each letter: A 10, B 12, C 16, D 30, E 19, F 80, G 17, H 60, I 13, K 45, L 50, M 24, N 36, O 22, P 33, Q 42, R 18, S 15, T 44, V 64, W 46, X 39, Y 28, Z 56.
- **Word codes.** 101 numbered words and names from 2 (armee) to 126 (Secretarius), roughly alphabetical; the numbers skip the alphabet numbers. Some are later additions: 103-126 and "(103) Kayserin", "(104) Coadiutoria", "Commissaire 29".
- **Other signs.** Four signs stand for words: = alliirte, a struck 0 feindt, ~ and a struck 8-like sign. There are six nulls bracketed "nichts": square, triangle, dot, cross, three small hooks and two stacked hooks.
- **Signs under the alphabet.** A second row of signs stands under ten letters (A, C, E, F, I, K, M, O, V, Z). Their purpose is not settled. Hatch marks of the same kind are written in pale ink under the two runs on 022 (under 45 K and 10 A on 022 L; under the run on 022 R). They may be a reader's marks. They do not change the reading.
- **Two transcriptions.** Two AI transcriptions agree on every alphabet number and on the numbers of all 101 word codes. The `status` column of `key.tsv` marks 21 code words and two word signs whose wording differs between `reader_A` and `reader_B`, or which one reader marked doubtful. Four of them occur in the passages:
  - 97 is undt (reader A "und (?)");
  - 112 is Caplirs (checked on the image);
  - 115 is probably Düren (Kurrent D with a u-bow; checked on the image);
  - 111 is not settled (Priester or Fürster) and stays a hole.
- **Codes used in the letters.** 9, 14, 20, 26, 40, 53, 57, 58, 62, 78, 83, 94, 95, 97 and 108-115.

## Method

1. **Upstream check (2 Dec 2026).** Lead 1696 was found by Daniel Bourdeau's Archivportal-D sweep of 2 Nov 2026. A vetting of 5 Nov found no cipher. The wave-20 vetting of 16 Nov found the cipher on 022-023, spot-tested the key (KEIN) and closed the lead as `key_lookup`. Nobody applied the key. There is no target folder, claim or pull request, and issue #542 has nothing on it to 1 Dec 22:10 UTC.
2. **Key.** Transcribed twice (above).
3. **Figures.** Transcribed twice, blind to the key and to each other. Helper 2 read the target pages and swept images 001-067; helper 3 read the target pages and swept 068-132. Neither found cipher outside the pages listed. They agree on the digits of 24 of 28 runs and of 40 of the 45 code numbers that both read. The lead agent settled the rest on the image (`transcription_landsberg1677.tsv`, column `agreement`, and `## Transcription doubts`). C01 (021 R) was read by one reader only.
4. **Decryption.** `scripts/decrypt.py` applies `key.tsv` to the transcription unchanged and writes `decryption_landsberg1677.txt`. Of 211 letter pairs, 205 are in the alphabet. The rest are one pair (86, in R04) and one run of nine figures (R20). All 46 code numbers are in the key.
5. **Reading.** Helper 4 transcribed the clear sentences around the passages (`reading_landsberg1677.md`, translated in `translation_landsberg1677.md`). Counts: `scripts/count_words.py`.

## What the passages say

The cipher hides names and the most sensitive points.

In January 1677:
- **The Fürstenberg brothers.** It is written for certain that the Bishop of Strasbourg (Franz Egon von Fürstenberg) and "Prince Guillaume von Fürstenberg" (Wilhelm Egon, held by the Emperor since 1674) would lose their revenues and benefices. Their cathedral provostships at Cologne and Hildesheim might then go to Neuburg. On 19 January Landsberg writes that the Emperor put their revenues under arrest on 20 November. From Nijmegen comes word that the two are to be left out of all the treaties. There is talk of the coadjutorship at Cologne, and Landsberg asks whether Wilhelm is still alive or dead.
- **Cologne.** The Electoral Cologne garrison has had no money in nine months.
- **Troops.**
  - If "our troops" came into the country, the Elector of Cologne and the Bishop of Paderborn would rejoice.
  - If the Emperor upheld the estates, the Elector, the Bishop of Paderborn and the Duke of Celle, with the Bishop of Osnabrück, would "crepiren" (burst with rage).
- **Paderborn.** The Bishop of Paderborn will not abandon the estates, especially if he should obtain Münster.

In February and March:
- **The Vienna officials.** The commissary does all he can before Caplirs and also knows how to [...] himself well before de Grana (one word unread). The Imperial Vice-Chancellor and the man under code 111 suffer on the estates' account. The Chief Court Chancellor, the Imperial Vice-Chancellor, Montecuccoli and 111 are to be kept as friends.
- **The envoys.** It is said that the Elector of Cologne will not allow the estates to send envoys there again next year.

The identifications in round brackets above and in the translation are ours and are not checked against a printed source.

## Departures from the key, and words read as written

- **R03 DUCKER** (023 L 14). Read as written; probably a name (Dücker); who is meant is not settled.
- **R06 KAESER** (052 R 20). One figure is under a dark correction stroke; the pale figure is 15 (S). A later hand wrote "Käiser" above the run. Kayser has its own code (103), but Landsberg spells the word out here and on 022 L (KAYSER).
- **R11 NEUBOURQ** (053 L 3-4). The run ends 42 (Q), clear on the image, where the sense wants G (17). This is not a one-figure slip, so the word counts as a hole; the reading marks it |NEUBOURQ|.
- **R15 LEBBET** (053 L 7). A spelling of lebet ("ob ... nach lebbet oder todt sei"); read.
- **R21 VERSTEEN** (111 R 17-18). A spelling of verstehen, without H; read.
- **R23 WIS** (111 R 20). 15 (S) where the sense wants 18 (R): "sein wi{s→r}". A one-figure slip, seen on the image; counted as read under the README rule of 14 Nov 2026.
- **R25 NOGH** (111 R 22). 17 (G) where the sense wants 16 (C): "solle no{g→c}h wol". A one-figure slip, seen on the image; counted as read.
- **Code 97 (und).** It is written as a code inside the clear text several times, beside the clear "und".

## Which readings rest on one model reader

- The clear German around the passages (helper 4 alone; the lead agent checked it only where it touched a cipher item).
- C01 (021 R 5, "Lovigni an 26"): the code 26 rests on helper 2 alone, and it could be a plain number. 26 stands as a plain count six lines lower ("26 granadischen Compagnien").
- The settlements of R06, R08, R11, R12 and R27 listed below (lead agent on the image).

## Remaining gaps

- R04 (023 L 14-15), one word, "sein [...] verlihren". The figures 1822301386166010 64181936 give RODI<86>CHAVREN. The 8 is darker, over another figure, and 86 is not in the key. Not read.
- R20 (111 R 17), one word: nine figures 461951719 before "sich WOL VERSTEEN". Both readers have the same figures; an odd count, so it cannot be divided. Not read.
- R11 NEUBOURQ (053 L 3-4): last pair 42 for G; counted as a hole.
- Code 111 (111 R 19, 125 R 1): the key word on image 133 is not settled (Priester or Fürster). The context, a list of Vienna ministers, wants a person. Two holes.

## Escalation

- A person who reads Kurrent could settle the key word of 111 and the figure under the dark stroke in R04 on images 133 and 023.
- The sibling volume of 1675 (Landsberg's correspondence with the same envoys, Archivportal-D record BL2TYBUQFRZUJFKJFNRAVE5YXTDODW5W) may hold more letters in this key and further uses of 111. It is not checked.

## Untried

- The 1675 volume (above).
- The second-row signs under the alphabet on image 133, and the hatch marks under the runs on 022, are not explained.
- No printed edition of these letters was found. The searches made are under `## Prior work`. Käthe Spiegel's study of Wilhelm von Fürstenberg's captivity (1936) was not seen.

## Transcription doubts

- R04 (023 L 14): 18223013[8]6166010 - read: 1386; checked: image (4x), decode, both transcriptions; the 8 is darker, over another figure; left as 86, not in the key.
- R06 (052 R 20): 451019[15]1918 - read: 15; checked: image, decode, both transcriptions (A 1[5/8], B [9/8?]); a pale 15 under a dark 8/S stroke; the gloss "Käiser" fits KAESER.
- R08 (053 L 1): 10181819[blot]1544 - read: 101818191544; checked: image, decode, both transcriptions; the blot lies on the 1 of 15 and covers no figure.
- R11 (053 L 4): 12226418[42] - read: 42; checked: image, both transcriptions; clear 42.
- R12 (053 L 5): 16221030136444221813[19] - read: 19; checked: image, decode, both transcriptions (A 1[4/9], B 1[9/4]); an open 9.
- R27 (125 R 4): 4[6]22505019 - read: 46; checked: image, decode, both transcriptions; a correction loop over the 6.
- C20 (023 L 16): [9?]57 - read: 57; checked: image, transcriptions; reader B's hook is the end of "Colnische".
- C25 and C39 (052 R 21, 111 R 21): [9/5]7 and [9/4]7 - read: 97; checked: image; open 9.
- C31-C32 (111 R 16): 114 △ + 8 115 - read: 114, nulls, 115; checked: image, key; the "8" is the key's null of two stacked hooks.
- 111 R 20: ● ∘∘∘ before 15191336 - read: nulls; checked: image, key.
- 022 R 3 and 5, 021 L 5: a single 5-like sign standing alone - read: the letter s, not a code; checked: transcriptions only; not counted.

## Prior work

- Daniel Bourdeau's sweep (2 Nov 2026) logged the volume as lead 1696 from the archive description ("Dechiffrierschlüssel"). A vetting of 5 Nov 2026 (`research/vetting_2026-11-04/vet_arch26.json`) found the key but no cipher. The wave-20 vetting of 16 Nov 2026 (`research/vetting_2026-11-16_w20_b13/`, `research/leads.json` lead 1696) found the cipher on 022-023, read KEIN with the key and closed the lead as a key lookup. No decipherment was made then.
- No decipherment of the time is in the volume, apart from the two later glosses on 052 R ("Käiser" over R06, "renten" under R07). They agree with the key.
- **Edition: none found** (2 Dec 2026).
  - Internet Archive metadata searches (Schmidtman with Landsberg; Seibertz with Schmidtman) gave nothing.
  - Two web searches found only archive records and studies of Wilhelm von Fürstenberg's captivity.
  - The Google Books full-text API was over quota and HathiTrust full-text search refused scripted access, so neither full text was searched.
  - Earlier upstream searches (5 and 16 Nov: Tomokiyo, Lasry, DECODE, the edition literature) found nothing either.

## Conditions of use of the images

The Landesarchiv NRW's "Nutzungsbedingungen für Inhalte und Digitalisate auf den Webseiten des Landesarchivs Nordrhein-Westfalen" (PDF, file dated 11 Jan 2022, fetched 2 Dec 2026), section 3, says:
- digitised archival material may be downloaded free at the resolution offered;
- it is under Creative Commons CC BY-SA;
- every use must cite the shelfmark, and reuse on the internet must give, for each image, the finding-aid link and the shelfmark.

The images were used at the resolution offered; none is in this folder.

## Files

- `key.tsv`: the key from image 133, both transcriptions and the settled value.
- `transcription_landsberg1677.tsv`: every cipher item, with both readers' figures and the settled figures.
- `decryption_landsberg1677.txt`: unedited output of `scripts/decrypt.py`.
- `reading_landsberg1677.md`, `translation_landsberg1677.md`: every sentence that holds cipher, in German and English.
- `scripts/decrypt.py`, `scripts/count_words.py`: rerun from this folder with `python scripts/decrypt.py` and `python scripts/count_words.py`.
