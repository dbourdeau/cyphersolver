# Capt. Joseph Manigault's Savannah Signal Office Cipher Letter (7 September 1863)

Status: read in part — **11 of 20 cipher words (55.0%, 9 holes)** on the strict exact count (every word containing a corrected ledger-copyist slip counts as a hole; 79 of 89 decoded units = 88.8% exact, 79 of 90 ink letters = 87.8%, 0 unmarked diffs in `docs/_replay.py`). *(Secondary note: **20 of 20 words understood; the sense of the sentence is not in doubt.**)*

A 100% enciphered Confederate Signal Corps letter sent from the Signal Office at Savannah, Georgia, on **7 September 1863** by **Capt. Joseph Manigault** (A.A.G. & Signal Officer) to **Lt. James Cary** (Acting Senior Signal Officer, Richmond, Virginia). It is entered on manuscript page 38 (frame `0025`, `rg-109-chapter-8-volume-32-misc-0025.jpg`, `4525x3600 px`) of NARA RG 109, *War Department Collection of Confederate Records*, Chapter VIII, Volume 32 Misc (*Letters Sent and Endorsements, Signal Office, Savannah, Georgia, November 1862 - October 1864*, `NAID 7557411`).

The body consists of **20 space-separated cursive cipher groups (90 verbatim ink letters, representing 92 original enciphered positions)** under the 15-letter Confederate Vigenere keyword **`OURDESTINYISONE`** ("Our Destiny Is One"). Full-text searches of *Official Records of the Union and Confederate Armies* Series I Volume 28 Part 2 (`warofrebellion282unit`) and public web indices returned zero hits for this letter, making this a newly read archival dispatch and an early archival witness to `OURDESTINYISONE` (four to six months earlier than the early-1864 Seddon, Magruder, and Polk dispatches cited in published surveys).

## How the cipher works

The letter uses the standard Confederate Army 26-letter Vigenere tableau (`C = (P + K) mod 26`, `P = (C - K) mod 26`, with `A = 0 ... Z = 25`) and the repeating 15-letter keyword `O U R D E S T I N Y I S O N E`, starting at offset `0` (`O`) on the first word of the message body (`W` = `I`). Clear framing lines (heading, address, salutation `"Lieutenant"`, and closing `"Very Respy / Yr obt Svt / Jos Manigault / AAG & Sig Officer"`) are excluded from the cipher stream.

Worked example — the closing sentence fragment (`G12`–`G20`, where the letterbook copyist made only two single-letter slips):

| Group | Ink | Key slice | Calculation (`(C - K) mod 26`) | Plaintext |
|---|---|---|---|---|
| `G12` | `gelxl` | `DESTI` | `G-D=D`, `E-E=A`, `L-S=T`, `X-T=E`, `L-I=D` | `DATED` |
| `G13` | `fcx` | `NYI` | `F-N=S`, `C-Y=E`, `X-I=P` | `SEP` |
| `G16` | `fsj` | `SON` | `F-S=N`, `S-O=E`, `J-N=W` | `NEW` |
| `G18` | `iab` | `INY` | `I-I=A`, `A-N=N`, `B-Y=D` | `AND` |
| `G20` | `jsfx` | `NEOU` | `J-N=W`, `S-E=O`, `F-O=R`, `X-U=D` | `WORD` |

Because the Savannah letterbook is a fair copy entered from a working cipher draft, the copyist introduced several classic 19th-century cursive copyist slips while keeping the underlying 92-position keystream intact:
- **Repeated `q -> g` confusion (3 times):** `G06` (`owbgoemgem` for `OWBQSOEMQEM`) and `G15` (`wfgxsbvvh` for `WFQXSBVVLO`).
- **Four letter-count slips (explicitly modeled in `decode.py` without altering `transcription/savannah-1863-09-07.txt`):** omitted initial `u` in `G04` (`mvgf` for `UMVGF`, `[h]onor`); omitted `s` in `G06` (`owbgoemgem` for `OWBQSOEMQEM`, `ack[no]wle[d]ge`); handwritten `w` split into `rv` in `G14` (`xwervh` for `XWEWH`, `fir[s]t`); and final `lo` merged into `h` in `G15` (`wfgxsbvvh` for `WFQXSBVVLO`, `co[n]taini[ng]`).
- **Five other single-letter substitutions:** `l` for `b` in `G02` (`lryi` = `[h]ave`); `e` for `l` in `G08` (`vswvetl` = `rece[i]pt`); heavy overwritten `w` for `h` in `G11` (`zrxwyi` = `let[t]er`); `a` for `d` in `G17` (`ezjyafwm` = `alph[a]bet`); `v` for `w` in `G19` (`svm` = `k[e]y`).

