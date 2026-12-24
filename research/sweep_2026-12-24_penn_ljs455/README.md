# Penn LJS 455 sweep (24 December 2026)

One pointer: two pages of an Arabic alchemical manuscript (University of Pennsylvania, Kislak Center, LJS 455, about
1400) carry 19 lines with runs of detached signs. **Not read.** It may not be a cipher: recipe notation or magic
signs are possible. **An Arabist's opinion is requested.** Nobody who reads Arabic has checked the signs or the clear
Arabic.

Run by Brice Dudout with Claude Code (Claude Opus 5.6; the copies and shape matching by separate Claude Opus agents).

## The item

- *Fawāʼid al-ḥabīb* by Ibn al-Bahāʼ (ff. 1r-196v), then *Zinjār al-ḥukamāʼ* by Aḥmad ibn Saʻd Allāh al-Hāshimī.
  "[Egypt?], [1400?]" in Penn's record: <https://find.library.upenn.edu/catalog/9951482483503681>.
- Images: <https://archive.org/details/ljs455> (Public Domain Mark), views n123 and n124, about ff. 61v-62r (the old
  number on n124 is 62). Read at 1378 x 1800 px, the largest size there. No image is included here.
- The volume (477 views) was screened at 400 px, so small signs elsewhere can have been missed.

## The signs

| | n123 | n124 |
|---|---|---|
| lines with detached signs | 15 (6, 7, 9, 10, 14-23, 25; some only in part) | 4 (the first four; the fourth in part) |
| signs, in each copy | 258 | 84 |
| shape classes, copy A / copy B | 35 / 35 | 26 / 30 |
| the two copies agree on | 249 of 261 (95 %) | 70 of 84 (83 %) |

Over both pages: 342 signs, 40 classes in copy A and 45 in copy B, after look-alikes are grouped (`tests/lire.py`).
The agreement is counted after that grouping. Before it, the copyists listed 112 and 101 codes, joined groups included.

- **Shapes like single Arabic letters**, mostly without dots: a vertical stroke like alif (94 of 342, the most common),
  ḥāʼ (35), kāf (23), wāw (20), dāl, rāʼ, ʻayn, mīm, lām, hāʼ, sīn, ṣād, ṭāʼ, yāʼ, lām-alif.
- **Shapes like digits**: 9, 8, 7, 3, 2.
- **Other shapes**: plain cross (11), T, angles open right or left, wide arch with or without a dot, slanted stroke,
  small ring, closed box on a foot, a lambda, a figure 8 on a long base.
- The stroke is often followed by the ḥāʼ shape. There are no regular word dividers. Some signs are joined in twos or threes.
- Red rings and red looped marks close two lines; they are not counted.
- Margin of n123, lines 12 and 15-17: slanted strokes and figures, order unsure. They could be a gloss. Not read.

Two copies were made by separate agents, by shape only, from the same image file: `tests/copieA`, `tests/copieB` (one
row per line, right to left on the page written left to right; `signs.md` defines the codes). They share an image and a model
family, so they are not fully independent. Main disagreements: the grouping of the ḥāʼ shapes and of the angles
(settled by grouping), and on n124 the start and end of the third line and eight single signs.

Other pages: n108 line 17, n118 line 21, n156 lines 2-3, n335 lines 16-17 and n336 lines 5-7 hold short groups of
signs (`small.tsv`). They were not tested. The same series stands on n335 and n336. Single overlined letters on n335 and
n336 may be ordinary number letters.

## The clear Arabic after the signs (n124, lines 4-6)

Proposed transcription, for an Arabist to check. `[?]` marks a doubtful word. No meaning is proposed.

> والحمه [?] عليه والله اعلم . وما رايت غرة [?] من العالم أحمق عقلا من الذي ترجم هذا الوضع . ولينظر ان شا الله تعالى وبه التوفيق

**The verb *tarjama* (ترجم)** in this passage usually means "to translate" or "to give a heading". In medieval Arabic it
is also a word for enciphering, as the review of #3455 pointed out. Two checks (24 December 2026): in Penn LJS 51, a
15th-century book of ciphers read in this repository (`targets/ljs51/`), *mutarjam* is the usual word for a ciphered text;
and Ibn al-Durayhim wrote a book on *ḥall al-tarjama*, "solving ciphers" in the translation given by
<https://en.wikipedia.org/wiki/Ibn_al-Durayhim>. No dictionary or edition was opened. So the word **supports a cipher but
does not prove one**; which sense is meant here is for an Arabist to say.

## What was tried, and failed

