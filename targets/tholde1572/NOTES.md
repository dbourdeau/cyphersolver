# Konrad Thölde's 1572 alchemical and medical cipher recipes (Universitätsbibliothek Marburg, Mscr. 25)

**Status:** read (29 Dec 2026). **No earlier reading found** of the 42 enciphered notebook words. Sirka Heyne's catalogue (*Die mittelalterlichen Handschriften der Universitätsbibliothek Marburg*, Wiesbaden: Harrassowitz, 2002, pp. 113–116; Handschriftenportal record `HSP-a9229a98-293c-346b-8fd5-2e0dbee18c34`) leaves the cipher words unread throughout (`[folgt chiffriertes Wort]`, `[Ingredienz in Geheimschrift]`). The 19-sign key itself is supplied by an 18th-century paper slip (*"Chiffre dieses Ms."*) pasted onto the inside front cover (`ubmr_Ms_25_0004`).

## What was happening

`Mscr. 25` is a 119-leaf octavo paper notebook of Latin and Early New High German alchemical, metallurgical, pigment-making, and medical recipes compiled in Germany and dated **1572** on `f. 1r`: *"das hier nach geschriebn stund hab ich von C Tholde Im 72"* (confirmed on `f. 63v`: *"per C. Tholden omnia"*). As Heyne (2002) and H. G. Lenz (*Johann Thoelde, ein Paracelsist und "Chymicus"*, diss. Marburg 1981, p. 13) note, this `C. Tholde` (probably Konrad II Thölde, mid-16th century) belonged to the Thölde family of Frankenhausen, from which came the Paracelsian chemist Johann Thölde (c. 1565–1614), editor and probable author of the *Basilius Valentinus* corpus.

