# Kaspij · Baku radio 3155 for Horvat, July 1921

**Read in part · 14 of 21 estimated cipher words (12 literal, 57.1%; two more repaired by one digit each).** Gorny asks Horvat to speak on his behalf about the future of the Az Brigade and to send a thorough report by courier. Interference interrupts a question about functions. The opening mentions a photographer and inkstands. The relation between them is unclear.

[Intercept](wire.txt) · [Literal decryption](decode.tsv) · [Russian](ru.txt) · [English](en.txt) · [Word count](words.tsv) · [Key](key.tsv) · [Prior art](PRIOR_ART.md)

## Document and key

Catalogue 8541. [Warsaw, CAW-WBH I.301.8.665/2, PDF p. 127](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=127), pencil 113, ink 266. The clear signature is gornyj. The dateline is Baku, 8 July 1921. BAK transmitted to AKA on 10 July at 14:50. The Lwów docket gives 21:35, receipt 964. The heading announces 135 groups for the mixed message. There are 65 groups of figures. The clear address has azdiwizii. Az Division and Az Brigade may refer to Azerbaijani formations. Their precise identities and the expansion of načosobporosta remain open.

**Read with a key from the Bureau's key book.** The Polish Cipher Bureau entered Kaspij under Enzeli–Baku on [631/3 p. 51, fol. 251](https://web.archive.org/web/20200703141720id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_3.pdf#page=51). The same name is circled on the wire. The match of this table to this particular message is the proposed contribution. Compare 47 = о here and я in the earlier [winter Kaspij traffic](https://github.com/dbourdeau/cyphersolver/pull/2216). The system name alone cannot choose the alphabet.

Join the figures in each run between clear words and take successive pairs from the left. Read row then column. The note names 35 and 44 as word dividers and specifies five-figure groups. The grid has 26 occupied cells, with no supplied alphabet values. Example from run 4, 43 47 21 07 47 44 27 43 21 45 27 gives моего / имени. Run 9 starts 29 67 61 16 21 61 47 43, курьером. The first pass had а at 14 and missed 16. The separate transcription and image check restore both.

The grid gives the run, position in that run and endpoints as group.digit in the complete wire. A slash is a divider. A question mark is a damaged or unassigned code or a single figure left at the end. The raw grid includes the second 90135 and second 14735. Both immediately repeat the end of a run after a divider. Treated as repetitions, their projections are respectively 90 13 | 5 and 14 73 | 5. Neither contributes a word. The five other trailing singles are all 3. No claim about their intended function.

## How much reads

Angle brackets enclose clear matter, transliterated or translated in place. The reading abbreviates the garbled exchange after the signature. See the transcript for the whole exchange. Square brackets indicate conjecture or loss. […] in the interlocutor and broken adjective has unknown extent. Each contiguous damaged word costs at least one hole. The scope of the interruption cannot be measured. Stops, repeated groups, dividers and incomplete final digits are outside the word count.

Twelve words are literal, including основательныи exactly as the table gives it. The reading keeps и. Modern Russian would have й. Two more qualify under the surviving-key rule. In G02 the 4 and 6 of 54607 give 46 in фот[46]графа. Change 46 to 47. In G56 the last two digits of 50907 give 07 = г in дгклад. Change 07 to 47. Both changes are visible as {+о} in the reading. The forms on the sheet stay in the decryption.

Seven holes remain. In R3 the string з[72][7.]кало has no secure division or name. In R4, 37 might be 47 = о or an extra divider in 35 37 35 35. In R5, .9 might be 09 = д. In R7 only ическое survives. In R8, 0. might be 05 = в. In R10, 13 → 03 suggests буду, but both last words depend on uncertain initial consonants. 64 → 65 gives там and 64 → 63 gives сам. Neither is preferred. The English leaves the choice open. The dash tire does not establish possession of the inkstands.

## Checks