The protocol was hashed before any key was tried (`tests/PROTOCOLE.md`, in French, SHA-256 `571a96fe...59ab1`). Keys were
sought on n123 and measured once on n124. Scores are mean log-probabilities per letter in an Arabic four-letter model
(al-Jawbarī, al-Bīrūnī, Ibn al-Bayṭār, al-Rāzī, from OpenITI).

**Unknown key, several signs per letter allowed.** To pass: beat 200 shuffles on n123, then p <= 0.0033 on n124, with both copies.

| model | copy | n123 | best of 200 shuffles | rank | n124, p (2,000 permuted keys) | result |
|---|---|---|---|---|---|---|
| all signs | A | -2.573 | -2.609 | 1 | 0.047 | fails on n124 |
| all signs | B | -2.568 | -2.612 | 1 | 0.009 | fails on n124 |
| vertical stroke is a null | A | -2.496 | -2.417 | 43 | 0.095 | fails |
| vertical stroke is a null | B | -2.542 | -2.423 | 112 | 0.127 | fails |
| stroke + next sign is one unit | A | -2.234 | -2.141 | 103 | 0.088 | fails |
| stroke + next sign is one unit | B | -2.250 | -2.145 | 146 | 0.205 | fails |

The "all signs" keys from the two copies give the same letter for only 137 of 258 signs.

**This does not rule out a substitution.** On artificial texts of the same size the solver recovers the key in 26 of 33
cases for "all signs", 16 of 33 and 7 of 33 for the other two. In a check added after the results, 7 % of copying
errors cut "all signs" to 12 of 60.

**Fixed alphabets**, tested on n123 against permuted values:

| alphabet | copy A, p | copy B, p | result |
|---|---|---|---|
| signs taken as the letters and digits they look like | 0.016 | 0.054 | not passed |
| reversed abjad | 0.84 | 0.88 | not passed |
| al-Qummī's alphabet (from memory, not checked) | 0.042 | 0.043 | not passed |
| Penn LJS 456 (matched on its written sign list) | 0.87 | 0.84 | not passed |
| Ibn Waḥshiyya, Hammer 1806: 82 alphabets recorded, 2 cover half of the signs | 0.016 and 0.10 | 0.041 and 0.15 | not passed (0.0025 needed) |
| Columbia MS Or 152a, first four views: 4 tables recorded | - | - | not testable: they cover 31 % of the signs at most |

p is given for all signs; dropping the vertical stroke is worse in every case tested. The shape matching is one pass by eye. The rights of the
Columbia images are not established, so nothing from them is included.

Departures from the protocol are in `tests/ECARTS.md` (French): two script faults, corrected in copies before n124 was measured.
To rerun: download the four OpenITI texts named in `tests/lm.py`, build the model with it, compile `sol.c`.

## Prior art (23-24 December 2026)

- This repository (`8c2b532f5d9`), its issues and pull requests: no hit for the shelfmark or the titles. `known.py`: no hit.
  PR #3378 was read at its public description only; it is about other manuscripts.
- Penn's catalogue record, Penn Digital Collections, Digital Scriptorium DS692 and the Christie's note (14 October 2003,
  lot 25): no mention of a cipher or signs. Christie's calls both works unrecorded.
- Web searches on the titles, the author and the shelfmark: no study found.
- DECODE: "Pennsylvania", no record. No other term was checked.
- `unsolved.htm` (snapshot of Tomokiyo's list): no Penn or alchemical entry.
- **Not seen:** *Transformation of Knowledge* (London, 2006), p. 110, which describes the manuscript; the OPenn page (no
  answer on two days); the text of Moureau and de Callataÿ, "In Code We Trust" (2021); HCPortal; Cryptiana online.

Because of these gaps this is filed as a pointer, not as a new cipher, and the row has no `vetting` block.

## What is left

1. An Arabist's opinion on the passage above and on whether the signs are writing at all.
2. The 2006 catalogue, *Transformation of Knowledge*, p. 110.
3. A third copy from a larger image, if OPenn has one.
4. Another copy of either work.
5. Cryptiana (Tomokiyo), page by page: only the snapshot of its list of unsolved ciphers was searched.
6. The literature on Arabic cryptology, for the same signs or the same use of *tarjama*: al-Kindī, Ibn ʻAdlān, Ibn
   Dunaynīr and Ibn al-Durayhim in the editions of Mrayati, Meer Alam and at-Tayyan (*Arabic Origins of Cryptology*); al-Kadi in
   *Cryptologia* (1992); Moureau and de Callataÿ (2021).

Items 2, 5 and 6 are needed before this can become a catalogue entry (review of #3455).
