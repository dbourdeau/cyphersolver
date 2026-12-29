# brand1905: cipher postcard to Hulda Brand, Hamburg to Dülken, May 1905 (HCPortal 1099, DECODE 3285, catalogue 5312)

Status: read · 7 of 8 cipher words (short-text floor: 1 open sign) · key recovered from the ciphertext alone

A picture postcard, "Hamburg, Partie an der Alster". After the clear words "Hamburg ab. 10.50" the sender writes in signs: on the way and rather tired.

## Source

- Tobias Schrödel collection, file cpc_1905-05-21_DE_Hamburg_DE_Dulken_, [HCPortal cryptogram 1099](https://crypto.hcportal.eu/dashboard/cryptograms/1099); also DECODE record 3285. No image is copied here.
- Address side: Fräulein Hulda Brand, Dülken, Rheinland, Langestr. The name is Hulda, not Hilda. Postmarks: Hamburg 19.5.05, Dülken 21.5.05. The recorded date is the day of arrival.

## The cipher

Simple substitution: one sign for one letter, 32 signs, 17 shapes, 18 with the dotted one (`key.tsv`). A dot above the sign for u makes ü. The gaps on the card do not always follow the words.

## Who read it

Mikael Hammarlind, with Claude: transcription, key, reading and translation (issue #4962, 29 December 2026; the same files are on [Zenodo 25746166](https://zenodo.org/records/25746166), licence CC BY 4.0).
**Earlier readings:** none found. HCPortal had it as not solved, by the contributor's check of 29 December 2026.

## Checks (review of 29 December 2026, an AI agent, not a person)

- All 32 signs compared with the HCPortal scan, knowing the text: no difference.
- `decode.py`: the reading follows the key.
- The contributor tested all combinations of German words against the pattern of equal and different signs. The review repeated it with another word list (`lang/lexicons/de.json.gz`, 129,075 words, *müde* added): for the second to fifth words only *unterwegs, ziemlich, und, müde* fit together. The first word can then be *bin, fin, kin, pin* or *ain*; only *bin* makes sense. The test takes the word division as given.

No person has checked the reading.

## Transcription doubts

- `K` (line 3, first sign) - read: ?; checked: image, decode; a stem with an arm to the right, stands once, no value in the key; perhaps v.

## Remaining gaps

- The first sign of line 3 (`K`, a stem with an arm to the right) - blocker: too-short; it stands once. *v. G.* (viele Grüße) fits; *h. G.* does not, because h has another sign.

## Escalation

- [n/a] siblings: no other card to Hulda Brand is known.
- [x] clear-pages: the clear words and the address give no key.
- [n/a] known-keys: a private alphabet.
- [x] print: web search, nothing.
- [x] key-rebuild: the word-pattern test above.
- [x] retry: the open sign looked at again on the scan.
