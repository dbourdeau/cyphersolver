# Notes — Johan Fegraeus to Ludwig Camerarius, Helsingör, 11 & 21 July 1632 (`Clm 10406`)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Overview
Two diplomatic dispatches from Johan Fegraeus (ennobled three days later as Strömfelt, 24 July 1632), Swedish resident at Helsingör, to Ludwig Camerarius in The Hague, dated 11 July 1632 (`Clm 10406`, n. 74, MDZ `bsb00116454` scans 283–284) and 21 July 1632 (`Clm 10406`, n. 77, scan 289; scan 290 is blank).

30 December 2026: `1632_07_21` set to read (120 of 125 cipher words, 0.960) by the rule of issue #4889 (words written over the cipher at the time count). `1632_07_11` (40 of 46) stays read in part.

Recipient Ludwig Camerarius wrote contemporary interlinear German glosses above `203` of the `404` active cipher tokens (`50.2%`), leaving **`201` tokens (`49.8%`) completely bare (unglossed)**. Although the host letters and Camerarius's glosses are written in German (with Latin phrases), Fegraeus systematically enciphered spelled-out words in **17th-century Swedish** (e.g. *erbodig wåga*, *delibererat och slutit*, *tager sig sådant oråd*, *blef diit skickat*, *en rätt och fast förhopningh*, *för sine sönner*, *Gudh ... segeren*, *meckta*).

## Shared 1632–1633 Swedish Chancery Cipher System
Cross-checking the harvested key against `origin/main` confirms that `fegraeus1632` uses the **exact same Swedish royal chancery cipher of 1632–1633** documented in `targets/oxenstierna1633/key.tsv` (Salvius–Oxenstierna, June–Aug 1633), `targets/delagardie1632/key.tsv` (Jakob De la Gardie, March 1632), and `targets/grubbe1632/dudout/key.tsv` (Lars Grubbe, Oct 1632):
- **4×6 boustrophedon homophonic letter matrix (`12–83`):** 24 letters (`a..z`, no `j`/`v`), 3 consecutive homophones per letter snaking column-by-column from bottom-right `z = 12–14` to bottom-left `t = 81–83`. All `56` two-digit letter codes active in `fegraeus1632` match `oxenstierna1633`/`delagardie1632`/`grubbe1632` with `0` contradictions.
- **Null block (`84–99`):** `86` (p284 L12), `87` (p289 L17), and `96` (p289 L25) match the `84–99` null block attested in `oxenstierna1633` and `delagardie1632`.
- **Shared function signs:** `rr` (*och/und*), `aa` (*medh/mit*), `ll` (*intet/nicht*), `mm` (*de/sie*), `dg` (*till/zu*), `t` (*i/in*), `C` (*han/er*), plus title/pronoun signs (`Q`, `O`, `OO`, `W`, `M`, `p`, `n`, `nn`, `H`).
- **Shared German-alphabetical 3-to-4-digit nomenclator (`159–3906`):** directly shared codes include `199` (*alla/alle*, attested in `oxenstierna1633` and resolving bare `199` on p289 L23), `1420` (*wänskap/Freundschaft*, attested in `delagardie1632`), `1745` (*gott/gute*, `oxenstierna1633`), `1825` (*Hertig/Hertzog*, `oxenstierna1633`), `1917` (*Holsten/Holstein*, `oxenstierna1633`, resolving gutter-clipped `191[7]` on p289 L25), and `2106` (*Konungen i Danmark*, `delagardie1632`). `fegraeus1632` newly attests **37 additional nomenclator codes** (`159`, `183`, `184`, `218`, `579`, `589`, `683`, `795`, `905`, `918`, `919`, `969`, `971`, `998`, `1418`, `1432`, `1523`, `1561`, `1726`, `1727`, `1753`, `1796`, `1995`, `2066`, `2066_half`, `2102`, `2126`, `2395`, `2591_half`, `2780`, `2935`, `3168`, `3449`, `3636`, `3735`, `3906`, `5315`).

## Validation
- **Dual blind transcription:** Two independent AI vision sessions (`transcription_passA.txt`, `transcription_passB.txt`) transcribed `clm10406_p284.jpg` and `clm10406_p289.jpg` strictly from zoomed crops without deciphering or reading each other's output (`374/406 = 92.12%` exact raw token agreement across cramped microfilm lines with tangled interlinear glosses). All `31` raw disagreements were adjudicated against 5× zoomed strip crops.
- **Deterministic replay & bare-run matched control:** `verify_replay.py` replays `key.tsv` deterministically across both letters (`397/404 = 98.27%` tokens mapped; `103/108 = 95.37%` on Letter 1, `294/296 = 99.32%` on Letter 2) and runs a matched-control test on the **completely bare (unglossed) spelled runs** (`112` bare two-digit letter tokens forming unglossed Swedish words like *erbodig*, *wåga*, *tager sig sådant*, *sistera*, *förena*, *blef diit skickat*, *en rätt ... fast förhopningh*, *Gudh*, *segeren*, *iu*) against `lang/lexicons/sv.json.gz` and 200 shuffled-key controls. Note: because the `12–83` matrix is already present on `origin/main` in `targets/oxenstierna1633`, this matched control verifies key fit on the unglossed passages of `fegraeus1632` rather than a blind key discovery from scratch.

