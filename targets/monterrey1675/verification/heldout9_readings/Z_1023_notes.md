# Reader Z: Monterrey to Villahermosa, Madrid 23 Oct 1675 (BNE Mss/2410 f. 272r-v)

Blind shape transcription by reader Z (Claude Opus 5.5), 20 Dec 2026. No key, decode, reading or other reader's file opened. Images: img/mss2410_v3_p272.jpg RIGHT (f. 272r), img/mss2410_v3_p273.jpg LEFT (f. 272v). Crops made with `sips` (4x; helper/crop.sh). The cipher TSV was hashed (Z_1023_cipher.sha256) before the translation was opened.

The hand is much cleaner than the April letter; most groups are unambiguous.

## Counts
Group = any token outside braces except `#slash`; `#struck(..)` counted separately.

| | f. 272r (272 R) | f. 272v (273 L) |
|---|---|---|
| written lines | 26 | 27 |
| cipher lines | 15 (10-24) | 15 (2-16) |
| groups | 221 (+1 struck) | 225 (+1 struck, +2 `#slash`) |
| doubtful (`?`) | 12 | 4 (one of them also cut by gutter) |
| cut/lost at gutter | 0 | 10 tokens with `[lost]` |

Total: 446 groups + 2 struck + 2 slashes.

## Cipher stretches
- **Stretch 1**: f. 272r line 10, after the clear "en que estoy de", begins `#struck(ga) b? 1 28 d? 17 51 ...`; runs through line 24 and ends `... man 21 a tu 117`, followed on the same line by the clear "no sera Justo que V.E." (then l.25 "dé abertura a que sea mayor nra fatalidad." and l.26 "pues en lo primero [..] V.E.").
- **Stretch 2**: f. 272v line 1 is clear ("y en lo segundo si. Yo tomaré por partido [..]"), cipher begins line 2 `pum 71 pur 68 ...` and runs through line 16 ending `... 65 ta #lambda [lost]` at the gutter. Clear text resumes line 17 "pero presto se entrara en mayor Inteli=gencia ..." to line 27 "de festejo p.a la celebridad de los años del Rey N. S[..]".
- Line 1 of f. 272v ends in the gutter after "partido" with a stroke (g/y-like); I cannot tell whether a clear word or the first cipher group is lost there.

## Gutter (f. 272v)
Right margin runs into the binding. Partial/lost at line ends: l.3 `c[lost]`, l.4 `am[lost]`, l.5 `6[lost]`, l.7 `u[lost]`, l.8 `r[lost]`, l.9 `[lost]` (a mark after 17), l.11 `m[lost]`, l.14 `de?[lost]`, l.15 `1[lost]`, l.16 `[lost]` (after the lambda sign). Lines 2 (`z`), 6 (`4`), 10 (`65`), 12, 13 end at or near the fold and may also have lost a group; 12 and 13 end well short of it. Clear lines 21-27 lose 1-4 letters at the fold. f. 272r has no gutter loss (its right edge is clean).

