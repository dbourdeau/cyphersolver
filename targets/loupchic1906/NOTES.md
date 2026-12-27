# Le Supplément, the "Ka" notices, February 1906 (catalogue 10582, 10583)

Status: read in part. 11 of 22 cipher words are given exactly by the key; 6 more are clear but have a replaced or missing letter; 5 (groups 5 and 6) are not read. The word count of groups 5 and 6 is itself a guess.

Two coded personal notices addressed to "Ka." in the "Petite correspondance" of *Le Supplément* (Paris), p. 4:

- **10582**, no. 2575, 1 February 1906, signed Loupchic: https://gallica.bnf.fr/ark:/12148/bpt6k7526033d
- **10583**, no. 2577, 10 February 1906: https://gallica.bnf.fr/ark:/12148/bpt6k75260372

Solution posted in issue #4307, files in PR #4429. This folder holds the transcription, the key, a script that decodes
and checks the groups, and the search program that found the key, with its controls (`search/`). The maintainers added
`decryption.txt`, `reading.md`, `translation.md` and `profile.json` in the review (27 December 2026).

## System

The notice of 1 February states it: "Ecris mon prénom, nom, nom de rue, et numérote les lettres. Tu pourras lire."
(Write my first name, surname and street name, and number the letters. You will be able to read.) Each number is a
position in that string, so a letter that occurs several times has several numbers.

## Key

**LOUIS FOREST, RUE DE LA BIENFAISANCE**: 30 letters, and 30 is the highest number used (`key.txt`).

- Numbers 6, 16 and 28 never occur. 16 and 28 are fixed by the street name; **6, the F of Forest, is inferred from the
  name only**.
- The key has no g, h, j, k, m, p, q, v, w, x, y, z. The writer puts b for p, n for m, s for x and f for v, and drops h.
  In group (8) the m is printed in clear between the numbers.

## Texts

- `transcription.txt`: both notices in full, from zoomed screenshots of the Gallica pages (the OCR drops the second
  "3, 8" of group (6) and garbles "âne !"). Group numbers (1)-(8) are added.
- `decode.txt`: the mechanical decode of all 91 numbers, written and checked by `python decode.py`.

| Group | Decode | Reading |
|---|---|---|
| (1) | delondre | de Londre[s] |
| (2) | basseraitaruesanedideuseuresrelferideausitu | [p]asserai ta rue sa[m]edi deu[x] [h]eures. Rel[ève] rideau si tu |
| (3) | necris | n'écris |
| (4) | telire | te lire |
| (5) | faifeir | [?va y voir] |
| (6) | enrifourur | [?Henri Four...] |
| (7) | docteur | docteur |
| (8) | taime | t'aime |

**1 February.** Suis revenu voyage, de Londre[s]. Espérais au retour, suivant lettre. Temps si, si long ! [P]asserai ta
rue sa[m]edi deu[x] [h]eures. Rel[ève] rideau si tu pense sortir bientôt. Loupchic.

> Back from my trip, from London. Was hoping, on my return, as per letter. Time so, so long! Will pass along your street
> Saturday two o'clock. Raise the curtain if you expect to go out soon. Loupchic.

**10 February.** Merci. N'écris plus. Vrai bonheur te lire. Si cas nécessaire [?va y voir] mad. [?Henri Four...], un
dimanche. Ton docteur, âne ! Trop joli rêve pour appar. T'aime.

> Thank you. Write no more. True happiness to read you. If need be, [?go and see] Mme [?Henri Four...], one Sunday. Your
> doctor, donkey! Too lovely a dream for flat [appar., abbreviated]. Love you.

## Outside check

*Le Supplément* of Tuesday 30 January 1906 (https://gallica.bnf.fr/ark:/12148/bpt6k75260320, p. 4, column 5) has, in the
same column, a notice in clear: "Ka. Pars pour Londres jusqu'à dimanche. Que le beau temps te remette. Loupchic."
(Leaving for London until Sunday. May the fine weather restore you.) The key gave *de Londre* in group (1) before this
notice was known, so it is a check from outside the cipher. chikchikchak found it in the OCR, which prints *reniette*;
the review read the page image: *remette*. The OCR of all 104 issues from November 1905 to June 1906 has no other notice
to Ka or from Loupchic (search by chikchikchak).

## Comparison with the page images

In the review (27 December 2026) an AI agent compared all 91 numbers and the clear words with the three pages on Gallica
(IIIF images). No number differs. The stop after "12, 9" in group (2) falls at a line end, and the same worn comma stands
after "11, 9" in group (7), so it is probably a comma that did not print fully and not a division of words. In group (6)
the first "3, 8," ends a line and the second begins the next one.

## Transcription doubts

- the stop after "12, 9" (group 2, line end) - read: a comma that did not print fully; checked: image, decode; no word ends there
- the second "3, 8" (group 6) - read: as printed; checked: image, decode; perhaps the compositor's repetition

## How the key was found

From the ciphertext, with the rule and the clear words printed in the notices: an exhaustive search over real names
(183 first names x 5,000 surnames x 6,965 street spellings, 632,488,911 keys), keeping keys under which group (7)
decodes to a seven-letter French word, ranked with a French 5-gram model. The key scores -146.9; the best key on any
other street -188.2; the same search with the key numbers shuffled -180.1 at best (three runs). On three made-up
notices the search put the true key first. Details, commands and outputs: `search/README.md`.

`docs/_validate.py` (27 December 2026, `validation.tsv`, model fr-modern): **underdetermined**. The key scores -2.772 per
letter, random keys -4.760 on average, but a key fitted freely to shuffled numbers reaches -2.405. So the letters alone
are too few for this test; the evidence is the stated rule, the search over real names and the clear notice.

## Remaining gaps

- Group (5) `faifeir` - blocker: too-short. "va y voir" is a proposal (f for v, i for y, and e where o is wanted).
- Group (6) `enrifourur` - blocker: too-short. "Henri" fits; the surname is open. The second "3, 8" may be a compositor's repetition ("Four...").
- Group (2) `relfe` - blocker: too-short. It lacks a letter of "relève"; the print has the same numbers.

Not gaps in the text: number 6 (F) is never used, and the F is taken from the name. Whether the sender was the journalist Louis Forest (Louis Nathan, 1872-1933, *Le Matin*)
is not established: nothing found places him in the rue de la Bienfaisance.

## Escalation

- [x] siblings: the OCR of 104 issues, November 1905 to June 1906, gives only the clear notice of 30 January.
- [x] clear-pages: the clear words of both notices and the clear notice are used above.
- [x] known-keys: not applicable; the key is the writer's own name and address.
- [x] print: no printed solution found (web search, December 2026).
- [x] key-rebuild: the key is complete; 27 of its 30 numbers occur.
- [x] retry: groups 5 and 6 decoded again from the page image; the numbers are as copied.

## Credit and licence

chikchikchak. Transcription, key, reading, translation and notes under CC BY 4.0; code under MIT. Claude Code
(Anthropic, Claude Opus 5.5) wrote the programs, made the transcription from screenshots supplied by chikchikchak, and
drafted these notes. No person has checked the reading against the page images.
