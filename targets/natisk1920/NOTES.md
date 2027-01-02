# Ten Soviet NATISK field radiograms, July–August 1920

Status: read in part.

Pairs of digits represent Russian letters. The operator regrouped the stream into five-digit fields. Contemporary Polish interlinear glosses on 6978 (pp. 72–74) and the opening of 6980 supply the table; the latter adds 64 = щ. Pair boundaries may restart after a transmitted stop or zero padding. All ten telegrams use the one table, so they share one folder. Two of them, 7077 (3 July) and 6999 (10–11 August), use it with every number one lower: the letter of a written pair p is the table letter at p + 1 (shift 1). A third, 6979 (5 July), has 97 subtracted from every pair (shift 3). 6999 names the cipher in its text ("вышлю шифр натиск"), and "Natisk" is pencilled on the 7077 form.

| Catalogue | Date | Correspondents | Cipher words read | State | Contents |
|---|---|---|---:|---|---|
| 6978 | 2 Aug 1920 | Vilumson, 3rd Cavalry Corps → Fourth Army command | 17 of 38 | read in part | The corps is in a critical position: ammunition is used up, the mobile artillery supply column cannot keep up, and repeated requests to the army went unanswered. |
| 6980 | 14–15 Jul 1920 | 12th Army chief of staff Seda[chev], 8 NQ → TVUE | 16 of 61 | decoded, not read | The writer tells Golikov to pursue the enemy toward Kovel and asks where the 71st Brigade is. |
| 6991 | 16–17 Jul 1920 | 8 NQ → 5 LS, personal names unknown | 43 of 117 | decoded, not read | The staff is to leave equipment in Olevsk to keep contact with army headquarters, then leave for Sarny on 17 July and arrive by midnight on 18 July. |
| 7078 | 31 Jul 1920 | Radio chief and military commissar, 8 NQ → TOV | 7 of 18 | decoded, not read | Radio station number six [one] six has opened at Kolki. |
| 6993 | 17–18 Jul 1920 | 8 NQ → 7 OV, relayed from Lwów | 6 of 25 | decoded, not read | A river crossing by the 19th Brigade of the 7th Division under machine-gun fire; most of the text is supplied. |
| 7000 | 2–3 Aug 1920 | 1 OZ → 3 RU, political chief of the Western Front | 6 of 68 | decoded, not read | A request for political staff for the corps tribunal and special department; most of the text is supplied. |
| 7001 | 11–12 Aug 1920 | 3rd Cavalry Corps, commissar Paverman, 1 TK → 3 LN | 27 of 83 | decoded, not read | Paverman's report on the 15th Division on 11 August; the exact words are mostly numbers and do not build sentences on their own. |
| 7077 | 3 Jul 1920 | 6th Division, Keppen and Chernov → chief of staff, 3rd Army | 16 of 23 | read in part | The army order reached the division staff at four o'clock on 3 July (shift 1). |
| 6979 | 5 Jul 1920 | Soviet field stations 7 OG 9 IZ 7 GZ AE 2 WL → Seventh Army relay 303 (Wilno) | 10 of 42 | decoded, not read | An operational report: units crossed the Berezina by ten o'clock and continue the advance on a village (shift 3; frozen table only, the contributor's eight cells not counted). |
| 6999 | 10–11 Aug 1920 | 1 TK → 6 UR | 19 of 31 | read in part | The new cipher "Revolution" has not arrived; the sender asks for it and will then send off the cipher "Natisk" (shift 1; rows 3–5 glossed in 1920). |

In the three counted telegrams (6978, 6999, 7077), 52 of 92 cipher words are read (56.5%); across all ten telegrams, 167 of 506. Each exact word of the unglossed pair streams (`strict_words.tsv`, and `word_spans.tsv` for 6978) is one read word; the other pair letters count as one hole per L letters in each run, rounded, where L is the mean length of the telegram's exact words. The glossed opening of 6980, the glossed frame of 6978 and the glossed rows 3–5 of 6999 are read from the contemporary decipherment and left out. Seven telegrams (6980, 6991, 6993, 7000, 7001, 7078 and 6979) are decoded, not read, and are not counted. `replay.py` measures these figures and checks them against profile.json.

