# Notes — Memmingen to Mauerstetten, 7 April 1918 (HCPortal 926, catalogue 5457)

Status: read (30 of 30 cipher words = 100.0% exact in mechanical replay; 0 holes; first break).

## Object and transcription
A World War I field postcard postmarked Memmingen, 7 April 1918 (`S. B. / 5. E. M. G. / I. A. K.`), addressed to `Frl. Maria Walter` in `Mauerstetten`, signed by **Gottfried**. The left message half carries the clear heading `Memmingen den 7. 4. 18.`, the clear salutation `Liebe {Kösinn}!` (uncertain Kurrent, perhaps *Cousine*), and eight lines (30 space-separated tokens) of an alphanumeric cipher mixing digits `0–9` with German Kurrent consonants (including the Kurrent `ch` ligature transcribed as `ch`).

## Cipher system and key
The 10 digits replace the five German vowels (`1–5`) and five high-frequency sonorants/sibilants (`6–9, 0`) in alphabetical order (`1=a, 2=e, 3=i, 4=o, 5=u, 6=l, 7=m, 8=n, 9=r, 0=s`); all other consonants remain plain Kurrent.

## Validation
- **Mechanical replay**: `docs/_replay.py --check memmingen1918_walter` reproduces all 30 of 30 words with `0 (0.0%)` unmarked differences.
- **Control**: `control.py` (5,000 random 10-digit key permutations) passes with `0/5,000` exceedances (`true key: word_hits=28/30, log_freq=220.75; verdict: pass`).

## Transcription doubts
- **L2 end (`B38` -> `Bin`)**: read: `B38` (`Bin`, digit `3` partially obscured under the postmark stamp; capital `B` distinct from `V` in `V3262`); checked: image, decode.
- **L3 (`g5t 18g2` -> `gut ange`)**: read: `g5t 18g2` (Kurrent `g` carries a rightward stroke through the tail unlike plain `z` in `d1z5`/`z5`; final `t` matches `028d2t`; `1` in `18g2` is written over an ink blot); checked: image, decode.
- **L4 (`L10` -> `Las`)**: read: `L10` (capital Kurrent `L` rather than `D`, giving *Las auch mal was horen*); checked: image, decode.
- **L5 (`048t1g` -> `sontag`)**: read: `048t1g` (`t` written over a blot, final Kurrent `g` with rightward tail stroke); checked: image, decode.
- **L8 (`G4ttf932d.` -> `Gottfried.`)**: read: `G4ttf932d.` (one word, sender's signature; Kurrent `tt` + `f` previously misread as `M`); checked: image, decode.
- **Clear salutation (`Liebe Kösinn!`)**: read: `Kösinn` (uncertain Kurrent with umlaut marks over `o`, long `s`, and `-inn`, perhaps *Cousine*); checked: image, decode.
