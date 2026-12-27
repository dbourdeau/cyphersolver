# John Weston to Charles II, 30 August 1657 (catalogue 12205)

Status: in progress (read in part): 8 of 13 printed cipher groups (seven spelled names and Cromwell). Five code groups are open.

## What it is

A royalist agent in England writes to the King about who may be trusted. Macray's calendar (vol. III, 1876, p. 169, no. 514) gives a summary with seven names left in one- and two-digit numbers and nine
code numbers of three digits, of which it explains only 213, as Cromwell. No. 515, of the next day, repeats the letter and adds: "The Colonel for whom he writes is the son; the father is dead."

**Writer and year.** Macray's heading is "Sir Robert Welsh [alias Walsh]", "[1656?]". warrofua reports that David Underdown (Royalist Conspiracy in England, 1960, p. 202 n. 2) gives the writer as John
Weston and the year as 1657. We did not see Underdown's pages. Macray's own index supports the writer: it lists "Walsh, -, i.e. - Weston" and says that the King writes to Weston by the name of Walsh (p. 345).
The remark about the Colonel fits John Stapley of Patcham, the son of Anthony Stapley, the regicide.

## The key

One number for one letter, several numbers for most letters. warrofua reports that Underdown (Appendix B, p. 343) printed a key and read five names: Huntington, Smith, Sussex, Stapely and
Mordent (35 of the 45 numbers). New in issue #3726: Love and Addams, with the values 4 M, 8 A, 23 D, 24 D and 53 L; and 48 = E, 97 = L, which Underdown has the other way round. key.tsv marks each value.

| group | place in the summary | reading | read by |
|---|---|---|---|
| 11. 27. 49. 35. 55. 49. 21. 36. 44. 71. | once a bitter enemy to Cromwell | Huntington | Underdown |
| 53. 43. 27. 48. | the business that Mr. ... suffered for | Love | warrofua |
| 9. 24. 23. 8. 4. 6. | by the means of one ... | Addams | warrofua |
| 7. 5. 93. 36. 11. | Major ... | Smith | Underdown |
| 6. 27. 87. 88. 65. 31. | of ... | Sussex | Underdown |
| 6. 35. 9. 26. 97. 48. 14. | Col. ... of the same county | Stapley | Underdown (Stapely) |
| 5. 57. 60. 74. 66. 71. 36. | Mr. ..., in the next county | Mordent (John Mordaunt) | Underdown |

**Love and Addams.** Christopher Love was beheaded in 1651 for a royalist plot. In LOVE two of the four letters (43 O, 27 V) and in ADDAMS two of the six (9 A, 6 S) come from the older key; the other
values are inferred from the names. 48 = E also stands in Stapley. 23 and 24 (D), 8 (A), 4 (M) and 53 (L) are seen once each. The names fit the sentence, and warrofua cites
Neal's History of the Puritans for Majors Adams and Huntington in the plot (not checked here).

## Checks

- Page image of p. 169 (calendarclarend00clargoog, leaf n188): the 45 numbers are the same in the issue.
- control.py: with the names given, all repeated numbers agree. This is a consistency test: the key was made from this letter, so there is no independent text to try it on.

## Transcription doubts

- none: the print is clear. weston1657.g01 `213` is explained by Macray's bracket, not by the key of letters.

## Remaining gaps

- g02 `421`, g03 `931`, g04 `889`, g11 `203`, g13 `154. 305. 219. 590.` - blocker: open-codes (no list for the three-digit codes)
- the full letters, of which only a summary is in print - blocker: needs-physical-access (Bodleian, MS Clarendon 52)

## Escalation

- [x] siblings: no. 515 repeats no. 514; the calendar prints no further cipher for it.
- [x] clear-pages: the summary was used.
- [x] print: Underdown 1960, reported by warrofua.
- [ ] known-keys: Weston's other letters of 1657-1658 in the Clarendon papers (Macray's index, p. 342) not tried for the codes.
- [x] key-rebuild: five values added, two corrected.
- [ ] physical: the manuscripts not seen.

## Who

David Underdown (1960): key and five names, as reported. warrofua, with Anthropic Claude (issue #3726): Love, Addams, the key correction, and the pointer to Underdown. Reviewed for the maintainers by an AI agent.
Licence: CC BY 4.0, stated by warrofua for all their issues in #3719 and #3726 (25 December 2026).
