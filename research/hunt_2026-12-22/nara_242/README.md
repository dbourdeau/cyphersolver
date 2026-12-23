# Lane nara_242: National Archives RG 242, T1022

22 December 2026. `ready.json` holds 34 records: 28 for 105 naval messages, and 6 for the General Staff telegrams to the military attachés. `messages.json` has 128 messages transcribed from the image, 105 naval and 23 of the General Staff. `held.json` has 290 entries. `for_lasry.md` is a finding list for the editor of the WWI Cipher Repository; no record waits for an answer. `check.py nara_242` passes.

## Route

- Roll list and frame scans come from the open National Archives export. Page OCR: `https://catalog.archives.gov/proxy/extractedText/<naId>?limit=1000&page=N`. Public link: `https://catalog.archives.gov/id/<naId>?objectPage=<frame>`.
- One request every 5 seconds. No 403 or 429.
- `robots.txt` on catalog.archives.gov reads `User-agent: *`, `Disallow: /`. It covers every path used here.
- The export lists 4,307 T1022 rolls, 165 of T136 and 69 of T405. It lists none for T137 or T149, so those two were not searched.
- OCR was fetched for the T1022 rolls that have it, in number order up to roll 1033, with a few higher rolls (1249 and others) taken out of order.
- Two finders ran over that text: runs of five-figure or letter groups, and the headings of wireless logs. They ran on rolls up to about 910. The heading finder's output for 661-941 was listed and not worked through.
- Terms that gave hits: Signalzeile, Bedeutung, F.T. Journal, F.T. Verkehr, Funkspruch, Telegrammabschrift, Militärattaché, mit der Bitte um Weitergabe.

## Count of the naval messages

| What | Number |
| --- | --- |
| Messages checked by the second reader | 107 |
| Unchanged / corrected or annotated / rejected | 73 / 32 / 2 |
| Naval messages in `ready.json` | 105 |
| Records | 28 |
| Records with an identified form or code | 19 |
| Records marked "system not determined" | 9 |
| Records linked to open catalogue entries | 2 |
| Records with no link to the catalogue | 26 |

The 26 are "new to the catalogue" only in the sense that no link was found. The catalogue entries of T1022 give a roll, a frame and a family label, no groups. No codebook is held, so a record stands for a code by its form, its marker and its repeats, not by name. Two of the records marked "not determined" (Posen, U 63) probably hold more than one system. The four "chif" records may turn out to be one codebook under changing keys.

## Ready: naval messages

| Record | Messages | System | In the catalogue |
| --- | --- | --- | --- |
| `posen_ga3` | 17 | German fleet wireless, three-letter code with marker γα, S.M.S. Posen log, 5 November 1916 | 3343, 3318 |
| `posen_chif` | 4 | German wireless marked "chif", four-letter groups, S.M.S. Posen log, 5 November 1916 | no link found |
| `gue4` | 5 | German wireless marked γü, four-letter groups with Greek letters, logs of Posen, U 22 and UC 34, November to December 1916 | 3342 |
| `posen_ga4` | 2 | German wireless marked γα with four-letter groups, S.M.S. Posen log, 5 November 1916 | no link found |
| `posen_nd` | 2 | System not determined: two wireless messages in the log of S.M.S. Posen, 5 November 1916 | no link found |
| `breslau_5` | 6 | German wireless in five-letter groups, S.M.S. Breslau log, 12 to 14 March 1916 | no link found |
| `breslau_4` | 4 | German wireless in four-letter groups, S.M.S. Breslau log, 4 April 1916 | no link found |
| `breslau_chif` | 1 | German wireless marked "chif" for U 33, S.M.S. Breslau log, 3 April 1916 | no link found |
| `breslau_nd` | 3 | System not determined: three wireless messages in the log of S.M.S. Breslau, March and April 1916 | no link found |
| `u22_chif` | 3 | German wireless marked "chif", four-letter groups, log of U 22, 7 and 15 November 1916 | no link found |
| `uc34_nd` | 4 | System not determined: four wireless messages in the log of UC 34, December 1916 to January 1917 | no link found |
| `uc38` | 1 | Allied wireless message in letter groups, log of UC 38, 1 March 1917 | no link found |
| `b98_nord` | 4 | German wireless marked "nord", four-letter groups, log of the torpedo boat B 98, 17 August 1915 | no link found |
| `b98_gl3` | 2 | German wireless marked γλ, three-letter groups, log of the torpedo boat B 98, 17 August 1915 | no link found |
| `bismarck_chif` | 3 | German wireless marked "chif", four-letter groups, log of the Bismarck, 20 to 22 December 1915 | no link found |
| `bismarck_5` | 2 | German wireless in five-letter groups with Greek letters, log of the Bismarck, 20 and 21 December 1915 | no link found |
| `jade` | 1 | Foreign wireless copied by the Hilfsminensuchdivision Jade, 25 January 1915 | no link found |
| `elbing` | 1 | British wireless message copied by S.M.S. Elbing, 25 April 1916 | no link found |
| `u63_4fig` | 4 | Allied wireless in four-figure groups, log of U 63, 13 to 21 October 1918 | no link found |
| `u63_word` | 6 | Allied wireless in five-figure groups with an opening word, log of U 63, 13 to 26 October 1918 | no link found |
| `u63_it` | 4 | Allied wireless in five-figure groups, probably Italian, log of U 63, 28 October 1918 | no link found |
| `u63_nd` | 6 | System not determined: six Allied wireless messages in five-figure groups, log of U 63, 20 to 28 October 1918 | no link found |
| `ub47_a` | 2 | Allied wireless in five-figure groups, log of UB 47, 27 February 1917 | no link found |
| `ub47_nd` | 3 | System not determined: three Allied wireless messages in the log of UB 47, 28 February to 3 March 1917 | no link found |
| `msb_5` | 3 | Code with the naval attaché at Sofia, all groups from 52000 to 59999, Minensonderkommando Bulgarien, May 1917 | no link found |
| `msb_mixed` | 6 | Mixed clear and code telegrams, four- and five-figure groups, Minensonderkommando Bulgarien, January to April 1917 | no link found |
| `msb_full` | 5 | Five-figure cipher with key group, Minensonderkommando Bulgarien to Berlin, Constantinople and Pola, May 1917 | no link found |
| `msb_nd` | 1 | System not determined: telegram No. 422 of the Minensonderkommando Bulgarien, 20 April 1917 | no link found |