The annotated pair correspondences are transcribed from pp. 72–74 of CAW I.301.8.670/2. The replay derives the table from these annotations before testing it on 6980. [WBH source](https://web.archive.org/web/20200704021115id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_670_2.pdf#page=72).

## 6978, Vilumson to Fourth Army command, 2 August 1920

Polish personnel wrote Russian glosses over the beginning and end of the intercept. The opening gloss alone supplies 24 pairs; it predicts 36 of the 45 letters of the closing gloss (the best of 1,000 within-line shuffles reaches 12). With the closing gloss added, the table reads 196 of the 214 slots of the unglossed middle passage, from the end of *положении* to the start of the signature, which gives 17 exact words. The middle passage is therefore read with a key recovered from the adjacent plaintext; the glossed frame is read from the contemporary decipherment. G. D. Gai printed a shorter version of the radiogram (no. 1033) in *На Варшаву!* (1928), appendix 7; it was found after the middle passage had been read, and it helped check the table and the sense. The sentence about the mobile artillery supply column is in the CAW strips and not in Gai. [Russian](telegrams/6978/reading.md) · [English](telegrams/6978/translation.md) · [pair output](telegrams/6978/decoded_pairs.tsv) · [transcription](telegrams/6978/transcription.tsv) · [second transcription](telegrams/6978/second_transcription.txt).

## 6999 and 7077, the table at shift 1

Claude Fable 5.2 found that two telegrams the table did not read at its own numbers read with every number taken one lower. 6999 (CAW I.301.8.672/3 p. 3, 10–11 August 1920, 1 TK → 6 UR) carries a pencil decipherment by the Polish cipher office above rows 3–5; set against the row below it, two digits per letter, it fits without contradiction, and its values are the table's values minus one (о 74 for 75, а 52 for 53, н 83 for 84, р 33 for 34, т 31 for 32). The unglossed rows say that the sender has still not received the new cipher "Revolution", asks for it urgently, and will send off the cipher "Natisk" as soon as it comes. 7077 (I.301.8.648/1 p. 3, a Hughes tape of the Mińsk station, 3 July 1920) is the 6th Division's receipt of the 3rd Army's order at four o'clock on 3 July, signed by the divisional chief of staff Keppen and the commissar Chernov. [6999 Russian](telegrams/6999/reading.md) · [English](telegrams/6999/translation.md) · [7077 Russian](telegrams/7077/reading.md) · [English](telegrams/7077/translation.md).

The frozen table is used unchanged; only the shift differs. `replay.py` checks the shift two ways. Over all 100 shifts, shift 1 gives a table value to 205 of the 223 pairs of 6999 (best other shift 129). For 7077 the form has no gloss, so shift 1 rests on the pair-value scan (127 of 132 pairs, best other shift 73) and the pencilled name “Natisk” on the form. On the 6999 gloss, the table at shift 1 gives 56 of the 57 gloss letters whose pair has a value (62 letters in all; best other shift 4); the one disagreement is the в of революция, where the table gives ц. The reading lane added further values (ф 13, в 28, в 48, е 07, н 85, г 54, у 68 at table numbers); four of them stand under the 6999 gloss (ф, в 28, е 07, н 85). They are not added to the shared table, which would change the other telegrams' output: the letters that need them are bracketed and counted as holes. With the lane's values the counts would be 22 of 32 (6999) and 18 of 23 (7077), as an OpenAI GPT-6.2 Sol review recounted them.

Each tape is cut into segments (`segments.txt`): cipher pairs, zero pads, figures sent in clear, digits not received, and in 7077 one group sent wrongly and repeated (68370, then 69370), which is left out. The replay checks that the segments hold exactly the digits of `transcription.txt`, in order. The pair phase restarts after each clear figure or pad.

Grzegorz Nowik (2004) quotes the 6999 request and the promised return of NATISK in Polish, extending beyond the pencil gloss on the tape. The edition contributes the digits and partial Russian wording of the surviving cipher runs, including the distinction between the gloss and the reading made with the frozen table at shift 1. No matching print excerpt was found for 7077 in Nowik or in the indexed parts of *Bitwa o Ukrainę*. [Publication evidence](PRIOR_ART.md#polish-editions-for-6999-and-7077).

## 6979, radiogram no. 200, 5 July 1920, the table with 97 subtracted

ragEWHeG (Maksym Sniezhko, issue #2170, with Claude) found that the main text of radiogram no. 200 (CAW I.301.8.669 part 1, pp. 39-40; heading `7 og 9 iz 7 gz ae 2 wl = 11 nr 200 95 gr 0507 1145`, relayed from Wilno by the Seventh Army, relay 303 of 5 July 16:30) reads with this folder's table once 97 is subtracted from every written pair, which is shift 3 in the notation above. He found the constant by screening all 100 constants and the book's zmienniki against the book tables. `replay.py` checks it the same way as 6999 and 7077: at shift 3 the frozen table gives a value to 162 of the 178 pairs of the 75 main groups (the best other shift gives 91). The 17 four-digit groups before the main text and `688 0320 326241` are not part of this system and were not tried against any table. The Russian is an operational report: by ten o'clock on 5 July units of six... brigades crossed the Berezina and continue the advance on a village; the commissar signs. The date fits the Berezina crossing of the Western Front's July offensive (the contributor's fit; not checked against a source here).

Counted with the frozen table alone, 10 exact words are read (к, десяти, июля, части, шесть, бригад, через, реку, на, военком), 42 cipher words with 32 holes. The contributor adds eight cell values (`evidence/6979-cells.tsv`: 54 а, 87 с, 83 а, 92 н, 72 и, 86 я, and 59 г and 79 б, which the frozen table already has); with them he reads ОПЕРАТИВНАЯ, ЧАСАМ, ПЯТАГО, ПЕРЕПРАВИЛИСЬ, НАСТУПЛЕНИЕ too. They are not added to the shared table, which would change the other telegrams' output (the rule of this folder for lane values), so the letters that need them are holes here. [Russian](telegrams/6979/reading.md) · [English](telegrams/6979/translation.md) · [transcription](telegrams/6979/transcription.txt) · [pair output](telegrams/6979/decryption.tsv).

## Fuller readings of 30 December 2026 (issue #5355)

Tarruck Wheeler went through the telegrams again with two more table values, 58 = х and 13 = ф, and with a rule that
cuts the figures into pairs again after a lost or added figure. George Lasry's table for this cipher
(https://www.ww1ciphers.com/code/soviet-natisk, December 2026) has both values, and also 85 = н, as the contributor
reports; the review did not open that page. The texts of 6979, 6980, 6991, 6993, 6999 (the end), 7000 and 7001 are in
[fuller_2026-12-30/readings.md](fuller_2026-12-30/readings.md), with the letters the table does not give in brackets.
`python targets/natisk1920/fuller_2026-12-30/check.py` finds 175 of their 351 words in the key output as printed (6980 28 of 56,
its glossed opening included; 6991 64 of 106; 6993 15 of 38; 7000 9 of 39; 7001 36 of 61; 6979 11 of 32; 6999 12 of 19).

These figures are counted on the printed texts and are not comparable with the 52 of 92 counted (167 of 506 overall) above, which `replay.py`
counts with the frozen table. That figure, the frozen table and the class stay as they are. In 6980 the earlier guess
Костополь is dropped: the figures give Городок and Стобыхва. The contributor's own count by the folder's rule (221 of
497 over all ten telegrams) was not reproduced.

## Verification

The Polish printings (Nowik 2004; *Bitwa o Ukrainę* 2020) give a check on the readings of 6980, 6991, 6993, 7000 and 7001 once the full pages are read; they were not used to build the table. The table from 6978 predicts 37 of 38 letters on the 6980 gloss, including all 37 it covers; in 1,000 within-line shuffles the best match is 15. On independent copies of 6991, 6993, 7000 and 7001 the fixed key beat 500 randomized keys on Russian trigram gain (`python3 targets/natisk1920/check_blind.py`). 7078 was read with the same table and its independently copied body agrees in all 39 tokens. The independent copy of the 6978 middle passage agrees with the primary in all 98 tape tokens.

Run `python3 targets/natisk1920/replay.py` from the repository root. The local freeze has no external timestamp.

For 6993 the edition covers p. 132, and for 7001 pp. 23–24, the portions the catalogue specifies. For 6991 only позднее is credited in the group of letters непозднее.

## Transcription doubts

- 6978, p. 73 strips 4–5 - read: four followed by a correction mark, then a short group 1758; checked: image, decode, transcription; both features stay in the digit stream and no digit is supplied.
- 6978, p. 73 strips 7 and 9 - read: 90965 and 58091 after the two explicit retransmission marks; checked: image, decode, transcription; the diplomatic file keeps both attempts.
- 6978, p. 74 closing - read: и for pair 62; checked: image, decode; the closing gloss writes й once for the same pair; the table keeps the opening value.
- 6980, p. 31, lines 9–15 - read: 1 / 53623, 46518, 162320; checked: image, decode, transcription; the independent copy omits the isolated 1, gives 45318 and reads 62320; the primary transcript keeps them.
- 6991, pp. 27–30 - read: ? for the lost digits; checked: image, decode, transcription; short fields receive question marks only for five-place alignment.
- 6993, p. 132 - read: 31??? and 6200; checked: image, decode, transcription; a clipped group and a short field mark boundaries.
- 7000, p. 10 - read: ? where crossed out; checked: image, decode, transcription; pencil, a red reading and the coloured service stroke obscure the lower groups.
- 7001, pp. 23–24 - read: overlong field kept; checked: image, decode, transcription; pairs restart at each manuscript row.
- 7078, p. 6 - read: zero pads kept; checked: image, decode, transcription; the independent copy agrees on all 37 number groups and both stops.
- 6999, p. 3, row 3 group 1 and row 4 groups 2 and 4 - read: 525?5, 77261, 23333 (last digit typed over); checked: image, decode (review); the gloss confirms й and р there; the earlier copy had 77281 and 2333?.
- 6999, p. 3, row 9 group 3 and row 10 group 5 - read: 79??? and 21?? 33; checked: image, decode, transcription; three digits not received, two struck out; the decode leaves these pairs unread.
- 7077, p. 3, strip 5 - read: 02435, then "..1.1. op" in clear, then 83526; checked: image, decode (review); the clear op is not cipher.
- 7077, p. 3, strip 4 - read: 68370 69370; checked: image, decode (review); the first group is a wrong sending repeated correctly and is left out.
- 6979, pp. 39-40, groups 2951?, 7781?, 931?9, 61?81, 11?40, 5960?, 1?956, 5781? - read: printed 29515, 77815, 93159, 61581, 11640, 59605, 15956, 57815 with a typed 5 or 6 overstruck or blended; checked: image (13 Dec 2026), decode; the digit is left as ? in the transcription as in the issue; the pair is unread.
- 6979, p. 39, group 9600 - read: ?9600; checked: image, decode; printed with four digits, the lost digit is placed first as in the issue (a conjecture).

## Remaining gaps

- 6979, the 17 four-digit groups and `688 0320 326241` before the main text - blocker: not-attempted; they are not the pair system of the main text; no table or additive was tried on them here.
- 6979, the lost digit of the group printed 9600 and eight 5/6 blends marked ? - blocker: illegible; the placement of the lost digit is the contributor's conjecture (with it the pairs of the rest stay in one alignment); no other copy of the radiogram is known.
- Pairs with no value in the table (for example the pair supplied as х in Олевске необ[х]одимые and in [ч]еты[р]е) - blocker: too-short; these pairs occur neither in the Polish glosses nor in Gai's text, and they occur too few times in seven short telegrams to fix a value; the values the sense suggests are supplied in brackets and counted as holes. Two of them, 58 = х and 13 = ф, are used in the fuller readings of 30 December 2026.
- Clipped groups, short fields and digits under pencil, red ink or the service stroke (6980, 6991, 6993, 7000) - blocker: illegible; checked on the scans; no other copy of these strips exists except the independent transcriptions already compared.
- 6993, 7000 and 7001, the passages beyond the exact words - blocker: too-short; with the unvalued pairs and the uncertain pair phase after restarts, the exact words do not build sentences; these three are marked decoded, not read.
- 6978, the damaged serial and minute - blocker: illegible; the tape is damaged there; Gai prints the serial 1033, which is not counted as read.
- 6999 and 7077, pairs with no value in the table at shift 1 (ф in шифр and шифром, у in получении, в in ваша and военком, г in десятаго) - blocker: too-short; they occur in no gloss but that of 6999 itself and in too few places to fix a value for the shared table; the letters the sense needs are bracketed and counted as holes.
- 6999, the lost beginning, three digits of row 9 not received and the damaged end of row 10 - blocker: illegible; the operator typed "Początku brak" and dots for the digits not received; no other copy of the radiogram is known.

## Escalation

- [x] siblings — The same pair table reads nine intercepts; the 6978 sheet and the opening of 6980 supply its values; 6999 and 7077 read with it at shift 1, and the 6999 gloss confirms the shift.
- [x] clear-pages — Compared the printed and pencilled interlinear text with the unglossed strips and with the adjacent dispatches.
- [x] known-keys — Applied the historical table rebuilt from 6978 and the first strips of 6980.
- [x] print — Compared Gai (1928) and the July directives as recorded in PRIOR_ART.md. For 6999 and 7077, the Google Books feed was searched in Russian and Polish, with Zenodo, GitHub and Cyphersolver also checked on 12 December 2026. Nowik (2004) quotes 6999 in Polish. Part 3/1 of *Bitwa o Ukrainę* could not be consulted in full. Nowik (2004) and *Bitwa o Ukrainę* part 3/2 (2020) also print Polish versions of five of the seven telegrams (6980, 6991, 6993, 7000, 7001), found on 12 Dec 2026 from snippets only (issue #2010); the full pages are not read. The *Bitwa Warszawska* volumes remain unchecked.
- [x] key-rebuild — On 6980 the earlier table predicts every covered letter before one entry is added from the gloss; values suggested only by context are not added to the table.
- [x] retry — Replayed the independent and primary copies; alternate phases and inferred values are left out of the exact count.

## Source

The archive, shelfmarks, scan links, page ranges and PDF digests are listed in [sources.tsv](sources.tsv). The Russian editions and English translations are under [telegrams](telegrams/). Brackets mark conjectural letters, words and expansions. A bare ellipsis marks damage of unknown extent.

Polish radio-intelligence personnel supplied the intercepts and the glosses. G. D. Gai's 1928 text of 6978 is credited as a key or decipherment used. Daniel Bourdeau catalogued and vetted the targets; Marek Grajek described the collection. The shift of 6979 and its first reading are by Maksym Sniezhko (@ragEWHeG) with Claude (issue #2170, 13 Dec 2026); the maintainers' review replayed the decode, and the groups were compared with the scan. AI tools (Codex, Claude, Gemini) were used under Craig Vander Galien's direction; responsibility rests with him. For 6999 and 7077, Claude Fable 5.2 found the shift and read both from the scans; an internal review by OpenAI GPT-6.2 Sol re-read the disputed groups and replayed every segment; Claude Opus 5.5 packaged them with the frozen table. [Gai, appendix 7](https://djvu.online/file/rDKfaM4WzDMnW) · [Grajek](https://ecp.ep.liu.se/index.php/histocrypt/article/download/158/114/57).

## Write-up check (11 December 2026)

- The site page was written from this file and profile.json; every figure on it was recomputed from them. No new search, key attempt or escalation step was run for the page.
- Statistical token-key test: recorded as not applicable (the table comes from glosses on the same sheets and no pairs file was made); the gloss test on 6980 and the shuffled controls above are the checks.
- No crop of the scans is on the page: the reuse terms of the CAW-WBH PDFs are not stated and no copy is held in the repository, so the page links the public archived PDFs. The "watch it decipher" figure is built from the 6978 middle (`decoded_pairs.tsv`, 214 pairs, 18 with no table value).
- `replay.py` is this folder's own check script, not a `docs/_replay.py` adapter (no `mechanical()` or `reading()`), so `python docs/_replay.py natisk1920` cannot run it.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [CAW-WBH, I.301.8.671/1, p. 131, 17–18 July 1920](https://www.ww1ciphers.com/m/15238) (his count: 77 of 81 (deciphered)). 27% of his words stand without brackets; our key on our transcription gives 27% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.671/1, p. 131, 17–18 July 1920](https://www.ww1ciphers.com/m/15238). 27% of the words of his text stand without brackets. Our own key on our own transcription gives 27% letter for letter. State kept.
- [CAW-WBH, I.301.8.672/3, p. 10, 2–3 August 1920](https://www.ww1ciphers.com/m/15239). 35% of the words of his text stand without brackets. Our own key on our own transcription gives 21% letter for letter. State kept.
- [CAW-WBH, I.301.8.672/3, p. 22, 11–12 August 1920](https://www.ww1ciphers.com/m/15240). 59% of the words of his text stand without brackets. Our own key on our own transcription gives 59% letter for letter. State kept: too many brackets in his own text to follow it.
