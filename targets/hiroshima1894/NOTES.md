# Hiroshima 1894: Urgent 5th Division cipher telegram on Chinese-language interpreters (JACAR C06060726600)

Status: **read in part, open avenues** (strict Cyphersolver 19 Nov 2026 rule: **29/34 sure words = 85.3%** [or **28/33 = 84.8%** in a 33-word split]; with the 3 Δ=0 intra-word slips `フ[ソ]ク`, `[ベ]ムリ`, `ツウ[ベ]ム` emended, **32/34 = 94.1%**, leaving only the 7-unit regiment qualifier `[... 2]` = raw `ダイツウホエ` unresolved). Transcription verified 100% sign by sign on native 3310×4680px PNGs rendered from the JACAR PDF.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Document

| Field | Value |
|---|---|
| Reference | **JACAR C06060726600**, frames **0873–0874** (2 pages, 3310×4680px) |
| Series / Call no. | 大本営-日清戦役電報綴-M27-3-115 (NIDS, Ministry of Defense / 防衛省防衛研究所) |
| JACAR title | `６月６日 東郷少佐発 寺内大佐宛` *(cataloguing error: sender is **東条少佐**＝東条英教, not 東郷; `作成者名称` correctly reads `東条少佐`)* |
| Date / Time | 6 June 1894 (明治27年6月6日), 11:06 AM sent from Hiroshima (no. 312); received Tokyo Kōjimachi same day (着第11號) |
| Urgency | Urgent (`ウナ` / boxed stamp `至急`) |
| Sender | `ヒロシマ ダイゴシダン シレイブ トウセウセウサ` (Major Tōjō Hidenori, 5th Division HQ, Hiroshima) |
| Recipient | `サンボウホンブ テラウチタイサ` (Colonel Terauchi Masatake, General Staff, Tokyo) |
| Telegraph count | Header `字 114` = **112 visible body units + 2 (`ウナ`) = 114 EXACT** (verified against same-day controls `C06060726300` and `C06060728700`) |
| Images | Not reproduced (JACAR marks images All rights reserved). PDFs inspected locally during analysis. |

## Why this document is confirmed untranslated & complete 6 June chronology

Both frames (0873–0874) contain only the telegraph delivery form and katakana cipher with zero translation sheet or interlinear plaintext. Primary-source cross-verification across `着電綴（一）` (`M27-3-115`) and `発電綴（一）` (`M27-1-113`) establishes the complete exchange:

1. **09:53 AM (`C06060726200`, translation `C06060726100`):** Tōjō → Terauchi (Table 1): asks to attach Major Watanabe (11th Inf. Regt., formerly in Korea) to the brigade.
2. **11:06 AM (`C06060726600`, this target, untranslated):** Tōjō → Terauchi (Table 3): relays Lt. Gen. Nozu's view on attaching Chinese-language interpreters (`支那語ノ通弁若干`).
3. **Afternoon (`C06060725800` / `C06060725900` / `C06060726000`):** Tōjō → Terauchi: awaiting replies on both "Major Watanabe" and "the Chinese-language interpreters" (`過刻電報ニテ問合セタル渡辺少佐ノ事ト支那語通弁ノ事トニ関スル返事ヲ待チ居レリ`).
4. **16:35 (`C06060666600`, frames 0020–0021, `発電綴（一）`, verified from PDF):** Terauchi → Tōjō (Table 7, with interlinear plaintext & kanji draft): **`支那語ノ通弁ハ本部ニ於テ仕向ケル筈、別ニ心配ヲ要セズ`** (kanji draft: `支那語ノ通弁ハ本部ニ於テ仕向ル別ニ心配ヲ要セズ`). This is the exact original reply referenced in `C06060667100`. Because Terauchi simply stated Headquarters would supply the interpreters, it does not name the regiment mentioned at the end of `C06060726600`.
5. **18:45 (`C06060666700`):** Terauchi → Tōjō (Table 7): reply on Major Watanabe.
6. **22:45 (`C06060667100`, verified from PDF):** Terauchi → Tōjō (Table 1): `渡辺ノコト支那語通弁ノコトハ既ニ返事セリヨリ返レ`.
7. **7 June, 10:40 AM (`C06060667300`):** IGHQ → 6th Div. Commander Kuroki: urgently summons Captain **小澤徳平** (company commander, 13th Inf. Regt., Kumamoto; veteran 1888 secret China/Taiwan surveyor for the General Staff) to Tokyo.

