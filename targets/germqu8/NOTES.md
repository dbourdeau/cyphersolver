# Frankfurt am Main, UB, Ms. germ. qu. 8 (1482, ff. 125r, 125v, 126r, 130v, 224r)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Summary

Thirty-six Latin alchemical and medical terms enciphered in a late-15th-century five-vowel Arabic-numeral substitution cipher (`1=a, 2=e, 3=i, 4=o, 5=u/v`) across five folios (ff. 125r, 125v, 126r, 130v, and 224r) of an alchemical and mining miscellany dated **1482** (Frankfurt am Main, Universitätsbibliothek Johann Christian Senckenberg, Ms. germ. qu. 8; open IIIF manifest `3650177`). The enciphered words conceal key headings and ingredients in recipes for *aqua martis* (iron water), fixing saltpeter, making verdigris (*viride aeris*), preparing silver-vitriol-sulfur amalgams, making cinnabar (*cinobrio*), purifying common salt, making "true gold" (*uerum aurum*), and a plague remedy attributed to Georg Swiczer (*Contra pestilenciam remedium et preseruatiuum*).

Birgitt Weimann's catalogue (*Die mittelalterlichen Handschriften der Gruppe Manuscripta Germanica*, Frankfurt am Main 1980, pp. 21–24) notes the use of digits as vowel substitutes (*Ziffern als Vokalersatz*) in ff. 122r–131r and 224r — as well as a separate *Kreuzalphabet* (pigpen) heading on f. 224r — without printing any transcription or decoded text. In GitHub issue `#3486` (24 December 2026, CC BY 4.0), **Luca Di Santo (`Zelozzzz`)** read that separate two-word Latin pigpen heading on `f. 224r` (`ad podagram`, "against gout", over a juniper-oil recipe; kept as a note in `#3486` by the maintainers and excluded from this single-key vowel-digit folder under the one-folder-per-key rule) and noted in passing the opening of the vowel-digit plague heading at the top of `f. 224r` (`Contra p2st3l2ncz31 vera medicina et pres...`) without transcribing it fully or reading `ff. 125r–130v`. No earlier full transcription or reading of the 36 vowel-digit words across `ff. 125r, 125v, 126r, 130v, 224r` was found.

**Strict count (`decode.py --check`):** **28 of 36 cipher words exact (77.8%)** under the strict 1-to-1 key (`1=a, 2=e, 3=i, 4=o, 5=u/v`, accepting the attested medieval German-Latin spelling *cinobrio*; 27 of 36 = 75.0% if *cinobrio* is judged against classical *cinabrio*). All 8 remaining words are transparent in context (**36 of 36 = 100% identified**) and reflect genuine 15th-century scribal slips or blotting in the unique manuscript witness — notably five occurrences of a descending `1`/`j` stroke in `i`-slots (`L1m1n1m` ×2 [with a faint `i`-dot on W02], `s1l1s` ×2, `c4m(m)5n1s`; if treated as unenciphered homographic long `j`, strict matches rise to 33 of 36 = 91.7%), one garbled heading (`faxaen2`), one blotted final vowel (`53tr34l?`), and one contracted prefix (`p2(ser)51t355(m)`).

## How the cipher works

The five Latin vowels are replaced by the five 15th-century Arabic numerals `1–5` in alphabetical order while consonants and standard Latin abbreviations (such as Tironian `con-`, nasal macrons, and the `ser`-ligature) remain in clear Gothic cursive:

- `1 = a` (vertical stroke with slight top-left serif descending below baseline, homomorphic with Roman `j`)
- `2 = e` (Z-shaped `2`; distinct in function from rotunda `r` `ꝛ` after round-bowled `P` in `Pꝛ4` = *Pro*)
- `3 = i` (classic `3` with sweeping lower descender)
- `4 = o` (late-15th-century looped/ribbon `4` with crossing lower legs, matching plain `4` in `4or` and `p 4 dieb(us)` on the same leaves)
- `5 = u / v` (late-15th-century forked `5` with left hook joining a vertical descender)