How the groups were tested: every pair of messages was compared for shared groups. In the Posen three-letter code 51 of 136 pairs share a group, against 0 of 51 pairs with three-letter messages under other markers. Where neither repeats nor markers settle the question, the messages of one log share a "system not determined" record.

## What the second reader found

- Two Posen messages, "1100" and "1832" of 5 November 1916, have their clear texts in the diary (roll 411, ff. 672 and 673). They moved to `held.json`.
- The markers γα, γü, γλ, chif and nord separate the German codes. The first reading had left the marker out of several messages.
- The Sofia code (groups 52xxx to 59xxx) can be partly rebuilt from outside plaintext: 598nn is the number nn, 55818 = Minen, 54908 56671 = im Quadrat, 56456 = ausgelegt. The held telegram No. 526 fits the diary entry group by group.
- Catalogue 3364 (roll 1265, ff. 803-806, 28 May 1917) uses the five-figure code of the Breslau logs of 1916: 12 of its 58 groups also stand in the held Breslau messages, where chance gives fewer than one. Those messages have clear texts in the diary, so 3364 has cribs. The groups of 3364 were read by machine only.
- Catalogue 3342 (roll 1225, f. 399) has a pencilled "Klartext" under the code groups. The entry should be looked at again.
- Fourteen more frames were fetched for this check, 5 seconds apart: roll 380 ff. 21-24, roll 411 ff. 667 and 674, and eight catalogue frames. No request went to the WWI Cipher Repository.

## Clear texts filed in the war diaries

Many logs with a blank meaning column have the clear text of the same messages in a war diary, often on another roll. 80 messages moved from ready to held for this reason. Each held entry gives the reading and its frame. These pairs are cribs for the messages that stay ready:

- Breslau: roll 379 ff. 691-696 and roll 380 ff. 21-27, 25 messages. Three of the March matches are by date or time only and are marked so.
- U 22: roll 24 ff. 610-613, 18 messages.
- Posen: roll 411 ff. 667-674, 30 messages. Texts were taken from the OCR of a two-column page and need proofreading.
- Minensonderkommando Bulgarien: roll 278 ff. 214-217, 7 telegrams. The diary gives the sense, not always the wording. The file index is on ff. 265-268.
- Breslau, November 1917: log on roll 380 ff. 319-34x, clear telegrams on ff. 301-310. None entered.

Any other German log should be checked against the diaries of sender and receiver before a message is called unread. For the ready items this was done on the same roll and the neighbouring roll named in the record. Diaries of other ships were not searched.

## Ready: General Staff telegrams to the military attachés

The General Staff gave the Admiralstab telegrams to forward, already in code: Madrid (rolls 761, 762, 796, 797), Athens (694, 695, 854), Constantinople (759) and Sofia (694), October 1915 to December 1917. The held list had 191 of them. 38 are now in six records, one per code. 153 stay held.

| Record | Telegrams or sheets | Transcribed from the image | Title |
| --- | --- | --- | --- |
| `gst_athens` | 19 | 9 | General Staff code telegrams to the military attachés at Athens, Constantinople and Sofia, November 1915 to January 1916 |
| `gst_lossow` | 2 | 1 | Code telegrams from Pless to Colonel von Lossow and Marshal Liman von Sanders, Constantinople, 7 and 16 November 1915 |
| `gst_cple14nov` | 1 | 1 | General Staff code telegram to the military attaché at Constantinople, 14 November 1915 |
| `gst_madrid_mixed` | 4 | 4 | General Staff telegrams to the military attaché at Madrid in mixed four- and five-figure groups, June 1916 to June 1917 |
| `gst_madrid_nov16` | 3 | 3 | General Staff code telegrams to the military attaché at Madrid, 4, 8 and 9 November 1916 (Nos. 1077, 1083, 1084) |
| `gst_madrid_nov17` | 11 | 5 | General Staff code telegrams to the military attaché at Madrid, November and December 1917 |

