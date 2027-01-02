# limantour1893_caslob — Forensic Notes (catalogue #12927, #10821, #10822, #11422 and the companion Libro1.18)

**Status:** read, with a printed code book (*The ABC Universal Commercial Electric Telegraphic Code*, 4th ed., 1881); the shifts were recovered from the cipher alone. **55 of 65** code words (84.6%) in five cables: `Libro1.3` 21 of 24, `Libro1.18` 10 of 13, `Libro2.420` 12 of 14, `Libro2.426` 8 of 9, `Libro6.412` 4 of 5. The five opening names, which only give the shift, are not counted.

**Two submissions, one key.** PR #6197 (Feng-Yi (Hamilton) Wang, `agp1p7`) brought the two cables of June 1893 (31 of 37) and PR #6201 (the same contributor) the three later ones (24 of 28), in a folder `limantour1893_caslob_sisters`. They use the same book and the same rule, so the maintainers joined the two folders on 2 January 2027. The first part of these notes is that of #6197; the section "The three sister cables" is that of #6201. The joined-up English in `reading.md` was made by the maintainers from the contributor's key.

## Archival provenance & scan hashes

All five outgoing letterpress copybook scans were accessed from the public CEHM-Carso viewer (`visor.cehm.org.mx`, Fondo CDLIV, *Colección José Y. Limantour*). Zero images or crops are committed.

| Shelfmark | Date | Indicator | Shift | Size (bytes) | SHA-256 |
| --- | --- | --- | ---: | ---: | --- |
| `CDLIV.Copiadores.Ministro-I.1.Libro1.3.0001.jpg` | 27 Jun 1893 | `Edwin` | `-200` | 1,484,848 | `81a176b7297728612a931332466abbc2bb3f47ce0a82b34729a50e71384ec03e` |
| `CDLIV.Copiadores.Ministro-I.1.Libro1.18.0001.jpg` | 28 Jun 1893 | `Charles` | `+50` | 1,306,374 | `7f9ebc7160c6a84d6b04f91b0674cfa45f2824abdc443d495147c759d6dd405a` |
| `CDLIV.Copiadores.Ministro-I.1.Libro2.420.0001.jpg` | 12 Aug 1893 | `Henry` | `-100` | 1,194,035 | `d365bc3101a8e362d49921cbac5c59bdd3ad2a79e08b26b8b1719f19170dca71` |
| `CDLIV.Copiadores.Ministro-I.1.Libro2.426.0001.jpg` | 14 Aug 1893 | `Alfred` | `+90` | 1,191,515 | `4aa0afa9531557a98d29fd02ae8311987b15f4e69565ef1123788389c19c6ff4` |
| `CDLIV.Copiadores.Ministro-I.2.Libro6.412.0001.jpg` | 1 Feb 1894 | `Charles` | `+50` | 1,346,571 | `91efb6675218277b8070c82915e21c7a460078fc0fefb77865abfd81c6d9611f` |

Codebook reference: W. Clauson-Thue, *The ABC Universal Commercial Electric Telegraphic Code*, 4th ed. (third issue), London: Eden Fisher & Co., 1881 (`https://archive.org/details/abcuniversalco00clau`; Archive.org `leafNum = printed_page + 28`, BookReader 0-indexed URL parameter `n = printed_page + 27`). Every decoded entry below was checked visually against the Archive.org page scans (50 numbered entries per page across the main table, `00001..15550`, plus the Sterling price/quantity table on pp. 430–431, `22851..23047`). Note two minor print/OCR details verified on the scans: `15199` (p. 304, leaf 332) is printed single-word **`Wetshod`** (OCR split it as `'Wet shod'`), and `14999` (p. 300, leaf 328) is alphabetically **`Wafting`** (between `Waftage` and `Wafture`) printed with a broken/misset `j`-like glyph (`Wajting`).

## Codebook identification (4th ed. 1881 vs 5th ed. 1901)

Across all 66 cipher-word occurrences gathered from the five Caslob cables:
- **ABC 4th edition (1881, `abcuniversalco00clau`):** **55/66 (83.3%)** exact match (counting `15199 Wetshod`, OCR-split as `'Wet shod'`, and OCR `15160 Wecpingly`).
- **ABC 5th edition (1901, `abcuniversalcom00clau`):** **12/66 (18.2%)** match.

The 1893–1894 Caslob correspondence is unambiguously built on **ABC 4th edition (1881)** with a small private supplement. Note that this is a completely separate codebook from Limantour's Frankfurt cable (`Libro1.187`, catalogue `#11956`, `targets/limantour1893`), which uses an adaptation of Frank Miller (1882).

## Diplomatic transcription & line alignment

Matches `transcription/limantour1893_caslob.txt` exactly:

