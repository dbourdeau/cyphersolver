# Catalogue 11064: Giuseppe Mazzini to unnamed 'Fratelli', May 1869

Status: read in part. 11 of 14 cipher words read with nothing supplied; 38 of 46 numbers give the reading's letter
(docs/_replay.py). Three holes, one over the short-text floor of two: two place names the numbers do not give as printed,
and one misprinted line number (Gen[ova]).

## What it is

A letter from Lugano, May 1869, to a committee the edition leaves unnamed ("A .........", "Fratelli"). The autograph is in
the Museo del Risorgimento, Rome; the Edizione Nazionale (vol. LXXXVII) prints the cipher numbers bare. Mazzini explains
that he has held back a group that wanted to rise at once, and gives the date he has in mind: mid-August, with the
following of Genoa, Milan and the Centre assured; work must be pushed in Salerno; a group reports buying arms. The rising
planned for 1869 did not happen; the same plan returns in 1870 (targets/mazzini1870, mazzini1870giarrizzo). The mention
of Salerno and the Clarina key (which Mazzini assigns to Naples in 1870) suggest a southern committee; that is our
inference, not the edition's.

## The system and the key

Mazzini's verse book cipher (as in mazzini1870): Roman numeral = line of a poem, Arabic numbers = letters of that line,
letters only; the line holds until the next Roman numeral. Key: Giovanni Berchet, Clarina (1824), first stanza, six lines
(KEY_TEXTS.md). Mazzini names it in a letter of 3 May 1870 to Niccolò Le Piane in Naples (vol. LXXXIX p. 162): "ritenete
per base la Clarina di Berchet. Dav[ide] ha i Profughi di Parga." Checked on the page image.

## Transcription doubts

Printed type, one page (p. 336, leaf n333 of scrittieditiedin87mazz). The doubts are numbers that do not give a word.

- 11064 g01 `V.15.3.5., etc.` - read: ###.; checked: image (p. 336, leaf n333, zoomed), decode, transcription (the Gemini agent's); key gives vlr.; a place, not identified.
- 11064 g03 `9.III.2.1.7., etc.` - read: agos.; checked: image (p. 336, leaf n333, zoomed), decode, transcription (the Gemini agent's); line II carried over for 9 (= a).
- 11064 g05 `II.2.II.4.7., etc.` - read: [g]en.; checked: image (p. 336, leaf n333, zoomed), decode, transcription (the Gemini agent's); key gives oen.: II.2 (= o) printed where III.2 (= g, as in the group before) is needed: Gen[ova].
- 11064 g12 `I.7.2.10., etc` - read: pop.; checked: image (p. 336, leaf n333, zoomed), decode, transcription (the Gemini agent's); printed 'etc' without the full stop.
- 11064 g14 `II.16.9.VI.2.3., etc.` - read: ####.; checked: image (p. 336, leaf n333, zoomed), decode, transcription (the Gemini agent's); key gives maod.; a place or person, not identified.
Two readers: Claude's image transcription and the Gemini agent's agree group for group. No blind sheet: clean print.

- none other: the remaining nine groups are clean in print and give their words as printed.

## Remaining gaps

- g01 and g14 (two places) and g05 (Gen[ova]) - blocker: needs-physical-access (the autograph in Rome).
- Bare code numbers 19., 24.23.25., 40., 41. - blocker: open-codes.

## Escalation

- [x] siblings: the other open Mazzini catalogue letters (11036, 11051-11061, 11063, 11065-11067) were tried with all four
  keys of the Mazzini set (mazzini1870, mazzini1870giarrizzo and this target) and with Berchet's Profughi di Parga:
  none fits, so no sibling letter is missing from this target (contributor, PR #2606). 11062 was not part of that
  sweep (the range "11051-11063" in the body of #2606 should have said 11051-11061 and 11063; targets/mazzini1870/NOTES.md).
- [x] clear-pages: the edition prints the numbers bare, with no decipherment (vol. LXXXVII pp. 335-336); the clear
  text around each group is what the reading is checked against.
- [x] known-keys: the Clarina, the key Mazzini names for his Naples correspondence (vol. LXXXIX p. 162), gives 11 of
  the 14 words exactly (two places unread, one misprinted number); the other keys of the set were tried on the siblings above.
- [x] print: vol. LXXXVII and LXXXIX searched (LXXXIX OCR grepped) and a web search made: no printed decipherment (PRIOR_ART.md).
- [n/a] key-rebuild: the key is Berchet's printed stanza, complete for every position the groups use; there is
  nothing to extend.
- [x] retry: every single-number change tried on g01 and g14 (PR review of #2606, 17 Dec 2026): g01 (vlr) gives
  var, ver, vir among others, g14 (maod) gives mand, mard, maid among others; context does not single one out, so
  both stay holes. g05 is the one change (II.2 for III.2) that gives Gen[ova].

## Sibling letters and 11062

11062 (vol. LXXXVII, 1868, to Giuseppe Nathan) was not part of the PR #2606 sweep: the range "11051-11063" in the
body of #2606 should have said 11051-11061 and 11063, the letters that fit none of the known keys (targets/mazzini1870/NOTES.md,
"Related letter, not in this target"). The Gemini agent decodes 11062 with the Byron key of the Sara Nathan letters,
with one misprinted group (G01 gives bipwipno for bisogno) and one group on line X; its page images have not been
checked, so it is counted in neither target.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1869clarina --check`: reproduces (every difference marked).
- `python3 control.py`: 11/11 checkable words; 2000 line-wise shuffles max 2.
- `docs/_check_profile.py`: valid. `docs/_check_terms.py`: 0. `docs/_check_reading.py`: last line in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) followed Mazzini's own note to the Clarina
key and made the first transcription. Anthropic Claude Opus 5.5 (lead) checked the key letter and every group on the page
images and wrote this folder.
