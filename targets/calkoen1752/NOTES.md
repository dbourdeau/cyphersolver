# calkoen1752: Cornelis Calkoen, Dutch minister in Dresden, 9 August 1752, read with his 1749 code book

Status: already solved (78 of 86 cipher words, 0.907, 8 holes, exact from the surviving 1749 code book; 6 spelled words under missing table 284 plus 2 whole-word 1752 encipherer slips confirmed by the contemporary clear copy). **This letter was already deciphered at the time:** the office of the griffier of the States General filed a fair decipherment beside the signed cipher original (`Nationaal Archief, The Hague, 1.10.29 inv. 4151`, scans `0005 right–0006 left`). No earlier modern reading, key transcription, or published edition was found in this repository, DECODE, Cryptiana, or web searches.

[reading](1752aug09_reading.md) · [English translation](1752aug09_translation.md) · [contemporary clear copy](1752aug09_clear_copy.txt) · [transcription](1752aug09_transcription.txt) · [mechanical decryption](1752aug09_decryption.txt) · [key](key.tsv) · [slips](slips.tsv)

> Sir Charles Hanbury Williams made known to the King last Sunday in a private audience, by order of his Court, that the Imperial Court having been unable to be prevailed upon to contribute on its side that which was necessary for the election of a King of the Romans, although the King his Master had applied all the most vigorous efforts thereto, His Majesty of Great Britain had resolved for the present to let that affair run its course, and had sent orders to Lord Hyndford to return again.

## Result

Cornelis Calkoen, minister of the Dutch Republic to Poland and Saxony at Dresden, enciphered the opening paragraph of his signed dispatch of 9 August 1752 to Griffier Hendrik Fagel using the code book compiled for his mission in 1749: **Nationaal Archief, The Hague, 1.10.29 (Fagel papers), [inv. 1243](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/1243)** (*"Cijffer Voor den Heer Calckoen gaende als Minister van den Staet na Dresden 1749"*).

| metric | count | share |
|---|---:|---:|
| Cipher words exact from `inv. 1243` (`count.py`) | **78 / 86** | **0.907** |
| Word/name code tokens exact from `inv. 1243` | **60 / 62** | **0.968** |
| Cipher code units exact from `inv. 1243` (62 word/name + 6 letter runs) | **60 / 68** | **0.882** |
| Holes (6 spelled words on missing loose letter-table sheet `284` + 2 whole-word 1752 encipherer slips) | **8** | **0.093** |

The dispatch falls short of 95% for one clear, outside archival reason: all 23 scans of `inv. 1243` were inspected on disk (`0001` marbled front cover, `0002` blank inside front cover and blank folded flyleaf partially overlaying opening 1 `392–438`, `0003–0004` duplicate photographs of opening 1 `Accès 300–438`, `0005–0019` remaining alphabetical word and geographical-name tables, `0020–0022` blank leaves, `0023` marbled back cover). Its separate loose letter-table sheet—selected by the switch code `284` on line 1—does not survive in `inv. 1243`, leaving six short spelled words (`audientie`, `bekent`, `was`, `kragtige`, `was`, `lopen`, 31 letter-table tokens / 30 distinct numbers in all) open under the codebook alone. Every single word and name code in the letter is accounted for by `inv. 1243`.

## How the cipher works

`1.10.29 inv. 1243` is a one-part alphabetical Dutch diplomatic nomenclator of 1–3 digit numbers arranged in four diacritic series, plus a separate (missing) homophonic letter table for unmarked numbers `1–240`:

| series | written here | range in `inv. 1243` | contents |
|---|---|---|---|
| no mark | `307` | `300`–`999` (scans `0003`–`0006`; `0003` and `0004` duplicate opening 1 `Accès 300–438`, partly overlaid by the blank flyleaf on `0002`) | Dutch words and phrases, `A` to `G` (*Accès* to *geweest is*) |
| grave accent above | `g96` | `g1`–`g999` (scans `0006`–`0011`) | Dutch words and phrases, `G` to `R` (*geweest zijn* to *remplacement*) |
| circumflex above | `c559` | `c1`–`c999` (scans `0011`–`0014`) | Dutch words and phrases, `R` to `Z` (*gerencontreert* to *1760*), days, months, years |
| small ring above | `o134` | `o1`–`o863` (scans `0014`–`0019`) | numerals (`o1`–`o64`), then countries, courts, sovereigns, diplomats, and cities alphabetically from *Barbarijen* to *Tartarijen* |
| unmarked `< 300` | `284`, `6,51,...` | not bound in `inv. 1243` | table-switch sign (`284`) followed by comma-separated letter/syllable numbers (`1–240`) |