### `Libro1.3` (27 June 1893)
- Header: `México, Junio 27 de 1,893. / Caslob. / London.`
- Line `01`: `Edwin jabler to Camacho and`
- Line `02`: `reuters amethyst idioticon will timidity also`
- Line `03`: `as suggested by you but government has no-`
- Line `04`: `banquet impose embalm on fervour montagne`
- Line `05`: `and wetshod chantage session next slipshod`
- Line `06`: `am studiying smiler measure would like`
- Line `07`: `leaderless your excelsior annual saffron of`
- Line `08`: `montagne for asia and practical shrinker`
- Line `09`: `them over price sprained plus embalm outskirt`
- Line `10`: `further density sprained and its influence on`
- Line `11`: `settlement pedagogue of our anatomist.`
- Footer: `Pase. / Limantour`

### `Libro1.18` (28 June 1893)
- Header: `México, Junio 28 de 1,893. / Caslob. / London.`
- Line `01`: `Charles accablant cherub second`
- Line `02`: `contexture signed jocose with cendre parotid`
- Line `03`: `citation at disembody cendre primipilar`
- Line `04`: `prigionoto pospongano 312 Lbs. joker next.`
- Footer: `Limantour`

## Line-by-line decoding & visual verification

### `Libro1.3` — indicator `Edwin` = serial shift `-200`
| Line | Token | Src serial | Shift | Dst serial | Dst ABC 4th word | Printed meaning | Leaf / p. |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| 01 | `Edwin` | - | `-200` | - | - | `[SHIFT -200]` indicator | - |
| 01 | `jabler` | `07531` | `-200` | `07331` | `Infulas` | `Full instructions have been given (sent)` | 179->175 (p.147) |
| 02 | `amethyst` | `00868` | `-200` | `00668` | `Alchemist` | `Agent (s).` | 46->42 (p.14) |
| 02 | `idioticon` | `07031` | `-200` | `06831` | `Harpist` | `Here.` | 169->165 (p.137) |
| 02 | `timidity` | `14330` | `-200` | `14130` | `Tatling` | `Telegraph.` | 315->311 (p.283) |
| 04 | `banquet` | `01624` | `-200` | `01424` | `Atheism` | `Authority.` | 61->57 (p.29) |
| 04 | `embalm` | `05331` | `-200` | `05131` | `Durmentes` | `Duty.` | 135->131 (p.103) |
| 04 | `fervour` | `05922` | `-200` | `05722` | `Exposed` | `Export.` | 147->143 (p.115) |
| 04 | `montagne` | - | - | - | - | `[open — not in ABC 4th 1881]` | - |
| 05 | `wetshod` | `15199` | `-200` | `14999` | `Wafting` (`Wajting`) | `Must wait` | 332->328 (p.300) |
| 05 | `chantage` | - | - | - | - | `[open — not in ABC 4th 1881]` | - |
| 05 | `slipshod` | `13164` | `-200` | `12964` | `Sickliness` | `September.` | 292->288 (p.260) |
| 06 | `smiler` | `13202` | `-200` | `13002` | `Silky` | `Serious.` *(probable; cf. plain typo `similar`)* | 293->289 (p.261) |
| 07 | `leaderless` | `07898` | `-200` | `07698` | `Kindliness` | `Know.` | 186->182 (p.154) |
| 07 | `excelsior` | `05653` | `-200` | `05453` | `Engross` | `Estimate(s)` | 142->138 (p.110) |
| 07 | `saffron` | `12221` | `-200` | `12021` | `Rider` | `Requirements.` | 273->269 (p.241) |
| 08 | `montagne` | - | - | - | - | `[open — not in ABC 4th 1881]` | - |
| 08 | `shrinker` | `12940` | `-200` | `12740` | `Sentinel` | `Sell.` | 287->283 (p.255) |
| 09 | `sprained` | `13558` | `-200` | `13358` | `Sonrodarse` | `Silver.` | 300->296 (p.268) |
| 09 | `embalm` | `05331` | `-200` | `05131` | `Durmentes` | `Duty.` | 135->131 (p.103) |
| 09 | `outskirt` | `09853` | `-200` | `09653` | `Optable` | `What is your opinion (about)` | 226->222 (p.194) |
| 10 | `density` | `04397` | `-200` | `04197` | `Decoudre` | `Decline.` | 116->112 (p.84) |
| 10 | `sprained` | `13558` | `-200` | `13358` | `Sonrodarse` | `Silver.` | 300->296 (p.268) |
| 11 | `pedagogue` | `10318` | `-200` | `10118` | `Parade` | `Particulars.` | 235->231 (p.203) |
| 11 | `anatomist` | `00930` | `-200` | `00730` | `Allanite` | `Agreement.` | 47->43 (p.15) |

