# Notes — Memmingen to Mauerstetten, 7 April 1918 (HCPortal 926, catalogue 5457)

Status: no write-up (solved by others first: Eugen Antal's complete reading, HCPortal AI Decipherment Register entry 2166, 10 December 2026, found on 22 December 2026 after this reading; recorded as read from existing decipherment, kuehnast1899 and perwich1670 precedent). Class read: 28 of 30 cipher words sure = 93.3%; 2 holes, `B38` and `18g2`, each with one sign taken from the sense; the short-text floor of up to 2 holes is used. Not a first break.

## Object and transcription
A World War I field postcard postmarked Memmingen, 7 April 1918 (`S. B. / 5. E. M. G. K. / I. A. K.`), addressed to `Frl. Maria Walter` in `Mauerstetten`, signed by **Gottfried**. The sender line on the address side reads "Schütze Reisach", and the card goes to Maria Walter "b. Herrn K. Reisach": Gottfried is then a first name and the surname is probably Reisach. The left message half carries the clear heading `Memmingen den 7. 4. 18.`, the clear salutation `Liebe {Kösinn}!` (uncertain Kurrent, perhaps *Cousine*), and eight lines (30 space-separated tokens) of an alphanumeric cipher mixing digits `0–9` with German Kurrent consonants (including the Kurrent `ch` ligature transcribed as `ch`).

## Prior solution, found on 22 December 2026
Eugen Antal with OpenAI GPT-6.2 Sol deciphered the whole card on 10 December 2026 ([register entry 2166](https://ai.hcportal.eu/register/), [report](https://ai.hcportal.eu/register/docs/HCPortal_926_report.pdf)), nine days before PR #2796 was opened (19 December). HCPortal now marks cryptogram 926 `Solved`. His key is the one below, and his running text is the same: *Endlich komme ich dazu, Dir zu schreiben. Bin wieder gut angekommen. Lass auch mal was hören. Am Sonntag komme ich wahrscheinlich in Urlaub. Viele Grüße sendet Dir Gottfried.* He counts 27 of 28 word groups (he joins `18g2 k4728` and `w19 0ch23863ch`) and leaves only `B38` open. The reading here was made without his report, as far as the PR and its review show.

What this folder adds: a sign-by-sign transcription, a replay, a control, and one correction. His literal line 1 begins *ANDLICH*; the first sign on the master scan is a `2`, so the writer has *endlich*. The first sign of `18g2`, which his report does not mark, is over a blot and is counted here as a hole.

The card is also DECODE R3133 (`postcard_033`, listed without status, language or cipher type on 22 December 2026).

## Cipher system and key
The 10 digits replace the five German vowels (`1–5`) and five high-frequency sonorants/sibilants (`6–9, 0`) in alphabetical order (`1=a, 2=e, 3=i, 4=o, 5=u, 6=l, 7=m, 8=n, 9=r, 0=s`); all other consonants remain plain Kurrent.

## Validation
- **Mechanical replay**: `docs/_replay.py --check memmingen1918_walter` reproduces all 30 of 30 words with `0 (0.0%)` unmarked differences. The replay applies the key to the signs as transcribed, so it does not show that two of those signs (`3` in `B38`, `1` in `18g2`) come from the sense; they are counted as holes.
- **Control**: `control.py` (5,000 random 10-digit key permutations) passes with `0/5,000` exceedances (`true key: word_hits=28/30, log_freq=220.75; verdict: pass`).

## Transcription doubts
- **L2 end (`B38` -> `Bin`)**: read: `B38` (`Bin`, digit `3` almost wholly under the stamp, only an upper-right tip shows, so it is taken from the sense and the word is a hole; capital `B` distinct from `V` in `V3262`); checked: image, decode.
- **L3 (`g5t 18g2` -> `gut ange`)**: read: `g5t 18g2` (Kurrent `g` carries a rightward stroke through the tail unlike plain `z` in `d1z5`/`z5`; final `t` matches `028d2t`; the first sign of `18g2` is a heavy blot with a tall stroke: a `1` fits, but it is taken from the sense (*angekomen*) and the word is a hole); checked: image, decode.
- **L4 (`L10` -> `Las`)**: read: `L10` (capital Kurrent `L` rather than `D`, giving *Las auch mal was horen*); checked: image, decode.
- **L5 (`048t1g` -> `sontag`)**: read: `048t1g` (`t` written over a blot, final Kurrent `g` with rightward tail stroke); checked: image, decode.
- **L8 (`G4ttf932d.` -> `Gottfried.`)**: read: `G4ttf932d.` (one word, sender's signature; Kurrent `tt` + `f` previously misread as `M`); checked: image, decode.
- **Clear salutation (`Liebe Kösinn!`)**: read: `Kösinn` (uncertain Kurrent with umlaut marks over `o`, long `s`, and `-inn`, perhaps *Cousine*); checked: image, decode.
