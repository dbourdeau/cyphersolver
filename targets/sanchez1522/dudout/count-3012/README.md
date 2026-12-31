# R9618 and the postscript of 13 November 1522 (R9651 = R9655): each hole checked on the image, 30 December 2026

| Text | filed | key alone, unchanged | with two more values shown by a clear text | bar |
|---|---|---|---|---|
| R9618, to the Grand Chancellor, 26-30 June 1522 | 267 of 288, 92.7 % | **276 of 288, 95.8 %** | 278 of 288, 96.5 % | 274 |
| R9651's postscript, 13 November 1522 (the copy counted for R9655) | 127 of 138, 92.0 % | **129 of 138, 93.5 %** | 131 of 138, 94.9 % | 132 |

The bold figures are the ones in `profile.json`. `python recount.py` checks the spelling of each word gained and prints the table.
R9655's own copy (131 of 149) is not recounted: it has the same open codes, and is torn at three line starts.

## What changes
No sign and no key value is changed. Eleven words that the key spells exactly had been counted as holes:
- **R9618 (9)**: *reduzirse*, *Rey de Inglaterra* (one code, `hod`, three words as filed), *de*, *les*, *responderle*, *geles*, *dixele*.
- **R9651 (2)**: *leon* and *anqueuort*.

A word was sure only if two blind readers of the decoded text gave it alike. For *anqueuort* the readers' files show the same word, with a query by one of them. We think it is Enckevoirt, the datary of Adrian VI: the text has "el datario anqueuort". For R9618 the readers' files are not in the folder. We suppose that the readers divided the words differently, as in R9655 (*esperole* / *espero le*). *les* and *leon* had one sign marked as doubtful by one copyist of two. On the image it is the l-sign: a round head and a plain tail, where the t-sign has a stroke at the foot.

## Values shown by a clear text of the time (`values_from_clear.tsv`), not entered in the key
`nuc` nada, `toc` exercito and `no` mucha stand in `key_codes.tsv` with "?"; `zub` is absent. Each one faces a clear word in a decipherment of the time or in another copy of the same letter. R9647 writes in clear "De geronimo adorno no se nada" where R9651 has `zub nuf gad nuc`. If they are entered, the count is the third column, and other letters gain words too; those are not recounted here.

## Holes left
- R9618 (12): five codes without a value (`fac`, `sud`, `sel`, `lud`, `nal`); *palabras*, *palabra* (`mug`), *mejor* (`pif`), *exercito* (`toc`) and *muchas* (`no`), whose values have "?"; and two words that the key spells differently from the sense: "toberar" for *tolerar* (246r.12), "pube" for *duce* (246r.22). The image confirms the signs of both, so they stay holes.
- Postscript (9): `lud`, `tab`, `yob`, `na`, `zub`, *echo* (`vag`), *nada* (`nuc`), *Papa* twice (`mif`).
- **What would settle the postscript**: R9641 (27 October 1522, ff. 173r-174r) has a decipherment of the time with *el Papa* five times and *echo* once, but its cipher is transcribed only at the opening and the end. If `mif` stands there under *Papa*, the postscript passes the bar.

## Method and limits
- The holes, the rule and 135 control signs (45 for each text) were written and hashed before we opened an image (`HOLES-RULE.md`, `WITNESSES.tsv`, `HOLES-RULE.sha256`). The hash was not published beforehand.
- Controls: 135 of 135 signs agree with the image (45 of 45 in each text).
- The check was made by one AI agent that knew the reading. No person has checked the signs.
- The README rule on one-digit slips is not used: the key is a reconstruction (Tomokiyo 2025), not the surviving key.
- Images: DECODE R9618, R9651 and R9655, studied privately; none is reproduced here.
