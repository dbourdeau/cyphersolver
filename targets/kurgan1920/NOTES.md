# Kurgan, radiogram 36, November 1920 · catalogue 9514

Status: decoded, not read. The same transmission survives on seven sheets. It spells out numbers, two isolated letters and what looks like a name followed by a date. Their purpose is unknown. The clear heading gives 0811 0410. The interior **семь нояб** may refer to composition on 7 November. The intercepts are dated 8 November, probably 1920.

## The documents

The [Warsaw CAW-WBH copy A585](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=18) is I.301.8.665/1 p. 18. Compare p. 14 and [664/4 pp. 65–71](https://web.archive.org/web/20200703144208id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=65). PDF pages throughout. The call signs on the forms look like 6ák and 7sz. The catalogue has 6sz. In the header's 35 groups there are 34 cipher groups followed by a clear serial. The adjacent sheets 665/1 pp. 15 and 17 carry another wire.

The Bureau's [divider, p. 69](https://web.archive.org/web/20200703144208id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=69) says “Kurgan – mało mat[er.]” (little material). That says nothing final about success. The tape on p. 70 has pencil subtraction and repeat marks, with no plaintext located.

| Station | Forms and relays | Identifying evidence |
|---|---|---|
| 9 | 664/4 pp. 66, 71 | Kukulski, 0748, no. 214. The tape drops groups. |
| 7 | 664/4 pp. 67, 68 | Kolbe, 0800, 2784. Both jump to 304424 and end 1416. |
| 3 | 665/1 p. 18 and 664/4 p. 70 | Bukrant, 0750. Both have damaged G23–24 and 116153. |
| 24 | 665/1 p. 14 | Relay naming Hoffmann, 0750. Different routing and incomplete serial. |

These are four attributed reports. Independence of their reception is uncertain. In copies.tsv each column is a witness. Dots transcribe missing figures, a dash denotes an alignment gap. For station 7, 304424 is aligned at G23. A splice from G17 is possible. The collated text in wire.txt was fixed before fitting. Headings and closes there and in division.txt are clear. Brackets in division.txt withhold whole words. Question marks stand for unassigned pairs in the unedited decryption.tsv.

## How the table was found

The Bureau's pencil gives alternating 164320 and 023461. Subtract from the whole six-digit group modulo a million, starting with 164320, then split into three pairs. On G01–24 a pruned dictionary search used the doubled 16 28 04 24 20 28 pattern and Russian number names including четыре. It retained at most three extensions per step to depth eight. The 17 assignments are the train column of key.tsv. This procedure cannot prove optimality.

The check came later. [I.301.8.631/1 p. 47](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=47) gives column starts. Compare Снаряд and Затвор on pp. 75–76 and 80–81. The typed six-letter rule on p. 80 repeats 20. Both grids put letter four at 29. Write КУРГАН followed by the unused letters of абвгдежзиклмнопрстуфхцчшщьыюя, six letters per row. Begin at 01 10 20 29 19 09 and increase the first three columns by one each row, decreasing the last three by one. This reproduces both example grids with their own titles and **all 17 frozen Kurgan letters**. Of 720 title permutations only курган and кгруан match. The clear heading distinguishes them. No solved sheet headed Kurgan was located. Unseen cells are predictions.

The resulting text, without emendation, is

    [шетыре?та] восемь [ж] четыре семь ноль и четыре четыре девять тчк
    четыреста восемь к три семь ноль тчк [сребнен?о] семь нояб тчк

Of 19 estimated words, 16 are literal including и and к, or 14 without those singletons. The three тчк are stops. The original fit alone gave 15. The rule supplies 02 б in нояб, 18 ж and 06 ш.

## Tests

G25–34 were excluded from the dictionary fit. The pencil pairs were already transcribed and earlier tables had been tried on the whole wire. There was no public freeze. The fit maps 27/30 reserve positions. The runner-up gives the same reserve. Both ноль and семь occur on train. Fixing letters of четыре, семь and ноль lets all 100,000 internal permutation trials tie on the two numeral hits. The key-book check is stronger.

Run `python targets/kurgan1920/replay.py` and `python targets/kurgan1920/ru_validate.py` from the repository. The former checks the Russian itself. The generic replay uses three ASCII letters per Russian letter because its normalizer discards Cyrillic. Its literal alignment cannot judge a boundary or interpret ж. The latter uses the project's validator with the Stomoniakov Russian sample and NATISK normalization on all 102 pairs. The four-gram test is underdetermined (−3.531, best shuffled refit −3.401, power −2.858).

## Transcription doubts

- G01 and G03 - read: 227124 and 134739, checked: image, decode, transcription. Station 9 gives 327124 (чет). Both station 7 sheets have 134789. No copy gives 234739 (ста). The worksheet's 07 is an interpretation.
- G21 and G23–26 - read: 355447, 304424, 223768, 446534, 116173, checked: image, decode, transcription. A585 corrects 354447 in pencil. Station 24 supplies the intact middle groups. Station 3 has 116153.
- G30 - read: 304361, checked: image, decode, transcription. Two raw reports each way. A585 changes final 2 to 1 and the tape changes 1 to 2. The variant 304362 gives [Сребненко?]. The collated ending yields pair 00.

## Remaining gaps

- First numeral and surname - blocker: illegible. Disagreeing digits and no intact parallel settling both.
- Function of ж, the two single letters and the numbers - blocker: too-short. Only one distinct transmission.

## Escalation

- [x] siblings: collated all seven sheets. Only known copies matched the group search in 45 CAW parts.
- [x] clear-pages: checked the divider, worksheet, adjacent pages and forms. No parallel plaintext found.
- [x] known-keys: searched 631/1–5. Other keys sharing the additive fail here.
- [x] print: the searches in PRIOR_ART.md leave non-indexed collections open.
- [x] key-rebuild: compared the train fit with the six-letter route and both complete examples.
- [x] retry: tested the alternate beginning and surname without inserting them.

## Credit and AI disclosure

Craig Vander Galien. Daniel Bourdeau catalogued A585. Credit the Polish intercept staff and Cipher Bureau, CAW-WBH and the Internet Archive. Related work includes the Palxba reconstruction by Craig Vander Galien's team and ragEWHeG's Majkop and Bandit discussions (#2169, #2187). The Russian sample comes from Wikipedia contributors via tttzqw / Gemini 4 Carbon. Google Gemini collated the sheets and fitted the table. OpenAI Codex checked the scans, keyword construction and controls and prepared the submission. All model reviews were internal.
