# SOLNZE C4 · Kopp and the Moscow return traffic, April–May 1921 (669, 6482, 9226)

Status: decoded, not read (8 of 76 words, 10.5%, across all four decoded, not read telegrams on the strict count)

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Read in part. Key recovered from ciphertext-only.**

**Only two strict words per telegram.** Of 33 selected literal words, eight meet the frequency and transcription rule. The evidence supports the table more strongly than the proposed sentences.

- [Kopp No. 320, 2 May, catalogue 6482](https://web.archive.org/web/20200704084659id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=67) contains украинскаго вопроса. Only вопроса in that phrase clears the threshold. The other strict word is прошу.
- [No. 303, 29 April, lower item](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-0265.jpg) reports receipt of Swedish kronor. The number words два пять are left separate. [Catalogue 9226](https://web.archive.org/web/20200706011032id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_663_2.pdf#page=64) is a second copy, numbered like 503. Only шведских and один qualify.
- [2 April, upper item](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-041/M316-041-0778.jpg) asks about what may be a planned mobilization. The country, the reading of мобинизация and the name at the end are uncertain. Only какие and два qualify.
- [6 April, upper fragment](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-041/M316-041-0787.jpg) gives он появится в берлине с ним. Only все and апреля qualify. It is **decoded, not read**. The [Lejava reading](https://cyphersolver.com/lejava1921.html) covers the separate alphabetic telegram below.

## Sources and extent

NARA RG 59, Central Decimal File 861.00, M316 rolls 40–48, digital copies in RG 64. The US High Commission at Constantinople forwarded the intercepts to Washington. The parallel Polish series is in the Centralne Archiwum Wojskowe, Warsaw, NDWP Division II, I.301.8.660 and I.301.8.663. This edition covers the bodies linked below. Other telegrams on the same sheets are separate.

| ID | Scans | Use | Strict / words | Holes | State | Subject |
|---|---|---|---:|---:|---|---|
| S05 | [660_4-067.jpg](https://web.archive.org/web/20200704084659id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=67) | train | 2/13 | 11 | read in part | A conditional request for instructions concerning the Ukrainian question. The name and preceding qualifier are uncertain. |
| V01 | [M316-042-0265.jpg](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-0265.jpg) [Warsaw](https://web.archive.org/web/20200706011032id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_663_2.pdf#page=64) | train | 2/10 | 8 | read in part | Receipt of Swedish kronor. The number words are kept separately. The token before the verb remains unexplained. |
| 041-0778 | [M316-041-0778.jpg](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-041/M316-041-0778.jpg) | selected reserve | 2/26 | 24 | read in part | An inquiry apparently about a possible mobilization. The country, qualifiers, sender and serial are uncertain. |
| 041-0787 | [M316-041-0787.jpg](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-041/M316-041-0787.jpg) | screen | 2/27 | 25 | decoded, not read | A man is expected in Berlin. His identity and the instructions are damaged. |

Across the complete edition **8 of 76 estimated cipher words** (10.5%), 68 holes. This includes strict occurrences inside fragments. Only entries marked read in part are offered as prose. Allegations and proposals are what the senders reported.

## Key and method

The last two digits give row and column, each ordered 1 through 9, then 0. Each row runs for ten letters in the circular alphabet абвгдежзиклмнопрстуфхцчшщьыюя. The initials **ФОЛОМЕИВАР** rotate ВАРФОЛОМЕИ by three positions. No identification of a person follows from that word.

~~~
   0123456789
0  щрстуфхцчш
1  яфхцчшщьыю
2  чопрстуфхц
3  флмнопрсту
4  чопрстуфхц
5  хмнопрстуф
6  пежзиклмно
7  тиклмнопрс
8  мвгдежзикл
9  кабвгдежзи
~~~

The structural study paired the last two digits of one group with the first two of the next. Repeats suggested the first of these pairs carried the language. The rule selecting the other digits remains unknown. In particular, they have no established null or checking function.

The highest average conditional four-letter log score on S05 and V01 selected the rotation. The reference corpus was DVP SSSR II, III and V. See rotations.json for the ten scores and cells.tsv for the sealed letter and count per suffix. The training count requires intact adjacent groups. A value with zero training count is an extrapolation. A group at the end of a run can still give a letter in the edition.

## Checks and limits

An internal Gemini review had already proposed the word on S05, applied it to V01 and flagged 041-0778 before the local seal. The ten rotations were compared on S05 and V01 alone. The choice and cell counts were fixed before the transfer run. The selected 041-0778 is outside the fit, with prior exposure. The roll search then identified 041-0787, also a selected example. Neither is a random reserve. No public freeze or registered holdout is claimed.

A fit with no keyword input recovered all ten row starts on S05 alone, all nine observed rows on 041-0778 alone and eight of ten on 041-0787 alone. The last fit missed rows 2 and 0. The training pair has 137 clean units. Only 35 of 100 cells occur twice or more, and 41 never occur.

In the corrected 041-0778 text, 32 of 166 clean units use cells absent from training. Randomizing just those cells, with all observed values fixed, gave zero ties or wins out of 1,999 for each of two draws, uniform and weighted by Russian letter frequency. On 041-0787 the corresponding counts are zero and three. Among **20,010** tables from ten rotations of each of 2,000 frequent ten-letter forms in DVP II, III and V and the proposed word, this rotation ranked first on the training pair and on each Moscow item separately. This is a reproducible comparison within the training language corpus. The proposal was already known.

The 041-0778 internal transcription comparison settled 2987, 8879, 1952 and 5888 at positions 17, 51, 83 and 174. The scan retains 1475 at 114. The first three fixes restore literal основание, намечается and установить. None earns strict credit. The original 162 clean units score −2.7676. With the four fixes 166 score −2.7131. The interior check on the corrected text and on 041-0787 gives zero ties or wins in 1,999 restricted shuffles for each.

V01_collation.tsv records both copies by position. The Warsaw sheet gives 3723 against 3733 and has a raised 3 over the last digit of 3642. I omit an apparent cancelled repeat of 7395 and record the correction as 3643. The American overstrike 27?1 is printed as 2701 in the edition on the Warsaw evidence. The training counts still use 27?1. A shared copy source is possible. The copies earn one count.

The [other sheet linked under 6482](https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=60) is addressed to Polpred Riga and headed Nr 464 SWET. It has five-digit groups and a 30 May closing. It cannot complete Kopp No. 320.

Earlier decipherment remains **unknown**. British Soviet decrypts survive in [TNA HW 12/20–25](https://discovery.nationalarchives.gov.uk/details/r/C3086420). Their contents are offline. The [US War Department copies, RG 457 6707N](https://catalog.archives.gov/id/23890165), also remain unchecked. See [the searches](PRIOR_ART.md).

The Russian adapter to `docs/_validate.py` passed on all 474 assigned suffixes (-3.105, best of six shuffled refits -3.492). The artificial control scored -3.655 (underdetermined). This check scores all assigned letters, including fragmentary passages and any mechanical trailer values. The separate transfer tests remove the six-digit ending and break at any damaged pair. For each four-letter window the score is the log probability of its last letter given the first three. Shuffles preserve run boundaries, parity, the order of the two other digits, immediate repeats and block ends in blocks of at most 76. Redeals permute the values of occupied cells. The interior test drops the outer twelve positions at each end and any window touching a repeated or training trigram. A zero exceedance count is a finite-sample result.

## Reading conventions and replay

Each texts subfolder contains a reflowed transcription, a field-by-field decryption, the proposed Russian reading and an English translation. Clear service text is in ⟨ ⟩ with spacing and punctuation normalized. The first date is the sheet date. The cipher has no spaces. Keep и for й and е for ё. Stops, commas and № render тчк, зпт and нр. Other punctuation and capitals are editorial. In the readings […] marks an unread word or a gap of unknown extent and [?word] a doubtful reading or repair. Braces mark literal words with a rare cell. Function words shorter than three letters also receive no credit.

The ledger words.tsv covers every position. Each editorial segment counts once, including broken opening and closing groups, except for the three service signs and the trailer 3399 33 or 3399 34. A damaged compound or unknown-length gap counts as one segment unless divided explicitly. These are estimated word boundaries. To count strictly a word must have three or more letters, intact four-digit fields, no supplied letter or doubtful identification and at least two training occurrences of each suffix. The frequency threshold was chosen after decoding. In division.tsv a tilde withholds a segment and ! separates the trailer. The grid retains its raw key output.

Run `python targets/solnze1921c4/replay.py` and `python docs/_replay.py solnze1921c4 --check`. The first checks Cyrillic directly, including the strict ledger, translation markers and hashes. The site checker uses reversible Latin pairs and checks unchanged words. Its word totals include short and rare forms. Use the ledger for the strict count. Run `python targets/solnze1921c4/ru_validate.py` with and without `--control` for the whole text.

For the score replay, extract [II](https://dvp.sssr.su/II.pdf), [III](https://dvp.sssr.su/III.pdf) and [V](https://dvp.sssr.su/V.pdf) using `pdftotext -layout` to II.txt, III.txt and V.txt. Run `python targets/solnze1921c4/scores.py DIRECTORY` with NumPy. windows.json fixes the normalized corpus digest, the generator state per test and the excluded zero-based positions in the clean stream. The masks exclude training trigrams from S05 and the original masked V01. Run `python targets/solnze1921c4/controls.py DIRECTORY` from the repository root with the same DVP files. This repeats the free row fits, real-word rankings and unseen-cell randomizations in controls.json. The public replay uses the DVP word list because the Stomoniakov sample alone has too few distinct ten-letter words to reconstruct the internal review’s list. It uses the latter sample for letter weights. The ten rotations of each candidate are scored separately. The script restores the four original readings for the pre-correction comparison. The file transfer.json records the results separately.

## Transcription doubts

- S05 (CAW I.301.8.660/4 p.67 (cat #6482)) - read: see tape.txt and decode.tsv; checked: image, decode. The first group is ?596. At 61 the short foot and uncrossed shape give 6126 in place of the earlier 6176. Compare the crossed sevens in 5787 and 7455. The paper is registered 5 May.
- V01 (NARA M316-042-0265 lower (+ CAW 663/2 p.64, #9226)) - read: see tape.txt and decode.tsv; checked: image, decode. Keep 303 on the US copy and apparent 503 in Warsaw. The second copy supplies 2701 at slot 32, giving черигу with its meaning still open. Keep 32267 intact.
- 041-0778 (NARA M316-041-0778 upper) - read: see tape.txt and decode.tsv; checked: image, decode. The clear number appears to be 89 or 69. The four corrections and retained 1475 are listed above. Retain the solid overprint and 111?, 4?52 and 2??1. The crossed line stubs do not supply extra groups.
- 041-0787 (NARA M316-041-0787 upper) - read: see tape.txt and decode.tsv; checked: image, decode. The opening loss, the dotted field in line five and the cut final line remain marked. Follow the eleven visible rows in image order. The alphabetic message below has its own heading.

## Remaining gaps

- S05 - blocker: no-key-material. No surviving clear counterpart identifies the person or the qualifier before the Ukrainian question. The other sheet linked in the catalogue is a different telegram.
- V01 - blocker: too-short. Both copies lack a clear equivalent for черигу and the wording does not settle how to interpret the number.
- 041-0778 - blocker: illegible. An overprint and several doubtful groups interrupt the request. No parallel establishes the country, the classes or the signature.
- 041-0787 - blocker: illegible. Static took the start and the bottom line is clipped. The person and the instructions remain unresolved.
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

Human review: Craig Vander Galien reviewed this reading.

## Write-up check (15 Dec 2026)

- Headline share (15 Dec 2026): 6 of 49 estimated cipher words (12.2%), the documents then counted as read in part only. Since 1 Jan 2027 all four documents are decoded, not read, and `profile.json` carries the all-texts decoded share, 8 of 76 (10.5%).
- replay.py no longer hashes profile.json or NOTES.md (ledger files that change after the edition); the other hashes are kept.
- M316-041-0778 opened and the page crop cut from it. No image of the CAW pages is published.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp to Georgy Chicherin, 2 May 1921](https://www.ww1ciphers.com/m/15302). 82% of the words of his text stand without brackets. Our own key on our own transcription gives 29% letter for letter. State kept.
