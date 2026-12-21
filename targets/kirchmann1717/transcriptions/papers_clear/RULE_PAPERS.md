# Rule for the clear text and the period plain texts of eight papers (21 Dec 2026; written by Claude Opus 5.6, kirchmann_papers, before either reading is made)

Source: HStA Dresden 10026 Geheimes Kabinett Loc. 00695/05, archive frames held locally. L and R = left and right page of a frame.
This rule follows `transcriptions/n1_clear/RULE_N1_CLEAR.md` (21 Dec 2026) and adds points 6 and 7.

1. Two readings. Reader A: the lead agent (not blind: it has seen the package's decodes, ledgers and summaries). Readers B1 and
   B2: helper agents that see only the frames and their brief (no transcription, anchor, decode, key, reading, notes or reading A).
   Pages of B1: 0083R 0084L 0084R 0085L 0085R 0086L 0086R 0087L 0088R 0089L 0089R 0090L 0091R 0092L 0092R 0094L 0094R 0095L
   0095R 0096L 0096R 0097L, and the clear pages 0099R 0100L 0100R 0101L 0102R 0103L.
   Pages of B2: 0044R 0045L 0053L 0054R 0055L 0055R 0056R 0058L 0066L 0066R 0067L 0067R 0068R 0069L 0069R 0081L 0081R 0107R
   0108L 0110L 0110R.
2. Form: one file per page, `page<TAB>line<TAB>text`, one line per written line of the page. Spelling, abbreviations, accents,
   punctuation as written. Every run of cipher numbers, however long, is one token `#`. Clear numerals as numerals. A word struck out
   by the writer `[del: word]`; a word cut at the line end as cut; illegible `[?]`; guessed `[?word]`. Pages in two columns (0081L,
   0081R): `<page>a` = the left column, `<page>b` = the right column. Words written small between the lines over cipher numbers
   (glosses) go in `GLOSSES.tsv` (`page<TAB>line<TAB>gloss`), not in the page file.
3. Cipher numbers of 0095L, 0096L and 0096R (never transcribed before): both readers also give them, in `CIPHER_<page>.tsv`
   (`page<TAB>run_no<TAB>line<TAB>groups`), dots as written dropped, groups separated by spaces, `x` before a number struck through with its
   own stroke, `{a|b}` a doubtful number, `?` an illegible one, `~` before a number deleted with heavy strokes.
4. Collation by script after both readings are frozen; unequal stretches are places. Equal stretches take reader A's spelling.
5. Settlement on the full-resolution frame by the helper that did NOT read the page (B2 settles B1's pages, B1 settles B2's): it made
   neither reading of the place. It gets page, line, agreed words around, and the two variants in an order fixed by a seed, unlabelled.
   Sure or likely and one of the variants, or sure of a third reading: settled. Otherwise `{A|B}` or `[?]`, with the reason. The lead
   applies the calls by script and changes none. For the cipher numbers the same rule holds (rule c of 20 Dec 2026).
6. Plain texts of the time. README, Conventions (19 Nov 2026): a word is read "when the key gives it, or the plain text beside it does,
   with nothing supplied". The plain texts used:
   - 0081L-R: the clear left column of the same sheet (paper G5b);
   - 0099R-0103L: the chancery's decipherment, in another hand, of the cipher passages of Manteuffel's letter of 8 Jan 1717 (papers L8, L67);
   - 0054R, 0055L-R: Manteuffel's own clear minute of the letter of 5 Jan 1717 to Kirchmann (papers G2b, P41);
   - 0066-0067: Manteuffel's own clear minute of the letter of mid-Jan 1717 (paper L68 and 0069L-R, if the text proves the same);
   - the interlinear glosses (all papers).
   A word that the count of 20-21 Dec 2026 leaves a hole is read from the plain text of the time when:
   (a) the plain text has a word at that place, and the nearest read cipher words (or clear words) before and after the hole stand in the
       plain text in the same order next to it (other holes between them allowed only if they are filled the same way);
   (b) for the minutes (0054-0055, 0066-0067), which are the writer's drafts and not decipherments, also: at least half of the letters of
       the word stand in order in the unedited decode at that place (a name code: the decode has that name's code there);
   (c) nothing is supplied: a word the plain text does not have, or has in another wording, stays a hole.
   Such a word is marked `wordᵈ` (decipherment of the time or clear column), `wordᵐ` (minute) or `wordᵍ` (gloss), and is the period
   writer's reading, not ours. Where the plain text of the time and the key's letters disagree on a word already read, the key's word
   stands and the difference is listed.
7. Counts. The two counts of 20-21 Dec 2026 (key alone; read bar with slips and seven glosses) are not changed by this work; the count
   with the plain texts of the time is given beside them, per paper. The new cipher runs of 0095L-0096R are counted by the same script
   and rule and listed as an addition.
8. Freezes: this rule before any reading; the readings before collation; the calls before they are applied; the settled cipher of
   0095L-0096R before it is decoded.