The scribe applies the cipher selectively to sensitive recipe titles and ingredients, occasionally leaving individual vowels plain inside an enciphered word (`sulfur3s`, `sulf5r3s`, `1rmo(niaci)`).

**Worked example (`f. 130v`, lines 1–2):**

| Cipher word | Sign-by-sign decode | Reading |
|---|---|---|
| `Q 5 4 m 4 d 4` | `Q + u + o + m + o + d + o` | **Quomodo** (*How*) |
| `f 1 c 3 l 3 t 2 r` | `f + a + c + i + l + i + t + e + r` | **faciliter** (*easily*, `c` joined to `3`) |
| `f 3 1 t` | `f + i + a + t` | **fiat** (*may be made*) |
| `5 2 r 5 m` | `u + e + r + u + m` | **uerum** (*true*) |
| `1 5 r 5 m` | `a + u + r + u + m` | **aurum** (*gold*) |

## What was happening

Ms. germ. qu. 8 was compiled in **1482** in southern Rhenish Franconia (*Südliches Rheinfranken*) and entered the Frankfurt City and University Library in 1925 from the library of the patrician von Holzhausen family (Weimann 1980, pp. 21–24). It combines Latin and German metallurgical, alchemical, and medical recipes with mining regulations (including the Zeiring mining ordinance). The plague recipe on `f. 224r` names **Georg Swiczer** (*Georius Switensis*, Schweizer), also cited on `f. 51v`, as its author. Using Arabic numerals 1–5 for the five vowels was a classic late-medieval scholarly and alchemical concealment device (Bischoff 1954), here deployed specifically to mask key mineral and metal names (*ferro*, *lune*, *uitrioli*, *sulfuris*, *cinobrio*, *salis nitri*, *uerum aurum*, *calce solis*, *salis armoniaci*) and the plague-remedy title while leaving surrounding procedural instructions in clear Latin or German.

## Verification

Two blind AI-agent transcriptions were made from 2200-px UB Frankfurt IIIF crops of all five folios without sharing keys or transcriptions, followed by a third full-page blind re-copy of all five folios after review. All readings separately recovered the exact 5-vowel mapping (`1=a, 2=e, 3=i, 4=o, 5=u/v`). The review re-copy confirmed four words that were initially misread as scribal omissions or plain letters are actually complete on the page: `f. 126r W19` (`p r 2 p 1 r 1 c 3 4` = *preparacio*, `c` joined directly to `3`), `f. 130v W24` (`f 1 c 3 l 3 t 2 r` = *faciliter*, `c` joined directly to `3`), `f. 130v W28` (`c 1 l c 2` = *calce*, matching `c 1 l c 2 m` two lines below), and `f. 130v W29` (`s 4 l 3 s` = *solis*, looped `4` after long `s` matching `4` in *quomodo*). All 8 remaining strict holes (`W02, W06, W09, W10, W15, W20, W21, W36`) were re-checked at 2× native magnification and kept strictly as holes in the main count.

Statistical checks:
- `decode.py --check`: 28/36 exact words (77.8%), 92 cipher digits, 8 strict holes.
- `control.py` (exact permutation test over all 5! = 120 vowel-digit assignments holding clear consonants fixed): `real=28/36`, `perm_mean=5.86`, `perm_sd=3.58`, `z=6.18`, unique rank `1/120`.
- `docs/_validate.py` (`la-letters`, 168 read tokens, 22 types): `reading -2.457`, `random keys -5.863` (`sd 0.616`, `z 5.5`, `p 0.005`), `shuffled refit -3.049` (`sd 0.105`, `z 5.7`), `annealer power -2.690`, verdict `pass`.
- `docs/_replay.py --check`: 28/36 words exact (77.8%), 87/92 units exact (94.6%), 8 marked words, 0 unmarked differences.

## Transcription doubts