Clear grammatical endings are written directly after a word code (`g761+e` = *particulier-e*, `g87+de` = *hebben-de*, `g404+er` = *meest-er*, `c355+e` = *van zijn-e*, `c879+de` = *zij-de*). Short clear phrases (*de verkiesing van een Rooms Koning*, *gewend*) are interspersed between cipher runs.

### Worked line (`4151-0006R.01`, code by code)

```text
cipher:   o561                       g96   c559 g350  c948   g199   g761+e       284       6,51,13,11,33,7,26,8
inv.1243: de Ridder Hambury Williams heeft voor leeden Zondag in een particulier+e {switch}  [audientie]
clear:    De Ridder Williams         heeft voorlede    Zondag in een particuliere            audientie
```

Here `o561` (*de Ridder Hamburij Williams*, scan `0018`, under *Pruijssen* where Williams had previously served) supplies the full name that the clerk shortened to *De Ridder Williams*; `c559` (*voor*, scan `0013`) + `g350` (*leeden*, scan `0008`) forms *voorleeden* (*voorlede*); `g761` (*particulier*, scan `0010`) takes the clear suffix `-e`; and `284` switches to the missing letter table for the eight comma-separated numbers spelling *audientie*.

## What was happening

In August 1752 Britain, Hanover, and the Dutch Republic were trying to secure the peacetime election of Maria Theresa's eldest son, Archduke Joseph (later Emperor Joseph II), as King of the Romans (*Roomsch Koning*) to guarantee the Habsburg imperial succession without another European war. George II and his envoy in Dresden, Sir Charles Hanbury Williams, had negotiated a subsidy treaty with Saxony (concluded September 1751) to secure Augustus III's electoral vote, while Lord Hyndford (John Carmichael, 3rd Earl of Hyndford) was sent on a special mission to Vienna in 1752 to persuade Empress Maria Theresa to grant territorial/financial concessions to the Elector Palatine and other German princes.

Calkoen's cipher dispatch of 9 August 1752 reports the collapse of that 1752 initiative: because the Imperial Court in Vienna refused to contribute its share toward the election, George II instructed Williams to inform Augustus III in a private audience on Sunday 6 August that Britain was letting the matter rest for the present and recalling Lord Hyndford from Vienna. In the clear continuation of the same letter (`0007L–0007R`), Calkoen adds that Saxon First Minister Count Heinrich von Brühl promised a plan that week for settling the Saxon *Steuer* debt (of keen interest to Dutch creditors), that the Russian diplomat Count Mikhail Bestuzhev was expected from Vienna, and that Dresden had just sent four wagons of Meissen porcelain and eighteen Saxon miners to the King of Naples (Charles of Bourbon, husband of Augustus III's daughter Maria Amalia).

Historical context verified against the dispatch itself (`1.10.29 inv. 4151`, scans `0005R–0007R`) and standard Diplomatic/Eighteenth-Century history (Williams's 1751–1752 Dresden mission and Hyndford's 1752 Vienna mission over the King of the Romans election).

## Source

- **Cipher original and clear continuation:** Nationaal Archief, The Hague, `1.10.29` (Archief van de familie Fagel), [inv. 4151](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/4151), scan `0006` right (8 lines of cipher, signed original) and scan `0007` left–right (clear continuation, dated *"Dresden den 9 Augustus 1752"*, signed *"Calckoen"*).
- **Contemporary office decipherment:** Same folder, `1.10.29 inv. 4151`, scans `0005` right and `0006` left (*"Dat. 9 Augustus 1752. Missive van den Heer Calckoen"*).
- **Code book:** Nationaal Archief, The Hague, `1.10.29`, [inv. 1243](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/1243), 23 scans (`0001` marbled front cover, `0002` blank inside front cover and blank folded flyleaf partially overlaying opening 1 `392–438`, `0003–0004` duplicate photographs of opening 1 `Accès 300–438`, `0005–0019` remaining word and name tables, `0020–0022` blank leaves, `0023` marbled back cover; all 23 scans inspected on disk, with no loose letter-table sheet `284`). `key.tsv` transcribes the 57 codebook entries used in this dispatch (including `c739` *weder*, the intended entry behind slip `c730`), with exact scan numbers and verbatim codebook spellings.
- All scans are open on `nationaalarchief.nl`; no images are committed in this folder.

