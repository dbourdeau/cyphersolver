# landsberg1677: Dietrich von Landsberg to the Westphalian envoys at Vienna, January-March 1677 (lead 1696)

Status: read (owner’s ruling of 6 December 2026: a result above 95% is read; was read in part). The archival key gives 81 of 85 cipher words (0.953) under Daniel Bourdeau’s sure-words rule, over the 95% bar. Key state: partial (code 111 settled as Heister; the pair 86 and the probable 115 open). These comprise 36 of 39 words in the letter-cipher runs and 45 of 46 code occurrences. On 3 December the maintainer counted 79 of 85 (0.929). Reading code 111 as Heister adds two occurrences. Code 115 remains probable. This key lookup had no held-out test.

AI agents did the original work on Wednesday 2 Dec 2026, from about 17:54 to 18:55 Eastern time. No person has checked any of it: not the transcriptions, the key, the reading or the counts.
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
  - 111 reads Heister (two further image readings on 5 December, checked against the 1675 correspondence below).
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
- **The Vienna officials.** The commissary does all he can before Caplirs and also knows how to [...] himself well before de Grana (one word unread). The Imperial Vice-Chancellor and Heister suffer on the estates' account. The Chief Court Chancellor, the Imperial Vice-Chancellor, Montecuccoli and Heister are to be kept as friends.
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
- 022 R 3 and 5, 021 L 5: a single 5-like sign standing alone in the clear text, read as the letter s, not a code, on the transcriptions only; not counted. (Moved here from `## Transcription doubts` at the review, 3 Dec 2026: it is a sign of the clear text, not of the counted cipher, and was not checked on the image or the decode.)

## Remaining gaps