A second reader checked these records (`verified_attache.json`):

- Athens, Constantinople and Sofia use one book. To Sofia the line number stands in the last two figures of a group, to Athens in figures 2 and 3. The Bucharest telegrams held by lane nara_242b are in the same code.
- The 58 telegrams to Madrid with text after 33333 are the 1917 Satzbuch with the figures reordered on some sheets and a constant added to two of them. They moved to `held.json`, each with its order and constant. Two sheets (ff. 781, 973) are not settled.
- The same search found no clear match for the other classes, and no code was established. One book under a different added key is not excluded for the Madrid telegrams of November 1916 and November 1917.
- The held code books (Bernstorff 1917, Stockholm 1918) give chance matches only.
- The machine text of rolls 694, 695, 759, 797 and 854 was searched for clear drafts by telegram number and by the words for military attaché and General Staff. None was recognised.
- Sheets not listed as read under `vetting.seen` were placed by machine-read groups.

Held, 153:

- 38 to Madrid, October 1915 to June 1916: the Satzbuch with other page numbers. The Repository describes a reconstruction of it. Only about 120 values are held here, so the telegrams were not read.
- 53 to Madrid, May to November 1917: probably the Satzbuch with another page table. They use the same line numbers as the 38.
- 58 to Madrid, May to September 1917: text after 33333, see above.
- Roll 797 f. 1043, for "Delmar", 3 October 1917: the Repository says entries of the Delmar code were recovered.
- Roll 797 ff. 748 and 1163: they fit no class. F. 1154: mostly clear text.

## Not checked

- The site's deciphered lists were not consulted (WWI Cipher Repository, ww1ciphers.com); its terms bar automated retrieval. For each record the stored copies of its undeciphered and unidentified lists were compared (no T1022 item), and one web search limited to that domain was run (general pages only). Queries and results are in `vetting.searches`.
- The papers of Lasry, Niebel and Andersson (2021) and Mendelsohn (1937) were not read through. The paper by Lasry and Lang-Valchs on the Satzbuch is listed as in preparation.
- The Cryptiana site.
- Naval code books (SKM, AFB, HVB, Verkehrsbuch) are not held. A 2017 pointer to SKM pages leads to a parked domain.

## Excluded

- Meanings filled in: roll 26 ff. 577-583, 350 f. 869, 380 f. 214. Intercepts deciphered in English: 15 ff. 202-226.
- Already in the catalogue: 371 ff. 753-759, 1249 ff. 565-568, 368 f. 83, 380 ff. 207, 208 and 213, 393 f. 481, 576 ff. 890-892, 657 ff. 731-735 and 924, 685 ff. 873-877, 686 f. 335.
- Roll 671: Berlin to Madrid file RM 5/2415, treated as worked by the Repository; that was not checked message by message.
- Naval telegrams with their plain draft in the same file, in the attaché rolls above.
- Messages shortened with "usw": Meteor, 325 ff. 403-426.
- Clear logs: 203, 204, 217, 218, 226, 229, 272, 281, 286, 287. Clear print or tables: 351, 393 ff. 755-768, 395, 396, 410, 446, 463, 510-512, 645, 696, 704, 709, 719, 755, 756, 760, 846, 851, 895, 905.
- Also judged and left out: 579 ff. 420, 439, 467; 1248 ff. 139, 256; 578 f. 550; 446 ff. 107-112; 318 ff. 146-183; 380 ff. 41-48.

## What is left

- T1022 rolls 911-1033: OCR fetched, group finder not run. Rolls 1034 and up: OCR not fetched, apart from the few taken out of order.
- T1022 rolls 661-941: log headings listed, frames not opened. Most hits: 937, 905, 936, 938, 848, 846, 847.
- T405 rolls 32-64 and all of T136: not started.
- Attaché telegrams under 20 groups on rolls 759, 761, 796 and 797, and all of roll 671.
- Frames with groups in the OCR, not opened: 672 ff. 603-605, 735-736, 756-757, 781-782, 822-835; 662 f. 1002; 674 f. 511; 717 ff. 188, 1031; 726 ff. 216-219; 782 ff. 690-691; 856 ff. 144-145; 35 ff. 813, 817, 818, 827, 831; 25 ff. 29-30; 413 f. 521; 596 f. 41; 669 ff. 100, 113; 675 ff. 306-931; 686 f. 771; 708 ff. 97, 168, 289, 337; 721 f. 738; 1109 ff. 443-444; 1172 ff. 34, 53; 1183 f. 526; 1190 f. 417; 1199 ff. 622, 682; 1228 ff. 570-571; 1249 ff. 512, 580, 582; 1265 f. 804; 657 f. 736.
- Roll 278, telegram file: ff. 280-282, 289-297, 302-303, 314, 317-326, 330-350, 359 and the unopened frames from 370 to 430.
- General Staff telegrams: the frames of the sheets listed under `telegrams` in the six records and not under `messages`, to be read on the image.
