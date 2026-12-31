# Four telegrams counted with their office decipherments

31 December 2026, by Claude agents for Brice Dudout. The telegrams, the numbers and the office sheets were found and transcribed by Andrew Beling (Ricaut) and Bernardo Montalvo (Obregón, Denegri); the keys are Prabal Gupta's. Nothing of theirs is changed here.

- `RULE.md`: the rule. `holes.tsv`: the 18 holes, each with the office word and the words around it on the sheet. `count_office.py`: checks that the words stand on the sheet and counts. `words_office.tsv`: every cipher word with its source (key, office, hole).

| Telegram | Cipher words | Key alone | Key or office | Without the two-letter limit | Bar |
|---|---:|---:|---:|---:|---|
| Ricaut, 9 January 1915 | 40 | 36 | **38** | 39 | 38 |
| Obregón, 23 April | 10 | 7 | **10** | 10 | 2 holes at most |
| Obregón, 30 April | 36 | 28 | **34** | 35 | 2 holes at most |
| Denegri, 15 May | 11 | 8 | **11** | 11 | 2 holes at most |

**Same message.** Each sheet was typed in Carranza's office as the decipherment of the telegram it lies in front of, and is not a draft. The sheets hold words that the keys do not give (*urgente, solucionarse, circunstancias*), leave out others (*oro*) and have their own spelling, so they were not made from our keys.

**Holes that stay.** *urgente*: three numbers where one e is wanted. *entradas*: the office has *entrada* and leaves out the next word. *situación*: the page has "se" in clear, then *tuacion* in cipher. *solucionarse*: three letters off.

**Blind copy of two sheets, after the count.** Ricaut (p. 29) and Obregón of 30 April (p. 86) have no word to spare, so the two sheets were opened on Memórica and copied, letter by letter, by a new AI agent that had seen neither the telegrams nor our text. The rule was written before: a counted word stays only if this reader gives it at the same place without a doubt mark. All eight do: *millón, rechazados*; *papel, infestado, de, muy, medidas, emision*. The word *emision* stands in the last line above the crowded ones. The counts do not change.

**Limits**
- No word to spare for Ricaut and for Obregón of 30 April. If the two-letter words are not accepted (*millón*, *rechazados*), Ricaut goes back to 36 of 40.
- Where a digit was settled with the office sheet in view (19 of the 28 key words of 30 April, 3 of 7 on 23 April), the word now stands on the sheet as well, so the count does not rest on that digit.
- The sheets were transcribed by AI agents. The one for Ricaut (p. 29) was compared with the scan in the review of #4414; those for Obregón of 23 April (p. 81) and Denegri (p. 183) have one reader each, and we did not open those scans. The cipher forms were not copied again.
- The rule was written before the script was run, by an agent that already knew the holes and the office words. No person has checked this.

`python targets/carranza1915/count-3112/count_office.py --check`
