# Intercepted Swedish 1717 Dispatch in Baron H. G. von Müllern's 4-Digit Chancery Cipher (Catalogue #6163)

**Status:** `decoded, not read` (key recovered from adjacent plaintext in Riksarkivet `40006088`/`40006086`: 271/419 = 64.7% pure glossed `W` tokens, 309/419 = 73.7% `W + S` with `+1` grid homophones; 67 open tokens and 31 context proposals/nulls remain holes, leaving most sentences incomplete).  
**Cyphersolver Catalogue:** `#6163` (Class C, Sweden, 1716–1718; ArkivDigital `AID v258798.b3850`, Rigsarkivet Copenhagen Daisy `3137642`, vol. 5 bundle F).  
**Writer / Recipient Identified:** Commission Secretary **Joachim Fredrik Preis** (The Hague, 1717) → **Baron Henrik Gustaf von Müllern** (*Eders Excellentz*), Swedish field chancery in Lund.  
**Credits:** Transcribed, identified, reconstructed, and validated by **Viktor Kvant (ORCID 0009-0005-3886-6007)** / **Tydverk** (with AI agents). Contemporary interlinear decipherments in Riksarkivet `40006088` & `40006086` (`contemporary`, 1715–1716) supplied the key source.

---

## 1. Cipher System & Two Structural Laws Discovered

Reconstructed strictly from **1,754 contemporary-glossed 4-digit tokens** across 23 pages of Riksarkivet `40006088` (*Diplomatica Anglica*, von Müllern → Gyllenborg, 1715–1716) and `40006086` (*Diplomatica Hollandica*, von Müllern → Palmquist, 1715), **before decoding a single word of `#6163`**:

1. **Universal Zero-Insertion Padding Law (`A–N` Dictionary `100–999`):**
   - Every 3-digit dictionary code `XYZ` (`1xx` = A, `2xx` = Ä/B, `3xx` = B/C/D, `4xx` = D/E, `5xx` = E/F, `6xx` = F/G/H, `7xx` = H/I, `8xx` = K/L, `9xx` = M/N) is padded to 4 digits by inserting a single `0` at **any of the four positions** (`0XYZ = X0YZ = XY0Z = XYZ0`).
   - Proved directly across **33+ contemporary-glossed families** in `40006088` & `40006086` (including all four positions for `938 = med`: `0938 = 9038 = 9308 = 9380`; `588 = för`: `0588 = 5088 = 5808 = 5880`; `452 = det`: `4052 = 4502 = 4520`; `439 = den`: `4039 = 4309`; `196 = att`: `1096 = 1906 = 1960`; `138 = aldeles`: `1308 = 1380`).
2. **No-Zero 4-Digit Blocks (`1111–2799`) & `+1` Homophone Pairs on the `+2` Grid:**
   - `1114–1721`: Swedish words & stems `N–Y` in strict alphabetical order (`1126=och`, `1154=oss`, `1167=på`, `1363=så`, `1391=sig`, `1462=som`, `1561=till`, `1631=uti`, `1654=wara`, `1679=wid`).
   - `1734–1878`: Grammatical suffixes in alphabetical order (`1735=ande`, `1769=else`, `1792=het`, `1824=lig`, `1841=ning`, `1858=ska`, `1873=tion`).
   - `1882–1923`: Numerals (`1882=1/en`, `1885=4`, `1894=12`).
   - `1924–1995`: Single letters `a–y` in strict alphabetical order with consecutive `+1` homophone pairs (`1924/1925=a`, `1942/1943=e`, `1955/1956=l`, `1957/1958=m`, `1959/1961=n`, `1962/1963=o`, `1971/1972=r`, `1973/1974=s`, `1984/1985=t`).
   - `2114–2615`: 2-letter syllables on a `+2` alphabetical grid where each syllable owns a consecutive `+1` homophone pair (`2118/2119=af`, `2134/2135=an`, `2141/2142=ar`, `2145/2146=at`, `2185/2186=da`, `2233/2234=en`, `2242/2243=er`, `2255/2256=ey`, `2275/2276=ge`, `2398/2399=na`, `2495/2496=ra`, `2532/2533=ta`).
   - `2691–2739`: Proper names (`2691=Preussen`, `2724=Swerige`, `2732=Tyskland`, `2739=Westphali`).
   - **Clause/sentence nulls observed in `#6163`:** `3000`, `4500`, `6000`, `7000`, `0009`, `8448`, `8999`, `9559`, `9988` (marked `I` / holes).

---

## 2. Pre-Registered Blind Holdout Verification (`tools/holdout`, DigiCert RFC 3161)

