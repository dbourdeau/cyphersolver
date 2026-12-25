# Reading - JACAR C06060726600 (1894-06-06, 東条英教少佐 → 寺内正毅大佐, 第3号暗号電報)

Table 3 (1877 Army kana tables, `key.tsv`). Legend:
- plain kana = direct, unedited output of Table 3 on the transcribed image sign
- `[x]` = high-confidence intra-word emendation (glyph slip or Wabun Morse slip, Δ=0 telegraph units)
- `[... 2]` = unresolved stretch (2 words estimated from raw Table 3 output `ダイツウホエ`, 7 telegraph units)
- Orthography: historical Meiji kana as written (`ム` = `ン`, `エ` = `ヘ/エ`, `チヨウ` = `長/中`); spaces and punctuation added here for readability.

## 1. Raw Table 3 output (segmented, unedited)

```
ダイサンゴウ（
シナゴ ノ ツウベム ジヤクカム ヲ リヨダム ニ フヲク シ ヤリテ ヘニムリ ナルベシ ト ノ シダムチヨウ ノ カムガエ ナリ。
コノ コト ニ ツイテ カムガエ アルヤ。
ツウエニム ハ ダイツウ ホエレムタイ ノ チウタイチヨウ チウ ニ アリ。）
```

## 2. Emended kana reading

```
（第3号）
シナゴ ノ ツウベム ジヤクカム ヲ リヨダム ニ フ[ソ]ク シ ヤリテ [ベ]ムリ ナルベシ ト ノ シダムチヨウ ノ カムガエ ナリ。
コノ コト ニ ツイテ カムガエ アルヤ。
ツウ[ベ]ム ハ [... 2: raw ダイツウホエ] レムタイ ノ チウタイチヨウ チウ ニ アリ。
```

## 3. 文語・漢字仮名交じり読解

> 支那語ノ通弁若干ヲ旅団ニ附[属]シ遣リテ[便]利ナルベシトノ師団長ノ考エナリ。
> 此ノ事ニツイテ考エアルヤ。
> 通[弁]ハ[... 2: 生復号「ダイツウホエ」]聯隊ノ中隊長中ニアリ。

## 4. 現代語訳

> 師団長（野津道貫中将）は、「中国語（支那語）の通訳（通弁）を若干名、旅団に附属させて派遣すれば便利（有用）であろう」という考えである。
> この件について（参謀本部の）考えがあるか。
> 通訳（候補）は[... 2: 生復号「ダイツウホエ」]聯隊の中隊長の中にいる。

## 5. Notes on emendations and unresolved stretch (`[...]`)

| # | Location | Image cipher | Raw Table 3 decode | Reading / Status | Telegraph units | Evidence |
|---|---|---|---|---|---|---|
| 1 | p1 (col 4, row 4) | `ユ`（右下に小「×」印） | `ヲ` (`フヲク`) | `[ソ]` (`フ[ソ]ク` = 附属) | 1 (Δ=0) | Deliberate small `×` mark beneath `ユ` on the native 3310×4680 image; cursive `ユ` closely resembles `コ` (`ソ` in Table 3). |
| 2 | p1 (col 4 row 10 – col 5 row 1) | `セ イ` | `ヘ ニ` (`テヘニムリ`) | `[ベ]` (`[ベ]ムリ` = 便利) | 2 (Δ=0) | `ゼ` (`セ .---.` + `゛ ..`) differs from `セ イ` (`セ .---.` + `イ .-`) by a **single dot→dash Morse slip** (`d = 1`) right before `ク` (`...-`). Same `゛ → イ` slip repeats in #3. Compare `kagoshima1879` doc 1 (`ベンリナラン`). `テハ便利` would add +1 unit (115 ≠ 114), confirming `テ便利`. |
| 3 | p2 (col 1, rows 5–6) | `レ イ` | `エ ニ` (`ツウエニム`) | `[ベ]` (`ツウ[ベ]ム` = 通弁) | 2 (Δ=0) | Identical word `ツウベム` appears cleanly on p1 (col 2, rows 5–9: `フノゼク`). `セ` (`.---.`) lost outer dots → `レ` (`---`), and `゛` (`..`) lengthened one dot → `イ` (`.-`), `d = 3`. |
| 4 | p2 (col 1 row 9 – col 2 row 5) | `デ ニ フ ノ ス レ` | `ダ イ ツ ウ ホ エ` | **`[... 2]` (unresolved)** | **7** | **Empirical count check on same-day urgent sibling `C06060726300` (`ウナ`, header `92` = 90 body + 2 `ウナ`) proves `C06060726600`'s header `114` = 112 visible body + 2 `ウナ` (0 net dropped units).** Therefore the earlier tentative hypothesis `ダイジウ ホヘイ` (第十歩兵, 9 units) is **falsified on unit count** unless two deletions occurred elsewhere (none found), and a full audit of all 11 company commanders of the 10th Infantry Regiment in the Meiji 27 officer roster (NDL PID `2387727`) and JACAR found **zero** China/Chinese-language records. In addition, Hiroshima 5th Division spelled `歩兵` as 3-kana `ホヘイ` (never `ホエ`) in `C06060726300` the same evening. Remaining 7-unit structural possibilities (`ダイシウホエ`? `ダイ[○]ホ[ヘ]`? corrupted regiment designation?) require the Hiroshima sending draft. |

