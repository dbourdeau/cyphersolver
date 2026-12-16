# Hans to Grethe Färber, Schnaitheim to Herbrechtingen, 2 June 1902 (catalogue 5473)

Status: read (short-text floor, one hole in five cipher words)

Hans hid a second greeting in the pictures of the town hall and the school. It says *Besten Grus sendet D[e]in Hans* (“Best regards from [your] Hans”). His ordinary handwriting ends “Mit Gruß Dein Hans.” The cipher gives four words outright. Only the e of the pronoun is supplied. This count covers both arcs and excludes the surrounding Kurrent, which is only partly legible.

Tobias Schrödel collection, [HCPortal 1029](https://crypto.hcportal.eu/dashboard/cryptograms/1029). The date follows the [postmarks](https://api.hcportal.eu/media/3148/cpc_1902-06-02_DE_Schnaitheim_DE_Herbrechtingen__adr.jpg). The day written on the [picture side](https://api.hcportal.eu/media/3147/cpc_1902-06-02_DE_Schnaitheim_DE_Herbrechtingen__pic.jpg) is unclear. Image republication terms have not been verified. Both scans are linked only.

## How to read the numbers

Start at the lower left of the Rathaus oval. Follow the numbers clockwise, taking the isolated 8 beyond the bud, then continue from left to right above the Schule. The [transcription](transcription.txt) separates numbers by spaces. The writer used small strokes or dots and gave no secure word breaks.

Count from 1 in **AEIOU BCDFGHKLMNPQRSTVWXYZ**. The first six numbers, 6 2 19 20 2 15, give BESTEN. The next four give GRUS, with one S. The second 19 starts SENDET. The [literal result](decryption.txt) is BESTENGRUSSENDETD / INHANS. The [German reading](reading.md) and [translation](translation.md) mark the repair. DIR would require 18 in the second school position, where the image gives 15.

The clear signature was visible while the [first copy](initial.txt) was made. Tomáš Pavuk's [JOPPA5 notes](https://github.com/JOPPA5/hcsolve/blob/48e850e25723f701fed87fd7fec1f8c95861aee6/ciphers/hcp-1029/NOTES.md) were consulted after that copy and before proposing the [key](key.json). Pavuk had transcribed both arcs, noticed the looped 2, and tried shifted A1Z26 and affine tables. The alphabet family was chosen after noticing BESTEN GRUS. The order predicts 3, 11 and 1 in the school panel without further choices, but HANS was already visible. This was no blind prediction.

The card supports a vowel-first count with a consonant omitted between H and N. I/J counted once is a convention. The card never uses 12–14. With the vowels in ordinary order, omitting J, K, L or M gives identical text. Unseen positions and arbitrary vowel permutations remain undetermined.

## AI disclosure

OpenAI GPT-6.3 Astra copied the two number arcs and proposed the vowel-first order with Hans's signature in view. Anthropic Claude Opus 5.5 derived the same order separately from the image before seeing that proposal and checked the loop and the two adjacent 19s. OpenAI Codex collated the full-size scan and prepared the replay. No human collation is claimed.

## Transcription doubts

- Groups 2 and 5 (Rathaus) - read: 2 in both places. Checked: image, decode, transcription. The rising stroke after the fifth loop is shorter than the 1 of 15. It separates groups. The initial 21 would give V.
- Groups 7 and 8 - read: 10 and 18. Checked: image, decode, transcription. The pale 10 differs from the earlier proposed 20. The 8 in 18 has been retraced. The result is GR.
- Group 11 - read: 19. Checked: image, decode, transcription. There is no separator between the 1 and the 4-like or 9-like figure. The first copy split them as 1 4. The alternatives 14 and 1 4 give M and AO where S starts SENDET.
- Last 8 and first two school numbers - read: 8 / 3 15. Checked: image, decode, transcription. The dark marks below 8 belong to the flower. The 3 is heavily retraced and the next group meets a chimney. Neither copy shows a separate 2 for E.
- School ending - read: 11 1 15 19. Checked: image, decode, transcription. The short sloping stroke above the roof is a 1 rather than the earlier proposed 7. Both later copies give HANS.

## Remaining gaps

- E in D[e]in - blocker: illegible. The junction between the bud and the school shows no separate 2. The e may have been omitted or obscured under the retraced 3.
- Unused key positions - blocker: too-short. No number distinguishes the competing omissions. No number above 20 occurs.
- Clear margins - blocker: needs-physical-access. Faint pencil, print and the digital watermark obscure parts of the longer message. The excerpts retain those gaps.

## Escalation

- [x] siblings - No parallel card for these correspondents or glossed copy surfaced in the public inventories. This is a loose postcard.
- [x] clear-pages - The clear closing supports the pronoun and name. The address side gives the route and postmarks.
- [n/a] known-keys - The HCPortal record links no key. The earlier attempt gives no working table. Live DECODE access requires a login.
- [x] print - The [source search](PRIOR_ART.md) found no edition giving the missing letter or a table for this card.
- [x] key-rebuild - Compared vowel and consonant orderings, then checked every single consonant omission with the ordinary vowel order.
- [x] retry - Compared both copies with the full-size image and tried the competing group divisions and pronouns.

## Checks

Run `python targets/schnaitheim1902/replay.py` for both literal arcs, the validation pairs and the equivalent alphabets. Run `python docs/_replay.py schnaitheim1902 --check` for the marked difference. The full 23 groups are too short for `python docs/_validate.py schnaitheim1902` to give a statistical verdict on the key.
