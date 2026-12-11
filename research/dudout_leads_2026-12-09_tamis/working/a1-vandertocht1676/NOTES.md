# A1 — Jacob van der Tocht to Gaspar Fagel, Wittstock, 19/29 June 1676 (working notes)

**We could not get further; we share everything so anyone can finish it. Not read by the 95 % rule.**

Transcriptions, keys and readings were made by AI agents (Claude) run by Brice Dudout; no person has checked them.

## Source
- Nationaal Archief, Raadpensionaris Fagel, NL-HaNA 3.01.18 inv. 270, scans 0048 (right page) and 0049 (left page).
- Same volume as your catalogue 4424 (Van der Tocht to Fagel, 21/31 August 1676, scan 0108).
- No image is included. The images are on the Nationaal Archief site.

## What is in cipher
- 11 short cipher passages inside clear Dutch text, 99 groups in all. No contemporary decipherment on these pages.
- The clear text is about the Brandenburg court: a closer alliance with the States General, the children of the "tweede bed", the "oudsten Prins".
- System: Dutch numeric nomenclator. 3-digit codes (about 100-436) are words and names. 1-2 digit numbers and single letters are letters (homophones). Some letter pairs (R.J., B.B., X, CC, H.H.) are names.
- The sign written like a double loop (ꝏ) is a form of the digit 0. We write it 0.

## What we did
1. We built a key from the contemporary interlinear decipherments of two other Van der Tocht letters in the same volume: 21/31 August 1676 (scan 0108) and 5 November 1676 (scans 0158-0159). This first table has about 30 codes (`TABLE-CLE-v1.tsv`).
2. We froze that key, a scoring script and a Dutch reference word list, and wrote a pre-registration (`PREREG-B2.md`). Its hash was time-stamped (RFC 3161, DigiCert) on 8 Dec 2026 at 08:36:32 GMT, before the Wittstock pages were opened.
3. A calibration on the November letter (circular, not decisive) already gave S = 0.462 against a best control of 0.484. So the pre-registration predicted, in writing, that the test would fail.
4. We transcribed the Wittstock groups and froze the transcription before decoding (`TRANSCRIPTION-B2.txt`).
5. One run of the test (`MESURE-B2.txt`).
6. Later the same day, other agents built a much larger key (v4, 173 codes) from 14 glossed pages of the same volume. **That v4 key was never applied to the Wittstock letter.** See "What could unlock it".

## The test and why it failed
- Metric: share of groups that fall in a decoded unit whose words are all in the reference word list. 200 control keys with permuted values.
- Bar fixed in advance: S >= 0.85 and S >= best control + 0.30.
- Result: 99 groups; the key covers 0.253 of them; **S = 0.121**; controls median 0.152, p99 0.222, max 0.232. **Bar not met.**
- Why: the v1 key covered only a quarter of the groups. Also, the word-list metric accepts word codes even when they are permuted, so it cannot validate a nomenclator made mostly of word codes.

## What we read (partial)
Notation: **sure** / {probable} / ‹unresolved›. Clear context in quotes.
1. "… over de negotiatie van" ‹317 37 77 67› e ‹45 a p Za› **aen** "dit Hof"
2. "dat seekerlyk R.J." **van** ‹206› {doen} **hadde** "genoten"
3. ‹e d f r o a l› d ‹30› y e ‹7 13 43› r ‹w 2 59 5 0 n 6› e ‹p 44› (25 groups, almost all outside the key)
4. "en dat de" ‹00 57 35 13 15 21› "hem selfs sulx mondelinge hadde geseyd"
5. "weet ook wel dat hy Ed. daer voor houd" **dat** ‹100› RJ BB **aen** ‹206 99› {hooft} "vercocht"
6. "… d'opsicht van" ‹317 336› **van** "het tweede bed"
7. "gelyk als E. by 't leven van overleden" d h ‹32› r ‹336› "is geweest Furst van"
8. "Furst van" ‹f 40 09 36 a 77› e t a ‹59› "dat ongehoort was" (probably a place name, 10 groups; "Halberstadt" was tried and does not fit)
9. "den oudsten Prins van 't" ‹27 99 01 20 7 100 6 a c› e d "mogen worden"
10. ‹309› **van** ‹f e n c a p› e ‹r 5 59› "en dat hy … sal aen hand houden"
11. "en dat hy melde opsicht" ‹413 6 99 a 336› "en ten vollen geoccupeert is"

- Sure words: 7 (aen ×2, van ×3, hadde, dat) out of about 35-40 words in cipher: **about 20 %**.
- Note: with the v4 key, 394 = heeft (not "hooft"), 390 = hadde or in, 309 = geweest, 413 = over (probable). So passages 5, 10 and 11 above should be re-read with v4.

