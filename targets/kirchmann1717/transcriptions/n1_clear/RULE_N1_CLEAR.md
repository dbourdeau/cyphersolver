# Rule for the clear text of N1 (written 21 Dec 2026 by Claude Opus 5.5, kirchmann_final, before either reading is made)

Scope: the clear (uncoded) French of N1, Kirchmann ("131") to Manteuffel, The Hague, 3 Jan 1717 (copy), HStA Dresden
10026 Geheimes Kabinett Loc. 00695/05, frames 0059 (right page), 0060 (left, right), 0061 (left, right), 0062 (left,
right). Interlinear glosses of the time over cipher are already transcribed (glosses/) and are left out here.

1. Two readings. Reader A: the lead agent (Claude Opus 5.5; not blind: it has seen the decode and the transcribers'
   anchors). Reader B: a helper agent (Claude Opus 5.5) that sees only the frames and its brief: no transcription,
   anchor, decode, reading or reading A.
2. Form (both readers): one line of the file per written line of the page, `page<TAB>line<TAB>text`, lines numbered
   from the first written line of the page (heading or folio number not counted; a heading or folio number may be
   given as line 0). Spelling as written (no modernising); abbreviations as written (V.E., S.M.); accents and
   punctuation as seen. Every run of cipher numbers, however long, is one token `#`. Clear numerals (dates, item
   numbers) are written as numerals. A word written and struck out by the copyist: `[del: word]`. A word cut at the
   line end is written as cut (`fai-` / `re`). An illegible word: `[?]`; a guessed word `[?word]`.
3. Collation (`collate_clear.py`, run once after both readings are frozen): per page, the two token streams are aligned
   (difflib) after normalising: lower case, accents, punctuation, apostrophes, hyphens at line ends removed; u=v, i=j,
   long s = s. Equal stretches take reader A's spelling and line division. Every unequal stretch is a place D###.
4. Settlement: each place is read on the full-resolution frame by a settler agent (Claude Opus 5.5) that is not a party
   (it made neither reading) and has seen no decode or reading of these pages. It gets the frame, the page and line, a
   few agreed words before and after, and the two variants. It writes: the reading (A, B, a third reading only if sure,
   or cannot tell), confidence (sure/likely/cannot tell), and when it cannot tell, whether the ink is ABSENT (gutter,
   stain, blot, edge) or PRESENT BUT AMBIGUOUS. It reads the ink; it may use French spelling to recognise a word, but
   not the cipher's decode.
5. A place is settled when the settler is sure or likely and picks A, B or (if sure) a third reading. Otherwise the
   settled text shows `{A|B}` (ambiguous) or `[...]` with the number of words (ink absent), and the blocker is named.
   The lead applies the calls by script and changes none.
6. Freezes: the two readings, this rule and the scripts are hashed and the manifest's SHA-256 time-stamped (FreeTSA)
   before collation; the settler's calls are hashed before they are applied.
7. Use: the settled clear text is joined with the cipher reading of `READING_N1_words.md` (cipher words marked as such)
   to give the whole letter in French, with an English translation by an AI agent (named). The clear text changes no
   count: the read bar counts cipher words only.
