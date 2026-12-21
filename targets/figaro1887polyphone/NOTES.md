# Two personal notices in Le Figaro, August–September 1887

Read each group backwards with the published polyphonic digit table. Each digit admits several letters. Context selects the wording.

| Notice and source | Reading and limits | Texts |
|---|---|---|
| [5953 · 1887-08-21](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870821.jpg) · [Gallica issue](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18870821) | Sends a beloved a thousand kisses. Published reversed polyphonic system. The printed g is read as 9 at the end of two groups. Without those interpretations the first letters of bien-aimée and baisers remain open. | [Print](notices/5953/transcription.txt) · [Decryption](notices/5953/decryption.tsv) · [French](notices/5953/reading.txt) · [English](notices/5953/english.txt) |
| [5955 · 1887-09-12](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870912.jpg) · [Gallica issue](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18870912) | Asks when the recipient will return and expresses a longing to embrace her. Published reversed polyphonic system. The printed ! takes U in meurs. Every proposed word re-encodes with that convention. Several letters share each digit. | [Print](notices/5955/transcription.txt) · [Decryption](notices/5955/decryption.tsv) · [French](notices/5955/reading.txt) · [English](notices/5955/english.txt) |

The double brackets in the transcriptions mark cipher spans. In the decryption a brace lists alternative letters and a question mark leaves a position open. The last column gives the proposed literal wording in plaintext order.