Run `python targets/kaspij1921/replay.py` for the Russian text and count, and `python docs/_replay.py kaspij1921 --check` for the shared word comparison. The adapter uses reversible ASCII for Cyrillic, and represents doubtful words by holes. The local check also verifies every omitted divider and repeat against the grid. The English is editorial.

`python targets/kaspij1921/ru_validate.py` applies the repository validator to all runs before corrections, with the Russian four-gram sample used for Kurgan. It treats dividers as zero letters, breaks as gaps. There are 129 mapped letter positions and 18 dividers in 159 complete pair slots, including both repetitions. The test just reaches the 80-window minimum. Score −2.597 against −3.111 for the best of six shuffled refits, pass. With `--control` the artificial reading is underdetermined. This retrospective test does not establish the repairs. The external evidence is the letter grid and its explicit separator rule. No registered holdout.

## Transcription doubts

- G05, after 90135 - read: 90135, checked: image, decode, transcription. The faint 9 has an arch and lower terminal. G22–23 repeat 14735 in the same position before clear text.
- G07 and G10 - read: 14527 and 3.496, checked: image, decode, transcription. A gap follows the 1 at the left margin. 3. divides two complete words, consistent with 35.
- G20, G30 and G44 - read: 5727., 6367. and 7350., checked: image, decode, transcription. A dot precedes each comma. None supplies a particular digit.
- G59, after skoro - read: 05216, checked: image, decode, transcription. The top curves as in 67096, unlike the flat-topped 5 in the same group. The final 6 joins the next 1 for р in вероятно.
- G02, G28–29, G56, G62, G64 - read: 54607, 27353 73535, 50907, 73513, 73564, checked: image, decode, transcription. The 37 spans G28–29. The next 3 appears overstruck before the red pencil stroke. Both following 35s function as dividers. The proposed repairs above are absent from the sheet.
- Key 14, 16, 18 - read: ы, ь, и, checked: image, decode, transcription. Compare the two parts of 14 with 01 and the loop of 16 with 03. No clear breve on 18.
- Clear words after R6 and R10 - read: p[r?]o sa and t[r?]očka, checked: image, decode, transcription. Overtyping and an interference notice. The operator's surname is faint at the right edge.

## Remaining gaps

- R1, R3 and R4 - blocker: too-short. The dash leaves the syntax open. Unlisted pairs 72 and 37 each occur once, too little to extend the alphabet. No second copy was found.
- R2, R3, R5 and R8 - blocker: illegible. Four dotted fields, no intact reception to fill them.
- R6–7 - blocker: illegible. The interruption has taken an unknown length of the question.
- R9–10 - blocker: too-short. Single example of 18 and no parallel resolving the final two words.

## Escalation

- [x] siblings — checked neighbouring intercepts and worked copies in 665/2–3. No second July copy located.
- [x] clear-pages — checked the address, words between runs, dateline, station exchange and nearby translations.
- [x] known-keys — compared the solved books and the winter Kaspij table. The latter disagrees on frequent letters.
- [x] print — searched the Polish and Russian sources in PRIOR_ART.md. Unindexed texts remain outside the search.
- [n/a] key-rebuild — a surviving named grid supplies the letters. Extending 72, 37 or 64 from one broken word each would be arbitrary.
- [x] retry — kept the repeats, checked each dot and tried alternate readings of the damaged pairs.

## Credit and AI disclosure

Craig Vander Galien is responsible for this reading. Google Gemini and OpenAI Codex transcribed and decoded the wire and reviewed the work internally. Daniel Bourdeau catalogued it. Credit the Polish intercept staff and Cipher Bureau for the record and key, CAW-WBH and the Internet Archive for the scans, Wikipedia contributors and tttzqw / Gemini 4 Carbon for the Stomoniakov Russian sample, and the Kurgan, Rewolucja and NATISK contributors for the validation adapter.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station BAK to Station AKA, 8 July 1921](https://www.ww1ciphers.com/m/15219). 62% of the words of his text stand without brackets. Our own key on our own transcription gives 62% letter for letter. State kept: no higher state by our count.
