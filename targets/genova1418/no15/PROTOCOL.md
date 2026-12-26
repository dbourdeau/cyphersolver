# PROTOCOL for AGS Estado 1418,15 (written 26 Dec 2026, before any sign was copied, decoded or measured)
Model: ../PROTOCOL.md and AMENDMENT-1 to 4 of genova1418 (nos. 9, 10, 14). Same key, same letter model, same rule.

## Piece
D = AGS EST,LEG,1418,15 (PARES 6697827), Genoa, 25 May 1585, Pedro de Mendoza to Philip II, 6 images. Images 1 and 4 in clear, 5 and 6 blank or address. Cipher on images 2 and 3.

## Known beforehand, stated plainly
- The PARES notice (contents summary, no decipherment named, related unit 1418,14).
- The six images were seen in the viewer at 44 %: clear text legible, cipher signs not. The clear text of image 1 is that of no. 14, which is marked "Dup.da": D is probably another dispatch of the same letter.
- No. 14 has been decoded and read in part (genova1418). So the MEANING of D is partly known to the author. The copyists, arbiter and first readers are not told of no. 14.

## Held out
All cipher lines of images 2 and 3, nothing left out. No exploration portion: nothing is learned from D before the run.

## Keys, unchanged
K0 = Cg.12 as published (targets/sfondrati1583/key.tsv cff2ab99..., addendum c0e78d4b..., decrypt.py e0bc6f85...). K0 decides. K1 = K0 + next-letter rule of genova1418/KEY-K1.md (after Tomokiyo), reported beside it.

## Copies
Two blind copyists per page (strips cut at different heights; shapes only, SIGNS.md; no key, name, language or purpose). A third blind copyist settles the differences by shape. SIGNS.md is that of genova1418 with the correction of its AMENDMENT-3 (numbers up to 99) built in. Merged copies hashed before the run, never changed after.

## One run
Score = mean log-probability per letter, order-4 letter model on Don Quijote (27f5064a...). Seed 20261226. Families C (consonant values shuffled) and V (vowel values shuffled), 200 keys each; L (cursive letters) for K1.
PASS if ALL hold: at least 80 % of the signs valued; score above the 200 C and the 200 V controls; z(C) >= 4; gap over the best V control >= 0.30. Under 300 signs: short-text rule (2,000 keys per family). Anything else = fail, said as such.

## Collation with no. 14 (after the run, fixed here)
The frozen copies of D are aligned with the frozen final copies of no. 14 (C02, C03). Reported: share of identical tokens; places where one dispatch has a code word and the other spells the word in syllables.
- A code word gets a value "from the twin" only if the other dispatch spells it out at the same place with the neighbours on both sides matching in value under K0/K1. Anything else stays a hypothesis.
- Chance check: the same alignment of D with its own line order shuffled (200 times).
- If the two ciphertexts are the same sign for sign, D is NOT independent evidence for the key, and this is said beside the score.

## Reading
Two readers of the sense, independent, on D alone, without no. 14. Certain / probable {x} / restored [x] / not read; a code word is never certain. Consensus = certain for both. Rates truncated.
A second count, "with the twin", counts as certain a code word whose value is given by the twin under the rule above; both counts are always given, the first one decides the label.
"read" needs at least 95 % certain words; from 60 % "read in part"; below, "decoded, not read". Never "first", "new", "solved".

## Known gap
Hashes stay on this machine until the commit is pushed.