Rather than enciphering whole recipes, the 1572 compiler switched into a 19-symbol substitution cipher precisely at the **key ingredients** (vitriol, saltpeter, silver/*Luna*, copper/*Venus*, lead/*Saturn*, quicksilver/*argentum vivum*, blood, pig's blood, tile powder, saliva, white and black hellebore, egg white, vinegar, nutmeg, galangal, glowing iron, live coals, glass, salt, and horseradish/*meratich* for kidney stones), as well as at the name of a second informant on `f. 64v` (*"Das hienach geschrieben hab ich vom `sta[###]t`"*).

## How the cipher works

The cipher is a simple monoalphabetic substitution using 19 invented geometric/letter-derived signs (`S01`–`S19`, listed in `SIGNS.md` and `key.tsv`), written as discrete words inside plain Latin and German text. Occasional medieval Latin abbreviation marks (`-um`, `-orum`, `-i`, `-m`, `-tri`) stand over the final cipher sign (`argent[um]`, `tegular[um]`, `venere[m]`, `uitr[um]`, `saturn[i]`, `salni[tri]`).

An 18th-century hand pasted a paper slip titled *"Chiffre dieses Ms."* onto the inside front cover (`ubmr_Ms_25_0004`), supplying all 19 signs accurately. Its upper row pairs 14 signs (`S01`–`S14`) directly above `A. B. C. D. E. F. G. H. I. L. M. N. O. P.`; its lower row leaves the space above `Q.` blank (since `q` never occurs in the cipher words) and places the five signs `S15`–`S19` directly above `R., S, T., U., V.`:

- `S15` (directly above `R.` on the slip) = **`r`** (`porcini`, `pruna`, `fer[rum]`, `vitro`, `nitri`, `meratich`).
- `S16` (directly above `S` on the slip) = **`s`** (`sanguine`, `salis`, `saliua`, `nucis`, `muscati`, `saturni`).
- `S17` (directly above `T.` on the slip) = **`t`** (`vitrioli`, `acet[um]`, `muscati`, `nitri`, `saturni`, `meratich`).
- `S18` (directly above `U.` on the slip) = **`u`** (`lune`, `sanguine`, `vivum`, `nucis`, `muscati`, `pruna`, `saturnum`), also used once for `v` in `uitr[um]` (`f. 64r`).
- `S19` (directly above `V.` on the slip) = **`v`** (`vitrioli`, `venere[m]`, `vivum`, `ovi`, `vitro`), also used once for `u` in `tegular[um]` (`f. 19r`).

**Worked example (`f. 19r`, silvering red metals):**
`S01 S15 S07 S05 S12 S17` (`-um` bar) `S19 S09 S19 S18 S11`
`a r g e n t [um]` | `v i v u m` (*"argentum vivum"*, quicksilver).

**Worked example (`f. 120v`, kidney-stone remedy):**
`S11 S05 S15 S01 S17 S09 S03 S08`
`m e r a t i c h` (Early New High German *Meratich* / *Meerrettich*, horseradish, cut into small cubes and steeped in strong wine).

## Scope and excluded non-cipher material

- All ten folios bearing substitution-cipher words examined in the public UB Marburg digitization (`1r, 4r, 4v, 18v, 19r, 19v, 63v, 64r, 64v, 120v`) are transcribed and decoded in full (42 cipher words, 251 sign tokens, 18 distinct signs used). Adjacent folios (`1v, 2r, 3r, 5r, 20r, 65r, 65v`) were checked and contained clear text only; the remaining unexamined plain-text treatises in the 119-leaf codex were not paged folio by folio.
- `f. 118v` (at the end of the *Herba Martagon* tract, described by Heyne as *"Explicit läuft in Geheimschrift aus"*) was inspected on `ubmr_Ms_25_0239`: the text introduces the signs explicitly as *"debet scribere hos karacteres"* — medieval talismanic/magical *characteres* to be inscribed on parchment, not a substitution cipher — and is excluded from the ciphertext counts.

## Counts and verification

- **Measured decode (`decode.py --check`):** 41 of 42 cipher words exact (`97.6%`), 1 hole (`W41`, `f. 64v`, the informant's name `sta[###]t` after *"hab ich vom"*, whose three interior signs are crossed by a descender from *"geschrib[en]"* on the line above).
- **Statistical validation (`docs/_validate.py`, model `la-letters`):** 248 read tokens (3 unread), 18 types, 242 letters; reading `-2.744` vs. random keys `-6.057` (`sd 0.596`, `z = 5.6`, `p = 0.005`) and shuffled refit `-3.563` (`sd 0.137`, `z = 6.0`); verdict: **pass**.
- **Control test (`control.py`):** 1,000 random permutations of the 18 used signs over the 248 settled tokens; real score `-1.0021` vs. shuffled mean `-2.7864` (max `-1.8278`, `z = 6.83`, `p = 0.0010`).

## Transcription doubts

- **W41 (`f. 64v`, `sta[###]t`)**: read: `sta[###]t`; checked: image, decode — enlarged 3x crop confirms outer signs `S16 S17 S01` (`sta`) and final `S17` (`t`), while the three interior signs are crossed by a descending stroke from *"geschrib[en]"* on the line above; left unread as 1 hole.
- **W21 (`f. 19v`, `elabores`)**: read: `elabores`; checked: image, decode — enlarged 3x crop shows 8 signs `S05 S10 S01 S02 S13 S15 S05 S16`, matching `elabores` (*hellebori* in *"succ[i] elabores albi et nigri"*); `S02` (`b`) appears only here and matches the `B` sign on the 18th-century cover slip.
- **W09 (`f. 19r`, `terro`)**: read: `terro`; checked: image, decode — enlarged 2x crop clearly shows final `S13` (`o`) rather than `S05` (`e`), written as enciphered (`terro tenacis`).

## Sources

- Universitätsbibliothek Marburg, `Mscr. 25`, public IIIF digitization (`https://archiv.ub.uni-marburg.de/eb/2022/0015/manifest.json`, Public Domain / CC0). No images are committed. All transcription, decoding with the 18th-century cover slip, and checks were performed by AI agents; no person has checked the scans or reading.

## Remaining gaps

- `W41` (`f. 64v`, *"hab ich vom `sta[###]t`"*): 3 interior signs obscured by a descender from the line above — blocker: `illegible`; a person's eye or higher-resolution multispectral inspection of `f. 64v` (and archival records of Konrad Thölde's circle in Frankenhausen/Hesse) would settle the informant's surname.