## System and key

- **System:** 1877 Imperial Japanese Army kana substitution tables (`隠語表 第一号-第二十二号`, JACAR C09084568800; Satoshi Tomokiyo, Cryptiana, `meijiarmy.htm`; see also `targets/kagoshima1879/`).
- **Table used:** **Table 3** (`ダイサンゴウ` in clear before the opening parenthesis).
- **Shift rule:** `Table n = shift (8 - 2n) mod 44` against the Table 4 reversed-iroha sequence (44 signs, omitting `ヰ オ ヱ ン`). For `n = 3`, **shift = +2 mod 44**, strictly involutory (`enc3(enc3(x)) == x`). Voicing marks (`゛`) pass through unchanged (`リ゛` ↔ `ジ`); `ン` is written `ム` ↔ `ク`.
- **Key file:** `key.tsv`.

## Statistical verification and telegraph-count controls

Run `python3 verify_solution.py` to reproduce every number below:

- **Independent blind Japanese scoring across all 22 Army tables (no reference to our own reading/decryption):**
  - **Independent corpus:** 38 katakana plaintext runs (1,742 base-kana tokens; 689 distinct bigrams; 1,358 distinct trigrams) dynamically loaded from **six other Meiji Japanese targets in this repository** (`ito1894`, `kagoshima1879`, `meiji1874`, `motono1874`, `nagasaki1874`, `shiba1900`; `hiroshima1894` strictly excluded). Every Table 1–22 raw decode of the 93 cipher clusters in `transcription.txt` is scored blindly with add-*k* smoothed 1/2/3-gram log-likelihoods (per character) and Japanese dakuten validity (whether the 9 voiced cipher marks land on valid k/s/t/h-row base kana):
  - **1-gram LL (add-0.5):** **#1 = Table 3 (`-3.4628`, z = `+2.70`)** vs #2 Table 21 (`-3.7539`), margin `+0.2912`.
  - **2-gram LL (add-0.25):** **#1 = Table 3 (`-3.2667`, z = `+4.13`)** vs #2 Table 17 (`-4.0963`), margin `+0.8296` per bigram (92-bigram likelihood ratio ≈ $e^{76.3} \approx 1.4 \times 10^{33}$).
  - **3-gram LL (add-0.1):** **#1 = Table 3 (`-3.5598`, z = `+4.18`)** vs #2 Table 6 (`-3.8372`), margin `+0.2774`.
  - **Japanese dakuten validity:** **Table 3 is the only table achieving `9/9` (100%) valid Japanese dakuten** across all 22 tables (next best: Table 4 at `8/9`; all others `0/9`–`7/9`).
  - **Extended blind 2-gram control (all 44 shifts + 1,000 random 44-sign alphabets, seed 18940606):** Table 3 (shift `+2`) = **`-3.2667`** vs next best of 44 shifts = **`-4.0963`** (shift 18) and max of 1,000 random alphabets = **`-3.9284`**.

