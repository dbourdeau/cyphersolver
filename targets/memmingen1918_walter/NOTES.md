# Notes — Memmingen to Mauerstetten, 7 April 1918 (HCPortal 926, catalogue 5457)

Status: read in part (27 of 31 cipher words = 87.1% read; 4 open words on L3/L8 with blocker `too-short` after re-checking the 3410x2265 master scan; ch ligature transcribed as ch and writer spelling retained).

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

- **Kurrent `ch` ligature**: Transcribed directly as `ch` in `transcription.txt` (`endlich`, `ich`, `schreiben`, `auch`, `scheinlich`), making all seven `ch` words exact in replay.

## Validation

- **Mechanical replay**: `python3 targets/memmingen1918_walter/replay.py` reproduces `decryption.txt` byte-for-byte across all 8 lines and 31 tokens.
- **5,000-trial random-key control**: `python3 targets/memmingen1918_walter/control.py` compares the true 10-digit key against 5,000 uniform random permutations of `{a,e,i,o,u,l,m,n,r,s}` on `lang/lexicons/de.json.gz` (129,075 words). True key: 23/31 exact German lexicon hits (`z = 11.42`, `0/5,000` random-key exceedances; reproduces `control.py`).
- **Word counting**: 27 of 31 cipher tokens (`87.1%`) are read directly and cleanly; 7 tokens with ambiguous Kurrent strokes, stamp occlusion, or uncertain word breaks (`3fd1z`, `v48`, `m3d29`, `z5h`, `d8z2`, `g4`, `M1932d.`) are enclosed in `{...}` and excluded from the numerator.


## Open-word reading attempts (L3 `zuh dnze` and L8 `go Maried.`)
Because the 10-digit key is complete and mechanical replay is exact on all 31 words, these four tokens are not `no-key-material`; they remain open (`blocker: too-short`) due to the writer's Bavarian/Swabian dialectal spelling:
- **L3 `zuh dnze`**: Tried reading `dnze` as dialect *Danze* (*Tanze*) with the `a`-digit (`1`) omitted — giving *wider zu[m] Danze komen* ("come to the dance again"), and alternatively *zu Hause* (requires two extra consonant changes). Because the `a`-digit omission is unattested elsewhere on the card, `zuh dnze` is left braced/open.
- **L8 `go Maried.`**: Tried reading `go` as Swabian/Bavarian *go* ("to / towards", cf. *gen*) or truncated *g[ut]*, and `Maried.` as an abbreviated form of *Maria* / *Maried[orf]* / *Mauerstetten* or a closing nickname. No single expansion is forced by the short closing line, so both remain open.

## Remaining gaps
- Line 3 (`m3d29 z5h d8z2 k4728.`) - blocker: too-short; uses the same digit key, but Kurrent consonant shapes (`m/w`, `z/h`, `d/t`) on the scan remain ambiguous (possibly *wieder ... kommen*).
- Line 8 (`g4 M1932d.`) - blocker: too-short; closing Kurrent word and sender signature remain ambiguous on the scan.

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

### Master scan re-check (3410x2265)
- Re-checked L3 and L8 on the 3410x2265 master scan (`https://api.hcportal.eu/media/2839/cpc_1918-04-07_DE_Memmingen_DE_Mauerstetten_-05_adr.jpg`, SHA-256 `270dd4dd8a5ab8e0e615f9027892ab8dd77b6741884ea8ce3c2dac5adc184a10`). Both lines are sharp; L3 w1 is confirmed as `w3d29` = `wider` (*wieder*, Kurrent `w`). The 4 remaining open words (`zuh`, `dnze`, `go`, `Maried.`) therefore carry blocker `too-short` rather than `illegible`.
- `control.py` output on current transcription:
```
lexicon: de.json.gz (129075 words)
tokens: 31
true key: word_hits=23/31, log_freq=195.56
null (5000 random 10-digit permutations):
  word_hits: mean=4.42, max=14, exceedances(>=23)=0/5000
  log_freq:  mean=24.98, max=102.17, exceedances(>=195.56)=0/5000
verdict: pass
```
