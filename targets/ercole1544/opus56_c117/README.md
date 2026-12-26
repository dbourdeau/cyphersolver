# ercole1544: second transcription and first draft of a continuous reading of cc. 117r-118r

Catalogue 1554, letter 5 (cc. 117r-118r): 470 of 764 word units sure by the strict count (61.5%), 734 verbatim from this transcription (96.1%). A clear-text minute of the same letter exists in the Vatican register and supports the reading. Proposed status: read in part. The grade is the reviewer's.

Transcribed, read and translated by an AI model, Claude Opus 5.6 (Anthropic), on 25 December 2026, at the request of the submitter. No historian, palaeographer or native reader of Italian has checked it.

## How this relates to earlier work

- **The key is WAINUT's** (LcCompany), as published in `targets/ercole1544`. It is applied here, not rediscovered.
- WAINUT also published a transcription of these pages and marked the letter "decoded, not read", noting Luzzara, the crossing of the Po and the master of the horse. Those identifications are WAINUT's.
- The values 55 *ben* and 69 *così* are Andrew Aymeloglu's, as is the study of the Vatican register (up to the dispatch of 5 May) that led me to look there. The rule for "sure" words follows Brice Dudout's.
- New here: a second transcription from the images, a reading in sentences from first sign to last, an English translation, the link to the clear minute in the Vatican register, and values for the codes listed in `key_values.tsv`.

## Summary

The writer explains to "Your Excellency" why he refused to let "these young men of ours" muster troops on his land: messer Camillo had written, in His Excellency's name, that troops should not be raised in the dominion. With the French near and strong, he says, the refusal is now even more necessary. He then reports the week's events: money from Cremona came only at midday on Saturday; on Sunday the French took Luzzara and crossed the Po; on Monday, "which was yesterday", they took Casalmaggiore. He names Paolo Luzzasco, Sforza Pallavicino, a lord of the Sanseverino house and signor Malatesta, who is off to Rodigo.

## The clear minute in the Vatican register

