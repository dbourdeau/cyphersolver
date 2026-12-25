# waterford1921 - reading (English): decoded, not read

The decode is `decryption.txt` (key.tsv on transcription.txt, letter for letter, nothing changed). The word division
below is the one an independent AI reader (Claude Sonnet subagent, 22 Dec 2026) made with only the 100-position
body of the decode (six are "?"), told that it was a short English telegram of about 1921 with possible slips: no key, no document. The cipher has no word division; the dummies (enm ... wdf) are
left out. Holes are as that reader left them; a word it suggested for a hole stays a hole and is shown as `[?word]`.
A slip is a word with one letter wrong, extra or missing; it is marked, not corrected.

## Reading

[...] man{-r}agers and [?employers] [...] no [?operatives] [...] members or [...] ranks [?and] [?details]

## What the decode shows, letter for letter

rupfrtnates manragers and dpuo?yers crzafeaizshg? no operativ?? roazswroarm members or iragw?r ranks an? detaiusv

## Notes on the reading

- 100 body positions. The blind reader found 19 letters in exact words (and, no, members, or, ranks), 9 in one slip
  (manragers, an extra r), and left 72 positions in holes, some with a probable word. It judged the string real English
  (about 80%) and, in a separate test where the decode was mixed with four decodes of shuffled-key controls
  (`work/blind.py`, `work/blind_key.txt`), picked it as the only genuine one of the five (80%).
- Not read: under 30% of the letters are in words. The text is about lists of persons (managers, employers?,
  operatives?, members, ranks, details); more than that is not established.
- The copy is a second-hand typed copy with six letters already marked '?' by the I.R.A. copyist and a group with six
  letters: copying slips are expected and could explain some holes. Nothing here has been corrected to make words.
- A fuller restitution made by the lead agent, who knew the key and the context, is NOT a reading and is not used:
  it is in `NOTES.md` as a hypothesis for a human reader to test.