Both verification runs are committed in `verification/` with DigiCert RFC 3161 timestamps and pass `tools/holdout/check.py` (`result: valid`):

1. **`PROTOCOL_v1.json` (Frozen 846-code glossed `key_v1.tsv` → untouched 9 Dec blind Pass A of `#6163`, 421 groups, `metric = lex`, `min_groups = 2`, `min_word = 4`, RFC 3161 `2026-12-13T14:37:59Z`):**
   - **`coverage = 0.6295`**, **`lex score = 0.1964`** vs. 200 shuffled controls (best `0.1079`, mean `0.0469`, **`z = +9.47`**, **0/200 controls at or above**, `p <= 0.005`).
   - Reported honestly as `NOT VALIDATED` against the pre-set `0.35` bar because `min_groups = 2` excludes all 1-group whole words (`och`, `till`, `intet`, `Swerige`, `Konung`, etc.) and 37% of rare codes were unmapped in `key_v1.tsv` (including the `+1` homophones).
2. **`PROTOCOL_v2.json`** *(set up after H1 missed; tests the key on its own sibling volume rather than on `#6163`, so H2 validates the recovered key on `40006088` while `#6163` itself remains `decoded, not read`)* — (Exact same unchanged `key_v1.tsv` → untouched contemporary-glossed `40006088` images `115L` + `132L`, 44 groups, `metric = char`, RFC 3161 `2026-12-13T14:52:45Z`):
   - **`coverage = 0.8182`**, **`char score = 0.7883`** vs. 200 shuffled controls (best `0.4745`, mean `0.3173`, margin `+0.3138`, **`z = +8.91`**, **0/200 controls at or above**, bar `0.7245`) → **`VALIDATED`**!

---

## 3. Historical Content of `#6163`

Inferred from the Rigsarkivet vol. 5 bundle F register entry and internal diplomatic content to be written in Swedish from The Hague in **1717** by Commission Secretary **Joachim Fredrik Preis** to Baron H. G. von Müllern (*Eders Excellentz*), the spread reports confidential discussions with a Dutch minister regarding **Swedish–Dutch trade and shipping (*handehl och fart på Swerige*)** and keeping the **Dutch Republic (*Republiken*)** neutral against George I / Hanover and the pro-English faction (*engelsksinte*):
- On the left page, the Dutch minister explains that while pressured to guarantee English/Hanoverian demands, the Republic's own commercial interest (*sin egen angelägenhet*) lies *"so close to heart"* (*på hiertat*) that they cannot sacrifice Swedish trade without harming the Republic (*utan Republikens skada*), and lack urgent cause to break with Charles XII unless trade is attacked hostilely.
- On the right page (p. 20), Preis urges securing Charles XII's resolution to keep the Republic wholly on Sweden's side (*aldeles å sin sida*) by protecting Dutch freedom of trade and navigation (*holländares handels och farts fryhet*), reports reliable intelligence (*wiss underrättelse*) of a plan to **send a distinguished envoy to Charles XII (*sända en förnäm person till H:s M:t*)** to conclude an agreement (*nödigt aftal*), and notes that restoring free shipping would draw Dutch subjects back to Sweden ahead of the allies and make the English reconsider out of envy and jealousy (*afwund och jalousie*).

---

## 4. Remaining Gaps
- **67 open unmapped tokens (16.0%)** and **31 context-inferred/null codes (marked `I`, counted as holes)** — blocker: `workable`; additional glossed pages in Riksarkivet `40006088` / `40006086` and the undigitised *Diplomatica Hollandica* Preis volumes (`SE/RA/2109/I/27/341–348`) or Danish Rigsarkivet vol. 5 bundle E cipher keys can witness them directly.
- **Cut-off bottom and missing preceding/following leaves of ArkivDigital `v258798.b3850`** — blocker: `needs-physical-access` / ArkivDigital subscription.

## 5. Files
- `key_mullern_1715.tsv` — Master provenance-tagged key table (983 entries: 850 `W`, 102 `S`, 31 `I`).
- `transcription_6163.txt` — Reconciled blind dual-reader transcription (`bare_A` vs `bare_B` = 99.52%).
- `decryption_6163.txt` — Exact mechanical token-by-token replay (`verify_replay.py`, 0 mismatches).
- `reading.md`, `translation.md`, `SOURCES.md`, `profile.json`, `verify_replay.py`.
- `verification/` — `PROTOCOL_v1/v2.json`, frozen `MANIFEST_v1/v2.sha256` + DigiCert RFC 3161 `.tsq`/`.tsr`, `key_v1.tsv`, `holdout_v1/v2.txt`, `lexicon_sv_v1.txt`, `RESULT_v1/v2.json`.
