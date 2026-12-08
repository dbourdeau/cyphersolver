# Mihaly Teleki Correspondence (1678, Catalogue No. 2218, `teleki1678`)

Status: partial decipherment (code-token decode share `2,581 / 2,730 = 94.54%`; word-level Hungarian sense share `678 / 893 = 75.92%` lexicon-attested words, `66 / 893 = 7.39%` archaic spellings or print slips, `149 / 893 = 16.69%` open-code nomenclator holes).

## 1. Document and Prior-Art Attribution
Catalogue no. 2218 covers 13 letters written by Transylvanian Chancellor Mihaly Teleki from Kovar between 11 January and 4 March 1678, printed in Samuel Gergely (ed.), *Teleki Mihaly levelezese VIII (1678-1679)* (Budapest, 1926), nos. 9, 10, 20, 21, 25, 30, 36, 38, 41, 43, 50, 79, and 87 (pp. 9-96; Lang 2015 repertory IDs `C.Tel.04, 05, 07, 08, 11, 12, 14, 15, 16, 17, 19, 21, 22`), acquired from the open-access EME EDA repository (`10598/15581`, `EME_TelekiMihalyLevelezese8.pdf`).

**Prior-art and contributor attribution:**
- **Gyula Hegedus (2020):** *"Teleki Mihaly titka. Egy 17. szazadi kodolt uzenet feltorese"*, *NyelvVilag* 23 (2020), pp. 60-66, deciphered `C.Tel.15` (no. 38, p. 40, Teleki to Ferenc Rhedey, 23 Jan 1678). `C.Tel.15` is quarantined as prior art and credited to Hegedus (2020). Re-verification of Hegedus (2020) p. 66 confirms that Hegedus explicitly left all nomenclator codes above `34` (`65, 66, 68, 70, 75, 79`) unidentified.
- **Brice Dudout (`dudout`, 2026):** Identified `H15` homophone `11 = h` (*nem hitem [hittem] volna* in `C.Tel.22`) from DECODE `R4832` and prompted the forward-alphabetical `K3` (`C.Tel.16`) upgrade, honest `H15`-only holdout labeling, word-sense reading audit, and unseen `K1-K4` holdout search.
- **Benedek Lang (2015) & OTKA K-101544:** Benedek Lang's 2015 doctoral thesis repertory (*Titkosiras a kora ujkori Magyarorszagon*, pp. 286-289) lists all 13 letters as lacking a published decipherment; Lang's 2015 OTKA final report (`K-101544`) also notes an unpublished compilation mentioning `C.Tel.16`.

## 2. Complete Five-Key Solution Across All 13 Letters
All 12 previously unread letters (plus prior-art `C.Tel.15`) are deciphered across five distinct numerical keys:

