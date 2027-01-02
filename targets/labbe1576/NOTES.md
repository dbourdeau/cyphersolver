# Docteur Desiderio l'Abbé to Catherine de Médicis, Vienna and Prague, December 1576 – January 1578 (BnF Cinq Cents de Colbert 398)

**Status:** read in part — **409 of 529 cipher words (77.3%, 120 holes)** on the strict exact count across four bare diplomatic letters (68 enciphered passages, 200 cipher-bearing manuscript lines, 2,783 cipher tokens including 380 word dividers; **2,395/2,403 = 99.7%** exact verbatim letter/word units, **0** unmarked differences in `docs/_replay.py --check`, **0** open codes). Under the strict count, every word with a supplied letter counts as a hole (118 words clipped by the tight binding gutter or carrying minor scribal slips, plus 2 unread multi-letter binding-gutter holes on p. 522 and p. 576; blocker: `needs-physical-access`). *(Secondary count: **527 of 529 words understood (99.6%)**, meaning all words except the 2 multi-letter gutter holes are unambiguous in context once the clipped edge letters and single-letter scribal slips are supplied in brackets.)*  
**Statistical validation (`docs/_validate.py`):** `verdict: pass` on `fr-1600-letters` (reading `-2.198` vs. random keys `-5.731`, `z = +6.3`, `p = 0.005`, `n = 200`; vs. shuffled refit `-3.773`, `z = +56.3`, `n = 6`; annealer power `-2.198`; polyphony `0.0`), corroborated by `control.py` (`N = 2,000`, real `-2.1958` vs. null mean `-5.7035`, `z = +6.50`, `0/2000` exceed, `p <= 0.000500`).

---

## Summary Table

| Document | BnF Cinq Cents de Colbert 398 | Gallica Canvases (`btv1b525218133`) | Date & Place | Cipher Tokens (Non-Sep) | Words Counted | Strict Exact | Holes (Marked + Unread) | Strict Share | State | Words Understood |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---:|
| **Letter 1** (`p377-384`) | pp. 377–384 (cipher on pp. 377, 379–383) | `f411`–`f418` | 14–20 Dec 1576, Vienna | 1,097 (931) | 199 | **167** | 32 (32 + 0) | **83.9%** | `read in part` | 199 / 199 |
| **Letter 2** (`p403-406`) | pp. 403–406 (cipher on p. 405) | `f437`–`f440` | 12 Jan 1577 | 73 (61) | 14 | **14** | 0 (0 + 0) | **100.0%** | `read` | 14 / 14 |
| **Letter 3** (`p518-522`) | pp. 518–522 (cipher on pp. 519–522) | `f552`–`f556` | 16 Oct 1577, Vienna (`D. l'Abbe`) | 716 (610) | 135 | **103** | 32 (31 + 1) | **76.3%** | `read in part` | 134 / 135 |
| **Letter 4** (`p575-576`) | pp. 575–576 (standalone two-page cipher sheet) | `f609`–`f610` | Undated, ca. Jan 1578 | 897 (801) | 181 | **125** | 56 (55 + 1) | **69.1%** | `read in part` | 180 / 181 |
| **Total** | **Four bare letters** | **200 cipher lines** | **Dec 1576 – Jan 1578** | **2,783 (2,403)** | **529** | **409** | **120 (118 + 2)** | **77.3%** | **`read in part`** | **527 / 529 (99.6%)** |

---

## How the Cipher Works

Docteur Desiderio l'Abbé's cipher to Queen Mother Catherine de Médicis is a **two-digit monoalphabetic numerical cipher with two high-frequency word codes and a dot-flanked word divider** (`key.tsv`, 22 signs total). It is completely distinct from the variable-length numerical key with `6.` word spaces that the same agent used in 1577 with the Duke of Nevers (`targets/labbe1582/`, BnF fr. 3198):