- `4` (f. 125r, W05 `ferro`) - read: `4` (`o`); checked: image, decode; final ribbon `4` is slightly cramped and blotted at its lower crossing, but its top loop matches clear `4` elsewhere on `f. 125r`.
- `1` (f. 125r W02, W06 `[laminam]`, W10 `[salis]`; f. 126r W20 `[salis]`, W21 `[communis]`) - read: `1` (`a`, homomorphic with descending Roman `j`); checked: image, decode; all five occurrences show a hooked descending stroke identical in ductus to `1` (`a`) in the same words rather than `3` (`i`), contrasting with properly enciphered `S1l3s` on `f. 130v`; counted as strict holes.
- `f a x a e n 2` (f. 125r, W09 `[fixacione]`) - read: `faxaen2`; checked: image, decode; enlarged crop confirms plain `a` and `e` with missing `-cio-` and only final `2` enciphered; counted as a strict hole.
- `?` (f. 125v, W15 `[uitrioli]`) - read: unread (`?`); checked: image, decode; final vowel after `l` is heavily blotted and overwritten (bowl plus descender and slash) rather than a clean `3`; counted as a strict hole.
- `r` (f. 125r W08, f. 126r W17 `pro`) - read: rotunda `r` (`ꝛ`); checked: image, decode; sits immediately after round-bowled capital `P` before looped `4`, matching standard Gothic rotunda `r` rather than cipher `2`.
- `c 3` ligature (f. 125r W01/W07 `recipe`, f. 126r W19 `preparacio`, f. 130v W24 `faciliter`, f. 224r W35 `pestilenciam`) - read: `c 3` (`ci`); checked: image, decode; the scribe regularly joins curved `c` directly into the top of `3`, confirmed across all five occurrences on re-inspection.
- `c 1 l c 2` and `s 4 l 3 s` (f. 130v, W28 `calce` and W29 `solis`) - read: complete `c1lc2` and `s4l3s`; checked: image, decode; re-inspection at native resolution confirms the second `c` in `calce` (matching `c1lc2m` two lines below) and the looped `4` after long `s` in `solis` (matching `4` in `quomodo`).
- `2` (f. 224r, W36 `[preseruatiuum]`) - read: `p 2 (ser) 5 1 t 3 5 5(m)`; checked: image, decode; only a single `2`/rotunda-`r` stroke stands between `p` and the `ser`-ligature, omitting one letter of `pre-`; counted as a strict hole.

## Escalation

- [x] siblings: screened all digitized pages of the alchemical section (`ff. 122r–131r`, 19 pages) and the plague-remedy leaves (`ff. 223r–224v`, 4 pages) in UB Frankfurt IIIF manifest `3650177`; all 36 vowel-digit cipher words lie on `ff. 125r, 125v, 126r, 130v, 224r`. A separate two-word pigpen (*Kreuzalphabet*) heading on `f. 224r` (`ad podagram`, over a juniper-oil recipe) belongs to a second cipher system already noted and read by Luca Di Santo (`Zelozzzz`) in issue `#3486` and is kept outside this single-key folder.
- [x] clear-pages: read the surrounding clear Latin and German recipes on `ff. 125r–130v` and `f. 224r`, which confirm the exact alchemical procedures (*aqua martis*, saltpeter fixing, verdigris, silver-vitriol-sulfur amalgam, cinnabar, common salt, calcined gold) and plain `4` in `4or` and `p 4 dieb(us)`, but provide no separate clear copy of the 8 slipped headings.
- [x] known-keys: compared the five-digit vowel cipher (`1–5 = a–u`) against Bischoff (1954) medieval vowel-numeral ciphers; the alphabetical 1–5 mapping is a well-attested late-medieval type, here confirmed internally by all five digits repeating 12 to 25 times.
- [x] print: checked Birgitt Weimann's Frankfurt catalogue (*Die mittelalterlichen Handschriften der Gruppe Manuscripta Germanica*, 1980, pp. 21–24) and Handschriftenportal; Weimann notes the vowel-digit cipher without printing any transcription or reading.
- [x] key-rebuild: tested all 5! = 120 vowel-digit assignments holding plain consonants fixed (`control.py`: `z = 6.18`, unique rank `1/120`) and validated with `docs/_validate.py` (`la-letters`: `z = 5.5` random keys, `z = 5.7` shuffled refit, verdict `pass`).
- [x] retry: re-copied all five folios blind at native resolution and 2× magnification; four joined/looped readings (`preparacio`, `faciliter`, `calce`, `solis`) were recovered as exact, leaving 8 genuine scribal slips or one blotted final glyph in the unique 1482 witness.