Every ink slip is preserved verbatim in `transcription/savannah-1863-09-07.txt` and bracketed in `reading/savannah-1863-09-07.md`.

## What was happening

Immediately above this cipher letter on the same ledger page (MS p. 38, dated 5 September 1863), Capt. Joseph Manigault wrote in clear to Lt. Frank Markoe (Commanding Signal Corps, Charleston):

> *"Enclosed I herewith transmit to you the new alphabet adopted by those in authority at Richmond, it having become necessary to change the old alphabet in consequence of the desertion to the enemy of a member of the Signal Corps in East Florida - Lt James Carey requests this new alphabet be adopted at once. I also enclose the Key word in Cypher using the old key word to decypher it."*

Two days later, on **7 September 1863**, Manigault sent this enciphered acknowledgment to Lt. James Cary in Richmond confirming receipt of the 1 September package:

> **"I have the honor to acknowledge the receipt of your letter dated Sep first containing new alphabet and key word."**

On the facing ledger page (MS p. 39), Manigault recorded the distribution of the new alphabet to Savannah's signal stations (Headquarters, Fort Jackson, Beaulieu, Proctor Point, and Thunderbolt), noting each post's copy as `"returned and destroyed"` once memorized.

## Transcription and blind check

The four cipher lines on MS p. 38 were transcribed twice from enlarged native-resolution grayscale crops (`2082x244 px` and `2082x252 px`). The second reader worked strictly blind from the ink without knowledge of the keyword, plaintext, or cipher system, recording every ink-plausible letterform alternative before decoding (`work/readers.tsv`).

