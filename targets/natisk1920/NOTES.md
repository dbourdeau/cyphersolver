# Seven Soviet NATISK field radiograms, July–August 1920

Status: read in part.

Pairs of digits represent Russian letters. The operator regrouped the stream into five-digit fields. Contemporary Polish interlinear glosses on 6978 (pp. 72–74) and the opening of 6980 supply the table; the latter adds 64 = щ. Pair boundaries may restart after a transmitted stop or zero padding. All seven telegrams use the one table, so they share one folder.

| Catalogue | Date | Correspondents | Cipher words read | State | Contents |
|---|---|---|---:|---|---|
| 6978 | 2 Aug 1920 | Vilumson, 3rd Cavalry Corps → Fourth Army command | 17 of 38 | read in part | The corps is in a critical position: ammunition is used up, the mobile artillery supply column cannot keep up, and repeated requests to the army went unanswered. |
| 6980 | 14–15 Jul 1920 | 12th Army chief of staff Seda[chev], 8 NQ → TVUE | 16 of 61 | read in part | The writer tells Golikov to pursue the enemy toward Kovel and asks where the 71st Brigade is. |
| 6991 | 16–17 Jul 1920 | 8 NQ → 5 LS, personal names unknown | 43 of 117 | read in part | The staff is to leave equipment in Olevsk to keep contact with army headquarters, then leave for Sarny on 17 July and arrive by midnight on 18 July. |
| 7078 | 31 Jul 1920 | Radio chief and military commissar, 8 NQ → TOV | 7 of 18 | read in part | Radio station number six [one] six has opened at Kolki. |
| 6993 | 17–18 Jul 1920 | 8 NQ → 7 OV, relayed from Lwów | 6 of 25 | decoded, not read | A river crossing by the 19th Brigade of the 7th Division under machine-gun fire; most of the text is supplied. |
| 7000 | 2–3 Aug 1920 | 1 OZ → 3 RU, political chief of the Western Front | 6 of 68 | decoded, not read | A request for political staff for the corps tribunal and special department; most of the text is supplied. |
| 7001 | 11–12 Aug 1920 | 3rd Cavalry Corps, commissar Paverman, 1 TK → 3 LN | 27 of 83 | decoded, not read | Paverman's report on the 15th Division on 11 August; the exact words are mostly numbers and do not build sentences on their own. |

In the four counted telegrams, 83 of 234 cipher words are read (35.5%). Each exact word of the unglossed pair streams (`strict_words.tsv`, and `word_spans.tsv` for 6978) is one read word; the other pair letters count as one hole per L letters in each run, rounded, where L is the mean length of the telegram's exact words. The glossed opening of 6980 and the glossed frame of 6978 are read from the contemporary decipherment and left out. 6993, 7000 and 7001 are decoded, not read, and are not counted. `replay.py` measures these figures and checks them against profile.json.