Note on `session` (line `05`) and `settlement` (line `11`): both are **plain English** in the telegram (`[chantage] session next September`; `settlement [particulars] of our [agreement]`). Applying `-200` to their ABC 4th serials (`12811->12611` "Secure the order(s) offering", `12817->12617` "If you secure the freight") yields incoherent shipping phrases.

### `Libro1.18` — indicator `Charles` = serial shift `+50`
| Line | Token | Src serial | Shift | Dst serial | Dst ABC 4th word | Printed meaning | Leaf / p. |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| 01 | `Charles` | - | `+50` | - | - | `[SHIFT +50]` indicator | - |
| 01 | `accablant` | `00215` | `+50` | `00265` | `Accursed` | `According to` | 33->34 (p.6) |
| 01 | `cherub` | `02961` | `+50` | `03011` | `Chiselling` | `Clause.` | 88->89 (p.61) |
| 02 | `contexture` | `03593` | `+50` | `03643` | `Convoking` | `Contract.` | 100->101 (p.73) |
| 02 | `jocose` | `07609` | `+50` | `07659` | `Jumble` | `20th day of June` | 181->182 (p.154) |
| 02 | `cendre` | - | - | - | - | `[open — not in ABC 4th 1881]` | - |
| 02 | `parotid` | `10180` | `+50` | `10230` | `Pastime` | `Please pay to` | 232->233 (p.205) |
| 03 | `citation` | `03104` | `+50` | `03154` | `Clergy` | `[open anomaly — printed "South coast"]` | 91->92 (p.64) |
| 03 | `disembody` | `04799` | `+50` | `04849` | `Disquiet` | `Disposal.` | 124->125 (p.97) |
| 03 | `cendre` | - | - | - | - | `[open — not in ABC 4th 1881]` | - |
| 03 | `primipilar` | `22968` | `+50` | `23018` | `Pruttelen` | `£100,000` | 459 (p.431) |
| 04 | `prigionoto` | `22966` | `+50` | `23016` | `Provorsus` | `£90,000` | 459 (p.431) |
| 04 | `pospongano` | `22922` | `+50` | `22972` | `Privadero` | `£3,000` | 458->459 (p.431) |
| 04 | `joker` | `07619` | `+50` | `07669` | `Junketing` | `30th day of June` | 181->182 (p.154) |

**Arithmetic confirmation on `Libro1.18`:** Because ABC 4th's Sterling table (p. 431) steps coarsely (`90,000`, `95,000`, `100,000`, `125,000`; `3,000`, `3,250`), Limantour encodes **`£193,312`** additively as `primipilar` (`£100,000`) + `prigionoto` (`£90,000`) + `pospongano` (`£3,000`) + plain `312 Lbs.` (`£312`), strictly descending.

## Corroborating sister cables (out-of-sample replication)

- **`Libro2.420` (12 August 1893, `#10821`) — `Henry` = `-100`:**
  - `adventurer` (`00464->00364 Addendum` = `Action.`), `accrue` (`00258->00158 Absolution` = `Accept.`), `alecost` (`00680->00580 Agistant` = `Advised.`, visually verified on leaf 40), `anthem` (`01048->00948 Anemone` = `It does not appear`), `militated` (`08707->08607 Meeting` = `Matter(s).`), `sunlit` (`13901->13801 Styptique` = `Subject to`), `incursion` (`07244->07144 Implorer` = `Inclined.`), `jaspear` (`07576->07476 Intrigue` = `Interfere.`), `tithable` (`14351->14251 Theistic` = `Think.`), `lacerating` (`07730->07630 Jouvenceau` = `30th day of July`).
  - `cendre` appears twice (`between you and cendre`), confirming it is a **fixed unshifted private supplement word** for a counterparty/bank.
