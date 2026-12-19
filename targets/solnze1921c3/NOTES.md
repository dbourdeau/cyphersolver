# SOLNZE C3 · Berzin on Shuman and Lutovinov on Silesia, February–May 1921 (669, 6920)

**Read in part. Key recovered from ciphertext-only.**

[Lutovinov’s No. 461](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-1265.jpg) of 30 May describes a proposed independent Silesian republic on both banks of the Oder. The name of the party is damaged. [Moscow No. 189](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-0614.jpg) and its [continuation](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-0615.jpg) give instructions about Shuman and financing. The close names Berzin and gives 8 May and three seven nine. The intercept sheet is dated 12 May.

**41 strict word occurrences** in S13 and S15, plus **14** on W3 and **10** on 6920. The original reserve assignment failed, with zero words credited. That dispatch is excluded. No original reserve passed for C3. The later test on 6920 is separate. The internal check recovered all ten row starts from S15 alone and again from the return message alone. S13 gives six strict words. Its French names and the proposed verb remain conjectural.

[Moscow No. 3566](texts/6920/en.txt) of 11 February addresses Brodovsky in Berlin. It mentions **Шуман**, asks him to issue 50,000 marks and appears to request two passports for travel to Yugoslavia. A further transfer of one [?million] marks follows. The closing бррзин нр один один восем suggests **Berzin, No. 118**. W3, dated 8 May in the cipher, also concerns Shuman and financing and ends with Berzin, No. 379. Neither the damaged signature nor the identity of the two travellers is certain.

## Sources and extent

NARA RG 59, Central Decimal File 861.00, M316 rolls 40–48, digital copies in RG 64. The US High Commission at Constantinople forwarded the intercepts to Washington. The parallel Polish series is in the Centralne Archiwum Wojskowe, Warsaw, NDWP Division II, I.301.8.660 and I.301.8.663. This edition covers the bodies linked below. Other telegrams on the same sheets are separate.

