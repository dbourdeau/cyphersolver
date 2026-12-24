# calles1927: President Calles to Arturo M. Elías, New York, 29 January 1927

Status: no write-up. Already solved: the clear text stands in the same file, as Calles's pencil draft; the key was rebuilt from it here.

FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, [UNM item 7084, PDF p. 21](https://econtent.unm.edu/digital/api/collection/fapecft/id/7084/download#page=21) (catalogue 11831). File copy of telegram SPA-1027. The scans are linked, not copied.

[Transcription](transcription.txt) · [draft](period_draft.txt) · [key](key.tsv) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md) · [check](verify.py)

## What it says
Elías is to send the lawyer Frueauff to San Francisco for 4 February, to get in touch with General Obregón, in absolute secrecy. Elías answered in clear on 31 January (p. 35): Frueauff leaves the next day and will be in San Francisco on the evening of the fourth.

## The draft
Page 18 is Obregón's telegram of 28 January. The draft is written in pencil under it. Blue strokes stand over the letters and red strokes cut the text into fives. The contributor counts 121 blue strokes for 121 letters, and 21 of the 24 red strokes exactly at the group ends of the telegram; the review looked at the marks but did not count them.

## Key
Five alphabets in turn: letter n uses alphabet ((n - 1) mod 5) + 1. The telegram shows 67 cells of them ([key.tsv](key.tsv)); the rest is unknown. By the contributor's tests it is not the 1921 square of [otalora1921](../otalora1921/NOTES.md), and no single pair of mixed alphabets slides through all five rows. Issue #3557 (Feng-Yi (Hamilton) Wang, 24 Dec 2026, with Gemini) found that four rows fit one pair exactly: a plain-side order P and a cipher-side order C with cipher = C^-1(P(clear) + s) mod 26, shifts s = 0, 2, 10, 5 for alphabets 1, 2, 4, 5 (51 of 51 cells). Alphabet 3, left out of that fit, gives the same difference mod 13 in all 13 cells it can be tested on (9 at shift 25, 4 at 25 + 13: clear F, G, T, U). Reproduced in the review of #3557 with the issue's script on this key.tsv. It describes the cells the telegram shows; it adds no letter to the reading, and the 30 further cells the issue proposes are conjecture. TOKAXI has six letters and the period is five; what the word stands for is not known.

## Test
`python verify.py`. The draft fits all 121 letters without a conflict. With the alphabets built from letters 1 to 96 only, 18 of the last 25 letters decipher and all 18 agree with the draft. In the review, the draft set against the same 24 groups in random order gave at least 63 conflicts in 2,000 trials. The contributor sealed three plans before running them; the first two failed and the third is this one.

This proves that the draft is the text of the telegram. It is not an independent reading: the key comes from the draft, so the key output repeats it.

## Transcription doubts
- 4th letter of PHAMT - read: M; checked: image, decode; could be N
- 2nd letter of GFTHO - read: F; checked: image, decode; could be J
- 3rd and 4th letters of RLWML - read: WM; checked: image, decode; heavy ink
- 4th letter of PZAIL - read: I; checked: image, decode; could be T

## Limits
- All readers are AI models. No person has compared the groups with the scan.
- The lines of the draft were read with the telegram at hand.

## Remaining gaps
- the 63 cells of the five alphabets that this telegram does not use - blocker: no-key-material

## Escalation
- [x] siblings - the 1921 square of catalogue 11828 does not fit
- [x] clear-pages - draft on p. 18, answer on p. 35
- [x] known-keys - no key in the repository fits
- [ ] print - no edition found; the table of the clave Relaciones of 1927 was not found
- [x] key-rebuild - 67 cells
- [n/a] retry - every word is known

## Prior work
None found by the contributor in a web search on 23 December 2026, nor when the catalogue entry was made on 21 December 2026.

## Credit
Jacob Houtrouw (writing as Jake Tschakka), issue #3420: found the draft; transcription, key, reading and translation, made with Claude (Anthropic), CC BY 4.0. Lead: catalogue 11831.