The annotated pair correspondences are transcribed from pp. 72–74 of CAW I.301.8.670/2. The replay derives the table from these annotations before testing it on 6980. [WBH source](https://web.archive.org/web/20200704021115id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_670_2.pdf#page=72).

## 6978, Vilumson to Fourth Army command, 2 August 1920

Polish personnel wrote Russian glosses over the beginning and end of the intercept. The opening gloss alone supplies 24 pairs; it predicts 36 of the 45 letters of the closing gloss (the best of 1,000 within-line shuffles reaches 12). With the closing gloss added, the table reads 196 of the 214 slots of the unglossed middle passage, from the end of *положении* to the start of the signature, which gives 17 exact words. The middle passage is therefore read with a key recovered from the adjacent plaintext; the glossed frame is read from the contemporary decipherment. G. D. Gai printed a shorter version of the radiogram (no. 1033) in *На Варшаву!* (1928), appendix 7; it was found after the middle passage had been read, and it helped check the table and the sense. The sentence about the mobile artillery supply column is in the CAW strips and not in Gai. [Russian](telegrams/6978/reading.md) · [English](telegrams/6978/translation.md) · [pair output](telegrams/6978/decoded_pairs.tsv) · [transcription](telegrams/6978/transcription.tsv) · [second transcription](telegrams/6978/second_transcription.txt).

## Verification

The table from 6978 predicts 37 of 38 letters on the 6980 gloss, including all 37 it covers; in 1,000 within-line shuffles the best match is 15. On independent copies of 6991, 6993, 7000 and 7001 the fixed key beat 500 randomized keys on Russian trigram gain (`python3 targets/natisk1920/check_blind.py`). 7078 was read with the same table and its independently copied body agrees in all 39 tokens. The independent copy of the 6978 middle passage agrees with the primary in all 98 tape tokens.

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

## Remaining gaps

- Pairs with no value in the table (for example the pair supplied as х in Олевске необ[х]одимые and in [ч]еты[р]е) - blocker: too-short; these pairs occur neither in the Polish glosses nor in Gai's text, and they occur too few times in seven short telegrams to fix a value; the values the sense suggests are supplied in brackets and counted as holes.
- Clipped groups, short fields and digits under pencil, red ink or the service stroke (6980, 6991, 6993, 7000) - blocker: illegible; checked on the scans; no other copy of these strips exists except the independent transcriptions already compared.
- 6993, 7000 and 7001, the passages beyond the exact words - blocker: too-short; with the unvalued pairs and the uncertain pair phase after restarts, the exact words do not build sentences; these three are marked decoded, not read.
- 6978, the damaged serial and minute - blocker: illegible; the tape is damaged there; Gai prints the serial 1033, which is not counted as read.

## Escalation

- [x] siblings — The same pair table reads seven intercepts; the 6978 sheet and the opening of 6980 supply its values.
- [x] clear-pages — Compared the printed and pencilled interlinear text with the unglossed strips and with the adjacent dispatches.
- [x] known-keys — Applied the historical table rebuilt from 6978 and the first strips of 6980.
- [x] print — Compared Gai (1928) and the July directives with the messages listed in PRIOR_ART.md; Nowik (2010) and *Bitwa o Ukrainę* were not checked.
- [x] key-rebuild — On 6980 the earlier table predicts every covered letter before one entry is added from the gloss; values suggested only by context are not added to the table.
- [x] retry — Replayed the independent and primary copies; alternate phases and inferred values are left out of the exact count.

## Source

The archive, shelfmarks, scan links, page ranges and PDF digests are listed in [sources.tsv](sources.tsv). The Russian editions and English translations are under [telegrams](telegrams/). Brackets mark conjectural letters, words and expansions. A bare ellipsis marks damage of unknown extent.

Polish radio-intelligence personnel supplied the intercepts and the glosses. G. D. Gai's 1928 text of 6978 is credited as a key or decipherment used. Daniel Bourdeau catalogued and vetted the targets; Marek Grajek described the collection. AI tools (Codex, Claude, Gemini) were used under Craig Vander Galien's direction; responsibility rests with him. [Gai, appendix 7](https://djvu.online/file/rDKfaM4WzDMnW) · [Grajek](https://ecp.ep.liu.se/index.php/histocrypt/article/download/158/114/57).

## Write-up check (11 December 2026)

- The site page was written from this file and profile.json; every figure on it was recomputed from them. No new search, key attempt or escalation step was run for the page.
- Statistical token-key test: recorded as not applicable (the table comes from glosses on the same sheets and no pairs file was made); the gloss test on 6980 and the shuffled controls above are the checks.
- No crop of the scans is on the page: the reuse terms of the CAW-WBH PDFs are not stated and no copy is held in the repository, so the page links the public archived PDFs. The "watch it decipher" figure is built from the 6978 middle (`decoded_pairs.tsv`, 214 pairs, 18 with no table value).
- `replay.py` is this folder's own check script, not a `docs/_replay.py` adapter (no `mechanical()` or `reading()`), so `python docs/_replay.py natisk1920` cannot run it.
