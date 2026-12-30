# Ghunkianos Ashtaraketsi's Constantinople Cipher (Matenadaran MS 10853, 1786–1788)

**Prior decipherment credited:** Tatevik Manukyan and Knar Harutyunyan (*Banber Matenadarani* 25, 2018, pp. 218–231) discovered this previously uncatalogued 40-sign Armenian cipher alphabet in Matenadaran MS 10853 and published the f. 11b key sheet (p. 227) together with the Armenian reading of all five passages (pp. 227–230). Our package classifies the target honestly as `"already solved"` (`first_break: false`) and adds:

1. **Structural analysis of the 40-sign key sheet (17 exact base+dot diacritic pairs):** While Manukyan & Harutyunyan (2018, p. 227) noted generally that some signs use dots, direct paleographic analysis of the f. 11b key plate reveals that Ghunkianos built his 40-sign alphabet from roughly 23 base strokes plus **17 exact base+dot pairs** (`բ/չ`, `գ/ռ`, `դ/ս`, `ե/ֆ`, `զ/պ`, `է/օ`, `թ/ղ`, `ժ/ց`, `ի/և`, `լ/խ`, `ծ/հ`, `կ/ք`, `ձ/տ`, `ճ/փ`, `մ/ր`, `շ/ջ`, `ո/ւ`).
2. **Unified mechanical explanation of all four scribal anomaly families caught on the ink:** Every single scribal slip across the manuscript is a **single-dot addition or omission on one of those 17 base+dot pairs**:
   - `P01.L1` group 2 (MS 10853 f. 11b; Manukyan & Harutyunyan 2018, p. 227; caught on blind check): dotted `g16` (`հ`) written in place of dotless `g14` (`ծ`), giving `բհպ` for `բ[ծ]պ`;
   - `P05.L02–L05` (cat-and-mouse quatrain, f. 175a; Manukyan & Harutyunyan 2018, p. 229): dotted `g13` (`խ` = `V̇`) written in place of dotless `g12` (`լ` = `V`) across 7 words (8 tokens: `եկեխ, ծախ, եղեխ, խեզուս, խախ` [×2], `եղեխ, գախ`), while both `ընկել` and `եղել` on `P05.L05` genuinely write dotless `g12` (`լ`);
   - `P05.L04–L05` (caught on blind check): dotless `g17` (`ձ` = `∠`) written in place of dotted `g31` (`տ` = `∠̇`) in `կաձուն` (`կա[տ]ուն`) and `յեձսս` (`յե[տ]սս`);
   - `P05.L06`: dotless `g04` (`դ` = `5`) written in place of dotted `g29` (`ս` = `5̇`) in `Ստեփաննոդ` (`Ստեփաննո[ս]`).
3. **Blind-verified ink-level transcription (`cipher.txt`)** distinguishing all unenciphered plain Armenian words, titles, kinship glosses, and **three mixed plain-Armenian word openings** on f. 175a (`{հ}ռիփսիմէ`, `{խուր}րաթ`, `{նռ}նանայ`), plus confirming `P05.L01` `որդի` is enciphered (with plain `{որդին}` written beneath `պողոսի`) and `P05.L06` `ամիր` has only 4 cipher signs (no `g21 = յ`).
4. **Deterministic 40/40 structural key recovery (`derive_key.py`), 20,000-trial permutation control (`control.py`), mechanical replay (`decode.py`, `replay.py`, `replay.tsv`, `replay.json`), and first full English translation (`translation.md`).**

*(A companion cipher from the same 2018 article — Physician Balasan, Matenadaran MSS 3441 & 3609, 1833 — uses a separate 39-sign alphabet and is packaged separately in `targets/balasan1833/`.)*

---

## How the cipher works

Ghunkianos Ashtaraketsi's system is a **40-sign monoalphabetic substitution cipher** covering the 39 letters of the Armenian alphabet (`Ա`–`Ֆ`) plus a dedicated single sign (`g40`, a horizontal bar with a dot above) for the digraph **`ու`**. On Matenadaran MS 10853, f. 11b, he recorded the key in four horizontal rows marked in the left margin by the plain Armenian initial letter of each row (`ա`, `ծ`, `չ`, `փ`):

- Row 1 (`ա`, 13 signs): `ա բ գ դ ե զ է ը թ ժ ի լ խ` (`g01`–`g13`)
- Row 2 (`ծ`, 11 signs): `ծ կ հ ձ ղ ճ մ յ ն շ ո` (`g14`–`g24`)
- Row 3 (`չ`, 10 signs): `չ պ ջ ռ ս վ տ ր ց ւ` (`g25`–`g34`)
- Row 4 (`փ`, 6 signs): `փ ք և օ ֆ ու` (`g35`–`g40`)

Immediately below the key on f. 11b he wrote two enciphered alphabetical drills demonstrating the script: `P01` arranges the 36 classical letters into 12 triads stepping `+12` (`ԱԽՉ`, `Բ[Ծ]Պ`, ..., `ԼՈՔ`, plus `ևՕՖՈՒ`), and `P02` arranges them into 9 numerical tetrads stepping `+9` (`ԱԺՃՌ` = 1, 10, 100, 1000 ... `ԹՂՋՔ` = 9, 90, 900, 9000, plus `ևՕՖՈՒ`). `derive_key.py` shows that `P02` alone recovers all **40 / 40** sign mappings mechanically without reading the key sheet, and cross-checking `P01` against `P02` automatically flags the single ink dot-slip (`g16` for `g14`) in group 2.

### Worked line (`P03.L1`, ownership colophon on f. 11b)

