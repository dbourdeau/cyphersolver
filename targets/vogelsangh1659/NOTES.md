# Pieter Vogelsangh to Johan de Witt, 13 September 1659 and 29 March 1660 (cat. 13092)

**Status:** in progress — **read in part** (`17/23` exact cipher words = `73.9%`, `6` marked words = `6` holes; `112/117` counted units exact = `95.7%`, `0.0%` unmarked; `119` total cipher numbers in the 1725 print).

## Source
- **Author & Recipient:** Pieter Vogelsangh (Dutch envoy at Copenhagen during the Dano-Swedish War and siege of Copenhagen) to Grand Pensionary Johan de Witt.
- **Printed edition:** *Brieven, geschreven ende gewisselt tusschen den Heer Johan de Witt, Raedt-Pensionaris en Groot-Segelbewaerder van Hollandt en West-Vrieslandt, ende de Gevolmaghtigden van den Staedt der Vereenighde Nederlanden*, Vol. VI (The Hague: Hendrik Scheurleer, 1725), pp. 175–176 (letter of 13 September 1659) and p. 409 (letter of 29 March 1660).
- **Digital scan:** Internet Archive `brievengeschreve06witt`, leaves 183–184 (pp. 175–176) and leaf 417 (p. 409) (`https://archive.org/details/brievengeschreve06witt/page/n182/mode/1up`).
- **Catalogue:** Cyphersolver catalogue `#13092`. No decipherment is printed in the 1725 edition.

## Prior Work & Competing Submissions
- **Daniel Bourdeau (`dbourdeau`):** Logged catalogue `#13092` and recorded a key and draft reading on 23 December 2026 (`catalogue.json` `#13092`). Because of that earlier unpublished key and draft, this folder is recorded as an independent ciphertext-only re-solution (`first_break: false`) rather than a first break.
- **PR `#4732` (`bdudout`):** A separate pull request covering the same item (`targets/vogelsangh1659`) was opened after PR `#4649`; selection and grading are left to the maintainer.

## Cipher System
A 24-letter sliding reverse-numbered homophonic alphabet (`a b c d e f g h i k l m n o p q r s t v w x y z`, with `i=j`, `u=v`):
- Each cipher run is preceded by a capital key indicator letter `K` (`S` [misprinted `G` on p. 175], `T`, `A`, `M`).
- The number `90` (and its homophones `66, 42, 18` at steps of `-24`) represents `K`, `89` (`65, 41, 17`) represents `K+1`, and in general:
  `plaintext = ALPH[(ALPH.index(K) + (90 - n)) % 24]`.
- Equal signs (`=`) in the 1725 print mark word boundaries.

## Decoded Passages (119 numbers across 4 passages)
1. **L1_P1 (13 Sept 1659, pp. 175–176, 40 numbers):**
   - `S` (printed `G`): `80, 79, 71, 76, 55, 55, 67` -> **den Heer** (7/7 exact)
   - `T`: `73, 71, 72, 66, 60, 54, 89, 72, 52, 56, 66` -> **Montagu niet** (11/11 exact)
   - `T`: `59, 23, 42, 56, 20` -> `boter` = **b[e]ter** (4/5 exact; `23` is a digit transposition of `32` = `e`)
   - `T`: `60, 74, 67` -> **als** (3/3 exact)
   - `T`: `23, 56, 24, 43, 88, 80, 23, 33` -> `oensweod` = **[e]en Swe[e]d** (6/8 exact; same `23` for `32` = `e` twice)
   - `T`: `43, 56, 50, 76, 55, 67` -> `selifs` = **sel[f]s** (5/6 exact; intrusive `76` = `i`)
2. **L1_P2 (13 Sept 1659 P.S. §1, p. 176, 9 numbers):**
   - `A`: `78, 82, 62, 72, 74, 71, 82, 58, 76` -> `niet ruiip` = **niet ruii[m]** (*not abundant/ample*; 8/9 exact, `76` for `79` = `m`).
3. **L1_P3 (13 Sept 1659 P.S. §2, p. 176, 31 numbers):**
   - `A`: `77, 71, 86, 50= 59, 62, 48= 89, 62, 56, 62, 58, 63, 48= 47, 66, 78= 71= 70, 62, 80, 86, 87, 84, 62, 81, 56, 66, 62, 60, 72=` -> **over het beleidt van U WelEd geklaegt** (31/31 exact).
4. **L2_P1 (29 March 1660, p. 409, 39 numbers):**
   - `M`: `71, 51, 88, 61, 37, 58, 90, 87, 73, 49, 61, 74, 49, 83, 73, 85, 67, 88, 89, 71` -> `gcorrumpeerde Terlong` = **g[e]corrumpeerde Terlong** (Chevalier Hugues de Terlon, French ambassador; 1 dropped `e` marked).
   - `A`: `83, 62, 38, 26, 73, 82, 87, 62, 58` -> `Heer Sidei` = **Heer Sid[n]ei** (Algernon Sidney, English envoy; 1 omitted `n` marked).
   - `A`: `84, 86, 57, 80, 90, 86, 60, 72` -> **geklaegt** (8/8 exact).

## Remaining gaps
Under README Conventions (19 Nov 2026), a word with a corrected or supplied letter counts as a hole unless a surviving period key sheet exists to invoke the one-digit slip exception. `replay.tsv` flags **6 marked words** out of 23 cipher words (`17/23 = 73.9%`, exceeding the short-text floor and below the 95% read bar):
- **Letter 1 (pp. 175–176, `14/18` exact = `77.8%`, `4` holes):** `b[e]ter`, `[e]en`, `Swe[e]d` (repeated `23` for `32` = `e` in the 1725 print), and `ruii[m]` (`76` for `79` = `m`).
- **Letter 2 (p. 409, `3/5` exact = `60.0%`, `2` holes):** `g[e]corrumpeerde` (omitted `e`) and `Sid[n]ei` (omitted `n`).

## Escalation
Consulting the original manuscript letters of Pieter Vogelsangh to Johan de Witt (13 September 1659 and 29 March 1660) and any surviving period cipher table in the Nationaal Archief (The Hague, Archief Raadpensionaris Johan de Witt, 3.01.17) would determine whether `23` for `32`, `76` for `79`, and the two omitted letters are 1725 typesetter errors or original encipherer slips.

## Verification
- **Key replay (`docs/_replay.py vogelsangh1659 --check`):** `17/23` cipher words exact (`73.9%`), `6` marked words (`6` holes), `0.0%` unmarked; `112/117` counted units exact (`95.7%`).
- **Statistical null control (`control.py`):** 10,000 random 24-letter alphabet permutations with identical mod-24 homophonic structure give strong separation with 0/10,000 exceedances (`p < 0.0001`).
