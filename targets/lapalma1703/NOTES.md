# Willem de la Palma, Elmina, to the Chamber of Amsterdam of the West India Company: three letters in cipher, January to April 1703

Nationaal Archief (The Hague), NL-HaNA 1.05.01.02 (Second West India Company), inv. 484: letters of 16 January (scans 226-227), 8 March (228-229) and 23 April 1703 (230-231). Willem de la Palma was director-general on the Gold Coast.

**Already read at the time; no first reading is claimed.** Every line of cipher has its decipherment written under it, in a hand of the time. The letters of 16 January and 23 April also exist in clear, in the copies of the Chamber of Zeeland (inv. 1284, scans 5 and 6-7). This folder adds the key, which we did not find anywhere, and the transcription. The letter of 10 October 1703 (scan 232) is wholly in clear.

## System

Simple substitution, letter by letter, into letters and figures of an ordinary hand, so that a line looks like writing. Words are divided. Numbers stand in clear. No code words were seen.

- Two signs each for *e* (q, v), *a* (%, u) and *n* (x, long s); two for *i/j/y* (w, b), where w is mostly *i* and *j*, and b mostly *y* and *i*.
- One sign, g, for *u*, *v* and *q*.
- Some signs are swapped letters: p = g and 8 = p; k = s, s = d and d = h; e = t, t = o, o = m; l = r and 6 = l.
- No sign was isolated for *x*.

`key.tsv` has each value with its counts.

## Test

The protocol was hashed locally before any transcription; nothing was registered outside the machine. The key was taken by a script from letter 1 alone, frozen, then run once on letter 3 and compared with the Zeeland copy, which is separate from the interlinear text.

| | share of letters that agree |
|---|---|
| letter 3, frozen key | **0.808** |
| best of 2,000 keys with shuffled values | 0.344 |
| mean of the 2,000 | 0.177 |

The criteria were 0.85, and 0.30 above the best control. The second is met; **the first is not. The test is not passed.** Then letter 2 against its interlinear text, reported without a criterion: 0.740 (best of 200 controls 0.366).

What costs the points, after the fact:

- The copies confuse neighbouring shapes: e/c, t/l, b/6, s/5, q/g, 3/8. Two first copies agreed on only 68% of signs (many of the differences are stray dots).
- For that reason the frozen rule (most frequent value) gave c = *t*, 42 to 33. We now give c = **w**: at the start of words it stands for *w* in 43 of 64 cases (*wy, welke, willen, want*). With this one change letter 3 gives 0.817; this is not a test result.
- The line ends of scan 230 run into the binding, and the Zeeland copy spells some words differently.

## Copies

- All copies were made by Claude Opus agents. No person has checked them.
- The images are 1,100 pixels wide for a double page. All copies come from the same small images, so they do not count as separate witnesses. **A new copy from the full-size scans is the first thing to do.**
- Cipher: two agents saw only strips with the interlinear text masked; a third set settled the differences; a fourth set corrected the result with a sheet of shapes cut from letter 1. None had the key or the clear text. The sheet was labelled by the main agent, who knew them, so the last copy of letter 1 is not independent of the key.
- The main agent had seen all pages, clear text included, before writing the protocol, and had guessed about ten values by eye.
- Interlinear text of letters 1 and 2: two copies, the main agent's and a second agent's who did not have the cipher: 49 words of about 835 differ, most of them left open by the second agent. They were looked at again on the image; those still doubtful are marked `[?word]`.
- The Zeeland copy was transcribed by one agent and compared with the image by the main agent.
- The opening and closing formulas and the marginal summaries were not copied from the cipher.

The files as they were frozen are in `verification/` (protocol in French). To run the test again: `cd verification/travail`, then `python outils/mesure_B.py`.

## Transcription doubts

- c or e, l or t, 6 or b, 5 or s, q or g (throughout) - read: as in transcription.txt, `?` where the copyist marked it; checked: image, decode; not settled sign by sign at this image size.
- Letter 1, line A1.04, last word - read: Peck; checked: image, decode; the cipher begins 8q3 (*pec*), the clerk's word looks like *Peek* or *Peed*.
- Letter 1, line A1.15 - read: Amsone; checked: image, decode; name of an interloper, not identified.
- Letter 2, line C2.09 - read: "on"; checked: image, decode; the cipher has *on ontfangen*, perhaps a repeated syllable; the clerk seems to write *in*.
- Letter 2, line C2.02 - read: alleen; checked: image, decode; the clerk's word is blotted.
- Letter 2, line C3.07 - read: Weeteringe; checked: image, decode; the clerk's word looks like *Wetsringe*.
- Letter 2, line C3.15 - read: [... 2]; checked: image; words added in the margin run into the edge.

## Prior art, 25 December 2026

- This repository at 42676d5c4db, its issues and pull requests: nothing for Elmina, Palma (only the Portuguese expedition of 1916-17), WIC, 1.05.01.02 or Guinea 1703.
- DECODE, public search of the records on 25 December 2026: nothing for Elmina, Palma, Guinea or Gold Coast that concerns these letters. This is metadata only.
- Web searches: nothing on a cipher of Elmina.
- **Not consulted:** Albert van Dantzig, *The Dutch and the Guinea Coast 1674-1742* and his other source editions, which use De la Palma's letters of these years and may print or translate these; Cryptiana.

## Remaining gaps

- The full-size scans were not used (see Copies).
- The secret letters of 21 February 1705 and 21 February 1710 to the same Company, "mostly in Caracters", are mentioned in the resolutions; the originals were not located. If they use this alphabet, this key reads them. We have not seen them.

Photographs: Nationaal Archief. No image is copied here.