## Signs and letter forms
- p-shaped letter (bowl + long straight descender; the same letter as the clear text's "prefiero", "participa", "principal", "partido"): written `p`: `pem` (272r l.15), `pas` (272r l.17), `pum` (272v l.2, l.8), `pur` (272v l.2), `pom` (272v l.12). A raw-shape reader could write gem/gas/gum/gur/gom.
- `#struck(ga)` 272r l.10: "ga" crossed by a horizontal line, with a `#`-like mark written above between "de" and "ga" (an insertion/reference sign; not transcribed as a group).
- `#struck(30)` 272v l.10: first group of the line, crossed through.
- `b?` (272r l.10 and 272v l.10): a tall looped sign like b, or a 6 with an open bowl; both times right after a struck group. On 272v l.10 it is preceded by `p?`, a small p (bowl + short descender) standing alone.
- `bas` 272v l.3 and l.9: the same tall looped b + "as".
- `d?` 272r l.10: a with a tall looped ascender (d).
- `#lambda`: λ-like sign, 272r l.10, l.20; 272v l.16 (same as in the April letter).
- `#slash` 272v l.15: two long slanted strokes, `30 / 56` and `33 / 71`, cutting between groups (separators or deletion marks?).
- `+`: 272r l.14 (drawn т-like), 272v l.2.
- `N`: 272r l.14, 272v l.7. `z` plain everywhere (272r l.11; 272v l.2, 5, 6, 13); no barred z seen. `ze` 272v l.9.
- 272v l.11 `21 76` written close together (one 4-digit cluster "2176" is also possible).

## Doubts
f. 272r: l.10 `b?` `d?` (see above); l.12 `71?` (second digit has a small crossbar: 74?); l.14 `119?` (117?); l.16 `c?` (a lone c with a dot/blot at top), `67?` (reversed-c 7, or 63/69); l.18 `80?` (86?), `64?` (61?); l.21 `69?` (second 69 of the line; 63/67?); l.22 `75?` (second digit retouched dark, 76?), `17?` (retouched, small dots beside it); l.24 `65?` (63?). Also l.15 `in` has a stroke under "17 in"; l.15 `58` has a retouched 5; l.22 a small tick before `35`.
f. 272v: l.4 `in?` (n blotted); l.10 `p?` `b?`; l.14 `de?[lost]`. Also a dot in the left margin before l.14 and a short underlined dash in the left margin of l.17.

## Translation correspondence (task B; written after the cipher TSV hash was fixed)
File helper/Z_1023_translation.tsv: f. 271r = image 271 R (23 lines), f. 271v = image 272 L (9 lines, then blank; gutter clips "facilitad[o]" l.5 and "pres[..]" l.9). The translation is not a full copy of the letter: it starts at the cipher and is keyed to it by the `#` sign (in the left margin of f. 271r l.1, and above "de ga" on f. 272r l.10).

**Cipher stretch 1** (f. 272r l.10 `#struck(ga) b? 1 28 ...` to l.24 `... a tu 117`):
- Rendered by f. 271r l.1 from **"oyr remediable que es la composicion ..."** to l.13 **"... y aun fundam[en]to"**.
- Leave out "En que estoy de" (l.1). It is clear in the letter, f. 272r l.10: "en que estoy de". The struck `ga` sits right after it.

**Clear in the letter, copied into the translation (leave out of the reference):**
- f. 271r l.14 "no sera Justo que V.E. de abertura a que" and l.15-16 "sea mayor nra fatalidad, pues en lo primero no puede ser culpado V.E.". These are f. 272r l.24-26.
  - On f. 272r l.26 the words between "primero" and "V.E." lie under the BNE watermark. Their ascenders and descenders are cursive letters, not digits, so this is clear text. The words themselves cannot be read in the letter image.
- f. 271r l.17 "y en lo segundo si: Yo tomare por partido". This is f. 272v l.1.

**Cipher stretch 2** (f. 272v l.2 `pum 71 pur ...` to l.16 `... 65 ta #lambda [lost]`):
- Rendered by f. 271r l.18 from **"que quando el Pr[incip]e no quiera ajustarse ..."** through f. 271v l.9 **"... deseo de recuperar à Mecina"**.
- f. 271v l.9 "pero pres[..]" is the start of the clear passage on f. 272v l.17, "pero presto se entrara en mayor Inteligencia ...". Leave it out.
- f. 272v l.1 ends in the gutter after "partido" with an unreadable stroke. The translation has no word between "partido" and "que quando". So that stroke is probably a flourish or the first group of the cipher, not a lost clear word.

**Not in the translation:** the opening clear passage f. 272r l.1-10 ("Amigo y S.or mio ... en el conocim.to") and the closing clear passage f. 272v l.17-27 ("pero presto ... del Rey N. S[..]").

**Doubt:** f. 271r l.1 "de oyr" is unclear ("deloyr"). l.5 "ninguna operacion" has its middle letters retouched.
