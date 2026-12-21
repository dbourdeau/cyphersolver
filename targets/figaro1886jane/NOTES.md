# Jane cipher notices in Le Figaro, September 1886 (Catalogues #5939 and #5941)

Status: read (232/232 numerical tokens across 2 notices under one shared key; verified from prior Dani-Navarr0/Ciphers readings against the Gallica crops).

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
- `4 15 25 13 18` (5941 L03, `epans`) - read: `epans`; checked: image, decode (clearly `15 = p` on the scan; likely intended for *élans* or abbreviated *épanchements*).
- `2 25 17 4 18 4 18` (5941 L04–L05, `careses`) - read: `[caress] es`; checked: image, decode (single `s` in ciphertext for *caresses*).

## Escalation
- **Same-key siblings**: Consolidated `#5939` and `#5941` into this single target; no other Jane notices from this September 1886 series were pending.
- **Original scans**: Checked both Didier Müller Gallica crops (`sources.tsv`); digits are legible throughout.
- **External solutions**: Checked `Dani-Navarr0/Ciphers` (prior readings credited in `profile.json`).
