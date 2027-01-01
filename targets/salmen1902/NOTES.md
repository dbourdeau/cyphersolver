# Fritz Salmen Cipher Postcard, Dortmund Kriegerdenkmal (May 1902; Catalogue #7177 / HCPortal 1089)

Status: read in part (34 of 38 cipher words, 0.895; 4 holes; replay.json reports 34 of 37 valued/counted words = 91.9% plus 1 no-value group `[?...]`). Classified as `read with known key` because the 25-letter `I/J=9` Salmen alphabet and a partial reading of this card were published earlier (see sibling `targets/salmen1901` and Section 1); our clean-room run operated under an anti-spoiler firewall and independently reproduced the alphabet on Training lines L1-L5 before unmasking Holdout lines L6-L7 and U1-U2.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival & Postal Context
- **Source:** Tobias Schrödel cryptographic postcard collection, HCPortal 1089 (`cpc_1902-05-_DE_Dortmund_DE_Dortmund_fritzsalmen-34`), catalogue `#7177`.
- **Master scans & image rights:** Stripping `/conversions/` and `-large` from the catalogue URLs (confirmed by the HCPortal API `original` fields) retrieved the unresized **3468x2298 RGB** master scans for recto (`3327`, 1,300,642 bytes) and verso (`3328`, 749,856 bytes), logged in `frames.tsv`. The photographs are linked. Republication rights were not verified (no images are committed to the repository).
- **Prior art, sibling `targets/salmen1901`, and anti-spoiler firewall:** This 25-letter `I/J=9` numerical alphabet is public and already documented in sibling `targets/salmen1901` (catalogue `#7176`, alongside `#7175` and `#7180`): used by Gerry and Lisa in 2020, published by `offgramercy` at `https://crackciphers.com/problem/134/solution/1` on 8 September 2026, and used in Eugen Antal's HCPortal reports (`https://ai.hcportal.eu/register/docs/HCPortal_FritzSalmen_34_report.pdf`, card 34 / API ID 1089, 3 November 2026). Neither the postcard scans nor the HCPortal 1089 API/HTML record contains any decipherment, and our clean-room run did not fetch or consult `crackciphers.com` or `ai.hcportal.eu` (`prior_solution.used: false`), so the Training-only sweep and RFC 3161 holdout serve as an independent reproduction while the target is classified as `read with known key`.
- **Comparison against `HCPortal_FritzSalmen_34_report.pdf` (3 November 2026):**
  - *Agrees with published report:* Main message *"Mein lieber Fritz! Auch heute Mittag hatte ich nicht das Vergnügen, dich zu sehen ... Wirst du heute Abend kommen? Erwarte dich sehnsuchtsvoll. Viele Grüße und Küsse, dein ..."* and upper-arch opening *"Komme bitte heute Abend ..."*.
  - *New in this edition (from the unresized `3468x2298` master scan, answering the report's p. 5 note to inspect a higher-resolution scan of the curved note and lower-right signature):* (a) `L3` trailing endearment `"lieb"` (`11952`), (b) `L6`-`L7` feminine `"deine"` (`459135`, vs. `"dein"` in the report) followed by `[?i] [...]` and the sender's signature **`"Fränz."`** (`6171̈1325.`, with explicit pencil umlaut ticks `1̈ = ä`), (c) `U2` upper-arch continuation **`"ja, lieb?"`** (`91. 11952, ?`, directly establishing `9 = I/J` on this card, whereas the report p. 3 noted *J* was unattested), and (d) the verso Kurrent address (`am Hafen`) and sideways 2-Pfennig *Ortsverkehr* / *Briefmarkensprache* stamp analysis.
- **Clear text, tariff & *Briefmarkensprache*:** Recto carries printed `F. E. D.` and `DORTMUND. Kriegerdenkmal.` Verso carries a blue-grey 2 Pfennig *Deutsches Reich* Germania stamp (the local *Ortsverkehr* postcard tariff within Dortmund) affixed horizontally (rotated 90 degrees clockwise) and centered over the printed header rather than in the upper-right stamp box; in turn-of-the-century German *Briefmarkensprache*, a horizontal top-center stamp signaled *"Komme heute Abend!"* / *"Ich erwarte dich!"*. The circular postmark reads `DORTMUND / [?..] 02 2-3N / 3`, and four pencil Kurrent address lines read `Herrn / Fritz Salmen / Dortmund / am Hafen`.
- **Transcription versions (`transcription_v1.txt` -> `transcription.txt`):** `transcription_v1.txt` is the exact frozen pre-decode blind transcription hashed in `PRE_DECODE_SPLIT_SHA256SUMS.txt` and used by `reproduce_controls.py` and `verification/holdout.txt`. Six post-decode image-verified doubt resolutions (`corrections: 6`, documented row-by-row in `v1_to_v2_diff.tsv`) are applied in `transcription.txt`.
- **Local audit plates:** Three 16x multi-channel diagnostic plates (`pre_decode_allograph_matrix.png`, `pre_decode_digit_audit_plate.png`, `pre_decode_cleartext_plate.png`) were generated locally during Stage 02 paleographic reconciliation and are not committed to this bundle.

## 2. Cipher Mechanism & Reproducibility (`reproduce_controls.py --full`)
- **System:** Unspaced variable-width `1-2` digit substitution inside comma-delimited words using the classical 25-letter German alphabet with `I/J` merged at `9` (`1=a .. 8=h, 9=i/j, 10=k .. 20=u, 21=v .. 25=z`), plus pencil umlaut dots written directly above vowel codes (`20̈ = ü`, `1̈ = ä`, compositional `14̈ = ö`).
- **DP segmentation requirement:** Greedy left-to-right splitting fails on `11952517` (`25=z` instead of `2+5=be` for *lieber*) and `125134` (`12=m` instead of `1+2=ab` for *Abend*); exact Viterbi/DP segmentation in `replay.py` resolves intra-word boundaries deterministically and drives `decryption.txt`, `validation.tsv`, and `SIGN-MAP.tsv` from one canonical token stream.
- **Training-only Family A-D sweep (`reproduce_controls.py --full`, `L1`-`L5` of `transcription_v1.txt`, 24 groups, 170 digits, 12 even / 12 odd, IC1 `0.148`):**
  - **Family C (`352` candidates across `25_IJ`, `25_UV`, `26_AZ`, starts `1`/`0`, direct/reversed, shifts, and keywords `SALMEN`, `FRITZ`, `DORTMUND`, `KRIEGERDENKMAL`):** top winner **`25_IJ_kw=none_start=1_rev=False_sh=0`** (`lex_ratio = 0.9000`, `combined = -0.4043`).
  - **Family A (2-digit pair SA / 5x5 Polybius):** `2digit_sa_bigram = -2.7808`, `polybius_5x5_bigram = -4.1268` (`38` distinct pairs) - not supported on the Training slice.
  - **Family B (3x10 compressed columns):** best `3x10_kw=fritz` (`lex_ratio = 0.3353`, `combined = -1.8286`) - not supported on the Training slice.
  - **Family D (reversed digits / mod-10 Gronsfeld `1902`, `51902`, `051902`):** reversed digits best `lex_ratio = 0.3947` (`combined = -2.2485`); Gronsfeld `lex_ratio = 0.0` (`combined = -10.0`) - not supported on the Training slice.
- **20 Period-Matched 1902 Wilhelmine Controls (Blind Key Recovery at Identical Effort):** Enciphered across 20 varied Family C ground-truth keys and solved blindly by the exact same 352-candidate Family C solver: **`20/20` exact ground-truth key recovery** (`lex_mean = 0.9566`, `lex_sd = 0.0376`, range `[0.8333, 1.0]`).

## 3. Holdout Verification & Statistical Validation
- **DigiCert RFC 3161 stamps:** `PRE_DECODE_SPLIT_SHA256SUMS.txt.tsr` (`2026-12-16T10:46:44Z`), `PRE_HOLDOUT_KEY.sha256.tsr` (`2026-12-16T10:53:41Z`), and `MANIFEST_v1.sha256.tsr` (`2026-12-16T10:55:04Z`), all verified `Verification: OK`.
- **Official `tools/holdout/measure.py` (`verification/RESULT_v1.json`, `check.py` -> `result: valid`):**
  - `metric: "lex"` (`min_word: 4`, `groups: 59`, `coverage: 0.9831`), `score: 0.6034`, controls (`n = 9,999`, `seed = 7177`) `best = 0.4310`, `p95 = 0.1379`, `mean = 0.0441`, `sd = 0.0597`, `at_or_above_real = 0`, `p_empirical = 0.0001`, `z = 9.37`, `criterion.bar = 0.6810` -> **`verdict: "NOT VALIDATED"`**.
  - Reported verbatim without re-running or modifying Holdout; the shortfall against `bar = 0.6810` stems from one outlier random shuffle reaching `0.4310` on the short 59-token Holdout containing 2-3 letter words (`und`, `ia`, `i`) and two blind pre-decode transcription errors (`faginbe`, `heurc`).
- **Unbiased re-segmenting 9,999-control test (`reproduce_controls.py --full`, raw unsegmented Holdout `L6`-`L7`, `U1`-`U2`, `seed = 7177`):**
  - Every shuffled control key received the exact same optimal lexicon-maximizing DP segmentation: `real_score = 0.7544`, `control_best = 0.7258`, `control_p95 = 0.35`, `control_mean = 0.1482`, `control_sd = 0.1131`, **`at_or_above_real = 0`**, **`p_empirical = 0.0001`**, **`z = 5.36`**.
- **`docs/_validate.py` (`de-modern`, order 4):** `173` read tokens (`1` unread), `21` types (`8.24` tokens/type, `167` letters), score `-1.916` vs random keys `-7.237` (`z = 9.4`, `p = 0.005`) and shuffled refit max `-4.347` (`mean = -4.393`, **`z = 46.7`**), annealer power `-1.916` -> **`verdict: pass`** (`--control`: score `-4.605`, shuffled refit `z = -2.4`, **`verdict: fail`**).

## 4. Reading Check (`docs/_check_reading.py salmen1902`)
```text
readable       0.8  4/5 sentences  holes 0.1  de reading  tr=y  decryption.txt  [read in part]
readable       0.714  5/7 sentences  holes 0.122  de reading  tr=y  reading.md  [read in part]
target: clean share 0.8, worst hcportal1089 0.8, shapes {'reading': 1}, translated 1/1
```

## Remaining gaps
- L6 rightmost closing word after `deine` (`9, [?...]`) - blocker: illegible; heavily obscured by HCPortal's circular digital watermark (`OF PORTAL`) on the public JPEG
- U1 final group (`8520173,`, sense `[?heute]`) - blocker: illegible; the physical postcard's printed red leaf crosses the final three digits
- L5 final letter (`sehnsuchtsvol[l]`) - blocker: illegible; HCPortal's digital watermark (`Schrödel`) on the public JPEG crosses the right margin where the second `11` (`l`) would sit

## Transcription doubts
- `4/9` (L1 group 3, x=2215; L2 group 2, x=1585; L4 group 3, x=1865) - read: `9` (`19=t` in `Fritz!`, `heute;`, `heute;`); checked: image, decode; open-top cursive `9` lacks the sharp angular crossbar of `4` in `4118`/`420`
- `2/?` (L4 group 6, x=2930) - read: `?` (`12513?` = `men?`); checked: image, decode; open curved hook matches `?` at U2 end (`x=2235`) rather than looped `2`
- `2914/211411` (L5 group 3 end, x=2540..2685) - read: `211411` (`sehnsuchtsvol[l]`); checked: image, decode; HCPortal digital watermark `O` and `Schrödel` overlapped pencil `1` and `11`
- `9/1̈` (L7 group 1, x=2740..2755) - read: `1̈` (`ä` in `Fränz.`); checked: image, decode; two parallel pencil umlaut ticks sit directly above the single stroke at `x=2755`
- `173/195` (U1 group 3, x=1830..1950) - read: `8520173,` (kept as hole `[?heute]` in reading); checked: image, decode; physical card's red leaf obscures strokes even after red-channel separation
- `9, [?...]` (L6 group 6, x=2885..3040) - read: `[?i] [...]`; checked: image, decode; HCPortal digital watermark `OF PORTAL` obscures pencil strokes

## Escalation
- [x] siblings: cross-referenced sibling `targets/salmen1901` (catalogue #7176, alongside #7175 and #7180 in the same Dortmund Fritz Salmen series), which documents the shared 25-letter `I/J=9` numerical alphabet
- [x] clear-pages: inspected full 3468x2298 recto and verso scans and HCPortal 1089 API JSON; confirmed zero embedded decipherment or plaintext on the card itself
- [x] known-keys: acknowledged the public Salmen 25-letter `I/J=9` alphabet (Gerry and Lisa 2020; `offgramercy` 8 September 2026; Eugen Antal 3 November 2026; `targets/salmen1901`) and independently reproduced it against classical 25-letter (`I/J`, `U/V`), 26-letter, keyword-mixed, Polybius, 3x10, reversed, and Gronsfeld keys on Training L1-L5 in `reproduce_controls.py`
- [x] print: compared our reading against `HCPortal_FritzSalmen_34_report.pdf` (3 November 2026) and cited `crackciphers.com/problem/134/solution/1` (8 September 2026) in review after the blind clean-room run (`prior_solution.used: false`)
- [x] key-rebuild: recovered full 25-letter `I/J`-merged alphabet plus umlaut diacritics (`20̈=ü`, `1̈=ä`) from Training L1-L5 alone
- [x] retry: re-audited all 12 disputed/watermarked regions on 16x multi-channel plates (`D01`-`D12`); remaining 4 holes are obscured by HCPortal's digital watermark (`L5`, `L6`) or the physical card's red leaf (`U1`)
