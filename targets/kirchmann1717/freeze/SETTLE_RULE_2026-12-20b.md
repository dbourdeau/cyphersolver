# Settlement rule for the doubtful groups of kirchmann1717 (written 20 Dec 2026, before any of these places is looked at again)

Scope: every group that the merge of readers A and B left doubtful (`{a|b}`) in
- the third batch (k2) of 695/05: files 0053L, 0056R, 0058L, 0068R, 0069L, 0069R, 0110L, 0110R (98 places; the last
  round decoded and counted them without settling them, a breach of the project's rule; this repairs it);
- G3, G4 and G5: files 0050R, 0051L, 0051R, 0063R, 0064L, 0080R (the doubtful groups of the frozen settled files);
- any new page transcribed in this round (after its merge, before its decode).

1. The settler is a helper agent (Claude Opus 5.5) that has seen no key, no decode, no reading, no clear text and no
   earlier settlement of these pages. It receives only: image crops cut from the archive frames (no marks drawn on
   them), the page, the approximate line, the two groups written before and after the place by the readers, and the
   options the readers wrote. It is told not to decipher and not to guess from sense.
2. For each place the settler writes: the value the ink shows (one of the options, or another value the ink plainly
   shows), whether a single thin stroke runs through the number, a confidence (sure / likely / cannot tell), and in a
   few words what it sees.
3. A place is settled when the settler is sure or likely and its value is one of the options; or when it is sure of a
   value that is not among the options (a third value). Otherwise the place stays doubtful, keeps both options, and
   decodes as '?'. A number crossed out with heavy strokes or a blot (a clerk's deletion, unlike the key's single thin
   line) is recorded as ~N and dropped in the decode.
4. The lead agent applies the settler's calls mechanically (`scripts/apply_settle.py`), changes none of them, and does
   not open the decode of a page between this rule's time stamp and the hash of its settled files. The settled files
   are hashed and the manifest time-stamped (FreeTSA) before the decode is rerun.
5. After the decode, the word count is rerun with `targets/kirchmann1717/scripts/count_reading.py` unchanged. The
   reading file may be changed only to write what the key now gives for a word that was `[?]` or a hole; every such
   change is listed. The count is reported before and after settlement.
6. Groups that the count script lists as one digit away from the letter a word needs (LOOK) are read separately by the
   same settler, blind: it is given the place and asked what is written, with no options. Its answer goes into
   `reading/CHECKS_*.tsv` as 'slip' (written as transcribed), 'misread' (written as the one-digit alternative, with that
   value) 'undecided' (the image cannot tell the transcribed value from the alternative: the read bar's one-digit rule counts
   the word either way, as in the 18 Dec N1 checks; recorded as verdict 'slip' with the note 'undecided') or 'other' (anything
   else; the word stays a hole). This is done after the settlement and its freeze.
