# talleyrand1807: Talleyrand to the ambassador at Constantinople, No 42, Tilsit, 9 July 1807: key rebuilt from the decipherment of the time

Status: already deciphered at the time (the embassy's decipherment follows the letter), so the text is not new; our part is the transcription, a
partial key of 427 values and its tests. No write-up page yet.

Contributed by Brice Dudout, with Claude agents. No person has checked the figures on the image.

## Document

Centre des Archives diplomatiques de Nantes, 166PO/B/42: <https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/8c4mwd7brq2f>.
Views 22-32: the dispatch in figures, 135 lines, 1169 groups, 448 different, from 5 to 3577; the address, the closing formula and the
signature are in clear. Views 33-36: its decipherment, headed "Dechiffrement de la Dep. No 42. Tilsit 9 Juillet 1807". The ambassador
is General Sébastiani. Views 1-20 of the same volume hold another cipher (four small alphabets switched by 1450-1453, names from 1175), not treated here.

The images were read in the archive's viewer, page by page, in Brice Dudout's browser; they are not reproduced.

## What it says

Peace was signed at Tilsit on the 7th. Sébastiani is to have the Porte accept the articles that concern it, keep secret that France
receives the Seven Islands and Cattaro, and try to obtain passage through the Bosphorus for four Russian ships. He is to complain, with tact, that
the French gunners were sent away and that Sultan Mustafa has not written to Napoleon. For him alone: Napoleon's
system towards the Porte might change, and he is again the friend of Russia. See `reading.md` and `translation.md`.

## Key

`key.tsv`: words, syllables, letters and a few phrases ("la Sublime Porte" 130, "Sa Majesté" 675, "Votre Excellence" 954), no alphabetical order seen,
several numbers for common words. The clear text gives only the string of letters; where one group ends and the next begins is our reading.

- **confirmed** (202): two uses or more that agree;
- **probable** (225): one agreeing use at most, or a limit with the neighbour that is our choice; the letters may shift;
- **stop** (7): 128, 502, 708, 710, 886, 2378, 2613: no letters, mostly at the end of a sentence;
- **open** (14): 61, 242, 316, 334, 664, 665, 682, 760, 890, 980, 1252, 2432, 2611, 3062.

`basis`: `frozen` = in the table fixed before the held-out measure; `later` = added or changed afterwards, from views 31-32 or a second look at the
open numbers. 1151 of 1169 groups have a value or are stops. `controls/final_alignment.txt` gives the cut, group by group.

The figures and the decipherment differ in a few places. The decipherer left out a word at 25.10 ("que vous [61] à
Constantinople", perhaps "avez"), one at 28.05 ("s'il est [1252]", perhaps "vivant"; the clerk's sentence is lame there) and "troupes" (1053) at 32.04 ("par les
troupes russes"). At 29.08 he supplied "laisser" above the line: the figures have no such word. 36 stands for "main" at 25.01 and for "actuellement" at 29.01: perhaps
"main(tenant)". A passage of 12 groups is written twice at 26.04-26.06 and marked by tildes; one copy was left out of the tests.

## Tests

Plan, texts and program hashed before the alignment (`controls/PROTOCOL.md`, `controls/SHA256SUMS-pre.txt`); hashes local, not posted
in the freeze registry. The reader who copied both texts also built the key, so it had seen the held-out pages; no value was taken from them before the measure.

1. **Held-out part, once: pass.** Key fixed on views 22-30 only, then applied to views 31-32 (179 groups). With the 173 values confirmed in
   training: 82 groups covered, letters agreeing 200 of 220 = 0.909; 2,000 controls with the values dealt out at random: best 0.358, mean 0.237. Pass
   mark: 0.85 and best control + 0.30. With the single-use values too (388 values, 122 groups): 0.819, best control 0.248; reported, not decisive.
2. **Consistency in training, by the letter of the plan: not passed.** The plan compared the *median* of 24 runs in the real order with
   200 shuffled orders. The median is 55 agreeing uses of 759, no better than the shuffled orders (at most 76, mean 45; 37 of 200 reach 55 or more), because 21 of the 24 runs did not
   converge. The three that did reach the same solution: 592, 608 and 620 of 759. The plan should have named the best run; it is reported as it stands.

Deviation: the frozen program `align.c` failed on the training part (numerical underflow); `align2.c` corrects this and nothing else
(`controls/PROTOCOL-ADDENDUM.md`, written before the held-out measure). The best run was then corrected by hand on views 22-30 (`controls/build_key.py`).

## Transcription

Two AI readers copied the figures, the second blind to the first: 3 groups of 1169 differed (24.07 642, 28.09 806, 29.09 867), each settled on an
enlargement. The decipherment was also copied twice, the second time blind: about five small differences (il/ils, peut/peu, spelling), none
that changes a word of the sense. Both copies were made from the same captures of the viewer, so a fault of the captures would escape both.

## Prior work

- This repository (targets, catalogue, leads, pull requests): nothing on this piece. Its tables: of the 173 confirmed values, at most 2 agree with any
  existing table, over 50 or more shared numbers.
- Tomokiyo, Cryptiana, pages on French ciphers of the 18th and 19th centuries: no entry for Constantinople in 1807. His page on the
  Grande Armée's great ciphers was not opened.
- Édouard Driault, *La politique orientale de Napoléon. Sébastiani et Gardane, 1806-1808* (1904), cites a letter of Talleyrand to Sébastiani of 9 July 1807
  from the Foreign Ministry's Turkey correspondence, and quotes ciphered instructions of Napoleon, carried by Guilleminot, with nearly the same content and wording
  in the first person. The substance of this dispatch has therefore been known in print since 1904. He gives no key. A full printed text was not found in one search.
- Napoleon's order to Talleyrand for this dispatch is in print: *Correspondance de Napoléon Ier*, to Talleyrand, Tilsit, 9 July 1807
  (seen at review, 26 Dec 2026, in the online text of histoire-empire.org, not in the volume). It says that Guilleminot will carry "une lettre
  chiffrée de vous pour Sebastiani" and gives the contents point by point, in the first person. Its words on the French "que j'ai à Constantinople"
  support "avez" for group 61, which stays open.
- DECODE was not searched.

## Tried on another letter

Bernadotte to Ruffin, 1798 (385 legible groups, 11 to 1183), as a check: 116 groups covered, score z = -0.35 against 2,000 shuffled keys, 1,330 of them as good
or better. Not the same cipher, as expected.

## Remaining gaps

- 14 open numbers (18 groups). Blocker: open codes; another deciphered dispatch in this code would settle them.
- 225 probable values, for their limits. Same blocker.

## Escalation

- Rest of 166PO/B/42 after view 36, and the minister's other dispatches of 1807 in 166PO: not searched here for the same code.
- The minute of this dispatch in the Turkey correspondence (La Courneuve), cited by Driault: not seen.

## Transcription doubts

- 842 (22.04), 958 (22.13), 812 (23.05), 477 (23.06), 498 (25.08) - read: as given; checked: image, second copy, decode; overwritten or blotted, the values fit.
- 130 (28.10) - read: 130 or 190; checked: image, decode; the clear text ("mort") asks for t, so 190 in the tests; `ciphertext.txt` keeps 130?, so `decryption.txt` prints "lasublimeporte" there.
- 463 (32.03) - read: 463; checked: image, second copy; "e" expected here, while it stands after "il" at 26.05 and 26.06; unresolved.
