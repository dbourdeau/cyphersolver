# nfish1875: Nicholas Fish to Secretary of State Hamilton Fish, Berlin, 7 December 1875 (Sevellon A. Brown's May 1875 State Department Quagmire III cipher)

Status: read in part (41 of 53 plaintext words exact = 77.4%, 12 holes for words containing a corrected clerk-copy letter; 53 of 53 words understood in context; 234 of 247 ciphertext letters = 94.7% exact after reconciling 8 cursive ink alternatives listed by the blind reader, 226 of 247 = 91.5% exact from blind first-choice shapes alone, with 13 single-letter Berlin clerk copy slips across 12 words preserved verbatim in the transcription and bracket-marked in the reading).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

This folder holds one unglossed U.S. diplomatic cipher cable preserved in National Archives Record Group 59, microfilm publication M44 (*Despatches from U.S. Ministers to Germany*, roll 28, Vol. 10, Oct. 25 - Dec. 31, 1875), NAID 188823121, frame 0247 (digital object 188823368, right page). Headed `Enclosure 4. to No. 220. / Mr. N. Fish to Secretary of State Decr. 7. 1875 / Copy. Cipher-telegram.` and addressed `Fish, Secretary Washington D.C.`, it is signed `Fish Chargé` (Nicholas Fish, U.S. Chargé d'Affaires in Berlin and son of Secretary of State Hamilton Fish) and consists of 49 five-letter cipher groups plus a 2-letter closing group (`tj`), 247 letters in all. Although Despatch No. 220 (8 December 1875) lists Enclosure 4 as `"with translation of the same"`, no translation page is filed or filmed on M44 roll 28.

The left page of the same microfilm spread (frame 0247, `M44-028-0248.jpg`) holds the closing 21 five-letter cipher groups of Enclosure 3 to No. 220 (Secretary Hamilton Fish's 6 December 1875 outgoing wire from Washington under the same `JASMIN` key). Because the clear outgoing text of Enclosure 3 survives in Department instructions to Germany (M77), only the unglossed right-page Enclosure 4 (Nicholas Fish's 7 December 1875 reply) is packaged here.

## How the cipher works

The telegram uses the U.S. Department of State's **May 1875 interim cipher**, introduced in April-May 1875 by Chief Clerk Sevellon A. Brown to replace the compromised 1867 diplomatic codebook (`targets/statecode1867/`) before the Red Code was issued in November 1876. It is a **period-5 Quagmire III** polyalphabetic substitution cipher using a single shared 26-letter mixed sliding alphabet:

```
WKFMHGONEVIDTUZSRPXBLAJQCY
```

This exact 26-letter mixed base alphabet was supplied from the archival Department of State codebook roll NARA RG 59 T1171 roll 1 (`NAID 417267710`, frames 0576-0577), where it was carried over into the Spelling Code (p. 579) of the November 1876 Red Code; it was not recovered from ciphertext alone. No key sheet or keyword list for the 1875 interim cipher survives in T1171.

On the 247-letter ciphertext (`transcription/berlin-1875-12-07.txt`), the Index of Coincidence rises sharply at period 5 (`IC(1) = 0.0401`, `IC(5) = 0.0692`). Given the archival T1171 mixed base alphabet, ciphertext-only coordinate ascent against the repository's external English 4-gram model (`lang/lm.py`, `en-modern`, order 4) uniquely recovers the undocumented 5-position cyclic shift vector **`[25, 19, 7, 14, 11]`** (on both the reconciled transcription and the raw blind primary transcription):

```
C_i = ALPH[(POS[P_i] + shift[i mod 5]) mod 26]
P_i = ALPH[(POS[C_i] - shift[i mod 5]) mod 26]
```

Algebraically, aligning index letter **`J`** (`POS['J'] = 22`) on the plaintext slider against the five key letters **`A, S, M, I, N`** on the ciphertext slider yields `POS[k] - POS['J'] mod 26 = [25, 19, 7, 14, 11]`, identifying the six-letter keyword **`JASMIN`** (`J` as index letter plus `ASMIN` as the five cyclic shifts).

In `control.py`, the recovered key scores `-5.0008` per character on `en-modern` order 4, beating **1,000 of 1,000** random period-5 shift vectors on the same alphabet (`null = -10.0463 +/- 0.4063`, `z = +12.42`) and **1,000 of 1,000** random 26-letter Quagmire III alphabets at the same shifts (`null = -10.0726 +/- 0.3375`, `z = +15.03`).

## What was happening

Decoded (`reading/berlin-1875-12-07.md`), Nicholas Fish reports to Secretary of State Hamilton Fish at 8:10 p.m. on 7 December 1875 on his confidential diplomatic démarche at the German Foreign Office concerning the Ten Years' War in Cuba:

> Telegram of sixth received. Enclosure of one forty-eight read to Mr. von Bulow. He thanked for information, said he would lay it at an early day before Emperor and Prince Bismarck; that in the interest of peace and commerce Germany desired question settled, but he could only take the matter ad referendum.

This matches the historical narrative of Nicholas Fish's accompanying Despatch No. 220 (8 December 1875, NAID 188823121, frames 0240-0243): following Secretary Fish's circular instruction No. 148 (which enclosed his confidential instruction No. 266 to Caleb Cushing in Madrid warning that the United States might feel compelled to intervene if Spain failed to end the Cuban insurrection), Nicholas Fish met German State Secretary for Foreign Affairs Bernhard Ernst von Bülow on 7 December 1875. Von Bülow promised to lay the communication before Emperor Wilhelm I and Chancellor Otto von Bismarck, agreed that Germany desired a settlement in the interest of peace and commerce, and took the matter *ad referendum*.

## Transcription doubts

Two separate visual transcriptions were produced from the NARA scan (first by the main agent, second strictly blind without any alphabet, keyword, or plaintext context; recorded in `work/readers.tsv`). On the blind reader's primary shapes alone, 226 of 247 letters (91.5%) decode directly to the plaintext; reconciling 8 cursive ink pairs explicitly listed by the blind reader (`u`/`n`, `e`/`c`, `o`/`v`, `g`/`q`) brings exact letter agreement to 234 of 247 (94.7%). The remaining 13 positions are clear-ink Berlin clerk copy slips made when transcribing the file copy (`Copy. Cipher-telegram.`), preserved verbatim in `transcription/berlin-1875-12-07.txt` and bracket-marked in `reading/berlin-1875-12-07.md`. Every reconciled doubt and clerk slip is listed below:

- `u` (G02 pos 5, `szilu`) - read: `u` (`f` in `of`); checked: image, decode, transcription; blind reader gave `u` first choice (`{u|n}`), matching cup-shaped `u`.
- `j` (G05 pos 4, `ekxjx`) - read: `j` (`e` in `received`); checked: image, decode, transcription; blind reader caught dotted `j`.
- `e` (G06 pos 5, `quume`) - read: `e` (clerk slip for `c`, decoding `q` -> `[u]` in `enclosure`); checked: image, decode, transcription; ink clearly shows `e`, kept verbatim and bracketed in reading.
- `p` (G07 pos 5, `skurp`) - read: `p` (`o` in `one`); checked: image, decode, transcription; blind reader caught unlooped `p`.
- `o` (G09 pos 3, `dxocr`) - read: `o` (clerk slip for `s`, decoding `y` -> `[e]` in `eight`); checked: image, decode, transcription; ink clearly shows `o`, kept verbatim and bracketed in reading.
- `g` (G10 pos 3, `mggjo`) - read: `g` (clerk slip for `q`, decoding `c` -> `[r]` in `read`); checked: image, decode, transcription; clearly left-looped `g` in ink, kept verbatim and bracketed in reading.
- `u` (G12 pos 4, `eyzuc`) - read: `u` (clerk slip for `n`, decoding `y` -> `[b]` in `Bulow`); checked: image, decode, transcription; clearly cup-shaped `u` in ink, kept verbatim and bracketed in reading.
- `n` (G13 pos 3, `bynxp`) - read: `n` (`w` in `Bulow`); checked: image, decode, transcription; blind reader gave `u` with cursive alternative `n` (`{u|n}`); `n` is uniquely selected by the key and `Bulow`.
- `p` (G13 pos 5, `bynxp`) - read: `p` (clerk slip for `b`, decoding `o` -> `[e]` in `he`); checked: image, decode, transcription; blind reader confirmed unlooped `p`, kept verbatim and bracketed in reading.
- `q` (G14 pos 2, `dqfat`) - read: `q` (`h` in `thanked`); checked: image, decode, transcription; blind reader gave `q` first choice (`{q|g}`), right-rising without left loop.
- `c` (G17 pos 4, `fzbcp`) - read: `c` (`i` in `information`); checked: image, decode, transcription; blind reader gave `c` first choice (`{c|e}`).
- `c` (G18 pos 4, `oefcj`) - read: `c` (`i` in `said`); checked: image, decode, transcription; blind reader gave `e` with cursive alternative `c` (`{e|c}`); `c` is uniquely selected by the key and `said`.
- `n` (G19 pos 3, `mknlc`) - read: `n` (`w` in `would`); checked: image, decode, transcription; blind reader gave `u` with cursive alternative `n` (`{u|n}`); `n` is uniquely selected by the key and `would`.
- `a` (G22 pos 4, `okfag`) - read: `a` (clerk slip for `h`, decoding `n` -> `[r]` in `early`); checked: image, decode, transcription; ink clearly shows `a`, kept verbatim and bracketed in reading.
- `c` (G25 pos 3, `njcjk`) - read: `c` (`p` in `Emperor`); checked: image, decode, transcription; blind reader gave `e` with strong alternative `c` (`{e|c}`); `c` is uniquely selected by the key and `Emperor`.
- `v` (G26 pos 2, `gvfaj`) - read: `v` (`r` in `Emperor`); checked: image, decode, transcription; blind reader gave `o` with cursive alternative `v` (`{o|v}`); `v` is uniquely selected by the key and `Emperor`.
- `q` (G29 pos 5, `lvgsq`) - read: `q` (`t` in `that`); checked: image, decode, transcription; blind reader gave `q` first choice (`{q|g}`), right-hooked final `q`.
- `q` (G31 pos 2, `dqacx`) - read: `q` (`h` in `the`); checked: image, decode, transcription; blind reader gave `q` first choice (`{q|g}`).
- `a` (G31 pos 3, `dqacx`) - read: `a` (clerk slip for `s`, decoding `z` -> `[e]` in `the`); checked: image, decode, transcription; ink shows `a`/`o` (`{a|o}`), kept verbatim as `a` and bracketed in reading.
- `g` (G32 pos 3, `dkgjw`) - read: `g` (clerk slip for `q`, decoding `c` -> `[r]` in `interest`); checked: image, decode, transcription; clearly left-looped `g` in ink, kept verbatim and bracketed in reading.
- `l` (G34 pos 1, `lpsvx`) - read: `l` (`a` in `and`); checked: image, decode, transcription; blind reader confirmed tall `l`.
- `v` (G34 pos 4, `lpsvx`) - read: `v` (`a` in `and`); checked: image, decode, transcription; blind reader gave `o` with strong alternative `v` (`{o|v|a}`); `v` is uniquely selected by the key and `and`.
- `e` (G39 pos 5, `skxde`) - read: `e` (clerk slip for `c`, decoding `q` -> `[u]` in `question`); checked: image, decode, transcription; blind reader confirmed `e`, kept verbatim and bracketed in reading.
- `c` (G40 pos 4, `nebcp`) - read: `c` (`i` in `question`); checked: image, decode, transcription; blind reader gave `c` first choice (`{c|e}`).
- `q` (G41 pos 5, `oeswq`) - read: `q` (`t` in `but`); checked: image, decode, transcription; blind reader gave `q` first choice (`{q|g}`).
- `q` (G43 pos 2, `dqotp`) - read: `q` (`h` in `he`); checked: image, decode, transcription; blind reader gave `g` with cursive alternative `q` (`{g|q}`); `q` is uniquely selected by the key and `he`.
- `o` (G43 pos 3, `dqotp`) - read: `o` (clerk slip for `s`, decoding `y` -> `[e]` in `he`); checked: image, decode, transcription; clearly closed oval `o` in ink, kept verbatim and bracketed in reading.
- `v` (G45 pos 4, `bxbvt`) - read: `v` (`a` in `take`); checked: image, decode, transcription; blind reader gave `o` with cursive alternative `v` (`{o|v}`); `v` is uniquely selected by the key and `take`.
- `x` (G47 pos 5, `lgbjx`) - read: `x` (clerk slip for `k`, decoding `n` -> `[r]` in `matter`); checked: image, decode, transcription; clearly inked `x`, kept verbatim and bracketed in reading.
- `l` (G48 pos 1, `lhgju`) - read: `l` (`a` in `ad`); checked: image, decode, transcription; blind reader confirmed tall `l`.
- `g` (G48 pos 3, `lhgju`) - read: `g` (clerk slip for `q`, decoding `c` -> `[r]` in `referendum`); checked: image, decode, transcription; clearly left-looped `g`, kept verbatim and bracketed in reading.
- `u` (G49 pos 2, `nusaj`) - read: `u` (clerk slip for `v`, decoding `l` -> `[r]` in `referendum`); checked: image, decode, transcription; clearly cup-shaped `u`, kept verbatim and bracketed in reading.

## Remaining gaps

- **Thirteen single-letter clerk copy slips on the Berlin file copy** (`G06 e`, `G09 o`, `G10 g`, `G12 u`, `G13 p`, `G22 a`, `G31 a`, `G32 g`, `G39 e`, `G43 o`, `G47 x`, `G48 g`, `G49 u`): blocker: `needs-physical-access`. Twelve words contain a corrected letter and are counted as holes under the strict rule (41 of 53 exact = 77.4%, read in part; 53 of 53 words understood in context); the original received Western Union cable slip or missing Enclosure 4 translation sheet in NARA RG 59 State Department cable files would confirm whether each slip entered during Berlin file-copying or transatlantic transmission.

## Prior art

No prior publication or archival clear copy of Enclosure 4 was found. The missing translation page was not filmed in NARA M44 roll 28 (NAID 188823121), outgoing Department instructions (M77) hold only Washington's outgoing cables rather than Berlin's incoming reply, and searches of *Foreign Relations of the United States* (1875-1876) and web sources for Nicholas Fish's 7 December 1875 telegram returned no printed text of the cable. We welcome corrections if an earlier reading is known.

## Provenance and licence

All scans are public-domain US federal records from NARA Record Group 59 (`sources.tsv`: M44 roll 28, NAID 188823121, frame 0247; T1171 roll 1, NAID 417267710, frames 0576-0577). Andrew Beling set the research scope; AI agents located the unglossed Berlin cable, produced two separate visual transcriptions (the second blind), supplied the T1171 mixed base alphabet from the archival codebook, recovered the undocumented period-5 `JASMIN` shift key ciphertext-only, and ran the statistical controls. No person has checked the transcription against the scan yet.
