# Held-out tests C9 and C10, the Constable's cipher: written before key v7 is built and before the held-out cipher is transcribed

Written 21 Dec 2026 by the lead AI agent (Claude Opus 5.5) of the sixth Villahermosa FINISH round, working for Andrew
Beling. Local only. Continues the fifth round (Claude Opus 5.6, stopped by a safeguard before it built a key); its
settled bare texts (`../../villahermosa_finish5_2026-12-21/c1675/bare/*_final.tsv`, manifest stamped 21:15:54 UTC) were
re-derived today from the blind readers' files and the stamped rules: identical bytes.

## Keys tested
- **Key v7 (EM)**, tested as **C10**: the procedure of keys v3-v5 (`em_align2.py`, `seed.json`, LMAX 4, null prior 0.2,
  40 iterations; each code's value is its majority Viterbi segment, `key_from_viterbi.py`) run on every passage of the
  Constable's cipher deciphered at the time that is now outside any pending test: the key v5 pairs (`pairs_v5.json`:
  11 Sep 1675, 9 Oct 1675, 25 Oct 1673 and its postscript, 9 May 1674, 10 Apr 1675) plus the C7 passage (27 Mar 1675,
  Mss/2414 ff. 135r-136v against ff. 137r-138r: `holdout_v7.txt` against `reference_v7.txt`, the body and the postscript
  joined, the separator `|` and `?` dropped). Nothing else is used.
- **Key v7 (curated)**, tested as **C9**: key v7 (EM) with these changes only, each decided from the training alignment
  (`ctx.py`-style listings of the code's aligned segments in their training contexts) and listed in `v7/curation.tsv`
  with its reason:
  1. A code with at least 2 aligned occurrences whose majority segment covers fewer than half of them may be given another
     segment it actually received in training, when that segment, read in its contexts, completes the plaintext words on
     both sides in more occurrences than the majority value does.
  2. A code whose majority segment is empty (null) but which received the same non-empty segment in at least two
     occurrences may be given that segment by the same test.
  3. No value is invented: every curated value is a segment the code received in the training alignment. No code is added.
  4. The held-out letter and the bare letters are not looked at for this. (The lead saw a one-third-size view of the
     held-out spread on 21 Dec before this protocol, enough to see where its cipher and translation are; no group of it
     was read.)
- Both keys are frozen (sha256, FreeTSA stamp) before the held-out cipher is transcribed by the lead.

## Held-out passage (fixed now)
The Constable of Castile to Villahermosa, Madrid 17 June 1676: Inventario general de manuscritos, vol. VII, Mss/2411
**no. 21** ("en cifra, con su traducción", fol. 81). Cipher Mss/2411 f. 83r-v (volume 4 images 85 right and 86 left);
translation of the time f. 81r (image 83 right). The images were fetched by the fifth round on 21 Dec 2026
(`sources/raw/villahermosa_finish5_2026-12-21/`, SHA256SUMS); no agent has transcribed or decoded them. If the cipher is
not in the Constable's system, the translation does not render it, or fewer than 40 groups remain, C9 and C10 are
reported as not run and no other passage is substituted.

Steps: two readers: pivot reader U, a helper AI agent (Claude Opus 5.5) blind to every key, decode and reading, who also
transcribes the translation (one reader); reader L, the lead, shapes only, after the keys are frozen and before U's file
is opened. Disputes settled as for C7 (`SETTLE_RULE_0327.md`): the pivot is changed only where an enlarged crop clearly
shows the other reading; partly visible gutter groups read differently become `[lost]`; struck groups stay struck; doubt
marks do not decide; naming as `NAMING_SHEET.md` (j = f, to = 10, b = 6, bracket = l). The reference is the translation
of the cipher part only, in the order of the cipher, normalised as in C7 (`build_holdout_C7.py`), leaving out the clear
opening ("Por la carta ... escrive") and the clear close ("Remitome a los despachos ...") as they stand in the cipher letter.
Freeze (sha256 manifest), FreeTSA stamp; one measurement each with `tools/holdout/measure.py`, seeds 16760617 (C9) and
16760618 (C10).

## Metric and pass rule (as C1-C8)
Metric `char`; **pass = score >= 0.70 and score >= best of 200 shuffled-key controls + 0.30**. A fail is reported first.
The held-out is a 1676 letter: a fail could mean a change of key after 1675 as well as a bad key. That is stated with any fail.

## What a pass allows (fixed now)
- If C9 passes, key v7 (curated) is the counted key; if only C10 passes, key v7 (EM); if neither, key v5 stays counted.
- The counted key decodes, unchanged, the three bare letters settled by the fifth round (28 Aug, 20 Nov and 19 Jun 1675,
  Mss/2410 ff. 169-170, 77-79, 304-307). Each is read word by word under the conventions of `reading/0913_reading_keyv5.md`
  and counted with `scripts/count_reading.py`. Words that rest on a place the lead decided in settling (`lead` in the
  final decisions tables) are counted and also listed separately.
- The 13 Sep 1673 letter is re-judged only where the counted key differs from key v5; the new count replaces the old only
  if it is not lower.
- The fourth round's PROTOCOL_v6_extensions.md (codes 69 and 87 alone, on held-out bare text) is superseded by this test
  and is not run; its two values are tested here only as part of key v7.