| Rank (2-gram) | Table | Shift | 1-gram LL | 2-gram LL | 3-gram LL | Valid dakuten | Raw preview (first 18 clusters) |
|---:|---:|---:|---:|---:|---:|---:|---|
| **1** | **3** | **2** | **-3.4628** | **-3.2667** | **-3.5598** | **9/9** | `シナゴノツウベムジヤクカムヲリヨダム` |
| 2 | 17 | 18 | -3.9809 | -4.0963 | -3.9580 | 3/9 | `ウホヨ゙リハチア゙トヴルヌモトシユセズト` |
| 3 | 7 | 38 | -3.8289 | -4.1085 | -3.9132 | 2/9 | `ニケミ゙テヤエガコニ゙サアラコネレムヴコ` |
| 4 | 2 | 4 | -4.1009 | -4.2498 | -3.9339 | 4/9 | `メツゲムレラニ゙ナメ゙ノウヲナヌトワガナ` |
| 5 | 1 | 6 | -4.2941 | -4.2961 | -3.8652 | 1/9 | `キレヤ゙ナヨネロ゙ツギムラヌツチホルヺツ` |
| 6 | 14 | 24 | -4.1820 | -4.3156 | -3.8700 | 3/9 | `ソセリ゙ハヒロマ゙イゾホニキイアコユメ゙イ` |
| 7 | 18 | 16 | -4.4481 | -4.3642 | -3.8963 | 5/9 | `クトレ゙ルホヌギリグワヲスリモミイロ゙リ` |
| 8 | 5 | 42 | -4.2774 | -4.3728 | -3.9044 | 4/9 | `スノザケムマヌ゙ヤズコフソヤタワツネ゙ヤ` |
| 9 | 9 | 34 | -4.0606 | -4.3802 | -3.9179 | 6/9 | `チテゼユコキゾサヂミメクサウナヤマ゙サ` |
| 10 | 4 | 0 | -4.1315 | -4.3811 | -3.9203 | 8/9 | `モムデヤナクヂノモ゙ケマタノカルレゾノ` |
| 11 | 19 | 14 | -4.0633 | -4.3893 | -3.9174 | 1/9 | `マリヅワトヲメ゙ルマ゙ヨカロルスヒハニ゙ル` |
| 12 | 11 | 30 | -4.0023 | -4.3977 | -3.9245 | 3/9 | `ヲユバヒサシラ゙ミヺセモフミマノコエ゙ミ` |
| 13 | 13 | 26 | -4.0063 | -4.4063 | -3.8577 | 7/9 | `タヒドイミスグセダハロアセエケサギセ` |
| 14 | 15 | 22 | -3.9521 | -4.4289 | -3.8653 | 5/9 | `ネイル゙ホセニブハネ゙トヘメハキテミジハ` |
| 15 | 8 | 36 | -3.9502 | -4.4319 | -3.8628 | 7/9 | `ヘコビサケアダテベユキウテラツノグテ` |
| 16 | 20 | 12 | -4.0041 | -4.4428 | -3.8670 | 6/9 | `フルナ゙ヨリカジワブレタニワロセホベワ` |
| 17 | 21 | 10 | -3.7539 | -4.4468 | -3.9047 | 5/9 | `エワム゙レルタモ゙ヨエ゙ツソヘヨニイトヂヨ` |
| 18 | 10 | 32 | -4.4166 | -4.4472 | -3.8578 | 3/9 | `ヌサイ゙ミテメネ゙ユヌ゙ヒシマユクムケブユ` |
| 19 | 22 | 8 | -4.3970 | -4.4527 | -3.8458 | 4/9 | `アヨノ゙ツワソズレア゙ナネチレヘハリヌ゙レ` |
| 20 | 12 | 28 | -4.1146 | -4.4635 | -3.8976 | 2/9 | `カミボセユモヴヒガイスエヒフヤテア゙ヒ` |
| 21 | 16 | 20 | -4.0239 | -4.5276 | -3.8842 | 2/9 | `ラハヷトイヘエ゙ホラ゙リチシホメサヒモ゙ホ` |
| 22 | 6 | 40 | -4.4069 | -4.5783 | -3.8372 | 0/9 | `ロヤユ゙コノフヺケロ゙テエネケソヨナラ゙ケ` |

- **Telegraph character-count rule verified on three same-volume telegrams (`日本政府電信送達紙`):**
  1. **Dakuten blank-row grid rule:** On both `C06060726300` and `C06060726600` (written by the exact same Tokyo clerk on 6 June 1894), every dakuten (`゛`) or handakuten (`゜`) occupies the immediately following grid cell as a blank row, so each 10-row column represents exactly 10 telegraph units. This independently confirms all 11 dakuten positions on `C06060726600` (including `p1(2,10)` `リ゛` carrying to `p1(3,1)` blank, and `p2(1,9)` `デ` occupying `p2(1,10)` blank) and proves `p1(5,2)` `ク` and all of `p2` col 2 have zero dakuten.
  2. **Urgency prefix `ウナ` (+2 units) is included in header `字`:**
     - `C06060728700` (8 June, Table 3, ordinary, **no `ウナ`**): `ダイサンゴウ(シクリ゛リヒアノテニウモ゛ノニクユロメ)` = 29 body units = header **`二九` (29)** exact.
     - `C06060726300` (6 June 20:30, Table 1, **urgent `ウナ`**): 9 full 10-unit columns = 90 body units + **2 (`ウナ`)** = header **`92`** exact.
     - `C06060726600` (6 June 11:06, Table 3, **urgent `ウナ`**): **112 visible body units** (`ダイサンゴウ` 6+2, `()` 2, p1 cipher 62+8, p2 cipher 31+1) + **2 (`ウナ`)** = header **`114`** exact (**0 net dropped units**).

