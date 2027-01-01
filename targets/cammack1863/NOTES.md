# J. H. Cammack to Judah P. Benjamin (via Alexander Keith Jr.), 18 December 1863

Status: **already solved** (first deciphered without the key on 21 December 1863 by U.S. Military Telegraph Corps cipher operators Charles A. Tinker, David Homer Bates, and Albert B. Chandler; translation printed in Bates 1907, p. 74; six-alphabet key chart printed on p. 77). All 96 enciphered words (92 alphabetic + 4 numeric) and 2 unenciphered clear-English words (`reaches you`) of the 18 December 1863 facsimile (Bates 1907, p. 73) are transcribed and verified mechanically against the printed p. 77 key table (**412/413 glyphs mapped**, **381/393 = 96.9% alphabetic units exact**, **81/92 alphabetic and 4/4 numeric = 85/96 enciphered words exact letter-for-letter**, **96/96 = 100.0% read** with all 11 encipherment-slip words marked explicitly in `reading_lines.txt` and reproduced by `docs/_replay.py`).

## Sources and Prior Reading

- **Primary source scans:** David Homer Bates, *Lincoln in the Telegraph Office: Recollections of the United States Military Telegraph Corps during the Civil War* (New York: Century Co., 1907), pp. 71–78, public-domain scan on Internet Archive (`lincolnintelegra00bates`, leaves 88–94):
  - **p. 73 (leaf 89):** Line-engraved facsimile of J. H. Cammack's 18 December 1863 cipher letter.
  - **p. 74 (leaf 90):** War Department translation of the 18 December 1863 letter (from Bates's war diary) and of a second intercepted letter dated New York, 22 December 1863 (addressed to Benjamin H. Hill, Richmond, Va., concerning Confederate currency plates and machinery supervised by Hilton for Secretary of the Treasury C. G. Memminger; no facsimile of the 22 December ciphertext is printed).
  - **p. 77 (leaf 93):** Photographic facsimile of the captured Confederate six-alphabet key chart (*"found on April 6, 1865, by Charles A. Dana, among the archives of the Confederate State Department in Richmond, printed for the first time in 'Century Magazine' for June, 1907"*).
- **Prior decipherment:** Charles A. Tinker, David Homer Bates, and Albert B. Chandler (the War Department's *"Sacred Three"*) broke the 18 December 1863 letter without the key on 21 December 1863, and the 22 December letter on 24 December 1863 (Tinker letter to his mother, 27 December 1863, quoted in Bates 1907, p. 78; earlier narrative in *Harper's Magazine*, June 1898).
- **What this contribution adds:** First open, machine-verifiable blind double-transcription of the p. 73 facsimile and p. 77 six-alphabet key table (`reconciliation.tsv`: 97.6% blind agreement across 415 tokens prior to zoom settlement); deterministic mechanical replay (`decode.py`, `replay.py`); external English language-model permutation control (`control.py` using `lang/lm.py` `en-modern`); quantitative resolution of Bates's self-contradiction on intra-word alphabet mixing; refutation of Bates's p. 76 conflation with `thompson1864`; and recovery of five textual discrepancies between the actual cipher facsimile and Bates's p. 74 printed translation (most notably the omitted cipher word **`The`** before `12000`, the unenciphered cursive words **`reaches you`**, and the singular 7-glyph **`steamer`** on line 4).

## How the cipher works

The captured Richmond key sheet (Bates 1907, p. 77) provides **six homophonic substitution alphabets (`A`–`Z`)** plus a **digit table (`1`–`9` and six homophones for `0`)**:

1. **Row 1 (Pigpen / geometric angles):** Chevrons (`< ^ > v`, A–H) and tic-tac-toe box corners (`┌ ⊓ ┐ ⊏ □ ⊐ └ ⊔ ┘`, I–Z), alternating dotted and undotted.
2. **Row 2 (Telegraph-style dots, dashes, bars, and capitals):** Combinations of dots, horizontal/vertical strokes, and block letters (`...K = a`, `oo = b`, `H = c`, `--/- = d`, `...- = e`, `... = h`, `o.. = i`, `.. = l`, `-| = m`, `-- = n`, `-K = o`, `'' = s`, `--| = t`, `• = v`, `-|· = w`, `·— = y`).
3. **Row 3 (Cursive letter permutation):** A 26-letter script monoalphabetic substitution arranged almost entirely in reversed pairs (`a=x, b=w, c=y, d=z, e=u, f=v, g=s, h=T, i=q, j=R, k=O, l=P, m=m, n=K, o=n, p=L, q=G, r=I, s=E, t=J, u=H, v=F, w=C, x=D, y=B, z=A`).
4. **Row 4 (Bars, dots, arches, and pictograms):** Dotted bars (`—` with 1–2 dots above/below), vertical bars (`|· = b`, `·| = h`), smooth arches (`∩ = e`, `∩· = c`, `·∩ = f`), and pictorial glyphs (`⊕ = n`, 3-dot smiley face = `p`, `$ = q`, treble clef = `r`, `¢: = s`, left-facing quadruped = `t`, `·= = w`, diagonal `# = x`, `☒ = y`).
5. **Row 5 (Boxes and rectangles):** Small rectangles containing `/`, `\`, `X`, or a vertical divider, distinguished by surrounding dots, outward ticks, or rounded semicircular "ears" on combinations of their four sides.
6. **Row 6 (Shorthand, dot constellations, pictograms, and waves):** Includes right-facing profile face (`i`), left-facing profile face (`s`), right-facing quadruped (`f`), dot constellations (`k, l, m, o, p`), top hat (`q`), boot (`r`), spire (`u`), and wavy lines (`w–z`).
7. **Digits:** `1 = S`, `2 = B` (script `β`), `3 = 8`, `4 =` quatrefoil, `5 =` trefoil, `6 =` circle with 4+ surrounding dots, `7 = ∪` over 3 dots, `8 =` circle with 3 surrounding dots, `9 =` double-curved `8`, and **`0` has six homophones** (`\\\`, `///`, `#` crosshatch, `ε3`, `*`, `丰`), allowing Cammack to write `12000` (`L07 W5`) without repeating any zero glyph (`S B \\\ /// #`).

Words are separated by commas (and occasional periods).

### Worked line (`L02`: *Hon, J, P, Benjamin.*)

| Cipher token | Visual shape | Key row | Strict p. 77 value | Settled letter |
|---|---|---:|---|---|
| `A_DN` | `v` (no dot) | 1 | `h` | `H` |
| `D_MK` | `-K` | 2 | `o` | `o` |
| `D_K` | `K` | 3 | `n` | `n` |
| `C_R` | cursive `R` | 3 | `j` | `J` |
| `S_FACE3` | 3-dot smiley face | 4 | `p` | `P` |
| `S_VD` | `|·` | 4 | `b` | `B` |
| `B_DIV` | `[| ]` divided rectangle | 5 | `e` | `e` |
| `B_SL_DAR` | `⧄` with dot above & right | 5 | `n` | `n` |
| `A_TL` | `┌` (no dot) | 1 | `j` | `j` |
| `S_MDA` | `—` with 1 dot above | 4 | `a` | `a` |
| `C_m` | cursive `m` | 3 | `m` | `m` |
| `D_4D` | `....` (4 dots) | 2 | `r` (or `k`) | `[i]` *(Cammack slip for `o..`)* |
| `S_CIRP` | `⊕` | 4 | `n` | `n` |

Notice that this single 8-letter name (**Benjamin**) mixes **five different alphabets** (Rows 1, 2, 3, 4, and 5) inside one word.

### Quantitative Resolution of Bates's Self-Contradiction on Alphabet Mixing

In his narrative (p. 75), Bates wrote that Cammack *"made the error — fatal to his purpose — of confining himself, as to any given word, to one particular code or alphabet, instead of using the six sets of hieroglyphics interchangeably."* Yet in his caption on p. 77, Bates wrote that the letters *"were written in a commingling of these six sets of hieroglyphics."*

Mechanical alphabet-tracking in `decode.py` settles both claims precisely:
- **Opening lines (`L01`–`L06`, 27 cipher words):** **16 of 27 words (59.3%) mix 2 to 5 alphabets inside a single word** (`Dec` = 3, `Hon` = 3, `Benjamin` = 5, `Willis` = 4, `is` = 2, `here` = 3, `the` = 3, `steamer` = 4, `will` = 4, `here` = 3, `about` = 3, `Christmas` = 4, `Lamar` = 2, `and` = 2, `Bowers` = 3, `via` = 2).
- **Body and closing (`L07`–`L21`, 69 cipher words):** Cammack abruptly abandoned intra-word mixing and shifted to sustained single-alphabet blocks — **65 of 69 words (94.2%) stay inside a single alphabet** (Alphabet 5 boxes on `L07`, Alphabet 3 cursive on `L08`, Alphabet 2 telegraph on `L08`–`L09`, Alphabet 4 bars/pictograms on `L09`–`L10`, Alphabet 2 on `L10`–`L12`, Alphabet 1 pigpen on `L12`–`L15`, plain English `reaches you`, Alphabet 4 on `L16`–`L18`, Alphabet 1 pigpen on `L19`, Alphabet 5 boxes on `L19`–`L20`, Alphabet 4 on `L21`). Only 4 words in `L07`–`L21` mix alphabets (`shipped` at `L09 W4`, `instructed` at `L10 W3`, `seize` at `L11 W5`, and `forwarded` at `L18 W3`). That sharp mid-letter shift toward long monoalphabetic runs is what gave the War Department operators their entry point.

### Audit of the 11 Encipherment-Slip / Key-Chart Discrepancy Words

Under the strict printed Bates p. 77 key table (`key.json`), **381 of 393 alphabetic cipher units (96.9%)**, **16 of 16 numeric cipher units (100.0%)**, and **85 of 96 enciphered words (88.5%)** decode exact letter-for-letter. Every discrepancy in the remaining 11 words is minor, transparent, and explicitly bracketed in `reading_lines.txt`:

1. `L02 W4` (`Benjam[i]n`): `D_4D` (`....` = Row 2 `r`/`k`) written for `i` (`o..`).
2. `L04 W1` (`s[t]eame[r]`): 4-ear box `B_X_4E` (Row 5 `w`) written for 3-ear `B_X_TLR` (`t`); plain `=` (`S_EQ`, Row 4 `j` on p. 77) written for `r`; and final `s` omitted (strictly 7 glyphs on the facsimile).
3. `L05 W1` (`ab[o]ut`) & `L12 W3` (`tw[o]`): undotted `⊏` (`A_BRK_L` = Row 1 `p`) written twice for dotted `⊏·` (`o`).
4. `L06 W5` (`Be[r]muda`): plain `=` (`S_EQ`, Row 4 `j` on p. 77) written again for `r` (compare `L21 W1` `J`, which writes `=` *with a dot inside*, `S_EQ_D`; Cammack appears to have distinguished dotted `=` = `j` from plain `=` = `r`).
5. `L09 W3` (`we[r]e`) & `L14 W3` (`o[r]ders`): looped cursive glyph (`C_d` / `C_S`, close to Row 3 `g`) written where Row 3 `I` (`r`) stands.
6. `L11 W5` (`sei[z]e`): `·—` (`D_DM` = Row 2 `y`) written for `z` (Row 2 `—+`).
7. `L13 W3` (`T[r]owbridge`): script `C_L` (Row 3 `p`) written for `r` (Row 3 `I`).
8. `L17 W2` (`[H]ow`): serifed `工` (`S_II` = Row 4 `i`/`g`) written for `h` (`·|`).
9. `L18 W3` (`[f]o[r]warded`): dot placed inside arch `∩·` (`S_ARCD` = Row 4 `c`) instead of above (`S_ARC_DA` = `f`), and four horizontal dashes `----` (`D_4M`, open variant not printed on p. 77) written for Row 2 `....` (`r`).

## Textual Differences Against Bates (1907, p. 74)

- **Header (`L02`):** The cipher facsimile reads only *Hon, J, P, Benjamin.* Bates's printed translation adds *"Secretary of State, Richmond, Va.:"*, which is not enciphered on p. 73.
- **Singular `steamer` (`L04 W1`):** The facsimile holds strictly 7 glyphs (`s[t]eame[r]`), omitting the final `s` (compare `L12 W4`, where `steamers` is spelled with all 8 pigpen glyphs).
- **Omitted word `The` (`L07 W4`):** Immediately before `12000` (`L07 W5`), the facsimile contains a complete 3-glyph Row 3 cursive word (`C_J C_T C_u` = **The**), which Bates accidentally dropped on p. 74 (*"two weeks ago. 12000 rifled muskets..."*).
- **Unenciphered clear English (`L15 W5`–`L16 W1`):** Cammack dropped out of cipher and wrote the two words **reaches you** in plain handwritten cursive English.
- **Literal punctuation (`L17 W5`, `L19 W3`–`W4`):** The facsimile writes a literal question mark after `draw?` (printed as a period in Bates p. 74) and literal apostrophes inside `rect's` and `rec'd` (printed `rects recd.` in Bates p. 74).
- **Numerals in `reading.md`:** Numeric cipher words (`18`, `1863`, `12000`, `$2000`) are verified verbatim in `decryption.txt` and `reading_lines.txt`, and spelled out in `reading.md` for prose readability.

## What was happening

In December 1863, New York City postmaster **Abram Wakeman** was under instructions from Washington to watch outgoing mail addressed to **Alexander Keith Jr.** in Halifax, Nova Scotia — a prominent Confederate blockade-running and mail-forwarding agent (later notorious as the 1875 Bremerhaven "dynamite fiend"). On **21 December 1863**, Wakeman forwarded to the War Department an intercepted cipher letter dropped in the New York post office on 18 December 1863, signed `J. H. C.` (**J. H. Cammack**) and addressed inside to Confederate Secretary of State **Judah P. Benjamin** in Richmond (Bates 1907, pp. 71–74).

As the War Department's cipher operators — **Charles A. Tinker**, **David Homer Bates**, and **Albert B. Chandler** — worked through the hieroglyphic letter with President Lincoln looking on, it revealed a plot in New York to ship 12,000 rifled muskets via Halifax and to seize two Atlantic passenger steamers (*"seize the other two steamers as per programme"*), likely inspired by the capture of the steamer *Chesapeake* off Cape Cod on 7 December 1863. A special cabinet meeting was called, and Assistant Secretary of War **Charles A. Dana** took the night train to New York to coordinate with Maj. Gen. **John A. Dix**, leading within a week to the arrest of six or eight conspirators and the seizure of arms and ammunition packed in provisions hogsheads (Bates 1907, pp. 75, 78). Three days later, on **24 December 1863**, the same three operators broke Cammack's second intercepted letter (dated 22 December 1863, addressed to Benjamin H. Hill for Confederate Treasury Secretary C. G. Memminger), exposing a New York engraving and banknote-machinery operation managed by Hilton for shipment via Halifax and Nassau (Bates 1907, pp. 72, 74–75, 78). Assistant Secretary of War Peter H. Watson awarded Tinker, Bates, and Chandler a retroactive pay raise effective 1 December 1863.

### Cross-Links to Other Civil War Targets in This Repository

1. **Direct link to `eckertsent1864` (T02–T05, 11–12 August 1864):** Eight months later, Secretary of War Edwin M. Stanton telegraphed New York postmaster Abram Wakeman in War Department Book No. 1 (`eckertsent1864`, T02, p. 149) ordering the arrest of Alexander Keith Jr. and explicitly referring back to this exact intercept as ***"the cipher stopped by you last winter."***
2. **Refutation of Bates's (1907, p. 76) conflation with `thompson1864`:** On p. 76, Bates mistakenly asserted that Cammack's six-alphabet hieroglyphic code (*"shown on page 77"*) *"was also used between Canada and Richmond for important despatches from and to Jacob Thompson and his associates, notably the despatch hereinafter referred to, dated October 13, 1864, from Thompson to Davis, and the latter's reply of October 19."* Comparing `cammack1863/key.json` directly against `thompson1864` (NARA RG 153 / M599 Exhibits 60 & 61) proves Bates conflated two wholly unrelated Confederate systems: Cammack used a six-alphabet hieroglyphic/pictorial homophonic cipher, whereas Thompson and Davis used a 26-alphabet counter-shifted folded letter cipher (`m a l b k c j d i e h f g z n y o x p w q v r u s t`) that is also distinct from Booth's Vigenère square (Exhibit 7).

## Verification

- **Blind double-transcription (`reconciliation.tsv`):** Two blind passes over 21 single-line 1-bit B&W strips (`<= 2 KB` each) agreed on **405/415 non-punctuation tokens (97.6%)** before settling the remaining 10 tokens on native-resolution word zooms.
- **Mechanical replay (`docs/_replay.py cammack1863 --check`):** All 92 alphabetic cipher words replay against `key.json` with **0 silent/unmarked differences** (`reproduces (every difference marked)`). All 4 numeric cipher words (`18`, `1863`, `12000`, `$2000`, 16/16 glyphs exact) are verified in `decode.py --check`.
- **External language-model control (`control.py --check`):** Scores the raw, uncorrected mechanical output of the 92 alphabetic cipher words under `lang/lm.py`'s external **`en-modern`** character n-gram model against `N = 1,000` random per-alphabet letter permutations and `N = 1,000` random global letter permutations (deterministic seed `42`; rerun twice). See `control_result.json` for exact z-scores (`0/1,000` null trials beat the true key in both tests, `p < 0.001`).

## Remaining gaps

- **18 December 1863 letter (p. 73 facsimile):** **0 unread words** (`96/96` cipher words read). The 11 words containing single-glyph encipherment slips or key-chart discrepancies (listed above, including the open 4-dash variant `D_4M` in `L18 W3 forwarded`) are settled by context and the 1863 War Department decipherment; inspecting the original handwritten manuscript (if it survives in NARA RG 107 / War Department Telegraph Office files or the Bates/Eckert papers) would confirm whether any minor stroke differences arose during the 1907 line-engraving process.
- **22 December 1863 letter (to Benjamin H. Hill):** Bates printed only the War Department's English translation (pp. 74–75) without a ciphertext facsimile. Including the second letter would require locating the intercepted ciphertext original in NARA RG 107 or the Bates/Tinker/Chandler papers.
