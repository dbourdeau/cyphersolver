# Russo-Chinese Bank Figure Code A (Pokotilov, 1900) — Seven Proposed New Codebook Values

This note documents **7 newly proposed four-digit codebook entries** (accounting for **8 of 1,230 cipher units** across 23 telegrams) for the Russo-Chinese Bank Figure Code A used by Dmitri Pokotilov in Peking between 28 May and 12 June 1900 (Politisches Archiv des Auswärtigen Amts, RZ 201/18497, images 293–377; catalogue `#12517–#12544`, Code A subset).

## Attribution and Scope

- **Everything outside these 7 values**—the transcriptions of all 23 telegrams, the 100-entry even/odd Julian day two-digit prefix bijection, the grammatical prefix system (`0–9`), the 525 reconstructed codebook entries, and the full decipherments/translations—is the work of **George Lasry** at *The WWI Cipher Repository*: <https://www.ww1ciphers.com/code/russo-chinese-bank-1900>.
- Because George Lasry's terms reserve his reconstructed code tables and decryptions, **none of his table rows, day-prefix mappings, or readings are copied here**. This directory contains only our 7 proposed additions (`new_values.tsv` and this note). The maintainers replaced the neighbouring values that the evidence rests on with a link to his page (28 December 2026): to follow each "place in codebook order", open his table there.
- We plan to share these 7 proposed values with George Lasry so he can review them and, if verified, incorporate them into his repository.
- **Verification notice**: No human has checked these readings against the original PAAA scans or archival Russian clear copies.

## Summary of the 7 Proposed Values (8 of 1,230 units)

See [new_values.tsv](new_values.tsv) for the machine-readable table.

| Odd 4-digit | Even 4-digit | Observed token(s) | Russian (1900) | English | Telegram(s) / Catalogue ID | Occurrences |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `0851` | `9351` | `29351` | `отецъ` | father | `img375` (`#12543`) | 1 |
| `2438` | `7738` | `27738` | `наслѣдникъ` | heir apparent | `img375` (`#12543`) | 1 |
| `6168` | `4068` | `6168` (×2) | `можетъ` | (he/it) can, may | `img367` (`#12540`), `img373` (`#12541`) | 2 |
| `7006` | `3106` | `3106` | `Пу-` | Pu- (syllable in Puxing) | `img375` (`#12543`) | 1 |
| `7125` | `3025` | `67125` | `полученіе` | receipt | `img307` (`#12523`) | 1 |
| `8204` | `0204` | `8204` | `до сихъ поръ` | so far, until now | `img293` (`#12517`) | 1 |
| `8784` | `0784` | `8784` | `приказаніе` | order, instruction | `img326` (`#12529`) | 1 |

---

## Detailed Evidence and Counter-Arguments

### 1. `0851` (odd) / `9351` (even) — `отецъ` ("father")