## Investigation of `[... 2]` (`デニフノスレ` → raw `ダイツウホエ`)

An initial hypothesis read `デニフノスレ` (7 units) as `ダイジウホヘイ` (第十歩兵, 9 units) via two dropped telegraph units (`リ゛→フ`, `d = 1`, +1; `セニ→レ`, `d = 6`, +1). Follow-up primary-source verification **falsified** the dropped-unit count argument and found **no** historical support for the 10th Infantry Regiment:

1. **Count falsification:** `C06060726300` proves `ウナ` (+2) already closes `112 + 2 = 114` with **zero** net dropped units. Thus the original cipher string for `デニフノスレ` was almost certainly **7 units**, not 9.
2. **Orthographic check:** On the exact same day (`C06060726300`), Hiroshima 5th Division HQ spelled `歩兵` as full 3-kana `ホヘイ` (and `騎兵`=`キヘイ`, `工兵`=`コウヘイ`), never 2-kana `ホエ`.
3. **Meiji 27 officer roster audit (`陸軍現役将校同相当官実役停年名簿 明治27年7月1日調`, NDL PID `2387727`):** All 11 company commanders of the 10th Infantry Regiment (Himeji, 4th Division — 余語征信, 野溝甚四郎, 上野直行, 富士田省三, 上山正友, 片倉千萬多, 下江孝, 岡田利義, 中尾敬, 河島至誠, 臼杵重英) were extracted and cross-checked in JACAR; **none** has any record of China dispatch or Chinese-language training (`C0606082817300` for 下江孝 is an 1898 Okinawa appointment). By contrast, verified Meiji 27 China-hand infantry company commanders were Capt. **小澤徳平** (13th Inf. Regt., Kumamoto — urgently summoned 7 June via `C06060667300`) and Capt. **牧野留五郎** (6th Inf. Regt., Nagoya), neither of whose regiment numbers (`第十三`, `第六`) fits `デニフノスレ`.
4. **Terauchi's reply (`C06060666600`):** Did not mention any regiment or officer.

Accordingly, `デニフノスレ` (`ダイツウホエ`) is kept explicitly marked as **`[... 2]`** pending access to the Hiroshima sending draft.

## Reading

See `reading.md` and `translation.md`:

> 支那語ノ通弁若干ヲ旅団ニ附[属]シ遣リテ[便]利ナルベシトノ師団長ノ考エナリ。此ノ事ニツイテ考エアルヤ。通[弁]ハ[... 2: 生復号「ダイツウホエ」]聯隊ノ中隊長中ニアリ。

## Transcription doubts

Every glyph flagged during initial pass and verification was inspected enlarged (2×, nearest-neighbor, **no overlay**) on `sheet_p1_key.png`, `sheet_p1_rest.png`, and `sheet_p2_all.png` (from native 3310×4680px PDF renders) and checked against Table 3 decode and the 10-unit-per-column grid rule:

- `リ゛` (`p1 col 2 row 10`, missed in initial 1-turn draft) - read: `リ゛` (Table 3 → `ジ`); checked: image, decode, grid; two unmistakable parallel dakuten strokes at upper-right, carrying its blank dakuten slot to `p1 col 3 row 1`, giving `ジヤクカム` (`若干`, "several").
- `ク` (`p1 col 4 row 1`, misread as `リ` in draft notes) - read: `ク` (Table 3 → `ム`); checked: image, decode; single angled hook and straight diagonal sweep with zero left vertical stroke, giving `リヨダムニ` (`旅団ニ`).
- `ユ` (`p1 col 4 row 4`) - read: `ユ` marked with deliberate small `×` beneath right bar (emended to `コ` → `ソ` in reading); checked: image, decode, grid; visually `ユ` with crisp dark `×` directly below-right, raw decode `フヲク`, emended `フ[ソ]ク` (`附属`), Δ=0 units.
- `タセイクシ` (`p1 col 4 rows 9–10, col 5 rows 1–3`) - read: `タ セ イ ク シ` (zero dakuten, confirmed by zero blank rows in col 4 and rows 1–5 of col 5; emended `セ イ` → `ゼ` = `ベ` in reading); checked: image, decode, Morse, grid; Wabun Morse `ゼ` (`.---. ..`) → `セイ` (`.---. .-`) is a single dot→dash slip (`d = 1`, Δ=0 units).
- `ク` (`p1 col 6 row 10`) - read: `ク` (Table 3 → `ム`); checked: image, decode; smeared/re-inked double stroke, confirmed `ク` by context `カムガエ`.
- `ソ _ モ` (`p1 col 7 rows 8–10`) - read: `ソ モ` (row 9 blank is vertical spacing, no dakuten on `ソ` → `コノコト`); checked: image, decode, count (`112 + 2 ウナ = 114` confirms `コノコト` has zero dakuten).
- `ニ` (`p1 col 8 row 3`, `p2 col 2 row 1`, `p2 col 2 row 9`, `p2 col 3 row 4`) - read: `ニ` (Table 3 → `イ`); checked: image, decode; compact low flat `乙`-like sign, cleanly distinct from tall `シ`, crossbarred `ヒ`, and plain `レ`.
- `フ` (`p2 col 1 row 3` and `p2 col 2 row 2`) - read: `フ` (Table 3 → `ツ`); checked: image, decode, grid; identical angular `┐` shape on both occurrences; zero dakuten (no blank row below `p2(2,2)`).
- `レ` (`p2 col 1 row 5` and `p2 col 2 row 5`) - read: `レ` (Table 3 → `エ`); checked: image, decode, grid; both are clean sweeping `L` shapes with no crossbar. In `p2(1,5–6)`, `レ イ` stands for `ゼ` (`ツウ[ベ]ム`, `d = 3`, Δ=0 units). In `p2(2,5)`, `レ` sits inside unresolved `[... 2]`.
- `ロ デ` (`p2 col 1 rows 8–9`) + blank row 10 - read: `ロ デ` (Table 3 → `ハ ダ`; blank row 10 is the standard dakuten slot for `デ`, removing the hallucinated `ウ` of the 1-turn draft); checked: image, decode, grid.
- `ス` (`p2 col 2 row 4`) - read: `ス` (Table 3 → `ホ`); checked: image, decode; textbook looped katakana `ス`, unambiguous.
- `p2 col 4 row 3` - read: closing parenthesis `)` (matches opening `(` at `p1 col 1 row 9`); checked: image, decode, count.

## Remaining gaps

