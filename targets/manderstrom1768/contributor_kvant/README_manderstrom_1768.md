# Christopher Manderström to Duke Karl (27 October 1768) — Swedish 9×29 Syllabary Cipher
**Archive:** Riksarkivet (Sweden), *Kungliga arkiv – Hertig Karl d.y.*, `SE/RA/710003/03/010/K 370` (`A0073765`, images `00039–00040`, Public Domain Mark)  
**IIIF Links:**
- `https://lbiiif.riksarkivet.se/arkis!A0073765_00039/full/max/0/default.jpg`
- `https://lbiiif.riksarkivet.se/arkis!A0073765_00040/full/max/0/default.jpg`
**Prior catalogue check:** 0 hits in DECODE (415 Swedish entries) and 0 hits in Cyphersolver (`A0073765`, `K 370`, `Manderstrom`).  
**Credit:** Viktor Kvant (`@Precatio`, *Arcana regni* / *Chifferverkstad*)  
**Tools:** Independent dual-reader transcription (162/162 = 100.0% agreement), local Python verification (`skript/manderstrom_1768.py`), AI vision/text assistance verified against Riksarkivet IIIF scans.

## Historical Context
Dated *Stockholm d. 27. Oct. 1768*, Chamberlain **Christopher Manderström** (later Court Marshal to Queen Sofia Magdalena, 1772–1781) writes in plaintext (`00039–00040_L`) to 20-year-old **Duke Karl** (later King Karl XIII) about visiting Stockholm goldsmith **Per Suther's** workshop (run by *Hr. Halk*) for an urgent jewel commission. On the facing page (`00040_R`), he appends a 12-line Swedish 3-digit cipher with contemporary interlinear glosses reporting on a secret gift—*"the cross and the star"*—sent to Duke Karl's forbidden love **`B.H.`** (**Brita Margareta Horn af Ekebyholm**, born 24 Oct 1745, three days before the letter) from *"an absent friend who never forgets his B.H."* without naming Karl (`C.`).

## Key Architecture & Statistical Verification
- **9×29 alphabetical grid (`101–929`):** All 55 unique codes end in `01–29` (0 codes in `30–99`). Row `1xx` holds `U`-syllables (`101=Up`, `106=ut`) and personal codes (`121=C.`, `125=B.H.`). Rows `201–909` run strictly alphabetically `a → v` (**Kendall τ = 0.9922**, null `0.0035 ± 0.0973`, **z = +10.16**, `1,000/1,000` random permutations beaten).
- **Word separators / nulls:** Every Swedish word is separated by one of four 3-char groups: `x0x` (16×), `000` (12×), `xxx` (10×), `0x0` (8×).
- **Diacritics over digits:** Swedish `°` and `¨` are written directly above 3-digit codes (`817° = rå`, `708¨ = nä`, `626¨ = lö`).
- **Two 1768 scribal slips proving the grid:**
  1. In *henne* (`L06`: `506 507 323`), Manderström wrote `507` instead of `707` (`nn`, cf. *kunnat* `620 707 224`) — exact same column `07`, row `5` instead of `7`.
  2. In *korset* (`L07`: `619 818 825 829`), he wrote `818` (`re`, cf. *bref* `301 818 420`) instead of `815` (`r`), literally spelling *koreset*.

## Line-by-Line Transcription & Gloss (`A0073765_00040_R`)
| Line | Cipher tokens (162/162 A=B) | Period gloss / reading |
|---:|---|---|
| 1 | `125 000 505 815 0x0 514 427 0x0 403 x0x 620 707 224 000 817° 616 x0x` | B.H. har jag ej kunnat råka |
| 2 | `702 706 x0x 318 429 706 x0x 328 903 815 0x0 703 706 xxx 506` | men dagen efter min hem- |
| 3 | `628 619 628 822 829 000 420 817 706 0x0 101 824 623 xxx 909` | komst från Upsala v- |
| 4 | `815 x0x 514 427 x0x 511 000 822 902 319 706 0x0 716 0x0` | var jag i Staden och |
| 5 | `822 615 521 201 319 xxx 702 316 x0x 909 706 716 000` | skickade med Wanoch |
| 6 | `414 xxx 301 818 420 x0x 904 621 x0x 506 507 323 000` | et bref till henne |
| 7 | `702 316 xxx 619 818 825 829 x0x 716 000 822 904 411 708` | med korset och Stiernan |
| 8 | `706 000 [a. C.] 514 427 x0x 708¨ 628 319 x0x 604 903 829 000` | jag nämde intet |
| 9 | `121 xxx 106 217 000 224 x0x 319 829 x0x 909 815 x0x` | C., utan at det var |
| 10 | `420 817 706 000 408 xxx 420 817 706 909 815 217` | från en frånvarande |
| 11 | `319 xxx 909 706 000 822 724 0x0 213 316 819 427 xxx` | vänn som aldrig |
| 12 | `427 626¨ 629 411 0x0 822 604 000 125 x0x [a. D. u]` | glömmer sin B.H. |

## Word Count & English Translation
- **Words:** `46 / 46` sure (`100.0%`, `0` holes; all 46 words confirmed by both contemporary interlinear gloss and reconstructed 9×29 key).
- **Swedish:** *"B.H. har jag ej kunnat råka men dagen efter min hemkomst från Upsala var jag i Staden och skickade med Wanoch et bref till henne med korset och Stiernan [a. C.] jag nämde intet C., utan at det var från en frånvarande vänn som aldrig glömmer sin B.H. [a. D. u]"*
- **English:** *"I have not been able to meet B.H., but the day after my return from Uppsala I was in town and sent by Wanoch a letter to her with the cross and the Star [a. C.]. I did not mention C., only that it was from an absent friend who never forgets his B.H. [a. D. u]."*