## Who read it before

- **The office of the griffier of the States General (August 1752):** deciphered the letter in full on `1.10.29 inv. 4151`, scans `0005 right–0006 left` (`1752aug09_clear_copy.txt`).
- **Modern literature, DECODE, Cryptiana, and this repository:** no earlier reading found. Searches of `dbourdeau/cyphersolver` (targets, research notes, and open/closed pull requests), DECODE, and Cryptiana found no use of `1.10.29 inv. 1243` or `inv. 4151`. Other digitized Calkoen folders in `1.10.29` (1744–1757) were checked; no other letter in this code was found there.

## Slips and codebook variants

Two genuine 1752 encipherer slips (`slips.tsv`) were confirmed on native 2600 px image crops and against `inv. 1243`:

1. **`4151-0006R.02`, token 2 (`721`):** Calkoen wrote unmarked `721` (*devoir*, scan `0006`) without its grave accent; `g721` (*ordre*, scan `0010`) was intended, as confirmed both by the contemporary clear copy (*op ordre van zijn Hof*) and by Calkoen's own correctly accented `g721` on line 8 (*ordre hadde gezonden*).
2. **`4151-0006R.08`, token 9 (`c730`):** Calkoen wrote a clean closed `0` with no descender tail (`c730` = *gewaegt*, scan `0013`) where `c739` (*weder*, scan `0013`) was intended, confirmed by the clear copy (*van weder te rug te komen*).

Both slip words are confirmed by the contemporary clear copy of the same dispatch, and both remain bracketed (`[ordre]`, `[weder]`) in `1752aug09_reading.md` and counted as holes under README Conventions (whole-word code groups do not qualify under the one-digit-slip rule, and `721` for `g721` is a missing grave accent rather than a wrong digit). Counting all 8 bracketed holes (6 open letter-table words + 2 whole-word slips) gives **78 of 86 (0.907)**, and `docs/_replay.py` marks both slip differences cleanly (`marked: 2`, `0` unmarked differences).

Minor morphological variants between the codebook's literal output and the clerk's clear copy (all preserved literally inside `⟦...⟧` in `1752aug09_reading.md` and counted as exact): `o561` *de Ridder Hamburij Williams* (clerk: *De Ridder Williams*), `c559 g350` *voor leeden* (clerk: *voorlede*), `309` *aen de* (clerk: *aen den*), `656 928` *dat geen* (clerk: *datgeene*), `g136 c762` *hoe wel* (clerk: *hoewel*), `c848` *Zake* (clerk: *zaek*), `307 o315` *aen de Lord Hijndfort* (clerk: *aen den Lord Hyndford*).

## What was checked

- **Two separate blind AI transcriptions:** Pass A and a second blind AI pass (given only the cipher crop, with no key or clear copy) agreed on 100% of all 94 code tokens (62 word/name codes, 1 table-switch `284`, 31 letter-table numbers) plus all clear text. The one initial shape doubt (`{o361|o561}` on L01) was settled on native 2600 px crops as `o561` (matching the flat top roof of every `5` in this hand and confirmed by `inv. 1243` scan `0018`: *de Ridder Hamburij Williams*).
- **Codebook verification:** Every entry in `key.tsv` was transcribed directly from 2400 px scans of `1.10.29 inv. 1243`, with zoomed native crops confirming `g324` (*laten*), `g350` (*leeden*), `g378` (*gemaekt*), `g404` (*meest*), `g761` (*particulier*), `g784` (*gepermoveert*), `c25` (*geresolveert*), `c202/c203/c209` (*te*, *te*, *te rug*), `c559` (*voor*), `c730` (*gewaegt*), `c739` (*weder*), `c762` (*wel*), `c821` (*worden*), `c848` (*Zake*), `c875` (*gezonden*), `c879` (*zij*), and `c881` (*zijn*).
- **Scripts and checks:**
  - `python3 decode.py --check` reproduces `1752aug09_decryption.txt` verbatim.
  - `python3 count.py --check` confirms 78/86 cipher words (0.907, 8 bracketed holes: 6 open letter-table words + 2 whole-word 1752 encipherer slips confirmed by the contemporary clear copy); 60/62 (0.968) word-code tokens exact; 94 total code tokens and 87 distinct symbols (31 open distinct codes / 32 open code tokens).
  - `python3 control.py` (500 seeded trials, seed `17520809`):
    - Within-series value-shuffle ordered LCS against the 1752 clear copy: real **67/80 (0.838)** vs null **20.62 ± 2.97** (max 30), `z = +15.61`, `0/500 >= real` (`p < 0.0020`).
    - Within-series alphabetical concordance across `plain` + `grave` + `circumflex`: real **412/425 (0.9694)** vs null **0.5021 ± 0.0515** (max 0.6541), `z = +9.07`, `0/500 >= real` (`p < 0.0020`).
  - `docs/_replay.py calkoen1752 --check` passes with **0 unmarked differences** (`78/80 = 97.5%` exact, `2` marked slips, `6` open letter runs).