- `p2 col 1 row 9 – col 2 row 5` (`デニフノスレ` → raw `ダイツウホエ`, 7 units, `[... 2]` before `レムタイノチウタイチヨウチウニアリ`) - blocker: needs-physical-access; requires the Hiroshima 5th Division outgoing telegram draft for 6 June 1894, if extant at NIDS, to recover the uncorrupted 7-unit regiment qualifier (`C06060666600` did not echo it and the 1894 officer roster NDL PID `2387727` rules out any documented China-hand among the 10th Infantry Regiment's 11 company commanders).
- `p1(4,4)` (`ユ×`→`コ`), `p1(4,10)–(5,1)` (`セイ`→`ゼ`), `p2(1,5)–(1,6)` (`レイ`→`ゼ`) - blocker: workable; already cleanly settled at Δ=0 telegraph units by context and Morse distance, though the Hiroshima sending draft would give direct documentary confirmation.

## Open avenues

1. **5th Division (Hiroshima) outgoing telegram drafts — confirmed NOT available online on JACAR (25 Dec 2026):** Systematic JACAR searches across NIDS holdings confirm that **no 5th Division HQ outgoing telegram drafts (`発信簿`, `電報原稿`, `発着電`), nor a June 1894 5th Division HQ war diary (`第５師団司令部 陣中日誌`), are digitised or indexed online**:
   - `第５師団 発着電 明治２７年`: **0 hits**; `第５師団 電報原稿`: **0 hits**; `第５師団 発信簿`: **0 hits**.
   - `第５師団 発電綴 明治２７年` / `第五師団 発電綴 明治二十七年`: **1 hit** — only Tokyo IGHQ's own outgoing book (`C06060665800`, `大本営電報綴 / 明治２７年自６月３日至３０日「発電綴（一）」`).
   - `東条少佐 ６月６日`: **12 hits** — all in Tokyo IGHQ files (`発電綴（一）` `M27-1-113` and `着電綴（一）` `M27-3-115`).
   - `第５師団 明治２７年６月６日` (5 hits) and `第５師団司令部 明治２７年 ６月` (43 hits): all Tokyo Ministry of Army / IGHQ records (`陸軍省戦役日記 / 明治２７年６月「完 ２７ ８年戦役日記」` `C06021838000`–`C06021850000`, `日清戦役 / 命令訓令` `C13110302400`).
   - `第５師団 陣中日誌 明治２７年 ６月` (7 hits) and `混成第９旅団 陣中日誌 明治２７年` (4 hits): only logistics errata (`C06062198100`–`C06062200900`, `兵站監部陣中日誌正誤`) and a Dec 1894 engineer depot report (`C06062247600`).
   - Related Tokyo volumes checked: `明治２７年６月「２７、８年戦役諸報告」` (`C06060079800`) and `明治２７年自６月至１２月朝鮮事件綴込雑 陸軍省` (`C06031015500`, e.g., `C06031016400` of 11 June).
   - **Next physical-archive step:** Only an in-person enquiry at the **NIDS Military Archives (防衛省防衛研究所戦史研究センター, Tokyo)** or local Hiroshima archives can establish whether any uncatalogued 5th Division HQ outgoing telegram register for June 1894 survives off-line (and if so, recover the pre-transmission kana of `デニフノスレ` / `ダイツウホエ`).
2. **Personnel-file cross-check:** Check remaining 5th Division company commanders (`歩兵第11・21・12・22聯隊`, extracted from NDL `2387727`) and other divisions' 1894 China-trained captains in NIDS personnel files (`陸軍省大日記`) in case `ダイツウホエ` conceals an officer or unit designation in another regiment.

## Escalation

- [x] siblings: `C06060726100`/`C06060726200` (09:53 Watanabe inquiry), `C06060725800`–`C06060726000` (afternoon follow-up), `C06060666600` (16:35 exact Terauchi reply on interpreters, Table 7), `C06060666700` (18:45 Watanabe reply), `C06060667100` (22:45 confirmation), `C06060667300` (7 June 10:40 Ozawa Tokuhei summon), `C06060726300` (6 June 20:30 urgent Table 1 count control, `90+2=92`), and `C06060728700` (8 June Table 3 count control, `29=29`) all fetched and verified from primary JACAR PDFs.
- [x] clear-pages: none in `C06060726600` (confirmed untranslated).
- [x] known-keys: 1877 Army Table 3 (`C09084568800` / `targets/kagoshima1879/dudout/key.tsv`); independently verified #1 across all 22 tables (1/2/3-gram blind Japanese LL + 9/9 valid dakuten; 2-gram z = `+4.13`).
- [x] print / rosters & outgoing drafts: Meiji 27『陸軍現役将校同相当官実役停年名簿（明治27年7月1日調）』（NDL Digital Collections PID `2387727`, 480 pp. full-text OCR, 334 infantry company commanders）and JACAR searched in full for (a) Hiroshima 5th Division outgoing telegram drafts (`第五師団 発信 / 電報 / 陣中日誌 明治27年6月`: confirmed **not online on JACAR** — only Tokyo General Staff / Army Ministry files `大本営電報綴`, `戦役日記`, `朝鮮事件綴込雑` are digitized), and (b) China-dispatched / Chinese-speaking infantry company commanders across the 10th, 11th, 21st, 12th, 22nd, and all other regiments (confirmed China-hand company commanders in June 1894 are Capt. 小澤徳平 [13th Inf. Regt., summoned 7 June via `C06060667300`] and Capt. 牧野留五郎 [6th Inf. Regt.], neither matching 7-unit `デニフノスレ`).
- [n/a] key-rebuild: Table 3 is exact and complete.
- [x] retry: every filled cell on both frames zoomed 2× without overlay and cross-checked against Table 3, Wabun Morse edit distance, and the 10-unit-per-column grid rule.

## Tools used

- Native PDF-to-PNG rendering via macOS `PDFKit` / `CoreGraphics` (`clang` Objective-C, 3310×4680px grayscale, zero interpolation).
- Enlarged no-overlay glyph contact sheets via `CoreGraphics` nearest-neighbor cropping.
- Verification, statistical controls, Wabun Morse edit-distance checks, and 3-telegram count controls in pure Python 3 (`verify_solution.py`, zero third-party packages).
- Analysis performed with AI assistance (Antigravity); no human independent visual review yet.
