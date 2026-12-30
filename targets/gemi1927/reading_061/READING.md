# 118-010100-0049-061: partial transcription of the brush text

Source: 國史館 / Academia Historica, Taipei, 118-010100-0049-061 (30 August 1927, 3 pages). No image is included.

**State: decoded, not read. 139 of 233 characters by transcription (59.7%)**, taken from the period clear text. Our protocol called this result "read in part" (half-of-positions threshold, ours); the repository rule, 60%, prevails. The 95 % bar (222 of 233) is not reached. The class and state are our proposal, for the maintainers to set.

The words come from the brush characters written beside the groups, not from the rule. No hole was filled with the rule.

## What the text says

The transcribed parts report an army's strength (a figure above twenty thousand, broken by a hole), its guns (a total given as one hundred, then a hole) and regular expenses of more than 520,000 yuan a month, applied for and, it says, not issued. August pay is mentioned, but holes hide what became of it. In both figures the character 二 (two) was settled by T and T2, our weakest support.
This is a partial transcription with holes in every sentence. The text does not show whether the sender or a quoted army commander is speaking.

## Method (protocol v2, in French)

SHA-256 `e4e28ef3f0b2039b4d4c179decebb9a6c2d3638d81e8884292cc94580aaa6c13`, fixed before any reader started. The file is not here because it holds internal notes.

1. One position is one group, one character and one word. The 13 positions of the address (page 1, line 1, and line 2 ranks 1 to 5) are counted apart: 246 - 13 = 233.
2. Two AI readers, L-A and L-B, transcribed the images once each, apart, without the rule, the tables or each other's reading. A program set aside the positions exposed to the catalogue caption or the viewer's bar.
3. Where they differed, or only one gave a character, a third agent (T) looked at the isolated image. Where neither had a sure character, two agents (T and T2) read it apart, with no candidate shown, and both had to agree.
4. An agent (P) added punctuation and said, for each character, whether it makes sense in its sentence. P changed no character.
5. A checker (V) looked at the 50 doubtful positions and at 30 controls drawn by lot, without knowing which was which. If V did not give the same character, the position became uncertain. V's reading was never put in its place.
6. The transcription, the sentences, the judgement of sense and the translation were hashed as a lock. The counts came after, and those of the rule last.

A position counts when it is sure (agreed or settled) and P found sense in it. Written beforehand: we expected to miss the 95 %.

## Counts

| | positions | agreed | settled by T | settled by T and T2 | uncertain | no character | sure | sure, no sense | **counted by transcription** |
|---|---|---|---|---|---|---|---|---|---|
| **official** | 233 | 138 | 4 | 6 | 84 | 1 | 148 | 9 | **139** (59.7 %) |
| without page 3, line 1 | 225 | 134 | 4 | 6 | 80 | 1 | 144 | 8 | 136 |
| address, not in the official count | 13 | 6 | 1 | 0 | 6 | 0 | 7 | 1 | 6 |

Without the positions settled by T and T2, the weakest support, the official count is **133**.

**The rule alone, beside it.** It gives a character at 163 of the 233 positions. Transcription and rule both give one, with sense, at 94 positions; 84 are equal, 10 differ. Such a difference reopened nothing. This is not further evidence for the rule: the same pages had already served in the brush test.

## Limits

- **V agreed on only 19 of the 30 controls**, positions that both readers had given without a doubt, and on 17 of the 50 doubtful ones. 44 positions became uncertain, one of them in the address. The two readers agreed on 181 of the 183 positions where both gave a character; V's result shows that this agreement overstates how sure they are. V saw small isolated images.
- All agents are of one family of models (Claude). They can make the same mistake. No person has checked the transcription or the translation.
- The pencil digits are visible under the ink. The viewer's bar stayed on 4 of the 8 images, and both readers read it on one view before leaving it out.
- The sense may have helped the readers, beyond the places they declared.
- The agents' starting context held general project instructions and titles of memory notes. They report that they did not use them.
- The images are screen views of 1080 x 760 pixels, small for this hand.
- Who wrote the brush text, and when, is not established; we suppose a decipherment of the time. Its possible mistakes are kept as written.
- Page 3, line 1: which character goes with which group is ambiguous, hence the count without it.
- Some characters read are odd in their place (腮 in a county name, 机 as a count of guns, 碪). They are kept, not corrected.
- The hashes and times are local; there is no outside timestamp.

## Departures from the protocol

- Two framing files had a header line, which was removed without touching any other content.
- The translator corrected one line of its own file before handing it over.
- The messages to the agents were pasted by hand. A program then compared them with the agents' journals: the 9 messages received are identical to the hashed files, except for a final line break.
- 6 isolated images were badly framed for the settling step and 2 for the check. Those 6 positions stayed uncertain.
- T and V saw their images in series, not one at a time.

## Files

- `phrases.txt`: the text in sentences, byte for byte as locked. □ is a position left uncertain, ∅ a group with no character written. Punctuation is by P. The 9 sure characters without sense are shown but not counted.
- `translation_en.txt`: AI translation, checked by no person. `[...]` is one unread sign, `[... 2]` two, `[?word]` a doubt.
- `reading_061.tsv`: one line per position, address included. Status: `ACCORDE` (both readers agree), `DEPARTAGE_T` (settled by T), `DEPARTAGE_T_T2` (settled by T and T2), `INCERTAIN` (uncertain), `AUCUN` (no character written). Sense: `yes` or `no`, by P; `-` where there is no character to judge.
- `counts.json`: the counts of our two private count files, with their French field names (`lus` = counted by transcription, `surs` = sure, `communs` = equal in both). One field is left out: the one that gave the result the name used by our protocol, explained at the top of this page.
- `SHA256.txt`: hashes of these files and of the originals.

The images, the isolated images and the character-by-character output of the rule are left out.
