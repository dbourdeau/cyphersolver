# Verification & Re-check Log (`paets1674_oct`)

This log records the image-level re-checks performed on `targets/paets1674_oct/` (catalogue 4336, `NL-HaNA 3.01.18 inv. 385`, scans `0120R–0123R`). It documents a second image-checking pass with the key known (not an independent human verification).

> Superseded in part on 25 Dec 2026: a second copy made without sight of these files (issue #3780) corrects items 2, 4, 7, 8, 9 and 11 below (NOTES.md, Reading notes).

## 1. Full Page Coverage Check (`0120–0124`)

- `0120L`: Docket of preceding letter (`26 7b 1674`, *Amb.r Paets uyt Parys* / Madrid) — no cipher.
- `0120R`: Page 1 of 10 Oct 1674 despatch — 5 runs transcribed (`20R-01` to `20R-05`).
- `0121L`: Page 2 — 9 runs transcribed (`21L-01` to `21L-09`).
- `0121R`: Page 3 — 3 runs transcribed (`21R-01` to `21R-03`).
- `0122L`: Page 4 — 14 runs transcribed (`22L-01` to `22L-14`).
- `0122R`: Page 5 — 16 runs transcribed (`22R-01` to `22R-16`).
- `0123L`: Page 6 + signature + clear P.S. on Prince of Orange's cipher — 2 runs transcribed (`23L-01` to `23L-02`).
- `0123R`: Second postscript — 6 runs transcribed (`23R-01` to `23R-06`).
- `0124L`: Docket (`10 Oct. 1674`) — no cipher.
- **Total:** 55 runs, 1,190 tokens, 81 distinct tokens. Zero untranscribed pages remain.

## 2. 2x–3x Zoomed Image Re-checks on Doubtful Groups & Slips

1. **`20R-02` (`145`):** 2x zoom confirms `145`; unglossed 3-digit code, counted as a hole.
2. **`21L-06` (`haer met 25: ofte wel 20: 65,72. 12:`):** 2x zoom confirms `25:`, `20:`, and `12:` are clear numerals separated by cipher `65,72` (*of* in Alphabet D) before `61,75,70,73,64,73,66` (*schepen*).
3. **`21L-04` (`68,56,75,75,73`):** 3x zoom corrected initial `60` (`geuaertycce`) to `68` (`geuaerlycce`).
4. **`21R-02` (`255.` and `12,10,27,10,19,16,21,14`):** 2x zoom confirmed `255` (`{Haer Ho: Mo:}`, correcting initial misread `205`) and confirmed the encipherer omitted `22` (`o`) in `catalgne` (*Catal[o]gne*; counted as a hole).
5. **`22L-09` (`323`):** 2x zoom confirms `323` (`{den Coninck van Vranckryck}`).
6. **`22L-10` (`28,13,25,13,20`):** 3x zoom corrected initial `24` (`weren`) to `25` (`wesen`).
7. **`22L-12` (`17,13,19,22,13,20`):** 2x zoom confirms `17` (`i`) written in ink where `12` (`d`) is expected (`iempen` for *[d]empen*; counted as a hole).
8. **`22L-14` (`12,13,26`):** 3x zoom confirms `13` (`e`) written in ink where `32` (`a`) is expected (`det rycc` for *d[a]t rycc*; counted as a hole).
9. **`22R-02` (`45,44,39,37,51,38,42,42,37,44`):** 3x zoom confirms `38` (`f`) written in ink where `33` (`a`) is expected (`ongeufllen` for *ongev[a]llen*; counted as a hole).
10. **`22R-05`–`22R-06` (`37,37,44,41,39,49,50,37. 40,45,45,46` and `48,37,49,50,37,37,48,36,37`):** 2x zoom confirms `eenigste hoop` and `resteerde` (after a crossed-out digit before `48`).
11. **`23R-01`–`23R-02` (`336` and `308`):** 2x zoom confirms `336` (unglossed, counted as a hole) and `308` (`{den Coningh van Engelandt}`).

## 3. Deterministic Replay & Count Check

- `python3 targets/paets1674_oct/decode.py` reproduces `decryption_1674-10-10.txt` byte-for-byte.
- Every `recovered`/`glossed` entry in `key.tsv` is attested in `transcription_1674-10-10.txt`; all unattested letters are marked `unverified`.
