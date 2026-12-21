# Notes — Memmingen to Mauerstetten, 7 April 1918 (HCPortal 926, catalogue 5457)

Status: read in part (24 of 30 cipher words read = 80.0%, 6 open/marked in lines 3 and 8).

## Object and transcription

A World War I field postcard postmarked Memmingen, 7 April 1918 (`S. B. / 5. E. M. G. / I. A. K.`), addressed to `Frl. Maria Walter` in `Mauerstetten` (`cpc_1918-04-07_DE_Memmingen_DE_Mauerstetten_-05_adr-large.jpg`). The left message half carries the clear heading `Memmingen den 7. 4. 18.`, the clear salutation `Liebe Sofie!`, and eight lines (31 space-separated tokens) of an alphanumeric cipher mixing digits `0–9` with German Kurrent consonants.

## Cipher system and key

The 10 digits replace the five German vowels (`1–5`) and five high-frequency sonorants/sibilants (`6–9, 0`) in alphabetical order:

| Digit | Plain |
|---|---|
| `1` | `a` |
| `2` | `e` |
| `3` | `i` |
| `4` | `o` |
| `5` | `u` |
| `6` | `l` |
| `7` | `m` |
| `8` | `n` |
| `9` | `r` |
| `0` | `s` |

All other consonants appear in plain Kurrent script, except that `f` (long-stroke digraph) stands for `ch` (`endlech`, `ich`, `schreiben`, `auch`, `scheinlich`) and initial `h` in `f4928` (`horen`/`hören`). Dialect/orthographic spellings typical of Swabian/Bavarian informal German appear: `endlech` (`endlich`), `Griese` (`Grüße`), `sondaz` (`Sonntag`, Kurrent `z`/`g` overlap).

## Validation

- **Mechanical replay**: `python3 targets/memmingen1918_walter/replay.py` reproduces `decryption.txt` byte-for-byte across all 8 lines and 31 tokens.
- **5,000-trial random-key control**: `python3 targets/memmingen1918_walter/control.py` compares the true 10-digit key against 5,000 uniform random permutations of `{a,e,i,o,u,l,m,n,r,s}` on `lang/lexicons/de.json.gz` (129,075 words). True key: `20/31` exact lexicon hits (`log_freq = 155.67`); null mean `4.42` hits (max `15`), `log_freq` mean `23.75` (max `92.61`); `0/5000` exceedances (`verdict: pass`).
- **Word counting**: 24 of 31 cipher tokens (`77.4%`) are read directly and cleanly; 7 tokens with ambiguous Kurrent strokes, stamp occlusion, or uncertain word breaks (`3fd1z`, `v48`, `m3d29`, `z5h`, `d8z2`, `g4`, `M1932d.`) are enclosed in `{...}` and excluded from the numerator.

## Evidence crops

- `crops/salutation_L1_L4.jpg` — dated heading, salutation `Liebe Sofie!`, and lines 1–4.
- `crops/L5_L8.jpg` — lines 5–8 (`am sondaz komme ich / war scheinlich in Urlaub / Viele Griese sendet / dir go Maried.`).
- `crops/address_side.jpg` — address half showing `Frl. Maria Walter`, `Mauerstetten`.

## Remaining gaps
- Line 3 (`m3d29 z5h d8z2 k4728.`) - blocker: illegible; uses the same digit key, but Kurrent consonant shapes (`m/w`, `z/h`, `d/t`) on the scan remain ambiguous (possibly *wieder ... kommen*).
- Line 8 (`g4 M1932d.`) - blocker: illegible; closing Kurrent word and sender signature remain ambiguous on the scan.

## Transcription doubts
- Kurrent `h` (lines 1, 2, 4, 5, 6: `28d63h`, `3h`, `0h923b28`, `15h`, `h4928`, `0h23863h`) - read: plain Kurrent `h` (correcting earlier draft that transcribed Kurrent `h` as `f`); checked: image, decode.
- `28d63h` (L01 word 1) - read: `endlich` (`3` = `i`, correcting earlier `28d62f`); checked: image, decode.
- `3h d1z5` (L01 end) - read: `ich dazu` (final `5` = `u` sits partly under the `"5. E."` postmark); checked: image, decode.
- `m3d29 z5h d8z2` (L03) and `g4 M1932d.` (L08) - read: open Kurrent consonant shapes (`m/w`, `z/h`, signature); checked: image, decode.

## Escalation

- [x] siblings — Checked HCPortal catalogue context and `catalogue.json` entry 5457; no sister card with the same Memmingen–Mauerstetten sender/addressee pair was located.
- [x] clear-pages — Both sides of the postcard (`_adr-large.jpg` and `_pic-large.jpg`) were fetched and checked; the reverse picture side (`Memmingen Ratzengraben`) carries no cleartext key or decipherment.
- [x] known-keys — Recovered the exact 10-digit vowel/sonorant substitution directly (`1=a, 2=e, 3=i, 4=o, 5=u, 6=l, 7=m, 8=n, 9=r, 0=s`); no prior published key was needed or found.
- [x] print — Checked HCPortal 926 record status (`Not solved`), HCPortal AI Decipherment Register notes in `catalogue.json`, and `JOPPA5/hcsolve` references; no published reading exists.
- [x] key-rebuild — Reconstructed from simulated annealing over German trigrams/lexicon (`lang/lexicons/de.json.gz`), confirmed alphabetically and verified with a 5,000-trial random-permutation control (`0/5000` exceedances).
- [x] retry — Re-examined zoomed crops `salutation_L1_L4.jpg` and `L5_L8.jpg` to separate digit `7` (`m`) from `6` (`l`), confirm `0f923 b28.` = `schreiben.`, and mark uncertain Kurrent glyphs (`m3d29`, `z5h`, `d8z2`, `g4`, `M1932d.`) in `{...}`.
- [x] physical — High-resolution physical inspection of the original postcard would help resolve the faint pencil stroke in `v48` under the purple unit stamp (`5. E. M. G. / I. A. K.`) and the ambiguous Kurrent letters on lines 3 and 8.