| ID | Scans | Use | Strict / words | Holes | State | Subject |
|---|---|---|---:|---:|---|---|
| S13 | [M316-042-1260.jpg](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-1260.jpg) | train | 6/17 | 11 | decoded, not read | Fragment of a report on Silesia. The names look like Panafieu and Niessel. The damaged verb cannot establish their policy. |
| S15 | [M316-042-1265.jpg](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-1265.jpg) [M316-042-1266.jpg](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-1266.jpg) | train | 35/83 | 48 | read in part | A proposal for a Silesian republic on both banks of the Oder. The report goes on to a dispute over the plebiscite and the Polish army’s position. |
| W3 | [M316-042-0614.jpg](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-0614.jpg) [M316-042-0615.jpg](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-0615.jpg) | return | 14/32 | 18 | read in part | Instructions about Shuman’s work and financing. The dispatch ends with Berzin, 8 May and an internal 379. The intercept sheet is dated 12 May. |
| 6920 | [663/1 p. 139](https://web.archive.org/web/20200703151708id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_663_1.pdf#page=139) | later transfer | 10/37 | 27 | read in part | Instructions to Brodovsky about Shuman, 50,000 marks and two probable passports for travel to Yugoslavia. The signature, serial and larger amount need repairs. |

Across the complete edition **65 of 169 estimated cipher words** (38.5%), 104 holes. This includes strict occurrences inside fragments. Only entries marked read in part are offered as prose. Allegations and proposals are what the senders reported.

## Key and method

Read the last two digits of each printed group as row and column. Order both digits 1 to 9, then 0. Each row starts with the corresponding letter of **ЗОРИНГАЛЕЦ** and takes ten consecutive letters of the circular alphabet абвгдежзиклмнопрстуфхцчшщьыюя. The starts uniquely maximize training-frequency-weighted agreement with the unrestricted fit. See rotations.tsv.

~~~
   0123456789
0  бцчшщьыюяа
1  сзиклмнопр
2  чопрстуфхц
3  щрстуфхцчш
4  тиклмнопрс
5  цнопрстуфх
6  нгдежзиклм
7  кабвгдежзи
8  флмнопрсту
9  пежзиклмно
~~~

The structural study paired the last two digits of one group with the first two of the next. Repeats suggested the first of these pairs carried the language. The rule selecting the other digits remains unknown. In particular, they have no established null or checking function.

Simulated annealing on S13, S15 assigned a letter to each suffix, allowing homophones. The score combined smoothed Russian letter probabilities with each sign’s frequency among its homophones. The Russian reference was DVP SSSR II, III and V. The unrestricted fit and the row reconstruction appear side by side in cells.tsv. The training count requires intact adjacent groups. A value with zero training count is an extrapolation. A group at the end of a run can still give a letter in the edition.

## Checks and limits

The original key search used the training messages only. A file preview exposed S04, S05 and S10 before fitting. Cluster labels, statistics and some patterns for all five reserves were already known. The order of the local seal and test rests on the contributor’s record. No public freeze or registered holdout is claimed.

The two reserve bodies absent from that preview were S16 (C1, 440 clean units, 27 strict words, mean log score −2.9037) and S18 (C2, 292 units, 20 strict, −2.9096). Each beat all 1,999 shuffles and all 1,999 redeals separately, including on the restricted interior windows (206 and 151 respectively). These are separate tests of their own keys.

W3 was selected by an OCR screen **after** the seal. The internal reviewer transcribed it blind to the working transcription. It is corroboration, with selection bias. On 0615 line 2 read **2584 1232**, giving восьмого in context. Put raised **2173 after 6221** on 0614 line 3. Treat marginal 61, 10/15 and 78 before 6189, 1505 and 7851 as line restarts.

The review’s −3.0818 on 213 clean units reproduces with the raised group omitted (по[в]торяем). Including it as directed gives 217 fields, 214 clean units and **−3.0727**, with 0 of 1,999 shuffles and 0 of 1,999 redeals as high. Both runs are in transfer.json. I withhold повторяем from credit because its order is editorial. That leaves 14 strict words among 20 selected literal words. No key value changed.

[Faizulin, pp. 264–265, note 41](https://history.org.ua/LiberUA/978-966-02-7562-1/978-966-02-7562-1.pdf#page=264) quotes a Prague report of 27 May on Andrukh and the Kyiv bookshop in C1. Prague gives Авраменко and Petliura, Berlin Абраменко and Konovalets. [DVP SSSR IV, pp. 222–223, doc. 153](https://dvp.sssr.su/IV.pdf) of 18 July connects Colonel Freiberg with Ataman Semenov, supporting the damaged name in C2. These are different texts. The reciprocal 409 exchange belongs to C2 and Berzin’s No. 189 to C3. Neither return was used to fit a key.

Earlier decipherment remains **unknown**. British Soviet decrypts survive in [TNA HW 12/20–25](https://discovery.nationalarchives.gov.uk/details/r/C3086420). Their contents are offline. The [US War Department copies, RG 457 6707N](https://catalog.archives.gov/id/23890165), also remain unchecked. See [the searches](PRIOR_ART.md).

The Russian adapter to `docs/_validate.py` passed on all 1,119 assigned suffixes (-3.080, best of six shuffled refits -4.015). The artificial control scored -4.146 (underdetermined). This check scores all assigned letters, including fragmentary passages and any mechanical trailer values. The original transfer tests remove the six-digit ending and break at any damaged pair. For each four-letter window the score is the log probability of its last letter given the first three. Shuffles preserve run boundaries, parity, the order of the two other digits, immediate repeats and block ends in blocks of at most 76. Redeals permute the values of occupied cells. The interior test drops the outer twelve positions at each end and any window touching a repeated or training trigram. A zero exceedance count is a finite-sample result.

### Later transfer to 6920

For 6920 the unchanged C3 table gives ten strict words and seven exact words with rare cells, including Шуман. Of the strict words, переведен and three occurrences of один fall entirely after field 124. The same reserve has rare будет and марок. The February prefixes differ from the May traffic. In 11 of 186 the first two digits agree. The adjacent suffix and following prefix have no digit in common at 127 of 185 joins. No rule is assumed for these prefixes. The screen counts the first four digits of 339933 as a unit. The edition marks the entire trailer and credits none of it.

The [local split](texts/6920/reserve.json) after field 124 predates the route screen on the earlier tape. The first part selected the route. None of 9,999 shuffled refits reached either observed score. The native copy resolves 15 masked digits and changes field 47 from 9091 to 9691 without altering its suffix. The reserve score increased from 0.1307 on the original tape to 0.2241 on the native copy. Each had one held exceedance in 99,999 extended refits, including a score of 0.2308 on the native tape. This longer check qualifies the initial zero count. The corrections came after selection. These are within-message comparisons on previously studied material. No public freeze or correction for screening many messages is claimed.

Run `python targets/solnze1921c3/check6920.py DIRECTORY/III.txt` on the DVP text described below. This checks the earlier tape digest and the strict and rare words after the cut. It permutes only reserved groups of equal length and parity, keeping endpoints and immediate repeats fixed. With the route fixed, no shuffle in 10,000 matched the held score. Each held unit scores the log probability of its letters relative to uniform given the preceding two letters. The model uses the first 650,000 characters of DVP III and adds 0.3 to each trigram count. A gap breaks context and costs 1.5.

## Reading conventions and replay

Each texts subfolder contains a reflowed transcription, a field-by-field decryption, the proposed Russian reading and an English translation. Clear service text is in ⟨ ⟩ with spacing and punctuation normalized. The first date is the sheet date. The cipher has no spaces. Keep и for й and е for ё. Stops, commas and № render тчк, зпт and нр. Other punctuation and capitals are editorial. In the readings […] marks an unread word or a gap of unknown extent and [?word] a doubtful reading or repair. Braces mark literal words with a rare cell. Function words shorter than three letters also receive no credit.

The ledger words.tsv covers every position. Each editorial segment counts once, including broken opening and closing groups, except for the three service signs and the trailer 3399 33 or 3399 34. A damaged compound or unknown-length gap counts as one segment unless divided explicitly. These are estimated word boundaries. To count strictly a word must have three or more letters, intact four-digit fields, no supplied letter or doubtful identification and at least two training occurrences of each suffix. The frequency threshold was chosen after decoding. In division.tsv a tilde withholds a segment and ! separates the trailer. The grid retains its raw key output.

Run `python targets/solnze1921c3/replay.py` and `python docs/_replay.py solnze1921c3 --check`. The first checks Cyrillic directly, including the strict ledger, translation markers and hashes. The site checker uses reversible Latin pairs and checks unchanged words. Its word totals include short and rare forms. Use the ledger for the strict count. Run `python targets/solnze1921c3/ru_validate.py` with and without `--control` for the whole text.

For the score replay, extract [II](https://dvp.sssr.su/II.pdf), [III](https://dvp.sssr.su/III.pdf) and [V](https://dvp.sssr.su/V.pdf) using `pdftotext -layout` to II.txt, III.txt and V.txt. Run `python targets/solnze1921c3/scores.py DIRECTORY` with NumPy. windows.json fixes the normalized corpus digest, the generator state per test and the excluded zero-based positions in the clean stream. The exclusion list includes trigrams seen anywhere in the original training corpus. The file transfer.json records the results separately.

## Transcription doubts

- 6920 (663/1, p. 139) - read: 0897 at 30, 9691 at 47, 3025 at 50, 0175 at 62, 7352 and 4388 at 83–84, and 2832 at 100. Checked: image, decode, transcription. The possible 9025 at field 50 would leave the decoded suffix unchanged. The third digit at 100 is cramped. The verb stays doubtful. At 172, 174 and 182 the readings 2917, 4579 and 5566 give о, и and и. The header says w 155 although 186 groups precede 339933. The final field is split as in W3 for the ledger alone.
- S13 (NARA M316-042-1260) - read: see tape.txt and decode.tsv; checked: image, decode. Leading fade of unknown extent. Retain ?533, 647?, 0?01 and 867?. The raised 9 does not resolve the overwritten group.
- S15 (NARA M316-042-1265/1266) - read: see tape.txt and decode.tsv; checked: image, decode. The indicator is blacked out. Retain 86?6, 099?, 035?, 173? and ?873. The two printed sheets end in 3399 34.
- W3 (NARA M316-042-0614/0615) - read: see tape.txt and decode.tsv; checked: image, decode. Split B and N spacers. Preserve 7672 under a raised 2. Read 2584 1232 on 0615. The placement of 2173 and the omitted line starts are documented above. Keep 2220/S separate.

## Remaining gaps

- 6920 - blocker: illegible. No parallel resolves the given names, damaged signature, final digit of the internal serial or беопа. Field 100 is cramped. The literal text has сроехать.
- S13 - blocker: illegible. The beginning is clipped and the verb is damaged. The general’s name has no secure letter-by-letter confirmation.
- S15 - blocker: no-key-material. A blacked-out indicator and damaged party name, modifiers and ending have no intact parallel or checked period key.
- W3 - blocker: too-short. An isolated insertion and short marginal starts leave ordering uncertain. No second reception or clear copy settles the opening or the damaged first serial.
- Other digit pair and service groups - blocker: no-key-material. No operating instructions explain their selection, the short prefixes or the terminal material.
- Period readings - blocker: needs-physical-access. TNA HW 12/20–25 and RG 457 6707N are offline.

## Escalation

- [x] siblings — screened the other M316 rolls with fixed tables and searched the Polish register for matching groups. Separate receptions and post-selection are identified above.
- [x] clear-pages — checked related clear telegrams, endorsements and the diplomatic correspondence. No exact parallel was identified.
- [x] known-keys — checked the 631 solved-cipher books and earlier Kopp and Krassin work. No matching table was found.
- [x] print — checked Russian collections, the Polish print index and book searches. See PRIOR_ART.md for limitations.
- [x] key-rebuild — compared unrestricted assignments with the row pattern and tested unchanged assignments on other traffic.
- [x] retry — the internal review revisited doubtful groups against enlarged frames and checked letter assignments. Uncertain readings stay marked.

## Credit and disclosure

Craig Vander Galien. Daniel Bourdeau and the Cyphersolver project identified the traffic and published the earlier [Kopp investigation](https://cyphersolver.com/kopp1921.html). Thanks to the intercept staff at Constantinople and in Poland, NARA, CAW-WBH, the Internet Archive, the editors of the Soviet diplomatic documents, Yaroslav Faizulin, Wikipedia contributors, tttzqw with Gemini 4 Carbon for the Stomoniakov corpus, and the Rewolucja, NATISK and Konsul contributors for the Russian validation and replay methods.

AI disclosure. OpenAI Codex recovered the keys, proposed readings and prepared the edition. Google Gemini worked on the structural analysis, checked readings and retranscribed selected scans. Claude Code coordinated the work. All model reviews were internal.

Human review: Craig Vander Galien reviewed this reading. This statement applies to the earlier edition. The additional reading of 6920 has had internal model review.

## Write-up check (15 Dec 2026)

- Headline share: 59 of 152 estimated cipher words (38.8%), the documents counted as read in part only (README, "A reading must read"). The 65 of 169 above includes the documents marked decoded, not read.
- replay.py no longer hashes profile.json or NOTES.md (ledger files that change after the edition); the other hashes are kept.
- M316-042-0614 opened: the clear heading of No. 189 reads MAASENSTRASSE (the files had LAASENSTRASSE; corrected). The opening groups agree with texts/W3/tape.txt. Page crop cut from this frame.
- Portraits: Lutovinov (Commons "File:Lutovinov YuKh.jpg", public domain) and Chicherin, for No. 461.