- R04 (023 L 14-15), one word, "sein [...] verlihren" - blocker: illegible; the figures 1822301386166010 64181936 give RODI<86>CHAVREN. The 8 is darker, over another figure, and 86 is not in the key. Not read.
- R20 (111 R 17), one word: nine figures 461951719 before "sich WOL VERSTEEN" - blocker: illegible; both readers have the same figures; an odd count, so it cannot be divided. Not read. One-figure insertions and deletions were tried at the review (3 Dec 2026): the only result all in the alphabet, WEGE (dropping the 5), does not fit the sentence.
- R11 NEUBOURQ (053 L 3-4) - blocker: illegible (the nearest value: the figures are clear, a writer's error); last pair 42 for G, clear on the image; not a one-figure slip, so counted as a hole.
- Code 115 (111 R 16, C32). The two earlier readers differed on the name. Düren remains probable and counts as one hole - blocker: open-codes; the key word is a Kurrent word with a u-bow that two readers took as Düren but that nobody who reads Kurrent has confirmed.

## Escalation

- A reader of Kurrent could check the probable name Düren on image 133 and the figure under the dark stroke in R04 on image 023.
- The 1675 correspondence in W 004, Msc. VI Nr. 116 supplies a clear example of the name Heister. See the 5 December follow-up below.

Checklist from the integration of PR #1198 on 3 Dec 2026, updated 5 December:
- [x] siblings: images 001-132 of the volume swept by two readers, no cipher outside the pages listed; the envoys' ciphered replies are not in the volume; the 1675 letter checked on 5 December names General Heister twice (Nr. 116, image 120 R)
- [x] clear-pages: no decipherment of the time in the volume apart from the two later glosses on 052 R (Käiser, renten), which agree with the key
- [n/a] known-keys: the writer's own key sheet is in the volume and reads every passage; no other key of this correspondence is known
- [x] print: Internet Archive metadata and web searches (2 Dec), a further web search at the review (3 Dec: Landsberg, Schmidtman, Fürstenberg, Wien 1677, Westfalen, Chiffre) and the upstream searches of 5 and 16 Nov: no edition; Google Books and HathiTrust full text not searched; Spiegel (1936) not seen
- [n/a] key-rebuild: the key is the period sheet, applied unchanged; entry 111 reads Heister on the sheet, and the pair 86 is absent
- [x] retry: the 3 December retry left R04 and R20 open. On 5 December two readers identified 111 as Heister on the key sheet and the 1675 letter confirmed the name. Code 115 remains probable

## Untried

- A full page-by-page search of the 1675 volume for additional cipher or keys.
- The second-row signs under the alphabet on image 133, and the hatch marks under the runs on 022, are not explained.
- No printed edition of these letters was found. The searches made are under `## Prior work`. Käthe Spiegel's study of Wilhelm von Fürstenberg's captivity (1936) was not seen.

## Transcription doubts

- R04 (023 L 14): 18223013[8]6166010 - read: 1386; checked: image (4x), decode, both transcriptions; the 8 is darker, over another figure; left as 86, not in the key.
- R06 (052 R 20): 451019[15]1918 - read: 15; checked: image, decode, both transcriptions (A 1[5/8], B [9/8?]); a pale 15 under a dark 8/S stroke; the gloss "Käiser" fits KAESER.
- R08 (053 L 1): 10181819[blot]1544 - read: 101818191544; checked: image, decode, both transcriptions; the blot lies on the 1 of 15 and covers no figure.
- R11 (053 L 4): 12226418[42] - read: 42; checked: image, decode, both transcriptions; clear 42; the decode NEVBOVRQ wants G (17) for the last pair, so the word stays a hole (decode added to this line at the review, 3 Dec 2026).
- R12 (053 L 5): 16221030136444221813[19] - read: 19; checked: image, decode, both transcriptions (A 1[4/9], B 1[9/4]); an open 9.
- R27 (125 R 4): 4[6]22505019 - read: 46; checked: image, decode, both transcriptions; a correction loop over the 6.
- C20 (023 L 16): [9?]57 - read: 57; checked: image, decode, transcriptions; reader B's hook is the end of "Colnische"; 57 = garnison fits "Die Chur Colnische [garnison] leide grosse noth" (decode added at the review).
- C25 and C39 (052 R 21, 111 R 21): [9/5]7 and [9/4]7 - read: 97; checked: image, decode; open 9; 97 = undt joins two names in both places (decode added at the review).
- C31-C32 (111 R 16): 114 △ + 8 115 - read: 114, nulls, 115; checked: image, decode, key; the "8" is the key's null of two stacked hooks; read so, "ehr [Commissarius] [?Düren] VOR dem [Caplirs]" construes (decode added at the review).
- 111 R 20: ● ∘∘∘ before 15191336 - read: nulls; checked: image, decode, key; with the signs as nulls the run reads SEIN WI{s→r} in the sentence (decode added at the review).

## Maintainer review (3 Dec 2026, PR #1198)
Integrated from PR #1198 (Andrew Beling) with these fixups, each a decision by Daniel Bourdeau, 3 Dec 2026, applied by
Claude (AI agent) for Daniel Bourdeau:

- **Checked here.** An independent decode of `transcription_landsberg1677.tsv` with `key.tsv` (the folder's scripts
  were not run) gives `decryption_landsberg1677.txt` at all 74 items (28 runs, 46 codes). The count of 85 cipher words
  (39 in the runs, 46 codes) and its five holes (R04, R20, |NEUBOURQ|, 111 twice) were recounted by hand: 80/85 =
  0.941 as first counted, one word short of the 95% bar; superseded the same day by the decision on code 115 below
  (79/85 = 0.929, two words short of the bar). The two one-figure slips (wi{s→r}, no{g→c}h) are marked and
  listed under the rule of 14 Nov 2026. Not checked here: any figure against the images (not reachable from the
  review's session).
- **Code 115.** The reading writes the key word of 115 as [?Düren], a probable reading of the key sheet. Under the rule
  of 19 Nov 2026 (only sure words count) a probable word is a hole. **Decision by Daniel Bourdeau, 3 Dec 2026: the
  sure-words rule applies, so 115 counts as a hole: 79/85 (0.929)**, class read in part. The contributor's
  `scripts/count_words.py` counts it as read (80/85); the profile carries 79/85.
- **Reading review: grade B**, by Claude (AI agent) for Daniel Bourdeau: the cipher pieces read coherently inside the
  German and every hole is marked, but the clear German frame rests on one model reader, with many [?word] marks. The
  contributor's cold check, run by his own model, stays an author note (above).
- **Profile.** `outcome.key` set to `partial` (code 111 and the pair 86 have no value). The NEUBOURQ gap now says it is
  a writer's error, clear on the image; `illegible` is kept as the nearest blocker value. In NOTES the four gaps carry
  their blockers, the Escalation section has the checklist form, five transcription doubts record the decode check,
  and the 5-like sign of the clear text is moved out of the doubts (it is not a cipher sign).
- **Lead 1696** gets `outcome` and `writeup` fields pointing at this folder and its page. It stays closed
  (`key_lookup`); the method "read with known key" agrees with that verdict.
- **Translation, R11.** `translation_landsberg1677.md` (the contributor's file, left as sent) glosses |NEUBOURQ| as
  "the last letter is a slip"; it is a writer's error of more than one figure, counted as a hole (claims review, 3 Dec 2026).
- **Write-up now**, as read in part (superseded 6 Dec 2026: read, see the Status line), with the 1675 sibling volume under Escalation: R04 and R20 have outside blockers,
  and 111 needs a reader of Kurrent or the sibling volume.

## Code 111 in the two 1677 letters (5 December 2026)

The period key gives **Heister** between Montecuculi (110) and Caplirs (112). One reader proposed Heister from the key before finding the 1675 letter. A second reader, shown the key image without the proposal or earlier readings, independently wrote Heister. Both noted the difficulty of the joined letters. These are AI readings. The original readings of the key sheet are retained in the two reader columns of `key.tsv`. [Landesarchiv Nordrhein-Westfalen, Abteilung Westfalen, W 004, Msc. VI Nr. 119, image 133](https://www.landesarchiv-nrw.de/data01/Abt_Westfalen/Msc_VI/00119/MSC_VI_00119_133.jpg) · [Finding aid for Nr. 119](https://www.archivportal-d.de/item/YJK5OEKXRL2FKG7HBBUATGIAMESBDZRX)

In the same correspondence, Johann Adolf von Fürstenberg signed a letter at Vienna on 3 November 1675. The postscript on the facing leaf names General Heister twice in clear in an account concerning the Marquis de Grana. It provides an independent witness for the family name. The key and the postscript give no first name. [W 004, Msc. VI Nr. 116, signed letter and postscript, image 120](https://www.landesarchiv-nrw.de/data01/Abt_Westfalen/Msc_VI/00116/MSC_VI_00116_120.jpg) · [Opening, image 119](https://www.landesarchiv-nrw.de/data01/Abt_Westfalen/Msc_VI/00116/MSC_VI_00116_119.jpg) · [Address to Landsberg, image 121](https://www.landesarchiv-nrw.de/data01/Abt_Westfalen/Msc_VI/00116/MSC_VI_00116_121.jpg) · [Archive inventory of images for Nr. 116](https://www.landesarchiv-nrw.de/digitalisate/Abt_Westfalen/Msc_VI/00116/mets.xml)

On 23 February 1677 Landsberg names Heister beside the imperial vice-chancellor when thanking them for what they suffered on the estates’ behalf (C36). On 5 March he includes Heister among the officials whose friendship the envoys should preserve (C45). The 1677 digits at both positions were settled in the original work. [Nr. 119, image 111 R, line 19](https://www.landesarchiv-nrw.de/data01/Abt_Westfalen/Msc_VI/00119/MSC_VI_00119_111.jpg) · [Nr. 119, image 125 R, line 1](https://www.landesarchiv-nrw.de/data01/Abt_Westfalen/Msc_VI/00119/MSC_VI_00119_125.jpg)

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

## Earlier reading of two letters: Cabinet Noir (found 26 Dec 2026)

Descifrado's Cabinet Noir (https://github.com/el-descifrador/cabinet-noir, folder `landsberg-1677`, results nos. 78 and 79;
CC BY 4.0) read the letters of 19 January (images 050-053) and 23 February 1677 (images 110-113) first, with the same key
sheet on image 133. They came out in version 1.1.0, dated 29 September 2026 by the project and public on 30 September 2026 (its commit and
Zenodo record 10.5281/zenodo.23069237 were made that day). The reading here was made on 2 December 2026 and is independent: the folder's working files do not cite
Cabinet Noir, and we first opened it on 26 December 2026. The letter of 5 January 1677, the letter of the 7th (no month)
and the postscript of 5 March (images 021-023, 027, 125) are not in Cabinet Noir.

How the two compare (checked on 26 Dec 2026 against their `cle/cle_v133.tsv` and the two `dechiffrement.txt` files):
- **Key.** The 24 alphabet numbers agree. Of 127 code numbers in both tables, 97 have the same word and most of the rest
  differ in spelling only. Real differences: 111 (theirs "Fürsten", doubtful; here Heister, see the section of
  5 December 2026), 112 (theirs "Caprara", noting "Caplirs" as likelier; here Caplirs), 115 (theirs Baden; here [?Düren], a
  hole), and 35, 66, 70, 88-90, 92, 104 and 125, which the passages do not use.
- **Reading.** The same text in substance in both letters (Kaiser, the Fürstenberg revenues in arrest, the coadjutorship of
  Cologne, "ob ... lebbet oder todt", Münster; the commissary, de Grana, the Vice-Chancellor, Montecuccoli, "ist zu
  bedauren"). Their verifier gives 85.7% of groups and 81.2% of words for 19 January and 83.2% and 62.5% for 23 February.

Profile: credited as `prior solution` (descifrado) for these two letters (`covers`); `conditions.prior_solution` now says
`partial`, found after the reading.