1. **Key Family `K1` (`C.Tel.04, 05, 07, 08, 11`; 1,132/1,161 = 97.50%; Istvan Nalaczi, Janos Haller, Prince Mihaly Apafi):** Key recovered from ciphertext alone. Reverse-alphabetical numerical substitution from `50` down to `10` (vowels `50=a, 40=e, 30=i, 20=o, 10=u`; consonants `49=b` down to `29=z`, plus `23=j, 37=w`). On p. 19 (`C.Tel.07`, 15 Jan 1678), Teleki complains that this clavis has many gaps and announces he is sending Nalaczi a new clavis (`K4`).
2. **Key Family `K2` (`C.Tel.12`; 478/505 = 94.65%; Pal Szepesi, 19 Jan 1678):** Key recovered from ciphertext alone. High-range reverse-alphabetical substitution (`100=a, 90=e, 80=i, 70=o, 60=u`; consonants `99=b` down to `71/73=z`, `95=g`, `77=d`), expanded with digraphs, word-signs, and nomenclators (`63=az, 42=hogy, 51=wesselenyi, 18/48=sz, 14=ly, 15=ny, 12/52=gy, 10/6=cs, 19=tj, 17=u, 11=g, 8=p`) and round-hundred nulls (`0, 200, 300, 400, 700, 800`).
3. **Key Family `K3` (`C.Tel.16`; 233/242 = 96.28%; Pal Szalai, 24 Jan 1678):** Key recovered from ciphertext alone and upgraded in Stage 09 to its strict forward-alphabetical Hungarian clavis (`2=b, 3=c, 6=d, 7=f, 8/9=g, 10=a, 11=gy, 12=h, 13=i, 14=k, 15=l, 16=m, 17=n, 19=o, 20=e, 21=p, 23=r, 24=s, 25=sz, 26=t, 28=u, 29=o, 33=v, 34=j, 37=o`) plus high-range and clause-boundary nulls (`44, 80, 82, 83, 96, 97, 100`, proved mid-word in `gye[83][100]ngen` and `dol[96]gok`).
4. **Key Family `K4` (`C.Tel.14, 17, 19`; 683/748 = 91.31%; Istvan Nalaczi, 23-31 Jan 1678):** Key recovered from ciphertext alone. Forward-alphabetical consonants and digraphs (`1=f, 2/3=g, 4=gy, 5=h, 6=b, 7=c, 9=cs, 10=d, 11=k, 12=l, 13=ly, 14=m, 15=n, 16/18=p, 21=r, 22=s, 23=sz, 24=t, 29=z, 31=j, 41/60=v`), vowels (`20=e, 30=i, 40/50=a, 70=o, 80=u, 17=o, 26=u`), word-signs (`34=az` 20x, `37=hogy` 3x), clause-boundary null (`55` 3x), and round-hundred nulls (`100, 500, 600, 700, 800, 900`, confirmed mid-word in `ordinan[500]tia`).
5. **Key Family `H15` (`C.Tel.21, 22`; 55/74 = 74.32%; plus prior-art `C.Tel.15`, 239 tokens; all 3 to Ferenc Rhedey):** Matched to Gyula Hegedus's (2020) published `C.Tel.15` base key (`cosine = 0.808, 0.832`), plus `H15_11 = h` (*nem hitem volna*, `C.Tel.22`) credited to Brice Dudout (`dudout`) via DECODE `R4832`.

## 3. Statistical Validation and Honest Holdout Scope
- **Scope of Stage-05 `PROTOCOL_v1.json` / `RESULT_v1.json` (`H15` ONLY):** The Stage-05 pre-registered blind holdout (`PROTOCOL_v1.json` on `C.Tel.21-22`, `train_n = 0`, DigiCert RFC 3161 `MANIFEST_v1.sha256.tsr`) **tests the published Hegedus `H15` key only, NOT `K1-K4`** (`lex = 0.6792`, `z = 12.5`, `0/9,999`, `VALIDATED`; `tools/holdout/check.py teleki1678`: `result: valid`). `C.Tel.14, 17, 19` are labeled `TRAIN` / `family=K4` in `frames.tsv` and `transcription_v2.txt` (frozen `transcription_v1.txt` remains untouched).
- **Post-hoc `K4` Leave-One-Letter-Out Cross-Validation (`C.Tel.14+17` -> `C.Tel.19`, `9,999` controls):** Explicitly a **post-hoc** cross-validation (not a pre-registered blind holdout): locking only `K4` codes attested in `C.Tel.14 + C.Tel.17` and scoring `C.Tel.19` (`291` tokens) gave `lex = 0.4737` vs controls mean `0.042`, best `0.2424`, `z = 12.76`, `0/9,999` (`p = 0.0001`).
- **Official `docs/_validate.py` (`hu-modern`, order-4 character LM):**
  - Combined `K1+K2+K3+K4` (`2,526` read tokens, `142` types, `polyphony = 0.0`): reading `-2.616`, random keys `-6.324` (`z = 11.1`), shuffled refit `-4.048` (**`z = 37.6`**), verdict **`pass`**.
  - Per-family checks: `K1` (`z = 86.9`, `pass`), `K2` (`z = 14.9`, `pass`), `K3` (`-2.457`, `z = 13.3`, `pass`), `K4` (`z = 19.2`, `pass`).
  - Negative control (`--control`): `z = -0.7`, verdict **`underdetermined`** (does not pass).
- **Mechanical Key Replay (`docs/_replay.py teleki1678 --check`):** `744/744` words (`100.0%` exact), `2,518/2,518` units (`100.0%` exact), `0` unmarked, `0` dropped, `149` open codes -> `result: reproduces (every difference marked)`.
- **Code-Token Decode Share vs Word-Sense Reading Share (`word_sense_audit.tsv`):**
  - Code-token decode share: **`2,581 / 2,730 (94.54%)`** (`149` open-code tokens).
  - Word-level Hungarian sense share across `893` segmented units: **`678 / 893 (75.92%)`** directly attested in `hu.json.gz` / `lexicon_v1.txt`, `66 / 893 (7.39%)` archaic 17th-c. forms or Gergely print slips, and `149 / 893 (16.69%)` open-code nomenclator holes.

