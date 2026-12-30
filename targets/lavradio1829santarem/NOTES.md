# The Marquês de Lavradio to the Visconde de Santarém, Rome, 21 February and 27 May 1829 (not in the catalogue)

Status: in progress (decoded, not read: 95 of 126 cipher words come whole from the key, 75.4%, under the 95% bar). The class and state are our proposal, for the maintainers to set.

Source: Correspondência do 2.º Visconde de Santarém, ed. Rocha Martins, vol. II (1918), pp. 201-202 and 410-412 (Internet Archive, correspondenciac02sant). Clear text with passages in numbers, printed bare. Only the print was seen, not the manuscript.

Files: transcription.txt; key.tsv; decryption.txt (key output, unedited); words.tsv (each word, with both readers); reading.md; translation.md; replay.py, replay.tsv and replay.json; verification/ (criterion, two copies, scripts and result, as frozen; the criterion is in French).

## The key

One number for one letter, 23 values. key.tsv is a copy, byte for byte, of targets/lavradio1830santarem/key.tsv, used unchanged. This repository found the key on 23 December 2026 from these same two letters, in scanned text (research/hunt_2026-12-23/print_runs2/held.json). The letter of 18 October 1830 in the same key has its own folder, targets/lavradio1830santarem.

## Evidence for the key outside the two letters

- **Vol. II p. 286, Santarém to Lavradio, 24 March 1829 (Reservado No. 11):** "Não foi 7 a, 4 g, 8 r, 7 a, 10 d, 7 a vel a S. M. saber". The edition prints number and letter together: *agradavel*. It confirms four values: 7 a, 4 g, 8 r, 10 d. It says nothing on the other 19. We found no mention of the passage in this repository.
- The letter of 18 October 1830 gives AUSTRIA with the same key: seven numbers, six values (a, u, s, t, r, i).
- P. 286 again: the king approves that Lavradio should visit "o Monsenhor Polidori", as in the February cipher.
- P. 375, Santarém to Lavradio, 27 April 1829 (Reservado No. 14), which the May letter answers: the king approves "buscar a intervenção do Cardeal Franzoni". The May cipher has the same matter.

## Measurement: threshold not reached