## A related letter in the same key (sub-folder `anklam-letter-v0089/`)
- Van der Tocht to Fagel, camp before Anklam, August 1676, inv. 270 scan 0089, left page: a long cipher letter with **no** gloss.
- Second pre-registration (`PREREG-C.md`, time-stamped DigiCert 8 Dec 2026 12:27:23 GMT) with the frozen v4 key and a character 5-gram language model; calibration on scan 0149 right page (which has a contemporary decipherment in the margin).
- Calibration: S = 0.422, controls max 0.121; 24 of 28 glossed tokens exact. The bar 0.85 was out of reach, so failure was predicted in writing.
- One run on scan 0089 left: 441 groups, coverage 0.968, **S = 0.317**; controls min 0.045, median 0.082, p99 0.116, max 0.129. **Bar (0.85, and max + 0.30) not met.**
- Partial reading after the test: 223 words deciphered (about 860 characters): **185 sure (83 %)**, 13 probable, 5 restored, 20 unresolved. Not read by the 95 % rule. Topics: Derfflinger ("Dorpflyn"), Swerin "doot vyand" of the States and the Prince of Orange, the Electress and the Hofyser debt, an alliance "als Baron".

## What we did not try / what could unlock it
- **Apply the v4 key (`TABLE-CLE-v4.tsv`, 173 codes) to the Wittstock transcription.** This is the obvious next step. The v4 key covers about 0.95 of groups on new pages of the same volume.
- Codes still unknown in Wittstock: 206, 317, 336 (4×), 99 (3×), 100 (2×) and others. More glossed Van der Tocht letters would help: inv. 270 pages not yet learned include scans 0030-0034, 0038-0041, 0045-0047, 0059, 0091-0092, 0138 right, 0139 left, 0145-0148 right.
- The decipherment written in the margin and at the foot of scan 0149 right is not transcribed; it would add many codes.
- Other unglossed pages in inv. 270 not read: 0073 left, 0080 right, margins of 0085-0086 right, 0119 right, 0159 left, 0169 right.
- A clear copy of the Wittstock letter (a register of Fagel's incoming letters, or a copy sent on to the Prince of Orange) would settle it. We did not look for one.
- The key is not the Paets key (inv. 385, your PRs #1470/#1486/#1488): 133 = Elector of Brandenburg here, 209 in Paets.

## Polyvalent codes (important for anyone decoding)
In v4, several codes have two or more attested values, chosen by context: 390 = hadde / in; 400 = nader / connen; letters 0 = e / i, 6 = l / d, 9 = e / s / f, 00 = e / l / w, 20 = e / t, 40 = a / m, 60 = a / d, 70 = r / o. A one-value-per-code decoder will fail on these.

## Files
All text, mostly in French; codes and Dutch words are as in the original.

| File | What it is |
|---|---|
| `TRANSCRIPTION-B2.txt` | Wittstock letter: the 99 cipher groups, one line per passage, with the clear context. Frozen before decoding. |
| `KEY-B2.tsv` | The key applied to Wittstock (subset of v1: 24 word codes + 19 letter codes). |
| `DECODAGE-MECANIQUE-B2.txt` | Mechanical decode of Wittstock with KEY-B2 (‹x› = code not in the key). |
| `PREREG-B2.md` | Pre-registration of the Wittstock test (metric, controls, bar, written prediction of failure). |
| `MESURE-B2.txt` | Output of the single Wittstock run. |
| `calib_N.txt` | The November-letter groups used for the circular calibration. |
| `LECTURE-B2.md` | Partial reading of Wittstock, passage by passage, with sure / probable / unresolved. |
| `TABLE-CLE-v1.tsv` | First key table (about 30 codes) from the glossed letters of August and November 1676, with attestations. |
| `TABLE-CLE-v4.tsv` | Latest key table: 173 codes (135 sure, 25 probable, 10 polyvalent, 1 conflict, 2 unknown), with class (nom = name, mot = word, lettre = letter), number of attestations, pages and status (sûr = sure, probable, polyvalent, conflit = conflict, inconnu = unknown). Page labels are explained in its header. |
| `glossed-pages/TRANSCRIPTION-v*.txt` | Transcriptions of the 14 glossed pages used to build the keys (groups aligned with the contemporary gloss): scans 0005 right, 0081 left/right, 0082 left/right, 0083 left, 0108, 0156 right, 0158-0159, 0163 right, 0164 left (two parts), 0164 right, 0166 left. |
| `anklam-letter-v0089/TRANSCRIPTION-v0089g.txt` | Unglossed Anklam letter (scan 0089 left): 58 segments, 441 groups. Frozen before the test. |
| `anklam-letter-v0089/PREREG-C.md` | Pre-registration of the second test (language-model metric, controls, bar, written prediction of failure). |
| `anklam-letter-v0089/TRANSCRIPTION-v0149d.txt` | Calibration page (scan 0149 right). |
| `anklam-letter-v0089/ETALONNAGE-v0149d.txt` | Calibration output on scan 0149 right. |
| `anklam-letter-v0089/MESURE-C.txt` | Output of the single run on scan 0089 left (with the decode, segment by segment). |
| `anklam-letter-v0089/LECTURE-v0089g.md` | Partial reading of the Anklam letter (clear in italics, decipherment in roman; sure / {probable} / [restored] / ‹unresolved›) and notes for a v5 key. |
| `anklam-letter-v0089/LECTURE-v0089g-segments.txt` | The same reading, segment by segment. |

Left out: scoring scripts, the reference word list and language-model corpus (built from your Paets readings), hash and time-stamp files, older key versions v2 and v3 (superseded by v4). Ask if you want any of them.