Barb. lat. 5792, ff. 53r-54v ([viewer](https://digi.vatlib.it/view/MSS_Barb.lat.5792/0107)) holds a clear-text minute of this letter, headed as cipher to Don Ferrante and dated Mantua, 6 May 1544. This settles three things the leaves do not say: the sender (Cardinal Ercole Gonzaga), the recipient (Ferrante Gonzaga) and the date. The date had been inferred before the register was opened, from "Monday, which was yesterday".

The minute is worded differently from the ciphered letter, so it cannot confirm every word. The passage at E11-E15, which quotes messer Camillo, has no counterpart in it.

**Test.** A copy of the reading was frozen before the register was opened (`reading_0117_0118.md`, sha256 starting d1b3bd34), then aligned with my own reading of the minute. The freezing is my statement; nobody witnessed it.

| Words of 4+ letters found in the same order in the minute | Share |
|---|---|
| All | 246 of 403, 61.0% |
| Words where both transcriptions of the cipher agree | 124 of 191, 64.9% |
| Words where they differ, so resting on my signs alone | 109 of 190, 57.4% |
| Control: the minute with its words shuffled, 20 runs | mean 9.9%, highest 12.7% |

Words resting on my signs alone are matched nearly as often as the agreed ones. That supports the transcription as a whole; it does not prove any single word that has no match. The minute was read by the same AI model, on screen. No image or transcription of it is included, because the Vatican Library requires permission for reproduction.

**After the register was opened** these changes were made: 59 *quanto* at E19 (the digits had been misread as `s z`), 75 as `[?dunque]` (I had proposed *ancor*, which was wrong), and 36 at E23 as `[?questo]`. The proposals for 36, 56, 63, 65 and 66 were made before it and agree with it. The current reading must therefore not be scored against the register as if it were independent.

## Earlier notice of the content

- G. Brunelli's article on Ercole Gonzaga in the *Dizionario Biografico degli Italiani* quotes a sentence from a letter to Ferrante of 6 May 1544, citing *Mantova. La storia*, II, p. 316. It is the sentence at F05-F07. Part of the content has therefore been in print for decades.
- I searched the project's issues and pull requests by title and the web, and found no other reading of these cipher leaves. That is not proof that none exists, and no priority is claimed.

## Files

| File | What it is |
|---|---|
| `transcription_0117_0118.txt` | the signs, 69 lines; E = c. 117r, F = c. 117v, G = c. 118r, as in the published file |
| `decryption_0117_0118.txt` | unedited output of the key |
| `reading_0117_0118.md` | Italian reading in sentences, with marks |
| `editorial_0117_0118.md` | every departure from the key's output |
| `translation_0117_0118.md` | English, with the same holes |
| `key_values.tsv` | values that are doubtful, new or proposed |
| `reading_source.txt`, `build.py` | source of the reading, and the script that makes and checks the files above |
| `base_key.tsv`, `base_transcription.txt` | unchanged copies of WAINUT's published files, needed by `build.py` |

`python3 -I build.py` stops if an unmarked word differs from the key's output by one letter, or if any sign is left out.

## Counts

| | Word units | Share |
|---|---|---|
| Total | 764 | |
| Verbatim from this transcription | 734 | 96.1% |
| of which sure: both transcriptions give the same signs | 470 | 61.5% |
| Repaired (`word°`) | 19 | 2.5% |
| Proposed (`[?word]`) | 9 | 1.2% |
| Open code or unread | 2 | 0.3% |

A unit is a word, with elided words counted apart and a code counted as one. The two transcriptions agree on 2,527 signs (84.6% of the longer). The gap between 96.1% and 61.5% is therefore words that rest on my reading of the signs alone. A blind third reading of the signs where the two differ would settle most of them.

## Checks

- Share of letters inside Italian words of five letters or more: 66.7% with the key, 46.8% for the published transcription with the same key, at most 2.8% over 200 shuffled keys (mean 0.4%).
- Letter-pair score: -2.57 with the key; best of 1,000 shuffled keys -3.51.
- These show that the key is right and that this transcription yields more Italian than the first. They do not show that any single word is right. **The transcription was not blind**: I knew the key, and sense may have helped to choose between look-alike signs, which also raises the first figure.

## Transcription doubts

- `31` (F02, start) - read: 31, *io*; checked: image, decode, transcription; the last digit is inked over and has a dot. The sense wants 30, *che*, and the minute has a relative clause here, so the reading has `[?che]` and counts a hole.
- `75` (E26, second code) - read: 75, *italiani*; checked: image, decode; the digits are clear, but *Italians* makes no sense here and the minute has *donque*. Shown as `[?dunque]`; either 75 has a second value or the writer slipped.
- `36` (E23) - read: 36; checked: image, decode; the sense and the minute want *questo* (39). Probably the writer's slip. Shown as `[?questo]`.
- `59` (E19) - read: 59, *quanto*; checked: image, decode; first read as `s z` (*fm*), corrected on an enlargement after the register was opened.
- `5?4` (F10, line end) - read: 54; checked: image; smudged. Open; the minute has nothing here.
- `?` (F07, third sign) - read: none; checked: image; overwritten, perhaps cancelled. *s'ha° hauto*.
- `f c … g` (E13) - read: *laspi antar*; checked: image, decode; the sense wants *lasci andar* (sign c for p, and g for q; both pairs look alike). Marked as repairs.
- `19` (F10) - read: 19, *ss*, giving *Monfessato*; checked: image, decode; *Monferrato* needs 18.
- `z` (F11) - read: z, *pensamo*; checked: image, decode; first read as 19, *pensasso*, and corrected on an enlargement.
- The remaining repairs are one-letter slips, listed in `editorial_0117_0118.md`.

## Remaining gaps

- Codes 46 (E12) and 54 (F10) - blocker: open-codes; the minute has no counterpart for either. 46 is a person who "is content" that the troops muster, perhaps *Sua Eccellenza*.
- Codes 36, 56, 63, 65, 66 and 75 - blocker: open-codes; the minute supports the values shown, but with one or two uses each they stay in brackets. For 66 Aymeloglu guesses *può* (one use, c. 102). Both cannot stand.
- 264 verbatim words where the two transcriptions differ - blocker: one reader; needs a blind third reading of those signs.

## Images

Biblioteca Estense Universitaria, Modena, Autografoteca Campori, Gonzaga, Ercole; Lodovico Media Library, IIIF manifest `cc7e0879-6146-4ea7-8444-d76047f1e04f`, licence stated CC BY-NC-SA. Used privately, none included. The Vatican manuscript was viewed in the library's online viewer only. Checked on 25 December 2026: the library's [licence page](https://lodovico.medialibrary.it/pagine/pagina.aspx?id=771) allows sharing and adaptation of the web-resolution files for non-commercial use with attribution, under the same licence. Neither that page nor the platform's [terms of use](https://lodovico.medialibrary.it/pagine/policy.aspx) mentions AI analysis; the terms do forbid systematic automated harvesting. Nobody at the library was asked.