- **Telegram & catalogue ID**: `img375` (`#12543`), dated 10 June 1900 (even Julian day; Pokotilov No. 391, to the Minister of Finance, St. Petersburg). Observed as `29351` (prefix `2` = genitive singular, root `9351` → odd base `0851`).
- **Place in codebook order**: Page `08` (odd) / `93` (even), Russian `от-` section. In 1900 Russian alphabetical order, `отецъ` falls between two neighbouring entries of George Lasry's table on this page, directly before the second (see his page).
- **Historical source**: Imperial edict of 10 June 1900 (14th day of the 5th lunar month, Guangxu 26) appointing Zaiyi, Prince Duan (端郡王載漪), as chief director of the Zongli Yamen. Contemporary European diplomatic dispatches routinely identified Prince Duan by his court relationship as "the father of the Heir Apparent" (his son Pujun having been designated *Da'age* / Heir Apparent in January 1900).
- **Surrounding sentence (in our own words)**: Pokotilov reports the 10 June imperial decree naming Prince Duan—identified here as the father of the heir apparent—to head the Zongli Yamen alongside three newly appointed ministers (Qixiu, Puxing, and Natong), noting that the first two are vehemently anti-foreign.
- **What would speak against it**:
  - Single occurrence across all 23 telegrams; there is no second independent context to cross-check the value.
  - The reading is coupled with `2438`/`7738` (`наслѣдникъ`) immediately following it (`29351 27738`), so both entries rest on the same historical identification of Prince Duan rather than independent attestations.
  - Numerically, any other Russian noun of the same alphabetical range would also satisfy the alphabetical slot, even though none fits Prince Duan's title historically.

### 2. `2438` (odd) / `7738` (even) — `наслѣдникъ` ("heir apparent")

- **Telegram & catalogue ID**: `img375` (`#12543`), dated 10 June 1900 (even Julian day; Pokotilov No. 391). Observed as `27738` (prefix `2` = genitive singular, root `7738` → odd base `2438`).
- **Place in codebook order**: Page `24` (odd) / `77` (even), Russian `на-` section. In 1900 Russian alphabetical order, `наслѣдникъ` comes before the next entries of George Lasry's table on this page (see his page).
- **Historical source**: Same 10 June 1900 Zongli Yamen appointment edict (Prince Duan as father of the Heir Apparent Pujun).
- **Surrounding sentence (in our own words)**: Directly following `29351` in Pokotilov's 10 June report on the Zongli Yamen reshuffle, `27738` supplies the genitive noun ("of the heir apparent") qualifying Prince Duan immediately before his name and title.
- **What would speak against it**:
  - Single occurrence across all 23 telegrams.
  - Coupled with `0851`/`9351` (`отецъ`); if Pokotilov used a different court epithet for Prince Duan, both entries would need revision.
  - No lower alphabetical anchor on page `24` below `2438` is attested in the corpus, so the alphabetical window is relatively wide.

### 3. `6168` (odd) / `4068` (even) — `можетъ` ("(he/she/it) can, may")

- **Telegram & catalogue ID**: Occurs twice on 9 June 1900 (odd Julian day):
  - `img367` (`#12540`, Pokotilov No. 12, to Wentzel, Chinese Eastern Railway Board, St. Petersburg).
  - `img373` (`#12541`, Pokotilov No. 388, to the Minister of Finance, St. Petersburg).
  Observed as unprefixed `6168` in both telegrams.
- **Place in codebook order**: Page `61` (odd) / `40` (even), Russian `мо-` section. It sits between two entries of George Lasry's table (see his page). Their order indicates grouping under the verb *мочь*, not a strict alphabetical place.
- **Historical source**: Two events of 9 June 1900: in `img373`, the Empress Dowager Cixi and the Guangxu Emperor returned to Peking from the Summer Palace after roughly two months; in `img367`, the Zongli Yamen complained to the Russian Minister (M. N. de Giers) about an alleged railway order expelling Japanese residents from Harbin.
- **Surrounding sentences (in our own words)**:
  - In `img367`, Pokotilov reports that the Russian Minister declined to get involved in the Harbin expulsion complaint and said he *can* only ask Jugovich what the matter is about.
  - In `img373`, after reporting the imperial court's return from the Summer Palace, Pokotilov expresses hope that this *may* have a favorable effect on the situation.
- **What would speak against it**:
  - In `img367`, the two groups immediately after `6168` and "only" (`5388 1513`) remain undecoded, so the governed infinitive verb is not directly confirmed by plaintext.
  - In `img373`, the phrasing is telegraphic (no explicit infinitive such as "exert/have" before "gratifying influence"), so another form of *мочь* (e.g., *мочь* or *могло бы*) cannot be excluded with certainty.
  - Both occurrences fall on the same odd Julian day, so the even-day counterpart `4068` is inferred from the day-prefix table rather than directly observed.

### 4. `7006` (odd) / `3106` (even) — `Пу-` (syllable *Pu-*, first syllable of Puxing / *Пу-синь*)

- **Telegram & catalogue ID**: `img375` (`#12543`), dated 10 June 1900 (even Julian day; Pokotilov No. 391). Observed as `3106` (even root → odd base `7006`), immediately preceding the syllable group for the second half of the name (see George Lasry's page).
- **Place in codebook order**: Page `70` (odd) / `31` (even), a page for which no other entry is attested in the corpus.
- **Historical source**: Same 10 June 1900 imperial edict naming Qixiu (啓秀), Puxing (溥興), and Natong (那桐) as new ministers of the Zongli Yamen under Prince Duan.
- **Surrounding sentence (in our own words)**: In `img375`, Pokotilov enumerates the three officials appointed to the Zongli Yamen alongside Prince Duan; `3106` forms the first syllable of the second appointee's name (*Pu-* + *-hsing* = Puxing).
- **What would speak against it**:
  - Single occurrence across all 23 telegrams.
  - Because no other groups on page `70` (`31` even) appear in the corpus, there is no alphabetical bracketing to verify that page `70` is a syllabic or `Пу-` section.
  - Without additional page-`70` attestations, we cannot be sure whether `7006` is a general syllable *Пу-* or a specialized proper-name entry.

### 5. `7125` (odd) / `3025` (even) — `полученіе` ("receipt")

- **Telegram & catalogue ID**: `img307` (`#12523`), dated 30 May 1900 (odd Julian day; Pokotilov No. 10, to Wentzel, Chinese Eastern Railway Board, St. Petersburg). Observed as `67125` (prefix `6` = prepositional singular, root `7125`).
- **Place in codebook order**: Page `71` (odd) / `30` (even), Russian `по-` section, directly after the entry for the verb "to receive" in George Lasry's table (see his page). This rests on **headword / morphological-family grouping** after that verb, **not** strict alphabetical order (since `е` precedes `и` in Russian).
- **Historical source**: Chinese Eastern Railway administrative correspondence (May 1900) concerning official circulars to arrest the perpetrators of the murder of Legasov and others.
- **Surrounding sentence (in our own words)**: In `img307`, Pokotilov writes to Wentzel that an undecoded party (`[cephalopod]`) officially notified him *of the receipt* of additional circulars aimed at capturing those responsible for killing Legasov and others.
- **What would speak against it**:
  - Single occurrence across all 23 telegrams; the even-day code `3025` is unattested.
  - Because `полученіе` precedes `получить` alphabetically, the assignment depends on the codebook placing derived verbal nouns immediately after their base verb (a pattern seen elsewhere in the book, e.g. verb + derived form, but not guaranteed at every slot).
  - Another derivative of *получить* (such as a participial or imperfective form) could theoretically occupy `7125`, though the preceding preposition *о*, prepositional-case prefix `6`, and following genitive plural ("of additional circulars") point strongly to the noun *полученіе*.

### 6. `8204` (odd) / `0204` (even) — `до сихъ поръ` ("so far, until now")

- **Telegram & catalogue ID**: `img293` (`#12517`), dated 28 May 1900 (odd Julian day; Pokotilov No. 365, to the Minister of Finance, St. Petersburg). Observed as unprefixed `8204`.
- **Place in codebook order**: Page `82` (odd) / `02` (even), Russian `до-` section. Sits in strict alphabetical order between two entries of George Lasry's table (see his page), the standard position for fixed `до` phrases in 19th-century Russian telegraphic codebooks.
- **Historical source**: Outbreak of Boxer attacks on the Peking–Hankow railway (Paotingfu and Lukouchiao stations burned on 28 May 1900).
- **Surrounding sentence (in our own words)**: After reporting that anti-Christian bands destroyed the line near Paotingfu and burned Lukouchiao station, Pokotilov relays a report to the Minister about major events, adding that *so far* no incidents have `[2724]` (undecoded verb).
- **What would speak against it**:
  - Single occurrence across all 23 telegrams; the even-day counterpart `0204` is unattested.
  - Both the preceding clause (`3780`, `9736`, `11896`) and the negated verb immediately after `8204` (`2724`) are undecoded, leaving the sentence partially open.
  - Five slots lie between the two known neighbours, so another short `до` phrase (e.g., *до настоящаго времени*, *до тѣхъ поръ*) or a word like *добавить* could also fit alphabetically.

### 7. `8784` (odd) / `0784` (even) — `приказаніе` ("order, instruction")

- **Telegram & catalogue ID**: `img326` (`#12529`), dated 3 June 1900 (odd Julian day; Pokotilov telegram to the Minister of Finance, St. Petersburg). Observed as unprefixed `8784` (accusative singular matching nominative for a neuter noun).
- **Place in codebook order**: Page `87` (odd) / `07` (even), Russian `при-` section. Sits in strict 1900 Russian alphabetical order between two entries of George Lasry's table (see his page).
- **Historical source**: Railway disruptions between Tientsin and Peking on 3 June 1900 during the Boxer crisis.
- **Surrounding sentence (in our own words)**: At the end of `img326`, Pokotilov notes that the British railway section chief (`[64083]`) received an *order* from an undecoded issuer (`[almsdeed]`) not to `[1504]`.
- **What would speak against it**:
  - Single occurrence across all 23 telegrams; the even-day code `0784` is unattested.
  - Three neighboring groups in the same short sentence (`64083`, `almsdeed`, `1504`) remain undecoded, limiting contextual confirmation.
  - Eleven slots separate the two known neighbours; while the preceding verb "received" favors a noun over a verb like *приказать*, another `прик-` noun cannot be ruled out completely without the original codebook.

---

## Remaining gaps

- **122 of 1,230 cipher units** across the 23 Figure Code A telegrams remain undecoded (including several groups directly adjacent to our proposed values: `5388` and `1513` in `img367`; `2724` in `img293`; `64083`, `almsdeed`, and `1504` in `img326`; `cephalopod` in `img307`).
- Six of the seven proposed values occur only once in the 23-telegram corpus (`6168` occurs twice, both on the same odd Julian day), so none of the seven has yet been cross-confirmed on both an odd and an even Julian day.
- No original copy of the Russo-Chinese Bank Figure Code A codebook or archival Russian clear-text copies of Pokotilov's 1900 Ministry of Finance / Chinese Eastern Railway dispatches have been consulted to confirm the exact Russian wording.

## Escalation

- **Contact George Lasry**: Share these 7 proposed values and their evidence with George Lasry (<https://www.ww1ciphers.com/code/russo-chinese-bank-1900>) for independent review and possible inclusion in his table (and, if he grants explicit permission to mirror his table in this repository, a full reproducible package can be revisited later).
- **Archival clear-copy check**: Checking Russian Ministry of Finance / Chinese Eastern Railway archives (RGIA, St. Petersburg) or published Boxer Rebellion diplomatic document collections for Pokotilov's May–June 1900 dispatches would decisively confirm these 7 values and resolve the remaining 122 open groups.
- **Human verification**: Have a Russian-speaking reviewer check the proposed 1900 orthography, grammatical prefixes, and PAAA scans (`RZ 201/18497`, images 293, 307, 326, 367, 373, 375).
