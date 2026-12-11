# `ibarra1560` — Francisco de Ibarra to Cardinal Carlo Borromeo, Milan, 5 April 1560 (`Catalogue #1333`)

**Status:** already solved in the archive (contemporary chancery decipherment located on `ff. 101r–102v` of the same six-folio packet; complete 57-symbol straddling numerical cipher and nomenclator key recovered and verified across all `3,346` adopted Pass-2 tokens)

## 1. Archival Identification and Packet Reconstruction

Catalogue entry `#1333` records Veneranda Biblioteca Ambrosiana, `F 100 inf., n. 49 (ff. 103r–104v)` under the OPAC item description *"Lettera in cifra", sender and recipient N.D., 1560*, noting continuous numerical ciphertext on `f. 103r` with no interlinear or attached decipherment linked to that item notice.

Inspection of the surrounding Ambrosiana `clavisng` image sequence (`files 57088–57099`) establishes that `F 100 inf., n. 49` is a six-folio diplomatic packet (`ff. 100r–105v`), numbered `49` at the upper left of `f. 100r` and closed on its outer address leaf `f. 105v` (inferred from the foliation, fold creases, and packet sequence to form the enclosing bifolium with `f. 100`):

| Folio(s) | `clavisng` file(s) | Physical role in packet `F 100 inf., n. 49` |
|---|---|---|
| `f. 100r` | `57088` | Signed cover letter (`n. 49`, `f. 100`): Italian chancery note dated *Di M[i]l[an]o à cinq[ue] d'aprile 1560* enclosing *"ciò, che sarà quà allegato"*, followed by a ten-line autograph Spanish postscript and signature of **Francisco de Ibarra** (*Fran[cis]co de ybarra*) |
| `f. 100v` | `57089` | Blank verso of `f. 100` |
| `ff. 101r–102v` | `57092–57095` | Contemporary chancery decipherment of `ff. 103r–104r` (`77` manuscript lines across four pages, with contemporary cancellations and interlinear revisions; inferred to have been prepared in Borromeo's Roman secretariat) |
| `ff. 103r–104r` | `57096, 57097, 57099` | Enclosed numerical cipher dispatch (`72` manuscript lines: `34` on `103r`, `31` on `103v`, `7` on `104r`; `3,346` cipher tokens in the adopted Pass-2 transcription) |
| `f. 104v` | `57098` | Blank verso of `f. 104` |
| `f. 105r` | `57091` | Blank recto of outer cover leaf (`f. 105`) |
| `f. 105v` | `57090` | Outer address panel (*All'Ill.mo et R.mo S.r mio S.or oss.mo il S.r Cardinale Borromeo etc.*), paper-guarded red wax seal, and recipient chancery docket (*De Milano / V. Aprile 1560 / Il S.r Fran.co d'Ibarra...*) |

Per Veneranda Biblioteca Ambrosiana copyright terms (watermarked on the `clavisng` JPEGs, as in `targets/biglia1565` and `targets/ambrosiana118`), scan images are not redistributed in the repository; all plain-text transcriptions and `clavisng` file identifiers (`57088–57099`) are provided here for direct verification.

## 2. Contributor Workflow: Initial Pass-1 Analysis and Archival Packet Collation

1. **Stage 1 (Blind Pass-1 transcription and exploratory ciphertext analysis on `ff. 103r–104r`):** In the contributor's workflow before inspecting `clavisng` files `57088–57094`, the `72` cipher lines of `ff. 103r–104r` (`57096, 57097, 57099`) were transcribed into `pass1_blind_transcription.txt` (`5,693` digits / `5,707` raw characters including `7` `:05:` marks, with `337` raw occurrences of digit `3`; `SHA-256: f5e62e935517727202d4126066bde696a9425918bfbc398e9a61778aadfc870a`). Digit-transition statistics indicated that single digit `3` acts as a word/phrase divider, while `2, 4, 6, 8` act both as single-digit vowels (`a, e, i, o`) and as tens digits of two-digit codes. Running conditional 5-gram simulated annealing (`solve_ibarra1560.c`) over a pre-segmented single-letter/`qu` Pass-1 stream against a 21-letter Renaissance Italian corpus (`141,604` letters assembled from repository Italian plaintexts) exposed the high-frequency vowel homophones and the twin-row 3×4 even-ending consonant grid, from which low-frequency twin-row counterparts (`52 = b`, `54 = f`), `08 = z`, and high-frequency function words (`01 = et`, `75 = per`, `85 = che/chi`, `95 = non`) were completed by grid symmetry and lexical context. Because no separate pre-collation key manifest was frozen externally before Stage 2, this chronology is recorded as contributor workflow rather than an audited blind holdout; retrospectively on the audited Pass-2 stream, those `45` alphabetic, separator, and core function-word symbols account for `3,262 / 3,346` tokens (`97.49%`).
2. **Stage 2 (Discovery of `ff. 100r–102v, 105v` and Pass-2 collation):** Surveying the adjacent `clavisng` sequence located the contemporary chancery decipherment (`57092–57095` = `ff. 101r–102v`), Ibarra's signed cover letter (`57088` = `f. 100r`), and the outer address/docket leaf (`57090` = `f. 105v`). Token-by-token collation of `ff. 103r–104r` against `ff. 101r–102v` and 3x scan strips established the five institutional/personal nomenclator codes (`:05:`, `11`, `15`, `41`, `45`), confirmed the remaining seven syllabic/lexical codes (`47 = qua`, `19 = auendo`, `27 = come`, `59 = questo/-a/-i/-e`, `69 = quello/-i`, `77 = essere`, `87 = essendo`), and resolved `9` Pass-1 lines that contained unparseable scan misreads, bringing adopted Pass-2 coverage to `57 / 57` symbols and `3,346 / 3,346` tokens (`100.0%`). Because the complete April 1560 decipherment stands in the same archival packet, `profile.json` classifies the target as `"already solved"` (`method: "key recovered based on adjacent plaintext"`, since the 57-symbol key was reconstructed and applied across all `3,346` tokens rather than transcribing `ff. 101r–102v` alone).

## 3. Cipher Architecture (`key_ibarra1560.tsv`)

Francisco de Ibarra's 1560 cipher is a structured **variable-length straddling homophonic substitution and nomenclator** organized by parity separation between even-ending alphabetic codes and odd-ending lexical/nomenclator codes, with digit `3` reserved exclusively as a separator (counts below refer to the adopted Pass-2 token stream `ff103r_104r_cipher_tokens.txt`):

- **Dedicated single-digit separator (`1` symbol):** `3` (`359` tokens in Pass 2; `337` raw `'3'` characters in Pass 1). Neither row `30–39` nor column `x3` is used anywhere in the table, so `3` never arises inside a two-digit symbol.
- **Vowels (`15` symbols; up to 3 homophones per vowel):**
  - Row `1x` and Row `2x` even columns (`x2, x4, x6, x8`), plus single-digit shorthands formed by dropping the leading `1` or `2`:
    - `a` = `2` (`153`), `12` (`98`), `22` (`94`)
    - `e` = `4` (`181`), `14` (`117`), `24` (`18`)
    - `i` = `6` (`109`), `16` (`174`), `26` (`31`)
    - `o` = `8` (`165`), `18` (`110` under the adopted reading of stained `104r.06`; `109` if that token were `28` or `8`), `28` (`35`)
  - Row `0x` even columns for `u/v`:
    - `u` = `02` (`43`), `04` (`47`), `06` (`10`)
- **Consonants (`25` symbols; twin-row 3×4 grid on rows `4x/5x`, `6x/7x`, `8x/9x` × even columns `x2, x4, x6, x8`, plus `08 = z`):**

| Row pair \ Column | `x2` | `x4` | `x6` | `x8` |
|---|---|---|---|---|
| `4x / 5x` | `42, 52 = b` | `44, 54 = f` | `46, 56 = l` | `48, 58 = p` |
| `6x / 7x` | `62, 72 = c` | `64, 74 = g` | `66, 76 = m` | `68, 78 = r` |
| `8x / 9x` | `82, 92 = d` | `84, 94 = t` | `86, 96 = n` | `88, 98 = s` |
| `0x` | — | — | — | `08 = z` |

  Columns `x2` (`b, c, d`), `x6` (`l, m, n`), and `x8` (`p, r, s`, skipping `q`) follow strict alphabetical order down the three row pairs, while column `x4` places `f, g` in the first two row pairs and `t` in `84, 94`. Silent `h` is omitted throughout (`o comunicato`, `le auese`, `omini`, `i occi`), `q` is written solely via `47 = qua`, `59 = quest-`, and `69 = quell-`, and geminate consonants are usually written single (`tute`, `fato`, `deto`, `efeto`, `dubio`, `sucedera`, alongside doubled `ff` `44 + 54` and `ss` `88 + 98` in `affetionatissimo` on `103v.03`). No two-digit code ever splits its two digits across a manuscript line break, and no nulls occur.
- **Odd-ending syllabic, lexical, and nomenclator codes (`16` attested symbols; columns `x1, x5, x7, x9`):**
  - Syllable (`1`): `47 = qua` (`7`)
  - Function words and stems (`10`): `01 = et` (`39`), `19 = auendo` (`1`), `27 = come` (`6`), `59 = questo` [stem `quest-`] (`16`), `69 = quello` [stem `quell-`] (`10`), `75 = per` (`23`), `77 = essere` (`1`), `85 = che` [also `chi`] (`76`), `87 = essendo` (`1`), `95 = non` (`13`)
  - Persons and titles (`5`): `:05: = Conte Federico` (`7`, written `05` beneath a supralinear two-dot diacritic), `11 = Sua Santita` (`8`, Pope Pius IV), `15 = Duca di Sessa` (`6`, Gonzalo Fernández de Córdoba), `41 = Re Catolico` (`7`, Philip II of Spain), `45 = Vostra Signoria Illustrissima` (`14`, Cardinal Carlo Borromeo). Unattested nomenclator entries that may have stood on Ibarra's physical key sheet (other odd-ending slots such as `21, 25, 29, 49, ...`) do not occur in `ff. 103r–104r`.

Because `2, 4, 6, 8` also initiate two-digit codes (`22–28, 42–48, 62–68, 82–88`), raw continuous digit strings between `3` separators admit multiple mechanical parses until resolved by Italian lexical context (`contribution: "decipherment with ambiguous key"`). Once divided into the intended `3,346` tokens in `ff103r_104r_cipher_tokens.txt`, concatenation reproduces `ff103r_104r_transcription.txt` byte-for-byte across all `72` lines.

## 4. Collation: Ciphertext (`ff. 103r–104r`) vs. Contemporary Decipherment (`ff. 101r–102v`)

Comparing the literal cipher text against the contemporary decipherment (`ff. 101r–102v`) illuminates several scribal revisions in the decipherment and preserves Ibarra's unsmoothed phrasing:

1. **`103r.01–02` vs. `101r.01–02` (`ne dasese conto a {V.S.Ill}`):** The cipher encodes `86 4 92 12 / 88 14 98 24 3 62 8 86 94 18 3 2 45` (*ne dasese conto a Vostra Signoria Illustrissima*). On `f. 101r` line 1, the deciphering clerk wrote `<del: ne desse conto [...]>`, struck that span out, inserted supralinear `^n'auuisasse^` before baseline `à`, and continued `V. S. Ill.ma` at the start of line 2.
2. **`103r.02` vs. `101r.02` (`le auese discorse`):** The cipher reads `92 6 88 62 8 68 98 4` (*discorse*, echoing *al discorso* on `103r.03`), whereas the decipherment reads *disposte*.
3. **`103r.08`, `103v.04`, `103r.30`, `103v.31` (Vernacular and Hispano-Lombard forms):** Ibarra's cipher writes *me a dito* (`103r.08`, `103v.04`), *cosi adonca* (`103r.30`), and `94 68 28 42 22` = *troba* (*si troba puoca uerita*, `103v.31`, *"little truth is found"*, with `b` for `v`, consistent with Spanish *betacismo* or northern Italian orthography), where `102r.19–20` has *si tratta poca uerità*.
4. **`103v.07`, `103v.11`, `103v.23`, `103v.27`, `103v.31` (Deletions in `ff. 101v–102r`):** Five cancellations on `ff. 101v–102r` (`<del: detto>` before *negocio* on `101v.20`, `<del: con buon>` after *incaminarlo* on `101v.24`, `<del: il tutto>` before *i negocij* on `102r.12`, `<del: si hanno>` before *ha da seruire* on `102r.16`, and `<del: sempre>` after *ua* on `102r.20`) remove words absent from the corresponding cipher passages, aligning those local clauses more closely with the cipher's wording.
5. **`104r.05–06` vs. `102v.02` (`il siuero amor`):** At the right margin of `104r.05`, the cipher reads `88 16 04 14 68` + `18` (*siuero*, with `04 = u` where *sincero* requires `nc`). On `f. 102v` line 2, the decipherment visibly reads `il <del: seruire> sincero amore`, corroborating the restoration `si[nc]ero`.
6. **`104r.07` vs. `102v.03` (`al {:05:}`):** After `:05:` (*Conte Federico*), the decipherment adds the explanatory gloss *suo fr[ate]llo* (*al S.r Conte suo fr[ate]llo*).

## 5. Historical Context (Milan and Rome, 5 April 1560)

Elected Pope Pius IV on 25 December 1559, Giovanni Angelo Medici summoned his twenty-one-year-old nephew **Carlo Borromeo** to Rome (creating him cardinal on 31 January 1560) and sought a major feudal establishment in Spanish-ruled Lombardy for Carlo's elder brother **Count Federico Borromeo** (`1535–1562`). Writing from Milan on 5 April 1560 — reporting in his Spanish postscript that **Gonzalo Fernández de Córdoba, 3rd Duke of Sessa** (Governor of Milan, `1558–1560`), planned to depart within two days for Genoa and that Ibarra intended to attend him there — Philip II's Spanish military administrator **Francisco de Ibarra** (*Contador General* / *Comisario General* of the army in Lombardy and Piedmont, later member of the Spanish Council of War) sends Borromeo confidential political intelligence:

- **Andrea Vela** had approached Sessa in Pius IV's name requesting Philip II's grant of the **State (Marquisate) of Novara** to Count Federico Borromeo. Outwardly Sessa possessed both authority and goodwill, yet Ibarra had privately learned that **Sessa's actual opinion opposed granting Novara** to Federico, for reasons Ibarra had imparted to the intermediary **Vignola**.
- Instead, Sessa had proposed to Philip II granting **Vigevano** (with minor additions) **on condition that Count Federico surrender the ancestral Borromeo stronghold of Arona in exchange** (*con conditione pero che il Conte Federico dasese Arona per contracambio*).
- Seeing the Novara negotiation faltering, Ibarra initiated his own discreet efforts at Court, while warning Pius IV and Carlo Borromeo to guard their secrecy with Andrea Vela and self-interested intermediaries, cultivate direct closeness with Philip II, and rely upon men of proven constancy rather than opportunists (*uiuendo con ch[i] uince*).

No prior published edition of this 5 April 1560 packet (`F 100 inf., n. 49, ff. 100r–105v`) was found in repository ledgers, DECODE, or web/bibliographic searches.

## Transcription doubts

- **Pass-1 to Pass-2 scan audit:** Between frozen `pass1_blind_transcription.txt` (`5,693` digits / `5,707` raw characters) and visually audited `ff103r_104r_transcription.txt` (`5,725` digits / `5,739` raw characters), `verify_ibarra1560.py` records `105` linewise character Levenshtein edits across `47 / 72` lines (`98.17%` raw Pass-1 character identity), checked on 3x enlarged left/right scan strips of `57096, 57097, 57099` (principally right-margin curvature, `9` Pass-1 lines with unparseable digit misreads, and `3` vs. `7/9` tail flourishes).
- **`104r.06` left margin (`18 3` before `22 66 8 68 3`):** A dark brown stain at the left edge of `f. 104r` line 6 partially obscures the opening digits before `3 22 66 8 68 3` (*amor*); the loop of `8` followed by `3` is visible under enlargement, completing `88 16 04 14 68 / 18` (*siuer-o*). Whether the stained tens digit before `8` is `1` (`18 = o`, adopted here), `2` (`28 = o`), or absent (`8 = o`), all three decode identically to `o` (shifting only the homophone tally between `18`, `28`, and `8` by `1`).
- **Four preserved 1560 encoder slips:** Four anomalous encodings physically supported on `ff. 103r–104r` are kept verbatim in `ff103r_104r_transcription.txt` and `ff103r_104r_decryption.md` and marked as bracketed restorations in `ff103r_104r_reading.md`: `103r.02` `82 4 88 6 92 78 12 68 26 22` (`desidraria` -> `desid[e]raria`), `103r.32` `16 96 94 14 04 4 86 74 22` (`inteuenga` -> `inte[r]uenga`), `103v.11` `88 16 74 18 68` (`sigor` -> `Sig[n]or`), and `104r.05–06` `88 16 04 14 68 18` (`siuero` -> `si[nc]ero`, corroborated by `<del: seruire> sincero amore` on `102v.02`). Together with `15` bracketed stem inflections (`quest[a/e/i]`, `quell[i]`, `ch[i]`), whole-reading measurement (`research/reading_audit/v10_relabel.py`) counts `858` sure words and all `19` holes (`858 / 877 = 0.978`), while the sentence-level `v2_score.py it` diagnostic reports `hole rate 0.021` (`18` holes in `867` scored words; `69 / 72 = 0.958` explicit-holes clean sentences).