- **Keyword matching:** Matched the published 15-letter Confederate Signal Corps keyword `OURDESTINYISONE` at offset 0 on the message body (period-15 language-model coordinate ascent on the ciphertext also surfaced `the ... of your ...` and the acknowledgment wording, while the keyword itself is recorded in published Confederate cryptology literature and credited accordingly).
- **Blind second-reader image-only count:** Across the 20 cipher groups (90 verbatim ink letters representing 92 original enciphered positions; `decode.py` merges the split `rv` in `G14` into 1 decoded keystep unit `14:rv`, giving 89 decoded units in `replay.json`), **76 of 89 decoded units (85.4%) / 76 of 90 verbatim ink letters (84.4%)** (`76 of 91 = 83.5%` of blind pass 2's raw characters) decode mechanically to the exact plaintext letters from the blind reader's first-choice shapes alone (10 of 20 words completely exact: `lam`, `gs`, `lvr`, `hn`, `lmcj`, `gelxl`, `fcx`, `fsj`, `iab`, `jsfx`).
- **Settled mechanical count (resolving 3 doubtful glyphs strictly within the blind reader's pre-listed ink alternatives):** **79 of 89 decoded units (88.8%) / 79 of 90 verbatim ink letters (87.8%) / 79 of 92 original enciphered positions (85.9%)** decode mechanically with zero smoothing, giving **11 of 20 words (55.0%, 9 holes)** on the strict exact count (where each of the 9 words containing a corrected copyist slip counts as a hole), while **20 of 20 words are understood; the sense of the sentence is not in doubt**.

## Transcription doubts

- `Ur/Vh/W/Nr/Ut/Vt/Ui` in `_` (`savannah-1863-09-07`, frame 0025, G01 pos 1) - read: `W` (decodes under key `O` to `I`); checked: image, decode, transcription; blind second reader listed `W` among the ink-plausible shapes for the ornate capital opening the body, Pass 1 read `W`, and only single-letter `W` yields `I` and keeps the subsequent keystream aligned at offset 1 for `G02`–`G20`.
- `t/l` in `vswvet_` (`savannah-1863-09-07`, frame 0025, G08 pos 7) - read: `l` (decodes under key `S` to `T` in `RECEIPT`); checked: image, decode, transcription; blind second reader noted the narrow open loop on the final tall stem and listed `t` or `l` (noting the crossbar of pos 6 overshoots pos 7), and only `l` yields `T`.
- `vr/vv/w` in `wfgxsb__h` (`savannah-1863-09-07`, frame 0025, G15 pos 7-8) - read: `vv` (decodes under key `IN` to `NI` in `CONTAINING`); checked: image, decode, transcription; blind second reader listed `vr`, `vv`, or `w` for the two downstrokes after `b`, Pass 1 read `vv`, and only `vv` yields `NI`.
- `s/o` in `g_` (`savannah-1863-09-07`, frame 0025, G05 pos 2) - read: `s` (decodes under key `E` to `O` in `TO`); checked: image, decode, transcription; blind second reader chose `s` first from the pointed top peak and teardrop belly with `o` as secondary, and only `s` yields `O`.
- `s/o/a` in `j_fx` (`savannah-1863-09-07`, frame 0025, G20 pos 2) - read: `s` (decodes under key `E` to `O` in `WORD`); checked: image, decode, transcription; blind second reader chose `s` first from the pointed peak and low baseline exit into `f` with `o` or `a` as alternatives, and only `s` yields `O`.

## Prior art and verification

- **Document prior art:** Full-text search of *Official Records of the Union and Confederate Armies* Series I Volume 28 Part 2 (`warofrebellion282unit`, covering South Carolina, Georgia, and Florida from June to December 1863) returned zero hits for Capt. Joseph Manigault, Lt. James Cary, or this 7 September 1863 letter. Web searches likewise returned no prior transcription or reading of this dispatch. We welcome corrections if an earlier reading is known.
- **Keyword prior art:** Satoshi Tomokiyo's two *Cryptiana* pages on Confederate ciphers — *"Confederate Ciphers during the Civil War: Various Vigenere Keywords"* (`https://cryptiana.web.fc2.com/code/civilwar4.htm`) and *"Confederate Ciphers (Other Than Vigenere) during the Civil War"* (`https://cryptiana.web.fc2.com/code/civilwar5.htm`) — survey Confederate Army Vigenere keywords (including `"Our Destiny Is One"`, attested in early-1864 dispatches of Seddon, Magruder, and Polk) and non-Vigenere Confederate systems (`civilwar5.htm` also quotes Beauregard sending *"a telegraphic cipher"* to W. H. C. Whiting on 14 December 1862, four days after companion target `beauregard1862`). This 7 September 1863 Savannah Signal Office ledger entry documents `OURDESTINYISONE` four to six months earlier, immediately following the 1 September 1863 Richmond signal-alphabet change.
- **Statistical controls (`control.py`):** Under `lang/lm.py` (`en-modern`, order 4, `spaces=True`, zero target words hardcoded), `OURDESTINYISONE` at offset 0 on the verbatim ink scores **`-3.7711` nats/char**, beating all 14 wrong offsets of `OURDESTINYISONE`, all seven other historical Confederate Vigenere keywords across every offset, and all 2,000 random 15-letter keys (`mean = -9.0163 +/- 0.4656`, `max = -6.8895`, **`z = 11.27`**, **`0/2000`**).

## Remaining gaps

- Twelve ledger-copyist letter and count slips across nine cipher groups (`G02`, `G04`, `G06`, `G08`, `G11`, `G14`, `G15`, `G17`, `G19`) - blocker: needs-physical-access; both visual readers confirm the written cursive shapes in the Savannah Signal Office letterbook (`NAID 7557411`, MS p. 38), giving 11 of 20 words (55.0%, 9 holes) on the strict exact count (20 of 20 words understood; the sense of the sentence is not in doubt). Locating Lt. James Cary's received original in Richmond Signal Bureau files would confirm whether each slip arose at ledger copying rather than initial encipherment.

*(Note: No person has yet compared the transcription and reading against the NARA page scan.)*

## Escalation

- [x] siblings: checked adjacent entries in NARA RG 109 Ch. VIII Vol. 32 Misc (`NAID 7557411`), finding Manigault's clear 5 September 1863 letter to Lt. Markoe on the same page (MS p. 38) and station-distribution notes on MS p. 39, with no second copy of this cipher letter
- [x] clear-pages: confirmed MS p. 38 carries no interlinear or marginal decipherment of the 7 September 1863 cipher body
- [x] known-keys: tested all eight historical Confederate Vigenere keywords across every offset; `OURDESTINYISONE` at offset 0 uniquely matches (`z = 11.27`, `0/2000` random beats)
- [x] print: searched *Official Records* Ser. I Vol. 28 Pt. 2 (`warofrebellion282unit`), Satoshi Tomokiyo's *Cryptiana* Confederate cipher pages (`civilwar4.htm`, `civilwar5.htm`), and web indices; zero hits for this letter
- [x] key-rebuild: the 15-letter Vigenere keyword `OURDESTINYISONE` is completely known; the 9 word holes are cursive letter-copyist slips in the Savannah fair-copy ledger, not unknown key letters
- [x] retry: every doubtful glyph and copyist slip was re-checked against native-resolution crops and a strictly blind second-reader transcription (`work/readers.tsv`)
