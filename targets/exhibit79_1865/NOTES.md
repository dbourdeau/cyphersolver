# Lincoln Assassination Trial Exhibit 79 ("Dear John" / "No. Five", 15 April 1865)

- **Status:** already solved (deciphered in May 1865 by Charles Duell and an unnamed resident of North Carolina; first printed in Benn Pitman 1865, p. 42, and T. B. Peterson 1865, p. 126). This folder supplies the archival transcription of both pages from NARA microfilm, recovers the unpublished 25-symbol cipher key, refutes David Homer Bates's (1907) Vigenere misattribution, and settles the 1865 print discrepancies directly from the manuscript.
- **Archive & shelfmark:** National Archives and Records Administration (NARA), Record Group 153 (Records of the Office of the Judge Advocate General, Army), Court-Martial Case File MM-2251 (`NAID 95116164`, original held in Treasure Room TR #10; court copy `NAID 40020845` pp. 77-78), Microfilm Publication M599, roll 15, images 411 (folded wrapper endorsed `Ex No 79`), 412 (page 1), and 413 (page 2).
- **Date & language:** Dated Washington, April 15, 1865; English.
- **Measured counts:** 240 of 245 cipher words (98.0%) produce continuous English directly from `key.tsv` (Page 1: 159 of 162, 98.1%; Page 2: 81 of 83, 97.6%; 940 of 945 cipher tokens decoded). From the image alone without context resolution of degraded strokes, 224 of 245 cipher words (91.4%) are unambiguous; 16 further words carry ink crowding or bleed-through settled on 2x/3x enlargements with the key; 5 words remain marked holes due to ink blots or bleed-through (`P1.L04 [i]s`, `P1.L04 [a]ll`, `P1.L05 ar[e]`, `P2.L04 th[e]`, `P2.L04 [..]`). Two plain segments (`15-65`, `O B`) and three crossed-out false starts (`P1.L08`, `P1.L11`, `P1.L18`) are excluded from the cipher-word total.

## Prior decipherment and what this folder adds

Charles Duell testified before the Military Commission on 5 June 1865 that he and James Ferguson had picked up the letter floating near the government wharf at Morehead City, North Carolina, on 1 or 2 May 1865, in an envelope addressed to "John W. Wise" (Pitman 1865, p. 42). Under cross-examination by defense counsel Frederick Aiken, Duell explained that an unnamed gentleman in North Carolina helped him break the cipher over two evenings by guessing `"Washington"` and `"April"` from the initial capital `W`, writing out the alphabet, and placing the digits and punctuation marks underneath each letter.

Neither Pitman (1865, p. 42) nor Peterson (1865, p. 126) printed the cipher text or key table. Forty-two years later, former War Department telegrapher David Homer Bates (*Lincoln in the Telegraph Office*, 1907, p. 84 n. 1) stated that Duell deciphered Exhibit 79 *"by means of the alphabet square"* (John Wilkes Booth's Vigenere tableau, Trial Exhibit 7). Transcribing the archival microfilm scans (M599 roll 15, images 412-413) proves Bates wrong: Exhibit 79 uses a simple monoalphabetic digit-and-dot substitution completely unrelated to Exhibit 7 or to Jacob Thompson's 26-alphabet counter cipher (Exhibits 60-61, `targets/thompson1864`).

## How the cipher works

Exhibit 79 is a monoalphabetic substitution cipher that preserves word division and leaves ten consonants unenciphered (`b, g, p, q, r, s, t, v, w, x`, along with plain capitals `W, J, P, G, R`, the date numerals `15-65`, and the closing initials `O B`). Fifteen letters are replaced by digits `1` through `8` and simple dot or cross marks (`key.tsv`). Only `z` does not appear in the letter.

- **Vowels and `y`:** `1 = a`, `2 = e`, `3 = i`, `4 = o`, `5 = u`, `6 = y`
- **Consonant digits:** `7 = l` (with 8 early plain cursive `l` strokes across five words in lines 3-7 of page 1 before consistent `7` thereafter), `8 = c`
- **Dot and cross marks:** `+ = d`, `.. = n`, `... = m`, `:. = h` (colon with low right dot), `:' = k` (colon with high right dot, mirroring `h`), `: = j` (two vertical dots), `; = f` (three vertical dots/semicolon column)

### Worked example (Page 2, Line 1)

| Cipher word | `.. 4` | `... 4 r 2` | `7 2 t t 2 r s` | `s :. 1 7 7` | `b 2` | `s 2 .. t` | `b 6` | `... 1 3 7` |
|---|---|---|---|---|---|---|---|---|
| Symbol-by-symbol | `n o` | `m o r e` | `l e t t e r s` | `s h a l l` | `b e` | `s e n t` | `b y` | `m a i l` |
| Plaintext | `no` | `more` | `letters` | `shall` | `be` | `sent` | `by` | `mail,` |

## What was happening

In May and June 1865, Judge Advocate General Joseph Holt and Assistant Judge Advocate John A. Bingham tried eight alleged conspirators before a Military Commission in Washington for the assassination of President Abraham Lincoln on 14 April 1865. Prosecution witnesses introduced several cipher exhibits to link Booth's Washington circle to Confederate agents in Canada and Richmond: Booth's Vigenere square (Exhibit 7), Judah P. Benjamin's cipher cylinder from Richmond (Exhibit 59), and Jacob Thompson's October 1864 dispatches (Exhibits 60-61, `targets/thompson1864`).

On 5 June 1865, Charles Duell and James Ferguson testified to retrieving Exhibit 79 from the water at Morehead City, North Carolina, on 1 or 2 May 1865 (Pitman 1865, p. 42). The letter, dated Washington, 15 April 1865, and signed `O B No. five` (printed `C. B. No. FIVE` in Pitman), announces that `"Pet"` has done his work well and `"Old Abe is in hell"`, claims `"Grant is in the hands of Old Gray ere this"`, faults `"Red Shoes"` for losing nerve in `"Seward's case"`, names `"Old Crook"` for Vice President Johnson, and urges `"John"` to `"bring Sherman"`. Historians of the assassination trial (including Edward Steers Jr.) generally view the letter with skepticism as a probable wartime hoax or planted fabrication rather than an authentic operational dispatch from Booth's circle, and defense counsel Thomas Ewing moved to strike it from the record for lack of proven connection to any defendant. Regardless of authorship, the manuscript is a genuine May 1865 court-martial exhibit whose cipher system and literal text can now be verified directly against the original microfilm.

## Archival corrections to 1865 and 1907 print editions

1. **Refutes Bates (1907, p. 84 n. 1):** Exhibit 79 is a monoalphabetic vowel-digit and dot-symbol cipher, confirming Duell's 1865 sworn description (*"stuck figures and characters under the letters of the alphabet"*, Pitman p. 42) and disproving Bates's claim that it used Booth's Vigenere square.
2. **Settles Pitman vs. Peterson on `pop` vs. `pass` (P1.L17):** The manuscript clearly reads `p 4 p` (`pop`), confirming Pitman (`lost the pop at City Point`) and showing Peterson's `pass` to be an editorial alteration.
3. **Settles Pitman vs. Peterson on `Old ______` vs. `Old L.` (P1.L16):** The manuscript reads `4 7 + | 1 7 7 w 1 6 s | b 2 :. 3 .. + | 7 4 s t` (`old allways behind lost`), with no enciphered name or initial between `old` and `allways`. The doubled `7 7` (`ll`) carries a wide upper flourish spanning both digits, and an unexplained tiny interlinear mark (`.. b` or `.. 6`) sits above the end of `behind`. Pitman printed an honest blank (`Old ______`), whereas Peterson printed `Old L.`.
4. **Literal spellings and omissions:** The manuscript includes `a` (`1`) in `show'd a lack` (P1.L07) and `he` (`:. 2`) in `but he fell back` (P1.L08), both omitted in Pitman and Peterson; reads `fruits of our labour` (P1.L12) rather than Pitman's `fruit of our labors` or Peterson's `fruits of labors`; writes `4 5 r` (`our`) in `laid our safe exit` (P1.L15, normalized to `for` in both 1865 editions); confirms Pitman's `our brave officers` (P1.L18) against Peterson's garble `our brothers of force`; confirms Pitman's `It's ordered` (P1.L21) against Peterson's `It is ordered that`; and preserves non-standard scribal spellings `apriel`, `sherming`, `injoy`, `allways`, `depends`, `carying`, `thre` (twice), `incourag-ement`, and `loose`.
5. **Closing initials (P2.L11):** Both blind transcriptions read the large plain uppercase initials as `O B` (a closed oval `O` with a thick period directly beneath it, followed by `B`), whereas Pitman printed `C. B.` and Peterson omitted the initials.

## Transcription doubts

Two separate blind transcriptions were made from cropped 2x 1-bit strips of images 412 and 413 (`work/readers.tsv`). The second reader worked from opaque numbered strips without seeing the key, the first draft, or any 1865 printed text. Disagreements and ink-degraded strokes were checked on 3x enlargements and dark-ink (`th=105`) bleed-through separations before finalizing `transcription.txt` (dark-ink separation also confirmed `P1.L04 W2` `4 7 +` = `old` cleanly beneath lighter verso bleed-through):

- `1 b 2` (P1.L04 W3) - read: `abe`; checked: image, decode, transcription; initial `1` sits close to the looped `b`, where the second blind pass saw `{t|4|h} .. 2`, and 3x enlargement (`z03`) plus the key settle `1 b 2` (`Old Abe`).
- `[BLOT] s` (P1.L04 W4) - read: `[i]s` (marked hole); checked: image, decode, transcription; a dark ink blot covers the first symbol before clear `s` even at dark-ink threshold `th=105`, so it stays a marked hole.
- `s 3 r` (P1.L04 W8) - read: `sir`; checked: image, decode, transcription; middle `3` is partly closed on the left (`{3|8}` in the second blind pass), and 3x enlargement (`z03`) plus the key settle `3 = i`.
- `[BLOT] l l` (P1.L04 W9) - read: `[a]ll` (marked hole); checked: image, decode, transcription; a heavy ink blot covers the first symbol before two early cursive `l` strokes even at `th=105`, so it stays a marked hole.
- `1 r [BLOT]` (P1.L05 W1) - read: `ar[e]` (marked hole); checked: image, decode, transcription; `1 r` are visible at the left margin, but the final sign is fused into a solid dark ink blob even at `th=105` (second blind pass recorded `{8|3|[BLOT]}`), so it stays a marked hole.
- `4 ..`, `6 4 5`, `... 5 s t` (P1.L05 W2, W3, W5) - read: `on`, `you`, `must`; checked: image, decode, transcription; the left half of line 5 is heavily inked and slightly smeared, where the second blind pass listed alternative digit/dot shapes, and 3x enlargement (`z03`) plus the key settle all three words.
- `s :. 2 r ... 3 .. g` (P1.L05 W7) - read: `sherming`; checked: image, decode, transcription; both blind passes saw `3` (`i`) and a trailing `g` rather than `1 ..` (`an`), confirmed on 2x enlargement (`z10`) and preserved literally as `sherming` for *Sherman*.
- `G r 1 .. t` (P1.L06 W1) - read: `Grant`; checked: image, decode, transcription; middle strokes after capital `G` are cramped in the second blind pass, and the 2x strip (`p412_s2`) plus the key settle `G r 1 .. t`.
- `R 2 +` and `.. 2 r v 2` (P1.L07 W2, W8) - read: `Red`, `nerve`; checked: image, decode, transcription; the left stem of capital `R` is smudged and `r v` in `nerve` are crowded, and 3x enlargement (`z05`) plus the key settle both.
- `8 1 r r 6 3 .. g` (P1.L14 W4) - read: `carrying`; checked: image, decode, transcription; the stroke after `8` closely resembles `r` (`{1|r}` in the second blind pass), and 2x enlargement (`z10`) plus the key settle `1 = a`.
- `7 3 v 2 s` and `t w 4` (P1.L18 W2, P1.L21 W2) - read: `lives`, `two`; checked: image, decode, transcription; the final `s` of `lives` is heavily inked and a bottom-edge blot touches below `t` in `two`, and 3x enlargement (`z07`) plus 2x strip (`p412_s6`) settle both.
- `1 .. +` and `8 4 ... 3 .. g` (P2.L02 W8, P2.L03 W9) - read: `and`, `coming`; checked: image, decode, transcription; verso bleed-through from page 1 touches the right margin of page 2, and 3x enlargement (`z08`) plus dark-ink separation (`th=105`) separate `1 .. +` and `8 4 ... 3 .. g` cleanly from the lighter bleed-through.
- `b 6` and `:' .. 2 2 s` (P2.L03 W2, P2.L07 W8) - read: `by`, `knees`; checked: image, decode, transcription; the opening `b` of `by` is slightly blotted and the adjacent dot clusters `:'` (`k`) and `..` (`n`) in `knees` sit closely together, and the 2x strips (`p413_s1`, `p413_s2`) plus the key settle both.
- `t :. [BLOT]` and `[BLOT]` (P2.L04 W9, W10) - read: `th[e]` and `[..]` (marked holes); checked: image, decode, transcription; heavy verso bleed-through from the page 1 line 4 ink blot obscures the final `2` of `the` and the following word (`news` in Pitman and Peterson) even at `th=105`, so both remain marked holes.

## Remaining gaps

- `P1.L04 W4 ([i]s)` - blocker: illegible; an ink blot on the original paper obscures the first symbol before `s`. Color photography of the original leaf in NARA Treasure Room TR #10 (`NAID 95116164`) might separate the ink under the blot.
- `P1.L04 W9 ([a]ll)` - blocker: illegible; an ink blot obscures the initial `1` before the two cursive `l` strokes.
- `P1.L05 W1 (ar[e])` - blocker: illegible; an ink blot at the left margin fuses with the final sign after `1 r`, remaining opaque even under dark-ink separation (`th=105`).
- `P2.L04 W9-W10 (th[e] [..])` - blocker: illegible; heavy bleed-through from the page 1 line 4 ink blot obscures the end of `the` and the following word (`news` in the 1865 trial print). Color photography of the original sheet in NARA RG 153 (`NAID 95116164`) would distinguish front ink from verso bleed-through.
- `P1.L16 interlinear mark above behind (.. b / .. 6)` - blocker: needs-physical-access; a tiny interlinear mark sits between lines 15 and 16 above the final `+` of `behind`, not accounted for in either 1865 printed edition. Inspecting the original leaf in color at NARA would clarify whether it is a stray pen-test, a superscript correction, or bleed-through.
- `Unattested letter z` - blocker: too-short; the letter `z` does not occur anywhere in Exhibit 79, so its cipher symbol cannot be recovered without another letter in the same cipher.

## Verification and controls

- `python3 decode.py --check` reproduces `decryption.txt` exactly (240/245 cipher words = 98.0%, 5 blotted holes, 940/945 cipher tokens decoded).
- `python3 control.py` tests 10,000 random permutations of the 15 enciphered symbol values (holding the 10 unenciphered plain consonants and 2 plain variants fixed) across the 240 unblotted cipher words against two external repository models: `en-modern` order-4 character LM (`lang/lm.py`) scores `-1.6170`/char vs null mean `-7.4218`, sd `0.6178`, max `-4.5354` (`z = 9.40`, `0/10,000`, `p <= 0.00010`); external English lexicon (`lang/lexicons/en.json.gz`) hits `226/240` (`94.2%`) vs null mean `22.24`, sd `10.66`, max `89` (`z = 19.11`, `0/10,000`, `p <= 0.00010`).
- `python3 docs/_replay.py exhibit79_1865 --check` confirms zero unmarked differences across all 245 cipher words (240 exact, 4 marked holes, 1 open code `[..]`; 940/940 decoded units exact).
- `python3 docs/_validate.py exhibit79_1865` (`en-modern` order 4, 940 tokens, 27 types, 925 letters): `verdict: pass` — reading `-2.014`/letter (polyphony `0.0`) vs random keys `-8.152`, sd `0.602`, max `-5.776` (`z = 10.2`, `p = 0.005`, `n = 200`) and shuffled-ciphertext annealed refit `-5.023`, sd `0.060`, max `-4.948` (`z = 50.2`, `p = 0.1429`, `n = 6`), annealer power `-2.014`.

## Prior art and checks

Checked `targets/`, all open and closed pull requests and issues in `dbourdeau/cyphersolver`, external GitHub code search, Benn Pitman (1865), T. B. Peterson (1865), Ben: Perley Poore (1865), David Homer Bates (1907), and web literature on the "Pet Letter" / Exhibit 79. The 1865 decipherment by Charles Duell is widely reprinted, but no prior folder in `cyphersolver` covers Exhibit 79 (`thompson1864` covers only Exhibits 60-61), and no published archival transcription or verified 25-symbol key table was found in the sources checked. Corrections or pointers to any earlier publication of the symbol table are welcome.

## Sources

- NARA RG 153, Court-Martial Case File MM-2251, Exhibit 79 (`NAID 95116164`), Microfilm Publication M599, roll 15, images 411 (`https://www.fold3.com/image/7399937`), 412 (`https://www.fold3.com/image/7399967`), and 413 (`https://www.fold3.com/image/7399968`). Images retrieved locally by Andrew Beling from the free-to-view Fold3 M599 microfilm series and not committed.
- Benn Pitman, *The Assassination of President Lincoln and the Trial of the Conspirators* (Cincinnati: Moore, Wilstach & Baldwin, 1865), p. 42 (`https://archive.org/details/assassinationofp00pitm`).
- T. B. Peterson, *The Trial of the Assassins and Conspirators* (Philadelphia: T. B. Peterson & Brothers, 1865), p. 126 (`https://archive.org/details/trialofassassins00pete`).
- David Homer Bates, *Lincoln in the Telegraph Office* (New York: Century Co., 1907), p. 84 n. 1 (`https://archive.org/details/lincolnintelegra1907bate`).