## Remaining gaps
- **Scattered nomenclator proper-name codes (`149 / 2,730 = 5.46%` of tokens across `K1-K4` and `H15`):** blocker `open-codes`. Proper-name nomenclator numbers (e.g. `K3` `53, 54, 71-74, 78, 197`; `K4` `147..499`; `K2` `410..490`; `H15` `>34`) remain marked `[?raw]` without contemporary key sheets to avoid speculative singleton guesses.

## Escalation
- `siblings`: done. Checked all 13 letters in catalogue 2218 (`C.Tel.04-22`), plus pre-froze `protocol/key_k1_k4_v2.tsv` via DigiCert RFC 3161 (`PRE_HOLDOUT_V2_SHA256SUMS.txt.tsr`, stamped `2026-12-08 12:31:10 GMT`) and scanned all 472 remaining PDF pages of Gergely Vol. VIII (`pp. 97-end`, 4 Mar 1678 - Dec 1679): 0 unseen `K1-K4` letters found (only one 10-token fragment on p. 528). Also queried public DECODE records `R4828-R4833` (`Pokoly-Nagy_G2_506`, `nr. 293, 295, 337, 363, 371-373, 380`): all 6 are marked `Private Ciphertext` without public images or transcriptions.
- `clear-pages`: done. Checked all surrounding clear Hungarian prose in Gergely (1926) Vol. VIII pp. 9-96; `C.Tel.07` (p. 19) explicitly announces the switch from `K1` to `K4`, and no contemporary clear decipherment accompanies any of the 12 letters.
- `known-keys`: done. Tested Gyula Hegedus's (2020) `C.Tel.15` key (`H15`) across all 12 letters (matched `C.Tel.21-22`, ruled out on all 10 `K1-K4` letters) and integrated `H15_11 = h` credited to Brice Dudout (`dudout`) via DECODE `R4832`.
- `print`: done. Verified Gergely (1926) Vol. VIII (EME EDA `10598/15581`), Hegedus (2020), Lang (2015), and OTKA `K-101544` (2015); confirmed no published decipherment exists for any of the 12 letters outside `C.Tel.15`.
- `key-rebuild`: done. Rebuilt `K1, K2, K3, K4` from ciphertext alone using order-4 Hungarian LM simulated annealing, forward/reverse-alphabetical bracketing, digraphs, word-signs (`az`, `hogy`, `wesselenyi`), and round-hundred/high-range nulls (`nullitas`).
- `retry`: done. Retried every unread group and doubtful numeral against 300-DPI and 6x-zoom page crops (`v1_to_v2_diff.tsv`, `word_sense_audit.tsv`, `replay.py`).

## Transcription doubts
- `C.Tel.12` Seg 02 tok 68 (`p. 31`, `p031_pdf079.png`): read `88` (`szivel`), corrected from `v1` OCR `83` (`szipel`); checked on 300-DPI scan and decoded Hungarian text (`v1_to_v2_diff.tsv`).
- `C.Tel.11` Seg 02 tok 4 and Seg 04 tok 16 (`p. 27`, `p027_pdf075.png`): read `20` (`az kozikben`, `csali ugyan kozottok`), corrected from `v1` OCR `2` where Gergely printed `2o-umlaut.`; checked on 300-DPI scan and decoded text (`v1_to_v2_diff.tsv`).
- `C.Tel.16` Seg 3 tok 24 (`ajanaota`), Seg 3 tok 75 (`koegyelmetek`), and Seg 4 tok 25 (`dolgokhov`) (`p. 42`, `p042_pdf090.png`): checked on 6x-zoom crops (`reports/audit_crops_s09/`); Gergely (1926) literally printed `10`, `19`, and `33` verbatim — preserved without silent emendation.
- `C.Tel.12` between Seg 15 and Seg 16 (`p. 32`, `p032_pdf080.png`): Gergely printed `II.` (`= 11`) between `97.` and `44.`; documented without altering the `2,730 == 2,730` token count.
- `C.Tel.05` (`p. 11`, `37`), `C.Tel.07` (`p. 19`, `37`), and `C.Tel.22` (`p. 96`, `11`): checked on 300-DPI/4x scans; all printed verbatim by Gergely (1926).
