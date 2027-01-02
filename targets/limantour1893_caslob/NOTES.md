# limantour1893_caslob — Forensic Notes (catalogue #12927 + companion Libro1.18)

**Outcome:** `read` — read with a printed code book (ABC, 4th ed.); the shifts were recovered from the cipher alone (**31/37** code tokens = **83.8%** exact ABC 4th ed. 1881 decode across `Libro1.3` and `Libro1.18`, excluding opening shift indicators; **33/39** = **84.6%** including `Edwin` and `Charles`).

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

## Remaining gaps

- `montagne` (2x in `Libro1.3`), `chantage` (1x in `Libro1.3`), `cendre` (2x in `Libro1.18`, 2x in `Libro2.420`) — **no-key-material**: absent from ABC 4th ed. (1881); part of a small fixed private French supplement between Limantour and Cassel.
- `citation` (1x in `Libro1.18`) — **open-codes**: `03104 + 50 = 03154 Clergy` prints `"South coast"`, incompatible with `"Please pay to ___ at disposal [cendre]"` (likely a private payee override or encoding slip).
- Full line-by-line PR packages for sister Caslob entries `#10821` (`Henry = -100`), `#10822` (`Alfred = +90`), and `#11422` (`Charles = +50`) are prepared separately.