- Score 0.798; the threshold set beforehand was 0.85. **Not reached.** By letter: 0.716 (February), 0.814 (May).
- Best of 200 controls (the key's letters shuffled): 0.082, mean 0.017. The second condition, 0.30 above the best control, is met. Both were required, so the test failed as set.
- The score is the share of the 600 signs covered by Portuguese words found in the clear text of the same volume, with no misprint corrected.
- The criterion was written and hashed before the decoding. One measurement; no threshold, word list or script changed after it. The hashes (verification/freeze.hash.txt) are from our own record, not a public timestamp, and this is not a registered held-out test.
- Before the measurement we noted, from clear text alone, that a print with 4% of wrong signs would score 0.77 to 0.90. This may explain the miss; it does not turn it into a pass.
- **Not an independent validation.** The key was found from these same letters.

## Two readers

| | words | sure by the key alone | sure after repair of a misprint | probable | restored | unresolved |
|---|---|---|---|---|---|---|
| reader 1 | 126 | 101 | not a class | 14 | 9 | 2 |
| reader 2 | 126 | 95 | 12 | 7 | 11 | 1 |
| **consensus** | **126** | **95** | - | **15** | **12** | **4 (holes)** |

| document | words sure / all | share | state |
|---|---|---|---|
| lavradio21feb1829 (pp. 201-202) | 11/16 | 68.8% | decoded, not read |
| lavradio27may1829 (pp. 410-412) | 84/110 | 76.4% | decoded, not read |

- Consensus rule: the more cautious class of the two; a difference of reading that is not settled is a hole. February: 4 probable, 1 restored. May: 11 probable, 11 restored, 4 holes.
- Reader 2 keeps 12 words "sure after repair of a misprint" apart. We do not count them as sure.
- Reader 2 had the numbers, the key and the page images, not reader 1's sheet. In reader 2's copy the image of p. 202 was cut off, so lines 202.1-202.2 were not checked on the image by that reader. They were compared again afterwards with the complete page image: no difference.

## What the letters say

21 February 1829:

- Lavradio has received Santarém's reserved despatches Nos. 3, 4 and 5 by the Spanish courier (clear text).
- On No. 3, the cipher speaks of making the Portuguese in Rome swear ("fazer", "jurar": probable).
- It says that this would upset negotiations that are well begun. Their object is not named.
- He therefore waits for the king's decisions (clear text).
- He still hopes for an audience of Monsignor Polidori and has not yet obtained it.

27 May 1829:

- After an audience of the Pope ("papa": one syllable supplied) Lavradio wrote to the Secretary of State. He sends a copy and has no answer yet.
- He is glad that the king approves his seeking the intervention of Cardinal Fransoni (name restored).
- Influential persons in Rome think that recognition by the powers will come shortly.
- It is feared that the king may be [...] to abdicate. The clear text before it speaks of the king of Sardinia.
- That kingdom has two parties, one for the prince of Carignan and one for the duke of Modena; trouble is expected.
- After naming Count Riccini in clear, he writes that "they" have been in touch with him and that their king defends "our" cause.
- The minister of Turin (probable), Crossa, was sorry not to have met him at the cardinal's house. Who reports this to whom is not certain.
- He concludes that these gentlemen see things with other eyes ("olhos": restored).

## Transcription doubts

Two copies made apart from the page images: 598 numbers of 598 the same. With the single letters "á" and "s" there are 600 signs (95 + 505). The 582 of the hunt notes came from scanned text.

- 11 (201.1) - read: 11; checked: image, decode, second copy; second digit worn.
- 14 (201.3, after "8, 7,") - read: 14; checked: image, decode, second copy; its 1 is faint.
- stop after 1 (411.12) - read: comma; checked: image, second copy; broken type, no effect on the number.
- mark after 7 (411.15) - read: comma; checked: image, second copy; a stain beside it.
- Nine signs outside the key, all printed so: 16, 58, 78, 80, 162, 0, "1s", "á", "s". They are left as printed. 58, 78 and 162 look like 5 8, 7 8 and 16 2 with a comma lost.

## Remaining gaps

- 31 words of 126 are not sure: 15 probable, 12 restored, 4 holes - blocker: needs-physical-access: many look like misprints of 1918, which only the manuscript can settle.
- The four holes, all in the May letter: w020 "excelencia" or "e[x]celenca"; w043 "do", the end of a participle whose beginning is not printed; w057 "pelo" or "polo"; w069 "ce", perhaps "se" or "me".
- A blank is printed on p. 410 before "ate hoje"; numbers may be missing there. Extent unknown; not counted.
- 16 has no value in key.tsv - blocker: no-key-material: x would suit two places (a16am, e162elenca). It is not added to the key.

## Escalation

- [x] siblings: the letter of 18 October 1830 (targets/lavradio1830santarem).
- [x] clear-pages: pp. 286 and 375 of vol. II.
- [x] known-keys: the key of 23 December 2026.
- [x] print: no reading printed beside the numbers.
- [ ] key-rebuild: 16 open.
- [ ] retry: a check by a person.
- [ ] physical: the manuscript not seen.

## Limits

- Copyists and readers are AI agents (Anthropic Claude). No person has checked the copies or the reading.
- DECODE was not searched. The proper names were not checked in any source outside the edition.

## Who

The key and the earlier reading from scanned text: Daniel Bourdeau's project (research/hunt_2026-12-23/print_runs2/held.json, with extracts of the May letter). Added here by Brice Dudout, with Claude agents: the two copies from the page images, the measurement, the two readers' sheets and the passage of p. 286.
