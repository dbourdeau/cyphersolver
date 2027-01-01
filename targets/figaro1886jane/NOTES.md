# Jane cipher notices in Le Figaro, September 1886 (Catalogues #5939 and #5941)

Status: no write-up (read in part from existing decipherment; 56/62 words = 90.3% exact in replay, 229/229 units; three marked single-letter slips per notice, over the Figaro short-text rule of two)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Overview
- **Documents**:
  - `5939` (1886-09-06): 97 numerical tokens across 4 lines, closing cleartext `- 1925. — Jane.` (`18860906-Jane.jpg`, SHA-256 `9c94a13421d89a9c56a5a7b4868c3a8113702602c97e8656612bf49f084877a2`).
  - `5941` (1886-09-08): 135 numerical tokens across 7 lines, closing cleartext `— Jane.` (`18860908-Jane.jpg`, SHA-256 `58a91fdd0a7b8d909f2454b14cec74f21814a239219c49928121f6573e0b20e1`).
- **Shared cipher**: 25-letter French alphabet (omitting `w`) shifted `-1` (`1=b .. 24=z`) with decade vowel homophones (`25–39 = a`, `40–49 = e`, `50–59 = i`, `60–69 = o`, `70–79 = u`).
- **Grouping**: Consolidated into one folder per `#2495` (same key, same correspondent). Source crops are linked in `sources.tsv` and not redistributed.

## Transcription doubts
- `15 4 13 18 42` (5939 L02, `pense`) - read: `[pensee]`; checked: image, decode (single `e` in ciphertext for *pensée*).
- `18 62 72 5 17 4` (5939 L02, `soufre`) - read: `[souffre]`; checked: image, decode (single `f` in ciphertext for *souffre*).
- `2 63 13 18 14 11 36 19 53 13 34` (5939 L04, `consolatina`) - read: `consolati[o]n a`; checked: image, decode (author omitted `o` before `n`).
- `18 71 5 8 17 4` (5941 L02, `sufire`) - read: `[suff] ire`; checked: image, decode (single `f` in ciphertext for *suffire*).
- `42 13 21 43 11 14 15 44 17` (5941 L02–L03, `enveloper`) - read: `envel [opper]`; checked: image, decode (single `p` in ciphertext for *envelopper*).
- `4 15 25 13 18` (5941 L03, `epans`) - read: `epans`; checked: image, decode (scan clearly prints `15 = p`, not `11 = l`; retained literally in mechanical replay, likely an authorial slip for *élans* or an abbreviation of *épanchements*).
- `2 25 17 4 18 4 18` (5941 L04–L05, `careses`) - read: `[caress] es`; checked: image, decode (single `s` in ciphertext for *caresses*).

## Remaining gaps
- `5939 L02 [pensee]` — single `e` printed for *pensée* (blocker: too-short).
- `5939 L02 [souffre]` — single `f` printed for *souffre* (blocker: too-short).
- `5939 L04 consolati[o]n` — `o` omitted in *consolation* (blocker: too-short).
- `5941 L02 [suff] ire` — single `f` printed for *suffire* (blocker: too-short).
- `5941 L03 [opper]` — single `p` printed for *envelopper* (blocker: too-short).
- `5941 L04 [caress] es` — single `s` printed for *caresses* (blocker: too-short).

## Escalation
- [x] siblings: Consolidated both September 1886 Jane notices (#5939 and #5941) into this folder.
- [x] clear-pages: Checked both Gallica issues and crops; no cleartext translation accompanies either notice.
- [x] known-keys: Applied the shared 25-letter shifted alphabet + decade vowel homophone table across both notices.
- [x] print: Checked Didier Müller index and Dani-Navarr0/Ciphers (prior readings credited).
- [x] key-rebuild: All 229/229 numerical tokens already decode cleanly; the 6 marked words are authorial/compositor single-letter omissions in the printed French, not missing key values.
- [x] retry: Re-verified all 6 marked words against both Gallica crops; no further key extension is needed.