- **19 single-letter two-digit codes** (`35=a`, `57=b`, `52=c`, `21=d`, `47=e`, `44=f`, `26=g`, `91=h`, `54=i/j`, `85=l`, `31=m`, `66=n`, `14=o`, `84=p`, `63=q`, `18=r`, `71=s`, `59=t`, `42=u/v`). No homophones and no nulls are used. (Note: Tomokiyo's published table contains a typographical duplication printing `31` under both `a` and `m`; all four manuscripts consistently confirm `35=a` [178 occurrences] and `31=m` [62 occurrences], with `31` appearing for `a` only twice as a scribal slip in `be[a]ucoup` and `Esp[a]igne`.)
- **2 two-digit word codes:** `23 = elle` (used twice on p. 522: `qu[elle] uoie elle enuoie`), `38 = et` (used three times on p. 575: `scuendi et rue[b]er`, `empereur et esort[e]`, `et le tout`).
- **Word divider (`.7.`):** Single-digit `7` flanked by raised dots marks word boundaries throughout most passages, though the scribe frequently omits `.7.` across short proclitic or compound sequences (e.g., `faictcertain`, `nonseulement`, `pourcertain`, `contreleturc` on pp. 575–576).
- **Paleographic note:** The writer consistently forms `18` (`r`) as a small curved entry hook (`1`) joined to a tilted `8` (distinct from upright `8` in `84`/`85`), and in one instance splits a two-digit code across a line break (`6` at the end of `383-02`, `3` at the start of `383-03` for `63 = q`).

### Worked Example (Letter 2, p. 405, lines `405-01`–`405-03a`, 100% verbatim)

Immediately after clear French *"ont soubscrit, et daultre parte"*, the manuscript reads:

```text
47 85 85 47  .7.  35 54 59  .7.  21 54 52 59  .7.  35 42  .7.  66 14 66 52 47  .7.  21 42  .7.  84 35 84 47
e  l  l  e    _   a  i  t    _   d  i  c  t    _   a  u    _   n  o  n  c  e    _   d  u    _   p  a  p  e
```

Result: **`elle ait dict au nonce du pape`** (*"His Majesty [lit. she, Sa Majesté] told the Papal Nuncio"*), continuing in clear French *"que l'evesque"* and then back into cipher (`405-03b`–`405-06`): **`auoit bien faict de nauoir uoulu soubscrire`** (*"had done well in refusing to subscribe"*).

---

## What Was Happening

The four bare letters in **BnF Cinq Cents de Colbert 398** were sent from Vienna and Prague between December 1576 and January 1578 by **Docteur Desiderio l'Abbé** (signing `D. l'Abbe` on p. 519; also the correspondent of the Duke of Nevers in `targets/labbe1582/`) to **Catherine de Médicis** (`Madame`), reporting directly on the Imperial court during the turbulent first fifteen months of **Emperor Rudolf II's** reign following the death of Maximilian II (12 October 1576):

1. **Letter 1 (Vienna, 14–20 December 1576, pp. 377–384):** Begun on `14. decemb. 1576.` (p. 377, mentioning prior dispatches sent *"par uoie de uerdun"*), closed `De Vienne ce 14e. Xbre. 76.` (p. 381), and extended by a ciphered postscript dated `le XXe` [20 December] (p. 383). L'Abbé reports on Imperial vice-chancellor Johann Baptist Weber (whom Rudolf II and Empress Maria disliked yet needed), warns on the eve of Rudolf's departure for Prague that the new Emperor is *"vrayement catolicque aus oeures"* and constantly spurred by his mother Empress Maria, the Papal Nuncio, and the Spanish Ambassador (*"gouuernes par iesuites"*), and predicts armed resistance across the Empire and Polish frontier. A cramped interlinear cipher note (p. 381) reports growing Polish discontent against Stephen Báthory and his Hungarian guard. The postscript reports Archduke Ernest forcing payment of pledged funds for the Polish venture despite Maximilian II's death, Constantinople intelligence predicting peace in Hungary in 1577 while the Ottomans prepare a strong naval/military expedition against Spain, the Mantuan envoy Riva's covert mission to negotiate with the Duke of Nevers, and Tuscan ministers claiming Rudolf promised to surrender a prisoner.
2. **Letter 2 (12 January 1577, pp. 403–406):** Headed `12. Janv. 1577` on p. 403 and closed `ce Xij.e de Janvier 1577` on p. 406. In six completely bare cipher lines on p. 405, l'Abbé reveals Rudolf II's double game with the Moravian Estates: refusing to hear their delegates unless the Bishop of Olomouc signs as head, while privately telling the Papal Nuncio that the Bishop had done well to refuse signing a demand for freedom of conscience.
3. **Letter 3 (Vienna, 16 October 1577, pp. 518–522):** Closed `De Vienne ce 16. d'octobre 77` and signed `D. l'Abbe` on p. 519, followed by a ciphered postscript (pp. 519–520) and a ciphered enclosure on Archduke Matthias's secret flight to the Low Countries (pp. 521–522). L'Abbé notes skepticism that Philip II will easily retain Milan and Naples, reports Rudolf II detaining the Spanish Ambassador's courier so the Imperial courier could depart first, and begs Catherine de Médicis to order the Governor of Verdun to investigate hostile statements by the Bailiff of the bishopric of Verdun against the King's service and l'Abbé's person. On pp. 521–522, he details Archduke Matthias receiving 80,000 crowns from the Low Countries, the Flemish envoy **Jan van Maelstede** (`Malstette`) negotiating with the Emperor in the name of the Estates to obtain Matthias, Rudolf II's refusal and decision to write to Don John of Austria and the Estates, the Imperial courier ordered to backdate his departure to the 3rd so Rudolf could swear ignorance of Matthias's flight, Florentine failure to obtain Siena investiture, Rudolf's reluctance to touch religion, and a royal secretary handing l'Abbé a packet/letter (`ce [...]ien`) without knowing Catherine's courier route.
4. **Letter 4 (Undated standalone two-page cipher sheet, ca. January 1578, pp. 575–576):** Bound directly between an unrelated letter of Johann I, Count Palatine of Zweibrücken (10 January 1578, p. 574) and Docteur l'Abbé's plain-text letter of 11 January 1578 (p. 577). Almost entirely enciphered, it reports that the Elector of Saxony (Augustus) counseled Archduke Matthias, and that **Lazarus von Schwendi** (`Scuendi`) and **Hans Rueber** (`Rue[b]er`)—the two leading Imperial military commanders of the 1577 Vienna border conference—urged Emperor Rudolf II and his counselors not to favor Spain, warning that backing Spain against the Estates of Flanders would dry up German money and imperial aid against the Ottomans (`contre le Turc`), leading Rudolf to resolve to do nothing without the Electors' advice. L'Abbé has this news from the mouth of a great lord, whom he compares to Grand Vizier Sokollu Mehmed Pasha (`come [Maho]met Bassa est au[pr]es du Turc`), reports an agent of the **Fuggers** (`des Fucre`) stating that his masters have resolved not to disburse another single denier for Spain, notes that the Flanders crisis is being referred to the Imperial Diet, and closes with Spain's complaint against Schwendi over Flanders and acceptance of the Emperor's excuses.

---

## Prior Work, Corrections, and Zero-Collision Audit

- **Satoshi Tomokiyo (*Cryptiana*, "French Numerical Ciphers from the 1570s", `frenchnumerical.htm`, 10 March 2026):** Identified this simple numerical cipher in BnF Cinq Cents de Colbert 398 (`pp. 379, 405, 519, 575`), published the key table (`a`–`u`, with a typographical duplication `a=31` alongside `m=31` where the manuscripts confirm `35=a` and `31=m`; plus `23=elle`, `38=et`, `.7.=space`), and printed short partial excerpts from pp. 381, 383–384 (~45 words) and pp. 521–522 (~110 words). Three archival corrections emerge from full page-by-page transcription:
  1. Tomokiyo's snippet *"de garder Milan et Naples"* attributed to p. 384 actually stands at the bottom of **p. 519** (`519-01`–`519-02`) in Letter 3.
  2. Tomokiyo's partial excerpt under p. 522 jumped directly from the end of p. 522 (`elle envoie`) into line 18 of the standalone sheet **p. 575** (`pour cellela, et que si elle...`); pp. 575–576 are a separate two-page cipher dispatch of ca. January 1578 whose first 17 lines and entire verso (p. 576) were previously unread.
  3. Letter 1 actually opens on **p. 377** (`14. decemb. 1576.`, with four previously unlisted cipher words *"par uoie de uerdun"*); Letter 2 (`pp. 403–406`, dated `12 January 1577` on both p. 403 and p. 406, cipher on `p. 405`) had zero prior reading.
- **Prior-art search (30 December 2026):** Checked all 2,946 upstream target folders in `dbourdeau/cyphersolver` (`targets/ancel1577` uses a completely different symbol cipher in Colbert 398 pp. 524–565; `targets/labbe1582` uses a completely different key in BnF fr. 3198), open and closed PRs and issues, external cipher repositories (`Harumi-Matsuba/vulcob1575-public`, `pangoleen/*`, `NoAutopilot/cipher-lab`, `el-descifrador/cabinet-noir`, `bdudout/europe-chiffree`), and web scholarship. No earlier full transcription or reading of any of these four letters was found; we welcome corrections if an earlier reading is known.

---

## Transcription, Blind Second-Reader Check, and Verification

- **Source images:** BnF Gallica open IIIF viewer (`ark:/12148/btv1b525218133`, canvases `f411`–`f418`, `f437`–`f440`, `f552`–`f557`, `f608`–`f611`), plus native-resolution regional crops for the BnF circular stamp on p. 575 (`f609`), the cramped interlinear lines on p. 381 (`f415`), and the right spine gutter on p. 576 (`f610`). No images are committed to the repository.
- **100% blind double-transcription (`work/readers.tsv`):** Every single one of the **200 cipher-bearing lines** across all four letters was transcribed completely blind (with no key or decipherment) by a first reader and separately by a second blind reader from 1-bit black-and-white line strips and facing-page gutter overhangs:
  - **160 of 200 lines** matched character-for-character on raw digit strings;
  - **5,165 of 5,201 digits (99.3%)** agreed across both blind passes;
  - All remaining edge/stamp/overwritten spots (`p. 377` L1–L2, `p. 381` interlinear, `p. 575` BnF stamp `575-31`–`33`, `p. 576` top gutter, and 6 zoomed scribal-slip spots) were verified blind on high-resolution crops (recovering `18 47` in `faire`, `47 85 47` in `ele[c]teu[r]s`, and `21 47` in `de` directly inside the BnF stamp on p. 575).
- **Strict image-only vs. understood counts (`docs/_replay.py labbe1576 --check`):**
  - **Words (strict exact count):** **409 / 529 exact verbatim (77.3%)** from the visible ink alone, with **120 holes** — **118 marked** restorations (primarily 1–2 letters tucked into the tight binding gutter of the bound Colbert volume, plus 8 verified single-letter scribal slips such as `31` for `35` in `be[a]ucoup` and `esp[a]igne`, `14` for `54` in `se[i]gneur` and `a[i]t`, `45` for `54` in `tra[i]cter`, `11` for `47` in `baill[e]`, and `55` for `59` in `for[te]`) and **2 unread** multi-letter gutter holes (`ce [...]ien`, `du seign[e]ur de [...]c`), **0 unmarked differences (0.0%)**, **0 dropped**, and **0 open codes**. As a second number, **527 / 529 words are understood (99.6%)** once the 118 bracketed binding-gutter and scribal-slip letters are supplied from context.
  - **Cipher units (excluding `.7.` separators):** **2,395 / 2,403 exact verbatim (99.7%)**, **4 marked**, **0 unmarked (0.0%)**, **4 unread** (the 4 surviving edge units of the two clipped hole words).
- **Statistical controls:**
  - `docs/_validate.py labbe1576 --no-write`: `fr-1600-letters`, 2,783 read tokens (0 unread), 22 types, 126.5 tokens/type, 2,409 letters, polyphony `0.0`: reading `-2.198` vs. random keys `-5.731` (`sd = 0.561`, `max = -4.301`, `z = +6.3`, `p = 0.005`, `n = 200`), vs. shuffled refit `-3.773` (`sd = 0.028`, `max = -3.724`, `z = +56.3`, `n = 6`), annealer power `-2.198` — **`verdict: pass`**.
  - `targets/labbe1576/control.py 2000`: `fr-1600-letters` (order 4, no spaces, 2,412 chars): real `-2.1958` vs. null mean `-5.7035` (`sd = 0.5400`, `max = -4.2499`), **`z = +6.50`**, **`0/2000` exceed (`p <= 0.000500`)**.
- **Human role:** Andrew Beling directed the project and review; AI agents transcribed all four letters in two blind passes, adjudicated the high-resolution stamp and gutter crops, applied the key, prepared the French readings and English translations, and ran the replay and statistical controls. **No person has compared the signs against the images.**

---

## Correction of 2 January 2027: plain French

An AI reader who had not seen our text copied all the plain French of pp. 377-383, 403-406, 518-522 and 575-576 again from the page images; each difference was settled on the enlarged image. The plain text had been partly written from the sense, and most of what stands between the cipher passages had been left out, in most places with only three dots to show it. The readings and translations now give the plain text of every page that has cipher, except where the binding hides it and except p. 377: only the opening of that page, with its four cipher words, is printed; the rest of it is clear text and is left out. The cipher digits, the key and the count (409 of 529) are the same. `work/readers.tsv` keeps the plain words as the first readers wrote them, *borse* among them.

| Place | Published | On the page |
|---|---|---|
| p. 576, l. 1 | borse (purse) | boche (mouth) |
| p. 519 | l'estre arrive ledict avis jusque a Saxe | l'estre arrive ledict [Mat]hias jusque a Saxe |
| p. 519 | bien aise | bien [...]erse, the word partly lost |
| p. 519 | vouloir | vouloit |
| p. 521 | deseu | deheu faire |
| p. 521 | left out | the courier who was to leave with Maelstede, and his servant |
| p. 381 | nest on | n'estoit ⟦qu'il⟧ |
| p. 576 | aye escrit | aye escr[it] deca (has written here) |

Among the passages that were left out: the assembly of the Moravian barons and the bishop of Olomouc's protest (p. 379), a talk about the Huguenots, the Germans and the Spaniards in Flanders (pp. 380-381), the new court and the secret council (p. 383), and the news of Báthory and Danzig (pp. 405 and 519). No person has compared the text with the scans.

## Transcription doubts

- `31` (`379-14`, `576-09`) - read: `be[a]ucoup`, `Esp[a]igne`; checked: image, decode, transcription; both blind passes and zoomed adjudication confirm literal `31` (`m`) written by the scribe as a single-digit slip for `35` (`a`); kept verbatim as `31` in `transcription.txt` and marked `[a]` in `reading_p377.md` / `reading_p575.md`.
- `14` (`520-12`, `575-17a`) - read: `[mon]se[i]gneur`, `a[i]t`; checked: image, decode, transcription; both blind passes confirm literal `14` (`o`) written by the scribe for `54` (`i`); kept verbatim as `14` in `transcription.txt` and marked `[i]` in the reading.
- `45` (`383-04`) - read: `tra[i]cter`; checked: image, decode, transcription; scribal digit transposition `45` for `54` (`i`, also noted by Tomokiyo); omitted from `key.tsv` and marked `[i]` in `reading_p377.md`.
- `11` (`575-05`) - read: `baill[e]`; checked: image, decode, transcription; zoomed adjudication confirms two straight vertical `1`s written after `85 85` (`ll`) as a scribal slip for `47` (`e`); marked `[e]` in `reading_p575.md`.
- `55` (`382-22`) - read: `for[te]`; checked: image, decode, transcription; zoomed adjudication confirms `44 14 18 55 .7.` before `[p]uossante armee`; marked `[te]` in `reading_p377.md`.
- `814` (`381-01`) - read: `Polonois`; checked: image, decode, transcription; native-resolution crop of the cramped interlinear insertion (`f415`) confirms `84 14` (`po`) squeezed together between lines.
- `[1/2]8` (`377-01`, `379`–`576`) - read: `18` (`r`); checked: image, decode, transcription; across all four letters the writer forms `18` as a small curved entry hook (`1`) joined to a tilted `8`, distinct from upright `8` in `84`/`85`.
- `18 47`, `47 85 47`, `21 47` (`575-31`–`575-33`, BnF circular stamp) - read: `faire`, `ele[c]teu[r]s`, `de`; checked: image, decode, transcription; native-resolution regional crop of `f609` confirmed all three digit sequences blind directly across the stamped lettering.
- `06` (`521-03`) - read: `66` (`n`, in `renoncia[t]ion`); checked: image, decode, transcription; second blind reader noted stemless oval `[0/6]6` for `66`.
- `ce [...]ien` (`522-03`–`522-04`) and `du seign[e]ur de [...]c` (`576-01`–`576-02`) - read: unread holes; checked: image, decode, transcription; digits disappear into the right binding gutter and cannot be recovered from the scan alone.

## Remaining gaps

All 120 strict-count word holes across the four letters stem from the tight spine binding of BnF Cinq Cents de Colbert 398 (plus 8 minor single-letter scribal slips); only 2 of the 529 words remain genuinely unread in context:

- Letter 3, p. 522, lines `522-03`–`522-04` (`ce [...]ien`, 1 unread word) - blocker: needs-physical-access; after clear French *"Le secretaire du du roi m'ait baille"*, line `522-03` ends `52 47` (`ce`) against the right spine gutter and line `522-04` opens `54 47 66` (`ien`) before *"pource quil ne scavoit par quelle uoie elle enuoie"*; unbinding inspection of BnF Cinq Cents de Colbert 398, p. 522, or a retained draft would settle the clipped sign (`sien`, `lien`, or `mien`).
- Letter 4, p. 576, lines `576-01`–`576-02` (`du seign[e]ur de [...]c`, 1 unread proper name) - blocker: needs-physical-access; after *"ceci uient de la"* and the plain word *"boche"* (mouth), line `576-01` ends `21 47` (`de`) against the right spine gutter and line `576-02` opens `52 .7.` (`c`) before *"qui est aupres [de] lempereur come [maho]met bassa est au[pr]es du turc"*; physical gutter inspection of BnF Cinq Cents de Colbert 398, p. 576, or a duplicate dispatch would recover the clipped surname (perhaps *Harrach/Harrac*).
- Single-letter binding-gutter restorations and minor scribal slips (118 marked words across pp. 380, 382, 519–522, 575–576) - blocker: needs-physical-access; tight spine margins on bound versos and rectos clip 1–2 letters at line edges, and 8 places show minor single-letter scribal slips (`be[a]ucoup`, `tra[i]cter`, `se[i]gneur`, `baill[e]`, `a[i]t`, `esp[a]igne`, `for[te]`, `d[e]`). All are bracketed in `reading_*.md` (0 unmarked differences in `docs/_replay.py --check`, 527 of 529 words understood); physical inspection of the bound gutter or retained drafts would confirm the tucked digits directly.

## Escalation

- [x] siblings: checked neighbouring folios and facing gutter overhangs across BnF Cinq Cents de Colbert 398 (`f411`–`f418`, `f437`–`f440`, `f552`–`f557`, `f608`–`f611`) and verified `targets/ancel1577` and `targets/labbe1582` use unrelated keys
- [x] clear-pages: checked all framing prose pages and margins across all four letters; no contemporary decipherment survives in Colbert 398
- [x] known-keys: verified every sign in the 22-sign table published by S. Tomokiyo (`frenchnumerical.htm`), correcting the `a=31` typo to `35=a` across all four letters
- [x] print: checked Tomokiyo's `frenchnumerical.htm`, all upstream targets, open/closed PRs, external cipher repositories, and published scholarship; no prior full reading exists
- [x] key-rebuild: all 22 cipher signs are completely known and verified (`z = +56.3` vs shuffled refit, 0 open codes); all 120 word holes are binding-gutter clips or scribal slips, not missing key values
- [x] retry: every line (200/200) was double-transcribed blind (`work/readers.tsv`) and native-resolution regional crops were adjudicated for the p. 575 BnF stamp, p. 381 interlinear lines, and p. 576 spine gutter