| Cipher signs | Mechanical decode (`key.tsv`) | Armenian reading | English gloss |
|---|---|---|---|
| `g11` | `ի` | `ի` | for / to |
| `g30 g01 g21 g05 g12 g40 g20 g22` | `վայելումն` | `վայելումն` | enjoyment / use |
| `g18 g40 g22 g15 g11 g01 g22 g24 g29` | `ղունկիանոս` | `ղունկիանոս` | of Ghunkianos |
| `g22 g40 g01 g29 g31 g11 g29` | `նուաստիս` | `նուաստիս` | humble / lowly me |

---

## What was happening

Matenadaran MS 10853 is a miscellany copied in **Constantinople between 1786 and 1788** by the scribe **Ghunkianos Ashtaraketsi** (of Ashtarak; catalogued in A. Malkhasyan, *Catalogue of Manuscripts of the Matenadaran*, vol. 3, Yerevan 2007, pp. 129–130; see also A. Harutyunyan, *Vem* 2016 No. 2, pp. 105–119, cited in Manukyan & Harutyunyan 2018, p. 226).

In addition to the f. 11b key sheet, alphabetic drills (`P01`–`P02`), and ownership colophon (`P03`), Ghunkianos used his cipher on ff. 174b–175a (`P04`–`P05`) for intimate personal and family memoranda within the Constantinople Armenian *amira* and pilgrim (*mahtesi*) community: a list of 18 enciphered family names paired with plain Armenian kinship notes (`P04`), a brief family header and playful vernacular quatrain about winter snow and a lazy cat (`P05.L01–L05`), and a roster of 19 living relatives headed in plain Armenian *"Our living [relatives], strengthened by God"* (`P05.L06–L23`, with a later plain-Armenian marginal note marking the death of Manush).

---

## Verification, statistical control, and replay

- **Mechanical decoding (`python3 decode.py --check`):** **433 / 433 cipher signs (100.0%)** across **85 cipher words/groups** (`23` alphabet drill groups in `P01`–`P02` and `62` prose/verse/name words in `P03`–`P05`) decode cleanly with zero unknown glyphs; 44 plain Armenian words/titles/glosses and 3 inline plain-Armenian word openings (`{հ}ռիփսիմէ`, `{խուր}րաթ`, `{նռ}նանայ`) stand in `{...}` and are excluded from cipher counts.
- **Structural key check (`python3 derive_key.py --check`):** Recovers **40 / 40** key entries directly from the `P02` numerical tetrad table (stride `+9`) without reading `key.tsv`, and cross-checks `P01` (`39 / 40` exact, flagging the 1 ink dot-slip `g16` for `g14` in group 2).
- **Statistical permutation control (`python3 control.py`):** Scored on the linguistic passages `P03`–`P05` (`34` observed cipher signs, excluding the two alphabetical drills `P01`–`P02` and all clear text in braces) against the bundled public-domain Classical Armenian (*Grabar*) character 4-gram LM (`corpus_grabar.txt.gz`, Agathangelos *Patmutiwn Hayots*, 1909 critical edition, 464,932 chars, 71,823 words, rebuildable via `build_corpus.py`):
  - Key score: **`-3.0989` nats/char**.
  - 20,000 random 34-sign shuffles: median `-6.3932`, mean `-6.4239 +/- 0.4789`, best `-4.7065`, **`z = +6.94`, `0 / 20,000 >= key`**.
- **Replay (`docs/_replay.py ghunkianos1786 --check`):** All **85** cipher words/groups replay cleanly with **0 unmarked differences** and **0 dropped units** (`72 / 85 = 84.7%` exact letter-for-letter; `13 / 85` marked bracketed corrections: 11 single-dot slips across `P01.L1` and `P05.L02–L06` plus 2 scribal abbreviations `ամիր[այ]` and `յարու[թ]ի[ւն]`; `421 / 433 = 97.2%` exact units).

---

## Transcription doubts

A blind paleographic second check was performed by a separate AI agent directly on the raw manuscript plates (the f. 11b key sheet and all five passage plates on ff. 11b, 174b–175a in Manukyan & Harutyunyan 2018, pp. 227–229) without consulting Manukyan & Harutyunyan's printed reading. That blind check caught every ink-level detail folded into the final transcription: the dot-slip `բհպ` in `P01.L1` group 2, the missing dots on `կաձուն` and `յեձսս` in `P05.L04–L05`, the 4-glyph form `ամիր` (no final `յ`) in `P05.L06`, and the plain-Armenian word openings on `P05.L18` (`{հ}ռիփսիմէ`), `P05.L22` (`{խուր}րաթ`), and `P05.L23` (`{նռ}նանայ`). Two minor visual caveats remain:

1. **`P05.L01` final glyph (`գէորգ`, MS 10853 f. 175a):** The first four glyphs (`g03 g07 g24 g32 = գէոր`) are crisp; the fifth glyph (`g03 = գ`, square bridge `⊓`) crosses directly over the vertical right-hand column rule beside the marginal numeral `87`, making its right leg faint, though the top bar and context (`Գէորգ`, standard Armenian given name) settle it cleanly.
2. **`P05.L05` initial glyph (`յե[տ]սս`, MS 10853 f. 175a):** Initial `g21` (`յ`) sits directly across the vertical left column rule beside the marginal account digit `8`, slightly cramping the glyph, though its bottom loop and dot remain visible and context confirms it.

No person has compared these transcriptions or readings against the original manuscript plates.

---

## Remaining gaps

None. All five photographed cipher passages on ff. 11b, 174b–175a (433 cipher signs, 85 cipher words/groups) are read 100%, with every dot-slip and abbreviation marked in brackets and zero unread holes.