- No human has checked the images, transcriptions, or counts.

## Remaining gaps

- **Six spelled words (`audientie`, `bekent`, `was`, `kragtige`, `was`, `lopen`; 31 letter-table numbers under table switch `284`)** — blocker: no-key-material; all 23 scans of `1.10.29 inv. 1243` (`0001` marbled front cover, `0002` blank inside front cover and blank folded flyleaf partially overlaying opening 1 `392–438`, `0003–0004` duplicate opening 1 `Accès 300–438`, `0005–0019` remaining word and name tables, `0020–0022` blank leaves, `0023` marbled back cover) were inspected on disk and contain no loose letter-table sheet `284`. Locating Calkoen's retained copy of the 1749 cipher or a surviving loose letter-table sheet in un-digitized Nationaal Archief holdings (States General secret correspondence with Poland/Saxony, `1.01.02`, or Calkoen's legation papers) would supply table `284`.
- **Two whole-word 1752 encipherer slips (`721` for `g721` `[ordre]` on line 2; `c730` for `c739` `[weder]` on line 8)** — blocker: needs-physical-access; both slips are clear in the original ink on scan `0006R` and resolved by the contemporary clear copy (`scans 0005R–0006L`), but stay counted as holes under README Conventions because whole-word code groups do not qualify for the one-digit-slip rule (and `721` is a missing grave accent).

## Escalation

- [x] siblings: all digitized Cornelis Calkoen folders in `1.10.29` (1744–1757) screened; no other letter in this code found.
- [x] clear-pages: contemporary office decipherment (`inv. 4151`, scans `0005R–0006L`) located and transcribed in full.
- [x] known-keys: `1.10.29 inv. 1243` (1749) matched directly and all 23 scans (`0001–0023`) inspected on disk (`0001` front cover, `0002` blank inside cover/folded flyleaf, `0003–0004` duplicate opening 1, `0005–0019` tables, `0020–0023` blanks/back cover; no loose letter-table `284`); upstream Dutch letter tables of 1744–1750 checked for table `284` (none matches).
- [x] print: web, DECODE, and Cryptiana searches found no earlier reading.
- [x] key-rebuild: `key.tsv` transcribed directly from `1.10.29 inv. 1243`.
- [x] retry: two separate blind AI transcriptions (100% agreement across all 94 code tokens plus clear text), native 2600 px zoom checks on `o561`, `721`, `g404+er`, and `c730`.

## Transcription doubts

- `o561` (`4151-0006R.01`, token 1) — read: `o561`; checked: image, decode, transcription; native 2600 px zoom crop, codebook (`inv. 1243` scan `0018`), contemporary clear copy, and two separate blind AI transcriptions; shapes initially noted blind: `{o361|o561}`, settled as `o561` by the flat top bar of `5` (distinct from `3`'s round upper bowl in this hand).
- `17` (`4151-0006R.04`, third number in letter run `2,32,17`) — read: `17`; checked: image, decode, transcription; native 2600 px zoom crop and two separate blind AI transcriptions; shapes initially noted blind: `{17|47}`, settled as `17` (narrow hooked `1`, unlike the wide crossbarred `4` in this hand); letter table `284` is missing so `decode` leaves the run open either way.

## Related

- `../deswart1745`: earlier 1745–1748 code shared by Calkoen at Dresden and De Swart at St Petersburg (*"'t Register der Cijffers van den Heer Calkoen"*); a distinct earlier system.
- `../deswart1748`, `../aylva1745`, `../larrey1748`: contemporary 1744–1750 Dutch diplomatic code books from the same Fagel series (`1.10.29 inv. 1267, 1236, 1241`).