- **`Libro2.426` (14 August 1893, `#10822`) — `Alfred` = `+90`:**
  - `verminates` (`14865->14955 Voiceless` = `View.`, independent double-pluralization matching `#10821`'s `15055 wardens - 100 = 14955 View.`), `paroxysm` (`10181->10271 Patter` = `"Payment in full"`, visually verified on p. 204 where `10180 Parotid` precedes `10181 Paroxysm`), and manuscript `viceregent` (clerk transposition of `14898 Vicegerent` + 90 = `14988 WAIT.`).
- **`Libro6.412` (`México Febrero 1/94`, 1 February 1894, `#11422`) — `Charles` = `+50` (same indicator 7 months later):**
  - `incentive` (`07198->07248 Indecorous` = `"Have private information"`, leaf 173 / p. 145), `swarming` (`13995->14045 Tabbinet` = `Take.`, leaf 309 / p. 281), `escapement` (`05574->05624 Evading` = `Expect.`, leaf 141 / p. 113), `soundable` (`13412->13462 Spearmint` = `Something.`, leaf 298 / p. 270). Decodes cleanly except `[?calomnie]`: *"Have private information from [?calomnie] confirming unlikelihood American government to take initiative; may we expect something from Germany?"*

## Non-circular statistical control (`control.py`)

`control.py` is 100% standalone: it embeds a compressed 15,500-byte raw OCR phrase word-count vector derived directly from Archive.org `abcuniversalco00clau` `djvu.xml` (`15,396/15,500` parsed entries, zero manual headword fixes) and accepts an optional `abc4_exact_page.tsv` path to re-derive the vector live. Without reading `NOTES.md`, `decryption/`, or any financial/target vocabulary, it evaluates **only** the structural fraction of decoded entries landing on 1-word bold dictionary headwords (and mean phrase word count) across every valid serial shift in `00001..15500`:

- `Libro1.3` (`Edwin = -200`, `n=21/21`, `13,638` valid shifts): **17/21** 1-word headwords vs null `1.44 ± 1.26` (**Z = +12.35**, rank **1/13,638**, *p* = `7.332e-05`); mean `1.43` words vs null `4.65 ± 0.52` (**Z = +6.13**, *p* = `7.332e-05`).
- `Libro1.18` (`Charles = +50`, `n=7/8` main-table raw OCR, `14,813` valid shifts; `4849 Disposal.` unparsed in raw `djvu.xml`): **2/7** vs null `0.48 ± 0.67` (Z = `+2.26`, rank `138/14,813`, *p* = `7.979e-02`); mean `2.86` vs null `4.64 ± 0.85` (Z = `+2.11`, *p* = `1.215e-02`). Independently confirmed by the exact Sterling-table sum (`£193,312`) and `Charles = +50` on `Libro6.412`.
- `Libro2.420` (`Henry = -100`, `n=10/10`, `14,496` valid shifts): **6/10** vs null `0.69 ± 0.79` (**Z = +6.70**, rank **1/14,496**, *p* = `6.898e-05`); mean `1.80` words vs null `4.64 ± 0.69` (**Z = +4.09**, *p* = `6.898e-05`).
- `Libro2.426` (`Alfred = +90`, `n=3/3` anchors, `15,201` valid shifts): **2/3** vs null `0.21 ± 0.44` (**Z = +4.08**, rank **5/15,201**, *p* = `1.434e-02`); mean `1.67` vs null `4.64 ± 1.27` (Z = `+2.33`, *p* = `4.868e-03`).
- `Libro6.412` (`Charles = +50`, `n=4/4`, `15,092` valid shifts): **3/4** vs null `0.27 ± 0.51` (**Z = +5.38**, rank **1/15,092**, *p* = `1.325e-03`); mean `1.50` vs null `4.64 ± 1.10` (Z = `+2.86`, *p* = `4.638e-04`).

## Archival corroboration & historical context

On **26 June 1893**, the Government of India closed its mints to the free coinage of silver, precipitating a global collapse in silver prices that acutely threatened Mexico's customs revenues and external debt service. Just 24 hours later (`Libro1.3`, 27 June 1893), Limantour cabled Ernest Cassel (`"Caslob"`) in London stating that the Mexican government lacked authority to impose an export duty on `[montagne]` (almost certainly Mexican silver dollars / bullion) without waiting for Congress's next session in September, and asking Cassel's estimate of Asia's annual demand and the effect of further silver decline on their settlement agreement. The following day (`Libro1.18`, 28 June 1893), Limantour issued payment instructions for **`£193,312`** due 30 June under clause 2 of the contract signed 20 June.

Limantour's subsequent letter to Luis Camacho (`CEHM CDLIV.Copiadores.Ministro-I.1.Libro1.259`, 10 July 1893) independently corroborates the negotiations and channel, referring to *"las negociaciones seguidas con el Sr. Cassel"* (p. 1), *"quedando sólo pendientes algunos pequeños detalles que no podían tratarse por esa vía"* (p. 5), and *"La llegada de Noetzlin y del representante de la casa Bleichroeder"* (p. 6).

## The three sister cables (from PR #6201, its notes unchanged apart from heading levels)

### Prior-art & collision audit (live 2027-01-02)

Checked live `https://raw.githubusercontent.com/dbourdeau/cyphersolver/main/catalogue.json` (7,936 entries) and GitHub PR/Issue searches on `dbourdeau/cyphersolver`:
- `#10821` (`CDLIV.Copiadores.Ministro-I.1.Libro2.420`, record 248629): `outcome = null`, `cls = B`, `S = 3`. No competing PR/issue claim.
- `#10822` (`CDLIV.Copiadores.Ministro-I.1.Libro2.426`, record 248636): `outcome = null`, `cls = B`, `S = 3`. No competing PR/issue claim.
- `#11422` (`CDLIV.Copiadores.Ministro-I.2.Libro6.412`, record 250139): `outcome = null`, `cls = B`, `S = 3`. No competing PR/issue claim. (Issue `#2976` covers only the Spanish Núñez 1899 cables `#10820`, `#10823–#10825`; `#10823` is `Libro2.427`.)
- **Related PR disclosure:** Open sister PR **`#6197`** (`targets/limantour1893_caslob`, claiming only `#12927` `Libro1.3` + companion `Libro1.18`) cross-references these three cables as corroboration, and merged PR **`#5788`** (`targets/limantour1893`, cat. `#11956`, Frankfurt cable) mentions `caslob`. Neither claims `#10821`, `#10822`, or `#11422`.
- **Uncatalogued 1894 Caslob openings (`Edgar` check):** Live `catalogue.json` has no *separate* catalogued `Edgar` row, but `#11422`'s `vetting.searches[0].query` quotes three uncatalogued 1894 Caslob openings verbatim: `"\"Caslob\" London 1894 Limantour with \"Charles incentive\", \"Edwin stamp proven\", \"Edgar inspecteur\", \"Alfred what eruginous\""`. Two already match our verified shifts:
  - `"Alfred what eruginous"` (`Alfred = +90`): `05568 Eruginous` + 90 = `05658 Excise` (`"Is (are) expected"`) → `"what is (are) expected"`.
  - `"Edwin stamp proven"` (`Edwin = -200`): `11027 Proven` - 200 = `10827 Prepondtr` (`"Proceeds."`) → `"[stamp] proceeds."` (`stamp` is absent from `abc4_exact_page.tsv`).
  - `"Edgar inspecteur"`: a 5th Christian-name indicator (`Edgar`); `inspecteur` is absent from `abc4_exact_page.tsv` and `abc4_djvu.txt` (unparsed OCR, private supplement, or another edition).

### Archival provenance & scan hashes

All three outgoing letterpress copybook scans come from the public CEHM-Carso viewer (`visor.cehm.org.mx`, Fondo CDLIV, *Colección José Y. Limantour*). Zero images or crops are included in this package.

| Cat. | Shelfmark | Scan Date | Indicator | Shift | Size (bytes) | SHA-256 |
| --- | --- | --- | --- | ---: | ---: | --- |
| `#10821` | `CDLIV.Copiadores.Ministro-I.1.Libro2.420.0001.jpg` | 12 Aug 1893 | `Henry` | `-100` | 1,194,035 | `d365bc3101a8e362d49921cbac5c59bdd3ad2a79e08b26b8b1719f19170dca71` |
| `#10822` | `CDLIV.Copiadores.Ministro-I.1.Libro2.426.0001.jpg` | 14 Aug 1893 | `Alfred` | `+90` | 1,191,515 | `4aa0afa9531557a98d29fd02ae8311987b15f4e69565ef1123788389c19c6ff4` |
| `#11422` | `CDLIV.Copiadores.Ministro-I.2.Libro6.412.0001.jpg` | 1 Feb 1894 | `Charles` | `+50` | 1,346,571 | `91efb6675218277b8070c82915e21c7a460078fc0fefb77865abfd81c6d9611f` |

Codebook: W. Clauson-Thue, *The ABC Universal Commercial Electric Telegraphic Code*, 4th ed. (third issue), London: Eden Fisher & Co., 1881 (`https://archive.org/details/abcuniversalco00clau`; `leafNum = printed_page + 28`, BookReader 0-indexed `n = printed_page + 27`, 50 entries per page).

### Paleographic notes & date correction

- **`Libro2.420` (`#10821`):** Crisp handwriting. Line 02 writes `á` (Spanish clerk acute accent on English `a`); line 05 ends `were I—` with a dash; line 07 writes `governments` without apostrophe (`government's`). Line 08 writes `noetz` (short telegraphic form for Édouard Noetzlin, corroborated by Limantour's 10 July 1893 letter to Camacho in `Libro1.259` mentioning *"La llegada de Noetzlin"*).
- **`Libro2.426` (`#10822`):** Crisp handwriting. Line 02 writes `viceregent` (clerk transposition of `14898 Vicegerent`) and capitalized `Constants` (no apostrophe, parallel to `governments` in `Libro2.420`). Line 04 writes `sixes` (plain English London market slang for Mexico's 6% external gold bonds) and `initiative` (plain English, same word as `Libro6.412`).
- **`Libro6.412` (`#11422`):** Fainter letterpress copy. Zoomed high-contrast inspection of the upper-right header confirms **`México Febrero 1/94`** (**1 February 1894** — sharp hooked serif `1` followed by `/` and `94`), correcting `catalogue.json`'s `"February 1894, about the 4th"`. Line 04 begins with a very faint `we` at the left margin (`may / we escapement soundable from Germany`).

### Complete visually verified ABC 4th ed. (1881) mapping

Every single source and destination entry below was verified directly on the Archive.org page scan (`abcuniversalco00clau`).

**OCR verification notes caught directly on the Archive.org page scans:**
1. **`00464 Adventurer`** (p. 10, leaf 38): raw Archive.org OCR (`abc4_exact_page.tsv`) already assigns `00464 Adventurer` (`00465` is `Adverb`), yielding **`00464 - 100 = 00364 Addendum = Action.`** (p. 8, leaf 36; confirmed visually on both leaves).
2. **`00948 Anemone`** (p. 19, leaf 47): raw `abc4_exact_page.tsv` shifted `Anemone` `+1` to **`00949`** (placing `Anemometer = "It cannot appear"` at `00948`). True printed target is **`01048 - 100 = 00948 Anemone = "It does not appear"`**.
3. **`10181 Paroxysm`** (p. 204, leaf 232): raw `abc4_exact_page.tsv` shifted `Paroxysm` `-1` to `10180` (`10180` is actually `Parotid`). True printed target is **`10181 + 90 = 10271 Patter = "Payment in full"`** (p. 206, leaf 234).
4. Also confirmed on p. 304 (leaf 332): **`15160 Weepingly`** is printed cleanly (OCR misread `Wecpingly`).

#### `Libro2.420` (`#10821`, 12 Aug 1893, `Henry` = `-100`)

| Line | Token | Src | Dst | Printed Entry | Pages (leaf) |
| --- | --- | --- | --- | --- | --- |
| 01 | `Henry` | - | - | `[SHIFT -100]` | - |
| 01 | `adventurer` | `00464 Adventurer` | `00364 Addendum` | `Action.` | p.10->p.8 (38->36) |
| 01 | `cendre` | - | - | `[open private supplement]` | - |
| 02 | `anthem` | `01048 Anthem` | `00948 Anemone` | `It does not appear` | p.21->p.19 (49->47) |
| 02 | `tithable` | `14351 Tithable` | `14251 Theistic` | `Think.` | p.288->p.286 (316->314) |
| 03 | `militated` | `08707 Militated` | `08607 Meeting` | `Matter(s).—(See Affairs)` | p.175->p.173 (203->201) |
| 03 | `sunlit` | `13901 Sunlit` | `13801 Styptique` | `Subject to` | p.279->p.277 (307->305) |
| 03 | `wardens` | `15055 Warden` (+`-s`) | `14955 Voiceless` | `View.` | p.302->p.300 (330->328) |
| 04 | `incursion` | `07244 Incursion` | `07144 Implorer` | `Inclined.` | p.145->p.143 (173->171) |
| 05 | `jaspear` | `07576 Jaspear` | `07476 Intrigue` | `Interfere.` | p.152->p.150 (180->178) |
| 05 | `cendre` | - | - | `[open private supplement]` | - |
| 06 | `alecost` | `00680 Alecost` | `00580 Agistant` | `Advised.` | p.14->p.12 (42->40) |
| 07 | `accrue` | `00258 Accrue` | `00158 Absolution` | `Accept.` | p.6->p.4 (34->32) |
| 07 | `wardens` | `15055 Warden` (+`-s`) | `14955 Voiceless` | `View.` | p.302->p.300 (330->328) |
| 08 | `lacerating` | `07730 Lacerating` | `07630 Jouvenceau` | `30th day of July` | p.155->p.153 (183->181) |

#### `Libro2.426` (`#10822`, 14 Aug 1893, `Alfred` = `+90`)

| Line | Token | Src | Dst | Printed Entry | Pages (leaf) |
| --- | --- | --- | --- | --- | --- |
| 01 | `Alfred` | - | - | `[SHIFT +90]` | - |
| 01 | `swingingly` | `14016 Swingingly` | `14106 Tapestried` | `Your telegram to hand` | p.281->p.283 (309->311) |
| 02 | `viceregent` | `14898 Vicegerent` (tr.) | `14988 WABBLE` | `WAIT.` | p.298->p.300 (326->328) |
| 02 | `Constants` | - | - | `[open name / handle]` | - |
| 02 | `verminates` | `14865 Verminate` (+`-s`) | `14955 Voiceless` | `View.` | p.298->p.300 (326->328) |
| 03 | `offset` | `09517 Offset` | `09607 Opacity` | `Only.` | p.191->p.193 (219->221) |
| 04 | `lurid` | `08275 Lurid` | `08365 Majoration` | `Make.` | p.166->p.168 (194->196) |
| 04 | `aloud` | `00781 Aloud` | `00871 Amid` | `Announce.` | p.16->p.18 (44->46) |
| 04 | `paroxysm` | `10181 Paroxysm` | `10271 Patter` | `Payment in full` | p.204->p.206 (232->234) |
| 05 | `weepingly` | `15160 Weepingly` | `15250 Whitebait` | `Will.` | p.304->p.305 (332->333) |

#### `Libro6.412` (`#11422`, 1 Feb 1894, `Charles` = `+50`)

| Line | Token | Src | Dst | Printed Entry | Pages (leaf) |
| --- | --- | --- | --- | --- | --- |
| 01 | `Charles` | - | - | `[SHIFT +50]` | - |
| 01 | `incentive` | `07198 Incentive` | `07248 Indecorous` | `Have private information` | p.144->p.145 (172->173) |
| 01 | `calomnie` | - | - | `[open private supplement]` | - |
| 03 | `swarming` | `13995 Swarming` | `14045 Tabbinet` | `Take.` | p.280->p.281 (308->309) |
| 04 | `escapement` | `05574 Escapement` | `05624 Evading` | `Expect.` | p.112->p.113 (140->141) |
| 04 | `soundable` | `13412 Soundable` | `13462 Spearmint` | `Something.` | p.269->p.270 (297->298) |

### Plain-English checks

Checked every plain English word present in ABC 4th ed. (1881):
- `breach` (`L2.420`, line 02): `02158 Breach - 100 = 02058 Bonify` (`"What is the rate of brokerage"`) — incoherent; plain English `"a breach"`.
- `solicited` (`L2.426`, line 03): `13310 Solicited + 90 = 13400 Sottish` (`"Have sold cost, freight, and insurance"`) — incoherent; plain English `"am strongly solicited on all sides"`.
- `initiative` (`L2.426`, line 04; `L6.412`, line 03): `07356 Initiative + 90 = 07446 Interline` (`"That is my (our) intention"`) and `+ 50 = 07406 Inspect` (`"At what rate can you insure against fire"`) — incoherent; plain English `"initiative"` in both cables.
- `sixes` (`L2.426`, line 04): absent from ABC 4th ed. (1881); standard London Stock Exchange slang for Mexico's 6% external gold bonds (1888, 1890, and 1893 issues).
- `diverse`, `friendly`, `probabilities`, `constant`, `governments`, `transmitted`, `warn`, `strongly`, `sides`, `confer`, `confirming`, `unlikelihood`, `american`, `government`, `Germany`: plain English (absent as ABC 4th headwords/codewords). **Sensitivity note:** lowercase `constant` (`L2.420` line 07, `"probabilities constant [accept]"`) is conservatively read as plain English, though `L2.420`'s clerk also wrote `noetz` lowercase while `L2.426` capitalized `Camacho` and `Constants`; if `constant` is the same proper name/handle as `Constants`, `L2.420` becomes `12/15 (80.0%, 3 holes)` and the combined total `24/29 (82.8%)`.

### Non-circular statistical control (`control.py`)

`control.py` is 100% standalone: it embeds the raw 15,500-byte phrase word-count vector generated directly from Archive.org `abcuniversalco00clau` OCR (`15,396/15,500` parsed, **zero** `OCR_HEADWORD_FIXES`, **zero** target vocabulary, **zero** hardcoded paths, **zero** reads of `NOTES.md`/`decryption/`). On the blind 1-word bold headword count metric, **all three sister cables rank #1 among all valid shifts**:

- **`Libro2.420` (`#10821`, `Henry = -100`, `n=11`, `14,395` valid shifts):** **7/11** raw OCR (8/11 on print; `00580 Agistant = Advised.` OCR-merged into 3 tokens) vs null `0.75 ± 0.83` (**Z = +7.51**, rank **1/14,395**, *p* = `6.947e-05`); mean `1.73` words vs null `4.64 ± 0.66` (**Z = +4.41**, *p* = `6.947e-05`).
- **`Libro2.426` (`#10822`, `Alfred = +90`, `n=8`, `14,696` valid shifts):** **6/8** vs null `0.55 ± 0.72` (**Z = +7.58**, rank **1/14,696**, *p* = `6.805e-05`); mean `1.62` words vs null `4.64 ± 0.79` (**Z = +3.82**, *p* = `6.805e-05`).
- **`Libro6.412` (`#11422`, `Charles = +50`, `n=4`, `15,092` valid shifts):** **3/4** vs null `0.27 ± 0.51` (**Z = +5.38**, rank **1/15,092**, *p* = `1.325e-03`); mean `1.50` words vs null `4.64 ± 1.10` (**Z = +2.86**, *p* = `4.638e-04`).

### Remaining open gaps

- `cendre` (2x, `Libro2.420`, also 2x in `Libro1.18`) — **no-key-material**: fixed private French supplement word for a counterparty/firm.
- `Constants` (1x, `Libro2.426`) — **no-key-material**: unverified capitalized possessive (`"Constant's views"`), proper name/telegraphic handle or private supplement word (cf. lowercase `constant` in `Libro2.420`).
- `calomnie` (1x, `Libro6.412`) — **no-key-material**: private French supplement word for an information source/name.

### Decoded readings of the three sister cables

### `#10821` — `Libro2.420` (12 August 1893, `Henry` = `-100`)
> **[Action.]** **[cendre: open]** **[It does not appear]** to me a breach at most **[Think.]** **[Matter(s).]** may be **[Subject to]** diverse **[View.]** notwithstanding would be **[Inclined.]** friendly **[Interfere.]** between you and **[cendre: open]** were I— previously **[Advised.]** about probabilities constant **[Accept.]** government's **[View.]** transmitted by Noetz[lin] **[30th day of July]**.

*(Independent confirmation: `wardens` = pluralized `15055 Warden` -> `14955 Voiceless = View.` occurs twice; `cendre` appears twice unchanged under both `Charles = +50` and `Henry = -100`, confirming a fixed private supplement name/firm.)*

### `#10822` — `Libro2.426` (14 August 1893, `Alfred` = `+90`)
> **[Your telegram to hand]** and will **[WAIT.]** **[Constants: open]** **[View.]** warn you **[Only.]** am strongly solicited on all sides **[Make.]** **[Announce.]** **[Payment in full]** sixes initiative Camacho **[Will.]** confer with you.

*(Clerk transposition `viceregent` = `14898 Vicegerent` + 90 = `14988 WABBLE = WAIT.`; pluralized `verminates` = `14865 Verminate` + 90 = `14955 Voiceless = View.`, sharing the exact destination serial `14955` with `#10821`'s `wardens`. `sixes` is plain English financial slang for Mexico's 6% external gold bonds; `initiative` is plain English.)*

### `#11422` — `Libro6.412` (1 February 1894, `Charles` = `+50`)
> **[Have private information]** from **[calomnie: open]** confirming unlikelihood American government to **[Take.]** initiative may we **[Expect.]** **[Something.]** from Germany

*(Same indicator `Charles = +50` as `Libro1.18` of 28 June 1893; `initiative` is plain English.)*

## Remaining gaps

- `cendre` (4 times: twice in `Libro1.18`, twice in `Libro2.420`), `montagne` (twice) and `chantage` (once) in `Libro1.3`, `calomnie` (once) in `Libro6.412` — blocker **no-key-material**: French words that are not in the ABC Code, 4th ed.; a small private supplement between Limantour and Cassel.
- `Constants` (once, `Libro2.426`) — blocker **no-key-material**: a name or a word of the private supplement. `constant` in `Libro2.420` may be the same name; it is taken as plain English here. If it is a code word, `Libro2.420` is 12 of 15 and the whole 55 of 66 (83.3%), still read.
- `citation` (once, `Libro1.18`) — blocker **open-codes**: `03104 + 50 = 03154 Clergy` prints "South coast", which does not fit the place of a payee.

## Escalation

- Siblings: five cables to Caslob read together; other openings of 1894 quoted in the vetting note of catalogue 11422 (`Alfred what eruginous`, `Edwin stamp proven`, `Edgar inspecteur`) are not transcribed here. They could show `cendre`, `montagne` and `calomnie` in other places.
- Clear pages: Limantour's letter to Camacho of 10 July 1893 (`Libro1.259`) names the negotiations with Cassel, not the private words.
- Known keys: the 5th edition of the ABC Code (1901) fits 12 of 66 words, the 4th 55 of 66. The Frankfurt cable of `targets/limantour1893` is in another book.
- Print: no edition of these cables was found by the contributor.
- Key rebuild and retry: the private words have no number in the book, so no shift can open them.

## Transcription doubts

The image was seen by the contributor only; "image" below means his look at it. Which places he compared a second time is not stated. The maintainers compared no scan (CEHM is not fetched, by rule), so the new date of `Libro6.412` is the contributor's alone.

- `smiler` in `Libro1.3` line 06 - read: *smiler*, "Serious"; checked: image (contributor), decode; it may be a slip for the plain word *similar*. Without it the cable is 20 of 24 and the whole 54 of 65, still read.
- `viceregent` in `Libro2.426` line 02 - read: *viceregent*, taken as `Vicegerent`, "WAIT"; checked: image (contributor), decode; the clerk's spelling.
- `Constants` in `Libro2.426` line 02 and `constant` in `Libro2.420` line 07 - read: one with a capital, left open, one without, taken as plain English; checked: image (contributor), decode; they may be the same name.
- `we` at the start of line 04 of `Libro6.412` - read: *we*; checked: image (contributor, enlarged), decode; very faint.
- the date of `Libro6.412` - read: `Febrero 1/94`; checked: image (contributor, enlarged), decode (not in cipher); the catalogue had "about the 4th".