## Remaining gaps

All 36 cipher words are fully intelligible in context; the 8 strict holes arise from scribal slips, descending `1`/`j` strokes in `i`-slots, or ink blotting in the unique 1482 manuscript witness and cannot be closed mechanically without another witness:

- f. 125r, W02 (`l 1 m 1 n 1 m`, `[laminam]`) - blocker: needs-physical-access; descending `1`/`j` stroke at char 4 (with faint dot above) instead of `3` (`i`) in the unique 1482 witness.
- f. 125r, W06 (`l 1 m 1 n 1 m`, `[laminam]`) - blocker: needs-physical-access; descending `1`/`j` stroke at char 4 instead of `3` (`i`) in the unique 1482 witness.
- f. 125r, W09 (`f a x a e n 2`, `[fixacione]`) - blocker: needs-physical-access; garbled scribal spelling (`faxaen2`, missing `-cio-`, plain `a`/`e`) in the unique 1482 witness.
- f. 125r, W10 (`s 1 l 1 s`, `[salis]`) - blocker: needs-physical-access; descending `1`/`j` stroke at char 4 instead of `3` (`i`; cf. clean `S1l3s` on `f. 130v`) in the unique 1482 witness.
- f. 125v, W15 (`5 3 t r 3 4 l ?`, `[uitrioli]`) - blocker: illegible; heavily blotted and overwritten final vowel (not a clean `3`) in the unique 1482 witness.
- f. 126r, W20 (`s 1 l 1 s`, `[salis]`) - blocker: needs-physical-access; descending `1`/`j` stroke at char 4 instead of `3` (`i`) in the unique 1482 witness.
- f. 126r, W21 (`c 4 m(m) 5 n 1 s`, `[communis]`) - blocker: needs-physical-access; descending `1`/`j` stroke at char 6 instead of `3` (`i`) in the unique 1482 witness.
- f. 224r, W36 (`p 2 (ser) 5 1 t 3 5 5(m)`, `[preseruatiuum]`) - blocker: needs-physical-access; only one `2`/rotunda-`r` stroke between `p` and the `ser`-ligature (omits `r` or `e` of `pre-`) in the unique 1482 witness.

## Sources

- Manuscript: Frankfurt am Main, Universitätsbibliothek Johann Christian Senckenberg, Ms. germ. qu. 8 (1482), ff. 125r, 125v, 126r, 130v, and 224r; digitized open access via UB Frankfurt IIIF (`https://sammlungen.ub.uni-frankfurt.de/i3f/v20/3650177/manifest`, canvases `3650431`, `3650432`, `3650433`, `3650442`, and `3650629`; no images committed).
- Catalogue: Birgitt Weimann, *Die mittelalterlichen Handschriften der Gruppe Manuscripta Germanica* (Kataloge der Stadt- und Universitätsbibliothek Frankfurt am Main, 5, IV), Frankfurt am Main: Klostermann, 1980, pp. 21–24 (via Handschriftenportal `HSP-396d93e2-1526-37d2-8a89-3530864b0fb8`).
- Prior note on `f. 224r` pigpen heading: Luca Di Santo (`Zelozzzz`), GitHub issue `#3486` (`https://github.com/dbourdeau/cyphersolver/issues/3486`, 24 Dec 2026, CC BY 4.0) — reads the two-word pigpen heading `ad podagram` (second system on `f. 224r`) and notes the opening of the vowel-digit plague heading at the top of `f. 224r`.

Andrew Beling (ajbeling), with AI agents.
