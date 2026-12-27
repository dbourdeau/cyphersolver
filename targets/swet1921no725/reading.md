# SWET Radiogram No. 725 — Russian Reading (2 August 1921, Catalogue #12697 / #9187)

**Route:** Stefan Brodowski (Berlin, relaying Ionov) → Georgy Chicherin (Moscow, for Lev Kamenev)  
**Primary Witness (`#12697`):** NARA, RG 59, Central Decimal File 861.00, M316, roll 44, frame 0498 (lower message: `AUGUST 4th 1921 / FROM BERLIN TO MOSCOW / TSCHITSCHERIN MOSKAU / FUNKSPRUCH Nr 725 VOM 2 AUGUST 1921 -SWET-`, signed `BRODOWSKI.`).  
**Sibling Polish Witness (`#9187`):** CAW-WBH, NDWP Division II, I.301.8.660, part 2, PDF pp. 77–78 (ff. 216–217), handwritten relay 25 (`funkspruch nr. 225 [for 725] vom 2 august 1921 swet`, signed `Brodowski`).  
**Key:** Frozen `targets/swet1921/key.tsv` (unchanged) + 29-column transposition **Order `028`** (`order_028.txt`).

---

## Unedited Mechanical Output (`decryption.txt`, NARA M316-044-0498)

> `"каменеву".прошуответананомерасемьодиншестьисемьдваодинчерныеибелыеелементыразныхоттенковначенаютпримазыватьсякделупомощи.мыбессильныввидуотсутствиясвязисвашимкомитетом.помимоответананашителеграммыважноускоритьприездвашихделегатовособеннот."горького"."ионов".`

---

## Word-Divided Russian Reading (with minimal bracketed restoration)

⟨Чичерину, Москва · Функшпрух № 725 от 2 августа 1921 · из Берлина · SWET⟩

«Каменеву». Прошу ответа на номера семь один шесть и семь два один. Чёрные и белые элементы разных оттенков нач[и]нают примазываться к делу помощи. Мы бессильны ввиду отсутствия связи с вашим комитетом. Помимо ответа на наши телеграммы, важно ускорить приезд ваших делегатов, особенно т. «Горького». «Ионов».

⟨Бродовский⟩

---

## Strict Verbatim Whole-Word Count

- **Unedited NARA M316-044-0498 (`decryption.txt`):** **44 / 45 words stand whole verbatim (`97.78%`)**, with **`0 / 178` unmapped signs (`?`)** and **zero transmission corruptions** across all 356 payload digits.
- **Orthographic / encoding notes:**
  - `елементы` (*элементы*) and `черные` (*чёрные*): counted as exact under `targets/swet1921/key.tsv`, because the frozen SWET-RU table contains neither `э` nor `ё` and systematically maps both to `е` (cf. `обетом` in `brodowski1921no582/reading-586.md`).
  - `наченают` (*начинают*): counted conservatively as the **1 non-verbatim word** (`44/45 = 97.78%`). It is not a transmission or transcription error: both independent witnesses — NARA M316-044-0498 (`#12697`, printed `16862`) and CAW-WBH I.301.8.660/2 (`#9187`, handwritten `16862`) — carry the exact same dinome `63=че` (likely reflecting either colloquial orthography or the encoder choosing the single-sign syllable `63=че` since `key.tsv` has no `чи` sign).
- **WWI Cipher Repository OCR correction:** The online `ww1ciphers.com` transcript of `#12697` misreads printed `I6862` (line 4, group 4) as `16662` (which changes `48=на` to `46=о`, producing `оченают`) and misreads `40000.-` as `400001`. Direct visual inspection of zoomed crops of `M316-044-0498.jpg` confirms the printed digits are `16862` and `40000.-`, matching CAW-WBH `#9187` (`16862`, `40000`).