## Recount of the letter of 21 July with the words over the cipher (30 Dec 2026)

Proposed by Brice Dudout, with Claude agents; the transcription, key and first reading are kvant's (PR #4318). The maintainers' answer in issue #4889: a word counts as read when it is written over the cipher at the time. The seven holes were looked at on scan 289 (`bsb00116454`), enlarged, by a model agent that knew the key's letters. No person has checked it.

| Place | Cipher | Key | Written over it | Counted |
|---|---|---|---|---|
| L23 | `77.62.79.8?.26.31` | *gunter* | *Gunter*, the whole word | read |
| L25 | `25.79.67.62.15.24.80` | *enhusen* | *Enhusen*, the whole word | read |
| L25 | before *Holstein* | *kricks* | nothing | hole |
| L14 | | *ecknnhg* | nothing that fits | hole |
| L14 | `6` | no value | *die* may stand here ("daß die ... Conditiones"), its place is not sure | hole |
| L26-27 | | *wglllediniagh* | nothing | hole |
| L39 | the sign before `77` | no value | nothing | hole |

**120 of 125 (0.960)**, against 118 of 125 (0.944) by the key and the sense. Gunter and Enhusen had their letters from the key already and were held back because they gave no sense; the writer over the lines read the same two words. What or who they are is not settled.

In the letter of 11 July (40 of 46) the words over the lines are a free rendering and do not cover the six holes: no change.

## Transcription doubts
All transcriptions and 5× crop adjudications were performed by AI vision sessions on MDZ 2400px microfilm scans (`bsb00116454`); **no human palaeographer has independently eye-checked the microfilm**.
- `3168` (`284_L04`) - read: `3168`; checked: image, decode, transcription; Pass A read `9968?` and Pass B read `9168?` due to Fegraeus's closed upper loop on `3`, but 5× crop matches `3168` on `284_L06`/`L07` and Camerarius's gloss directly above reads *ihrer K. Mt.*
- `187?` (`284_L05`) - read: `187?`; checked: image, decode (no value in the key), transcription; squeezed at right binding gutter after `73 19` (*allesam*), final digit partly clipped; left unmapped.
- `56?` (`284_L06`) - read: `56?`; checked: image, decode, transcription; Pass A read `46?` and Pass B read `16?` at left margin after a struck-out syllable; followed by `ll` before clear *erbodig*.
- `22?` (`284_L06`) - read: `22?`; checked: image, decode, transcription; Pass A read `5?` and Pass B read `52?` clipped in right binding gutter after `29 53` (*li-*); `22 = f` completes Swedish *lif* (matching gloss *mitt Leib* and L07 *und Blut*).
- `1726` (`284_L07`) - read: `1726`; checked: image, decode, transcription; both blind passes read `1426?` because the crossbar of `7` is thin, but 5× crop matches the `7` in `1745` two tokens left, sits in alphabetical G-range directly before `1727` (*Großfürst*), and is glossed *grosse*.
- `29?` (`284_L12`) - read: `29?`; checked: image, decode, transcription; Pass A read `23?` and Pass B read `28?` clipped at right gutter after `45 26` (*de-*) and before L13 `24 31 25 32 74 82` (*-ererat*), glossed *deliberirt*; `29` or `28` (`l`) fits *de[lib]ererat*.
- `dg` (`289_L14`, `289_L26`) - read: `dg`; checked: image, decode, transcription; Pass A read `29?`/`89?` (noting `or dg`) and Pass B read `29?`/`49?`; 5× crops show the exact `dg` ligature attested as *till/zu* in `delagardie1632` and `grubbe1632`.
- `53` (`289_L14`, `289_L16`, `289_L34`) - read: `53`; checked: image, decode, transcription; Fegraeus's open curved `5` was read as `93?`/`83` in blind passes on L14 (*sig*), L16 (*sistera*), and L34 (*förhopningh*); 5× crops confirm `53 = i` in all three bare Swedish words.
- `56 31` (`289_L17`) - read: `56 31`; checked: image, decode, transcription; Pass A read `96? 731?` and Pass B read `56? 731?` because a curved colon separator touched `31`; `56 31` + `65 77 32 24 16 15 25 31` decodes *progresser* (10/10 exact).
- `3735` (`289_L19`) - read: `3735`; checked: image, decode, transcription; Pass A read `3437?` and Pass B read `3734?` under tangled gloss descenders; 5× crop and gloss *Wallenstein* match `3735` on `289_L26`.
- `683` (`289_L20`) - read: `683`; checked: image, decode, transcription; Pass A read `853` and Pass B read `653?` (noting `683`); 5× crop, gloss *correspondenz*, and C-range alphabetical order before `795` confirm `683`.
- `79` (`289_L21`) - read: `79`; checked: image, decode, transcription; both passes read `29` where the flat top bar of `7` is faint; 5× crop and bare Swedish word *förena* (`21 63 31 24 79 73`) confirm `79 = n`.
- `2591_half` (`289_L21`) - read: `2591_half`; checked: image, decode, transcription; Pass A read `2591 1/2` and Pass B read `259 1/2`; 5× crop shows four digits `2591` + `1/2`, fitting O-range alphabetical order directly before `2595` (*ohne/uthan* in `oxenstierna1633`).
- `1917` (`289_L25`) - read: `1917`; checked: image, decode, transcription; right margin clips final digits (`190?` in Pass A/B); gloss reads *Holstein* and `oxenstierna1633` directly attests `1917 = Holsten`.
- `24` (`289_L35`) - read: `24`; checked: image, decode, transcription; Pass A read `29` and Pass B read `29?` where the curved `4` resembles `9`; 5× crop and gloss *Wesens* (*wesendes* = `58 25 16 24 79 47 26 15`) confirm `24 = e`.

