# Ordnungspolizei Doppelkasten radiograms, 27 February 1942 (`orpo1942`)

**Status: Solved (13 December 2026).** One pair of 5×5 squares decrypts all eight surviving slices of G.P.D. 665 (`D33`, `D34a/b`, `E72a/b`, `D67a/b`, and unified `C43` including `FTEILZ`). See [METHOD.md](METHOD.md) for the recovery method, [reading_de.md](reading_de.md) and [translation_en.md](translation_en.md) for the full German reading and English translation, [READINGS.md](READINGS.md) for textual commentary, and [reader.html](reader.html) for an offline pair-by-pair trace viewer. Run `python3 decode.py --check` and `python3 compare_readings.py` from this folder to verify all 552 complete pairs and editorial diffs with standard-library Python 3.

## Recovered key

```text
     A             B
 E N W I D     G D P O Q
 U M Y T H     R W A K B
 V P L S R     U E S V I
 B Q Z G O     M C L F N
 K C A X F     H Z X Y T
```

`A = ENWIDUMYTHVPLSRBQZGOKCAXF`, `B = GDPOQRWAKBUESVIMCLFNHZXYT`, width `17`, rounds `2`, same-row encryption shift `+1`, `I = J` ([key.json](key.json)).

## Archival source and target scope

Source: Frode Weierud, *German Police Doppelkastenschlüssel Messages* (CryptoCellar, 5 August 2020; `german-police-doka-messages.pdf`), transcribed from NARA RG 457 HCC Boxes 1386 and 202 (stamped `G.P.D. 665`, items 1–5) and listed in Klaus Schmeh's unsolved WWII ciphers (30 August 2020 / 2021 list).

Under the one-key rule (George Lasry, 14 October 2026), Weierud's six messages were split into two entries:
- **`orpo1942jun`:** Message `A115` of 16 June 1942 (discriminator `ARTTN`, a different daily key with a surviving Bletchley decrypt reproduced in Hanyok, *Eavesdropping on Hell*, NSA 2005).
- **`orpo1942` (this entry):** The 27 February 1942 daily key (`D33`, `D34`, `E72`, `D67`, plus `C43`, which is now confirmed to use the exact same two squares and line width).

| ID | Printed date | Route (corrected from Note G) | Letters (excl. discriminator) | Discriminator |
|---|---|---|---|---|
| D33 | 27 Feb 1942 | Berlin → SRS9 via DQH and SRS1 | 74 | KFWOJ (`WOJ`) |
| D34 | 27 Feb 1942 | DSO Kommandostab RFSS → SQF Mogilev | 160 + 86 | DNOSX (`OSX`) / DRANR (`ANR`) |
| E72 | 27 Feb 1942 | SRS2 Brest → SRS3 Proskurov via SRS1 | 178 + 144 | SBWYY (`WYY`) / LENRA (`ANR`) |
| D67 | 27 Feb 1942 | SRS2 Brest → SRS3 Proskurov via SRS1 | 170 + 158 | OWQWJ (`WOJ`) / WNSXO (`OSX`) |
| C43 | 28 Feb 1943* | SRS1 Rovno → SRS Kiev | 138 (incl. `FTEILZ`; part 2 lost) | SRXOS (`OSX`) |

*Routes corrected on 13 December 2026 from Note G in the original scans: the station before `NR` originated the message and the station after the letter count was the recipient. The route correction was also noted independently by Jason Yao in issue #2177. The four discriminators (`WOJ`, `OSX`/`XOS`, `ANR`, `WYY`) match the four-discriminator-per-daily-key rule. `C43`'s printed date (`28/2/43`) remains an archival question, as it decrypts cleanly with the same 27 February 1942 squares.*

In the UK National Archives catalogue, G.P.D. 665 falls within **TNA HW 16/33** (G.P.D. 584–746, January–April 1942), marked "Missing at transfer" (an earlier note mistakenly cited HW 16/17, which covers GPDD 1–50 in April–May 1942).

## Cipher specification

- **OKH draft (2 Dec 1940) and OKW manual (Dec 1941), *Schlüsselanleitung für den Doppelkastenschlüssel*:** Two 5×5 squares (`I = J`); plaintext written in double lines of **17** (a short final block is divided equally); each vertical pair is enciphered **twice** through the same pair of squares; same-row encryption shifts **+1** (one step right). Spelling conventions: `CH → Q`, `ß → SZ`, `X` as separator/punctuation, `ZWO` for 2.
- **Confirmed on `orpo1942`:** Single-pass *Doppelkasten* does not fit the intercepts, confirming double-pass `DK²`. Neither recovered square shows alphabetical keyword ordering under any cyclic shift of its columns. All 552 complete pairs across the 8 slices re-encrypt identically (`python3 decode.py --check`).

## Transcription doubts

- `T.` and `.M` (`E72b`, offsets 32–35) - read: `TX` → `MW` (pt offsets 16, 33) and `IM` → `EL` (pt offsets 34, 51); checked: image, decode; two illegible letters in Weierud's scan, kept as `?` in `raw.txt` and `decryption.txt` and inferred as `{+m}`, `{+we}`, `{+l}` in `reading_de.md` while preserving both surviving ciphertext letters `T` and `M`.
- `ALAPM` vs `ALT 5/2 ALXPM` (`D67a`, group 33, pair index 81) - read: `XP` → `GE` (changing raw `VURBI` to `VERBI`, joining `NDUNG` in `D67b` as `VERBINDUNG`); checked: image, decode; recorded scan alternative confirms `XP`.
- `FTEILZ` (`C43`, offsets 74–79) - read: `FT EI LZ` → `EH RP NT` (completing `UEBERNAHME` and `HPTM`); checked: image, decode; visible on page 10 of Weierud's scan, confirming unified 138-letter `C43`.
- `ZAVGO` (`D67a`, group 2/6) - read: `ZAVGO`; checked: image, decode; follows the operator's check line in Weierud's scan.
- Transmission/copying garbles (all slices, 34 pairs beyond `D67a` ALT) - read: audited pair-by-pair in [edits.csv](edits.csv) (32 single-letter and 2 two-letter ciphertext differences against [proposed.txt](proposed.txt)); checked: decode; raw output left unaltered in [raw.txt](raw.txt) and [decryption.txt](decryption.txt).

## Remaining gaps

- **`E72b` two damaged ciphertext letters** (`T.` and `.M`, offsets 32–35): illegible on the surviving intercept sheet; contextually filled with zero contradiction to the surviving letters, left open in raw output.
- **`D34a` opening `[?T]`** (`HSSuPF [?T] Mi`) and **`E72a` `[?je]`** (raw `IIE` before `ZWO`): exact expansion uncertain without parallel clear records.
- **`C43` opening callsign and lost part 2** (`[?ZUGWMSBERGORRW] meldet [?HSSuPF FRLHV]`): opening station/unit abbreviation not identified; the printed date (`28/2/43` vs 27 Feb 1942 key) and the missing second transmission remain archival questions.