**Exact telegraph-unit verification (verified on 3 same-volume telegrams):**
- Ordinary (no `ウナ`): `C06060728700` = 29 visible body units = header **`二九` (29)** exact.
- Urgent (`ウナ` = +2): `C06060726300` = 90 visible body units (9 full 10-unit columns, 1 blank grid row after every `゛`/`゜`) + 2 (`ウナ`) = header **`92`** exact.
- Urgent (`ウナ` = +2): `C06060726600` = **112 visible body units** (`ダイサンゴウ` 6+2, `()` 2, p1 cipher 62+8, p2 cipher 31+1) + **2 (`ウナ`)** = header **`114`** exact.

## 6. Word count (Read Bar)

Word units (**34 words** total, excluding the clear header `ダイサンゴウ`; `ダイツウホエ` estimated as 2 words — `ダイツウ` + `ホエ`, e.g. ordinal + arm/modifier before `レムタイ`):

1. `シナゴ` 2. `ノ` 3. `ツウベム` 4. `ジヤクカム` 5. `ヲ` 6. `リヨダム` 7. `ニ` 8. `フ[ソ]ク` 9. `シ` 10. `ヤリテ` 11. `[ベ]ムリ` 12. `ナルベシ` 13. `ト` 14. `ノ` 15. `シダムチヨウ` 16. `ノ` 17. `カムガエ` 18. `ナリ` 19. `コノ` 20. `コト` 21. `ニ` 22. `ツイテ` 23. `カムガエ` 24. `アルヤ` 25. `ツウ[ベ]ム` 26. `ハ` 27–28. `[... 2]` 29. `レムタイ` 30. `ノ` 31. `チウタイチヨウ` 32. `チウ` 33. `ニ` 34. `アリ`

*(Count = **34 words** with `ダイツウホエ` as 2 words + `レムタイ` as 1 separate word; or **33 words** if `ホエレムタイ` is one compound word as in our earlier 33-word split.)*

- **Strict Cyphersolver rule (19 Nov 2026 — sure words directly from unedited Table 3 only; all `[...]` count as holes):**
  - 34-word split (`[... 2]` + `レムタイ` separate): **29 / 34 = 85.3%** (5 holes: `フ[ソ]ク`, `[ベ]ムリ`, `ツウ[ベ]ム`, and `[... 2]`).
  - 33-word split (`シヤリテ` as 1 word, or `ホエレムタイ` as 1 compound): **28 / 33 = 84.8%** (5 holes).
  - Class: **`read in part, open avenues`** (≥ 80% strict, coherent sentences, verified external key).
- **With the 3 Δ=0 intra-word slips (`フ[ソ]ク`, `[ベ]ムリ`, `ツウ[ベ]ム`) counted as read:**
  - **32 / 34 = 94.1%** (only `[... 2]` = `ダイツウホエ` open).
