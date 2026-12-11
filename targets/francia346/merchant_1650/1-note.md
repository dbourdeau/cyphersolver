# Notes on three early-modern ciphers

Jason Alan Merchant (GitHub `jasonm-ai`). First version 9 Dec 2026; updated 10 Dec 2026 after the replies in dbourdeau/cyphersolver#1650.

These are working notes from an amateur project, offered to the people who did the groundwork. They build on published keys and transcriptions and do not overturn any of them. I have not checked any digit transcription against the original manuscripts myself (the f. 539 corrections are from the Gallica full-resolution image). Most new values rest on context and code-number order, not on a contemporary decipherment.

## Files in this gist

1. `1-note.md`: this note (summary, method, R73, sources)
2. `2-R5640-reading.md`: R5640 graded reading, English, value table with the #1650 cross-checks, three new values from other 1633 letters
3. `3-R5640-line-by-line.txt`: R5640 line-by-line decryption against the digit transcription
4. `4-joyeuse-f539-corrections.md`: the five f. 539 corrections and the checked transcription

## Grades used throughout

- **Confirmed**: a contemporary decipherment or clear copy carries the value.
- **Plausible (strong)**: fits every context found, and the code's number fits the nomenclator's order.
- **Plausible**: fits the few contexts found, nothing against it.
- **Open / unsupported**: too few contexts, or evidence against.

## Summary

| Item | What is offered | Strongest grade | Status after #1650 |
|---|---|---|---|
| Barberini to Ceva, Rome, April 1633 (AAV Segr. Stato Francia 346 f. 237v, DECODE R5640) | A first continuous reading of a letter with no known contemporary decipherment; proposed nomenclator values; a null rule | Plausible (strong) | Values recorded as a lead in `targets/francia346/NOTES.md`; Dudout's cross-check finds 7 values fit, 4 doubtful or unconfirmed, no contradictions |
| Dandini 1580 (ASV Segr. Stato Francia 283C f. 89r, DECODE R73) | Two nomenclator codes pinned by the R72 clear text; one passage re-read | Confirmed | All three accepted (round 32) |
| Joyeuse to Villars, Rome, 15 Feb 1594 (BnF Colbert 33 f. 539) | Five corrections to the existing transcription; still undeciphered | Observation | L4 recorded as pending; the other four are in file 4 |

## R5640 (Barberini to Ceva, April 1633)

R5640 is the only letter in Dudout's sample of the 1632-33 Ceva dossier with no contemporary decipherment. The full reading, the English and the value table are in `2-R5640-reading.md`.

### Nomenclator: a structural finding

Within each prefix the code words run in alphabetical order by first letter. All repository values from 439 to 498 run a, b, f, g, h, m, p, q, t without an inversion (permutation test p ≈ 5×10⁻⁵); the one exception is 411 = V.S. Prefix 3 runs S to V, 8xx f to g, 9xx m to n, 1xx mostly p to r. Outliers: 411, 104, 107, 127. The order holds by first letter only: within a letter it is not strict (see the note on 457/458 in file 2), and 7xx is not strictly alphabetical. I use the order as supporting evidence only.

### Null rule

A lone 2 directly before the separator 6 is a null. In Lasry's letters <372> reads as e + 2 three times ("alla corte cesarea", "insino a me che", "giudicare quanto"), and applying the rule makes four R5640 words parse cleanly. Related: "26" should not be read as a null, because 6 is always a separator; `ceva1632/cipher.py` currently does so (acknowledged in #1650).

## Dandini 1580 (Francia 283C f. 89r, R73)

Accepted by the repository in round 32; listed here for completeness. Token numbers are positions in Lasry's decryption file (D3191).

| Item | Grade | Evidence |
|---|---|---|
| 766^ = quando | Confirmed | R72 "onde <766^> be[ne] … il fatto" aligns with the clear text "onde quando bene non fusse vero il fatto". R73 #287 "et quando [324^] si …" reads well |
| 866^ = come | Confirmed | R72 "il fatto <866^> … presqpone" = clear text "il fatto come vien detto a V.S. da chi presuppone". R73 #175 "come fanno talvolta li servitori amorevoli de' lor patroni" |
| #349-360 "desse credenza" | Confirmed | Spelled entirely in Lasry's letter values; replaces "de [?secretezza]" |
| #413 "intieramente" (90 read as 92) | Plausible (strong), not new | Looks like a transcription slip; needs the image |
| 466^, 324^, 300^ | Open | Each used once, no clear copy |

A hypothesis worth testing: R73 codes group by their last two digits. x66^ are function words (che, per, tanto, quando, come); x24^ and x44^ are titles and royals; x88^ are mostly q-words. If it holds, 466^ is a connective and 324^ a title. Unlike the 1633 nomenclator, these codes are not alphabetical.

## Joyeuse f. 539

See `4-joyeuse-f539-corrections.md`.

## Prior work and sources

Everything above stands on other people's work:
- George Lasry (2020): the key and decryptions for the 1632-33 Ceva dossier letters and for R73.
- D. Bourdeau, B. Dudout and contributors, cyphersolver: the dossiers `targets/ceva1632/`, `targets/francia346/`, `targets/dandini1580r73/`, `targets/dandini1580/` and `targets/joyeuse/`; the R5640 and R5626 digit transcriptions (Dudout, Oct 2026) and the #1650 cross-check; the 1632 code values (33 gli, 88 del, 170 Re, 380 trattato, 831 Francesi and others); the f. 539 transcription.
- The DECODE team (B. Megyesi and colleagues, Stockholm University): the records R72, R73, R5626 and R5640 and their images and transcriptions.
- S. Tomokiyo, Cryptiana: identification of f. 539 (Joyeuse to Villars, 15 Feb 1594) as undeciphered, and the f. 530 alphabet.
- BnF / Gallica: the full-resolution images of Colbert 33.

## Method

The work was done by an amateur with AI assistants (Claude, with leads from Gemini). Every lead from an assistant was re-checked against the sources above before it went into this note, and several were rejected (for example 341 = Italia, 145 = scrive, and a claimed "gli [h]ano" in R5640 that does not occur in the digits). Scripts and full working files are available on request.