In Didier Müller’s archive, the notice of 27 September uses the same cipher system. Its reading is credited to Noah Ohrner. The English translations follow the selected French words. The shared digits allow other words, including several pronouns. [Published tables](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php) · [September 27 notice](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870927.jpg) · [Archive credits](https://www.apprendre-en-ligne.net/crypto/Figaro/casseurs.php)

## Transcription doubts

- g (5953, end of two groups) - read: printed g, interpreted as 9; checked: image, decode, transcription; the letter occurs twice. Reversing the words puts it at the opening B of bien-aimée and baisers.
- ! (5955, 23!68) - read: printed !, interpreted as U; checked: image, decode, transcription; the mark is visible where Navarro prints an uncertain sign. The other four values give me_rs.
- ! (5955, 23!68), alternative reading - read: printed !, interpreted as U (above); checked: image, decode, transcription (a second reader, an AI drafting for Brice Dudout, 15 Dec 2026, issue 2455); the ! could also be a compositor's slip for a 1 (u, already in the table), the same letter without a new key entry; the image cannot decide it, and no count changes.

## Remaining gaps

- The closing group 62761 of the 21 August notice (five signs) - blocker: too-short; read backwards under the table it allows 72 letter strings, none a French word in the repository lexicon. The same five signs close the 14 August and 4 September notices, so it is probably a signature; the forms that make names, Tonio and Tonie among them, cannot be told apart from the text. [14 August facsimile](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870814.jpg) · [4 September facsimile](https://www.apprendre-en-ligne.net/crypto/Figaro/1887/18870904.jpg)

## Escalation

What was tried for the closing group of 5953, 11 December 2026:

- [x] siblings: the notices of 14 August (5952) and 4 September (5954) end with the same group 62761 (checked on Müller's crops). Read under the same table, 14 August gives *merci l[e]ttres, t'aime comme jamais* (one printed 5 where *lettres* needs 6) and then the same five signs; the 4 September notice likewise ends with them. Neither message names its writer or recipient, and identical signs add no constraint on the letters. The 27 September notice in the same system, read by Noah Ohrner on Müller's site, has no closing group.
- [n/a] clear-pages: these are newspaper notices with no clear counterpart; Müller's archive and Navarro Leiva's transcriptions list none for any notice of the series.
- [x] known-keys: Müller's reversed polyphonic table [3000] is the only table known for the series and gives every other group of the two notices; under it the closing group reads only as one of its 72 strings (`python3 targets/figaro1887polyphone/replay.py --signature`).
- [x] print: Müller's 1887 display with plaintexts, his credits page and Navarro Leiva's solution index have no reading of 62761 in any of the three notices (see PRIOR_ART.md).
- [n/a] key-rebuild: every digit of the table already has its published letters; the doubt is which of them the writer meant, not a missing value.
- [x] retry: all 72 strings were checked against the repository French lexicon (lang/lexicons/fr.json.gz): none is a French word. A name remains the likely reading, but five signs with two or three letters each cannot fix it.

## Independent check (issue 2455, 15 Dec 2026)

Brice Dudout, a maintainer, with Claude drafting, made a blind transcription of both notices from the images: identical to ours (`08 66820762g 6262761 69928 236220g 62761.` and `77014 2631763 11 08 67263 61 23!68 67 6377263161.`); the g is a real lower-case g (twice, at the end of a group) and the ! a real exclamation mark. The count stays 70/75 signs. The signature 62761 (five identical polyphonic signs, 72 strings possible) is still open (recurs in #5952, #5596, #5667; Reinhard proposes *Tonio*, while *Tonie* is also compatible among the 72 polyphonic strings — see `comparisons/` and `../../research/figaro_1887_1888_polyphone/README.md`) and none was favoured by the image. The facsimiles were not opened here.

## Sources and verification

Source gallica.bnf.fr / Bibliothèque nationale de France. Didier Müller cropped and indexed the facsimiles. Daniel Navarro Leiva published comparison transcriptions. Craig Vander Galien directed the AI-assisted reading and takes responsibility for it. [Source index](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php) · [Prior-art checks](PRIOR_ART.md)

The [key](key.tsv) replay: `python docs/_replay.py figaro1887polyphone --check` applies the key to the transcription and compares the output with the French reading. The first letter of each digit is taken as the key's value and the others are declared as polyphony, so 12 of 15 cipher groups agree only through the declared alternatives; none differs without a mark, and the closing group of 5953 is unread. `python3 targets/figaro1887polyphone/replay.py` also checks the decryption and validation files. The repository's French statistical test reports "too short" for these notices.

## Additional sibling notices (`comparisons/`)

Eight further notices from the 1887–1888 reversed polyphonic digit correspondence (`#5952`, `#5956`, `#5596`, `#5598`, `#5600`, `#5602`, `#5667`, `#5668`) are archived under `comparisons/` (each with visual transcription, `key.tsv`, mechanical `replay.py`, 5,000-trial polyphonic control, and `sources.tsv`; crops not redistributed).

- **Prior art & credits**: The six notices `#5952`, `#5956`, `#5596`, `#5598`, `#5600`, and `#5667` were previously read by **Reinhard** (`aureleindicia/figaro-cryptogrammes`, `CATALOGUE.md` lines 240–250, November 2026) and checked in [`research/figaro_1887_1888_polyphone/README.md`](../../research/figaro_1887_1888_polyphone/README.md). Our readings agree with Reinhard's published selections (credited on each notice), and `#5602` / `#5668` extend the same table to two further September 1888 witnesses (*Lager* and *Vivi*).
- **Recurring names `62761` (*Tonio* / *Tonie*) and `6992828` (*Mimille*)**: Both names were first proposed by Reinhard (`CATALOGUE.md` lines 240–250). Because the French adjective *sage* in `#5667` is epicene (identical in masculine and feminine) and `62761` permits 72 strings under the polyphone table (`6 = e/o/z`), *sage* does not settle the grammatical gender; Reinhard's *Tonio* and our alternative *Tonie* are both compatible, with *Tonio* credited first as the prior proposal.
- **Comparison with `research/figaro_1887_1888_polyphone/README.md` notes**:
  - **`#5952` (`2631159` -> `LPTTRES` / `[lettres]`)**: Printed `5` (`f/p/y`) instead of `6` (`e/o/z`) in the second letter, matching the `LPTTRES` note in the research README.
  - **`#5596` (`61 636267` -> `te dévore` vs Reinhard's `je désire` / `DESERE`)**: Reversed `636267` = `762636`. Under the table (`7=d/n, 6=e/o/z, 2=i/s/v, 3=h/r/w`), the 4th digit is `6` (`e/o/z`, not `2=i`), so `d-e-v-o-r-e` (*te dévore*) matches all 6 digits without an error, whereas Reinhard's *je désire* requires reading `6` as `i` (`DESERE` in the research README). Both readings are noted.
  - **`#5600` (`61 3162` -> `[le] [jour]` vs Reinhard's `je veux`)**: `61` = `je` directly (`1=j, 6=e`); `3162` reversed = `2613` (`v-e-u-h/r/w`, 1 digit off `4=x` for *veux*), whereas our parallel with `#5596` (`69 3161` = *le jour*) requires 2 slips (`61` for `69` and `2` for `1`). Reinhard's *je veux* is cleaner (1 slip) and is noted alongside our comparison.
  - **`#5602` & `#5668`**: Two additional 1888 witnesses (`z = 10.75` and `z = 9.64`, 0/5,000 exceedances): `#5602` (*{Lager} [dîna] hier ici ; oreilles dû [tinter]. T'aime, t'aime.*, with `3640g` = `36409` where `g` is typeset for cursive `9=l`) and `#5668` (*[Partons] mardi retraite, {Vivi}, avec {Lager}, sans te voir.*).