## Remaining gaps
- `289_L23` *gunter*, `289_L25` *enhusen* and *kricks* - blocker: open-codes; the letters are clear, the words are not explained.
- `284_L05` right gutter code `187?` - blocker: illegible; clipped in the binding gutter of the BSB microfilm after *allesam*.
- `284_L06` bare tokens `56? ll` and `14 55` flanking *erbodig wåga* - blocker: needs-physical-access; `56? ll` (*p nicht*?) and `14 55` (*zp*?) do not form clear Swedish words under the `12–83` table and may reflect a marginal clipping or an unattested short-code convention requiring the original 1632 key sheet.
- `284_L11–L12` sequence `19? 20 19 72 80 4 7 64 18 54 16` (glossed *Sachen* above `18 54 16`) - blocker: needs-physical-access; contains single digits `4` and `7` outside the `12–83` matrix whose values are not attested in `oxenstierna1633`, `delagardie1632`, or `grubbe1632`.
- `284_L22` unglossed single-letter signs `L` and `a` in `mm L nn a 15 59 53 80 24 76` (*Swine[g/n]*) - blocker: needs-physical-access; these two letter signs do not occur under glosses in `fegraeus1632` or the three 1632–1633 sibling targets.
- `289_L14` bare sequence `24 49 43 79 78 67 77` (*ecknnhg*) and single digit `6` - blocker: needs-physical-access; mechanically decodes to `ecknnhg` under the verified `12–83` table (probable scribal encipherment slip or unfamiliar abbreviation), and single digit `6` is unattested outside `12–83`.
- `289_L26–L27` bare sequence `59 77 27 28 29 26 45 53 80 53 73 77 66` (*wglllediniagh*) - blocker: illegible; contains three consecutive `l`-homophones (`27 28 29`) clearly inked on the microfilm, pointing to a scribal encoding garble rather than a regular spelled word (ends in `-edningh`, possibly intended for *wägledningh*/*anledningh*, not forced into the reading).
- `289_L39` bare sign `V?` before `77 62 45 68 3168` (*Gudh Ihrer K. Mt.*) - blocker: needs-physical-access; single curved sign (`V`/`L`) unglossed here and unattested in the sibling 1632–1633 tables.

## Escalation
- [x] siblings: inspected scans 283–284 (n. 74) and 289–290 (n. 77) of `Clm 10406` (`bsb00116454`); cross-checked against all Swedish 1632–1633 chancery sibling targets on `origin/main` (`oxenstierna1633`, `delagardie1632`, `grubbe1632`), confirming 100% agreement on the `12–83` letter matrix, `84–99` null block, function signs, and 6 overlapping 4-digit nomenclator codes (`199`, `1420`, `1745`, `1825`, `1917`, `2106`).
- [x] clear-pages: read scan 283 in full (clear German opening of the 11 July 1632 letter on the Muscovite embassy) and confirmed scan 290 is a blank verso.
- [x] known-keys: checked `targets/`, `catalogue.json`, and `arkivbank.sqlite`; no prior target existed for `Clm 10406` or Fegraeus 1632; matched to the 1632–1633 Swedish chancery key family (`oxenstierna1633`/`delagardie1632`/`grubbe1632`).
- [x] print: searched web archives and scholarly editions (*AOSB*, *Handlingar rörande Skandinaviens historia*, Halm 1874 p. 131); Halm notes the cipher with interlinear glosses, and no printed edition of these two 11/21 July 1632 letters to Camerarius was located.
- [x] key-rebuild: reconstructed the full 4×6 boustrophedon matrix (`12–83`), null block (`84–99`), 16 function signs, and 43 nomenclator codes in `key.tsv` directly from the scans and sibling attestations.
- [x] retry: verified deterministic replay via `decode.py` and `verify_replay.py` (`397/404 = 98.27%` tokens mapped; `158/171 = 92.4%` cipher words read as sense, letter 2 `118/125 = 94.4%`: *gunter*, *enhusen* and *kricks* (289_L23, L25) are whole letters without sense here; bare-run Swedish matched-control validation passed).
