# Respublika · Radio 24, 26 October 1920 (year inferred) · [9602](https://cyphersolver.com/solve/9602.html)

**Decoded, not read.** The strongest passage is `пришлите срочно`, “send urgently”. The report mentions twenty hours and a shoal. A proposed vessel name needs a correction. The object of the request remains uncertain.

[Scan, CAW I.301.8.664/2 p. 68](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=68) · [Transcription](tape.txt) · [Recorded key](key.json) · [Unedited decryption](decode.tsv) · [Russian fragments](ru.txt) · [English glosses](en.txt)

Station 11 form 320 gives 2lr and perhaps 5cq, no. 24, 83 groups, 26/10 at 06:50. It says *początku brak* (beginning missing). It has no surviving cipher name. The year follows from neighbouring traffic. The visible body has 66 groups including two damaged ones, and two parenthesised marks. The bracketed files show only fragments. No continuous translation is offered.

## Key and tests

**Read after matching with key from external sources** is the method. The Polish Cipher Bureau recorded this table under *Respublika* on [631/2 p. 13](https://web.archive.org/web/20200704062805id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_2.pdf#page=13), [631/2 p. 35](https://web.archive.org/web/20200704062805id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_2.pdf#page=35), [631/2 p. 52](https://web.archive.org/web/20200704062805id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_2.pdf#page=52) and [631/2 p. 81](https://web.archive.org/web/20200704062805id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_2.pdf#page=81). In ascending order from 10 through 38 the letters are `гирпюбеашнывцфтдкжлощяхмчзуьс`. An early trial miscopied 26–29. The sheets give к ж л о. No letter values were fitted to this report.

Join the groups and take pairs starting at the first surviving digit and after each (9). Retain missing digits in position. In [decode.tsv](decode.tsv), A, B and C are the three runs. Positions start at digit one in each. A trailing single digit is shown without a code. The last run starts `33 16 28 37 00 13 12 11 18 28 11 24 16 38 12 29 34 19 29`, giving `мель?пришлитесрочно`. The code 00 is outside the row.

The [first pass](split_at_damage.tsv) also restarted after each damaged group. It and the continuous pairing above agree on all six counted words. Skipping digits to minimise the number of invalid pairs adds быть старшим. Neither word is counted. Taking only the last two groups gives `13 11 12 31 24`, пирят. The different boundary and missing ending leave Пирят[ин] tentative.

**Six literal words out of 33 estimated cipher words.** The [ledger](words.tsv) counts штаба, двадцать, час, мель, пришлите and срочно. A question mark denotes an unmapped pair or a missing digit. Clear matter is in ⟨ ⟩. Each […] costs one hole and a number inside the brackets gives the estimated size of a longer loss. The opening and both (9) marks have unknown extent and cost one each. The fragment еру and the 00 each cost one more. The possible abbreviation д?епрфл costs two. Four damaged or uncertain words follow час. The remaining stretches of 20, 38 and 29 slots cost four, seven and five holes, using six slots per word rounded up. The 83 in the heading does not establish how many words were lost.

The table ranked 1/10,001 against random alphabets on both the full text and the final run, on Russian Wikipedia and diplomatic-document models. These tests kept unread digits in place. The whole-text validator gives **too short** with 121 assigned pairs and 78 scored letters. Its artificial control failed. In a separate comparison the actual score was −3.308 and the best shuffled refit −3.449. A strong table match cannot supply the lost text.

## Transcription doubts

- Second call (heading) - read: 5cq[?], checked: image, decode, transcription. The last letter can also look like g. It is clear traffic and plays no part in choosing values.
- 72579 (row 1, cell 4) - read: 72579, checked: image, decode, transcription. The fourth digit has a flat top. Changing it to 1 gives 72519 and днепрфл. Keep д?епрфл in the literal output.
- 71925, (9), 62?28 (row 4, cells 1, 3, 10) - read: as shown, checked: image, decode, transcription. The first digit of 71925 is overwritten. The central dot in 62?28 stands for a missing digit. The parenthesis recurs in row 5 cell 9. Its extent is unknown.
- 33317 (row 5, cell 3) - read: retain the initial transcription for the test, checked: image, decode, transcription. The scan looks closer to 3335?. With 33351 72124 12173, starting at digit three gives 35 17 21 24 12 17, завтра. That requires both a reading choice and a restart.
- 71?2? (row 6, cell 9) - read: both dots unresolved, checked: image, decode, transcription. The continuation contains the stem буксир, but the surrounding letters do not establish a separate word or an exact request.
- 24 in губительнти (row 2, cell 7) - read: retain 24, checked: image, decode, transcription. Changing it to 20 gives губительныи. A related report names GUBITIELNOWO. It does not establish the correction here.

## Remaining gaps

- Opening and two interruptions - blocker: illegible. The start was already absent on receipt. There is no copy showing the missing material at either (9).
- Address, vessel and command - blocker: open-codes. Invalid pairs and a change of phase prevent a unique reading.
- Middle and close - blocker: illegible. There are lost or disputed digits and a final unpaired digit. The name and requested assistance remain open.

## Escalation

- [x] siblings — searched for more receptions and compared other Respublika traffic. The Bureau translation of no. 64 belongs to a different message.
- [x] clear-pages — compared [649/3 pp. 29–66](https://web.archive.org/web/20200703155604id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_649_3.pdf#page=29). No. 25 differs in serial, time and content.
- [x] known-keys — checked the solved-cipher books and the four Respublika sheets.
- [x] print — compared the material in [PRIOR_ART.md](PRIOR_ART.md). Google Books excerpts leave parts of the editions unseen.
- [x] key-rebuild — verified all 29 cells against the recorded row.
- [x] retry — compared pairing through damage, restarts, digit skipping and the final two groups in isolation.

## Reproduction and credit

From the repository root run `python3 targets/respublika1920/replay.py` and `python3 docs/_replay.py respublika1920 --check`. The first checks the raw grid, every ledger span, the Russian and English files, the measured share and the SHA-256 list after removing CR. The common replay filters out Cyrillic. Its adapter uses reversible Latin digraphs and masks the observed letters of doubtful words. Only [words.tsv](words.tsv) counts words without source digits and estimates the sizes of long gaps.

Run `python3 targets/respublika1920/compare.py` with NumPy for the Wikipedia ranks. It sums log(1 + count) for Russian letter sequences of length two to four, rounding weights to thousandths. Windows containing a gap score zero. Run `python3 targets/respublika1920/ru_validate.py` for the whole-text test, again with `--control` for the artificial text and with `--refit` for the separate short-text comparison. The latter uses two starts for each of six shuffles and leaves gaps fixed. These are diagnostic comparisons. No registered holdout is claimed.

Daniel Bourdeau catalogued this intercept. Credit the Polish radio staff and Cipher Bureau for the records and key material, CAW-WBH and the Internet Archive for access, and Grzegorz Nowik for the historical comparisons. The tests use Wikipedia contributors’ text from the Stomoniakov sample prepared by tttzqw with Gemini 4 Carbon, and methods from the Rewolucja, NATISK, Karmen and Klub contributions.

Google Gemini transcribed the intercept and tested the key. OpenAI Codex rechecked the images, searched for earlier readings and prepared this edition and replay. All model reviews were internal. Craig Vander Galien reviewed this reading.
