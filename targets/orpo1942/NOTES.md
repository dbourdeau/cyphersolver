# Ordnungspolizei Doppelkasten radiograms, 27 February 1942 (`orpo1942`)

**Status: read (key recovered from ciphertext-only by Amund S. Erichsen, 552 of 554 pairs; 13 Dec 2026).** One pair of 5×5 squares decrypts all eight surviving slices of G.P.D. 665 (`D33`, `D34a/b`, `E72a/b`, `D67a/b`, and unified `C43` including `FTEILZ`). See [METHOD.md](METHOD.md) for the recovery method, [reading_de.md](reading_de.md) and [translation_en.md](translation_en.md) for the full German reading and English translation, [READINGS.md](READINGS.md) for textual commentary, and [reader.html](reader.html) for an offline pair-by-pair trace viewer. Run `python3 decode.py --check` and `python3 compare_readings.py` from this folder to verify all 552 complete pairs and editorial diffs with standard-library Python 3.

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
- `W` (`D34b`, pos. 79, group `AFSUW`) - read: `W`, where Weierud's typed transcription (and `msgs.txt`) has `M`; checked: image (Weierud PDF scan p. 11: `AFSUW`, review round 18), decode (the pair decrypts into the German of D34b).
- `H` (`D67b`, pos. 101, group `...OHIOF`) - read: `H`, where Weierud's typed transcription (and `msgs.txt`) has `M`; checked: image (Weierud's scan, PDF p. 13: `OHIOF` is plain; Bryce Adams, issue #4966, and the maintainers, 29 December 2026), decode (the pair decrypts into the German of D67b).
- `QMRKV` (`C43`, offsets 20–24) - read: `QMRKV`, where Weierud's typed transcription has `QRMKV`; checked: image (PDF p. 10; Bryce Adams, issue #4966, and the maintainers, 29 December 2026).
- `ZAVGO` (`D67a`, group 2/6) - read: `ZAVGO`; checked: image, decode; follows the operator's check line `CTN 2/6 ZAVGO` in Weierud's scan. The body of the message (PDF p. 13) has `ZAVQQ` with the fourth letter struck out and `G` written above, so `ZAVGQ`, as Weierud typed it (pointed out by Bryce Adams, issue #4966; seen on the scan by the maintainers, 29 December 2026). The sheet gives both. With `Q` the pair `QL` deciphers to `TD`, which gives `TRANSPORTE` and `DURQ` with no change. As with `ALXPM`, the received text and [edits.csv](edits.csv) stay as they are and the alternative is recorded here.
- Transmission/copying garbles (all slices, 34 pairs beyond `D67a` ALT) - read: audited pair-by-pair in [edits.csv](edits.csv) (32 single-letter and 2 two-letter ciphertext differences against [proposed.txt](proposed.txt)); checked: decode; raw output left unaltered in [raw.txt](raw.txt) and [decryption.txt](decryption.txt).

## Outside check, 29 December 2026

Bryce Adams, with Antigravity / Gemini, copied all eight parts from the scans in Weierud's PDF (pp. 10–13) before opening the files here, by their account, and wrote the cipher again from the 1941 manual (issue #4966). 1,105 of 1,108 positions agree; the two open positions of E72b count as agreeing. The three others are in D67 part 1: `ZAVGQ` and `ALXPM` (both above), and `DROOL` for `DBQOL`, which they withdrew after a second look. The key and the reading are confirmed. In the review the maintainers compared C43 (138 letters, p. 10, no difference) and these places of D67 with the scan. All this was done with AI models; no person is recorded as having compared the sheets by eye. Their Morse-code statistics on the garbled letters were not run here.

## Remaining gaps

- **`E72b` two damaged ciphertext letters** (`T.` and `.M`, offsets 32–35): illegible on the surviving intercept sheet; contextually filled with zero contradiction to the surviving letters, left open in raw output.
- **`D34a` opening `[?T]`** (`HSSuPF [?T] Mi`) : exact expansion uncertain without parallel clear records. (`E72a` `IIE` before `ZWO` is no longer open: the same sheet writes *Nikolajew* as `NIKILAIIEW`, and D67 writes `NIKOLAIIEW`, so `II` stands for *j* and `IIE` is *je*; Bryce Adams, issue #4966.)
- **`C43` opening callsign and lost part 2** (`[?ZUGWMSBERGORRW] meldet [?HSSuPF FRLHV]`): opening station/unit abbreviation not identified; the printed date (`28/2/43` vs 27 Feb 1942 key) and the missing second transmission remain archival questions.

## Earlier attempt here (Sept-Oct 2026)

Restored at merge (review round 18, PR #2893, 20 Dec 2026): the project's own record of its failed attempt, as it stood on main
before the solve, kept unchanged below except that its headings are one level down. Where it differs from the sections above, the
sections above are current: the routes were corrected from Note G (13 Dec 2026), C43 decrypts with the 27 Feb squares, G.P.D. 665
falls in TNA HW 16/33 (not HW 16/17), and the "What would finish it" route (known plaintext) was not the one that worked: the key
was recovered from ciphertext only (METHOD.md). The solver files it names (`dksolve2.cs`, `kpsolve.cs`, `emsolve.cs`, `relax.py`,
`mksyn.py`) are still in this folder.

Split on 14 Oct 2026 under the one-key rule (George Lasry, 14 Oct 2026): this entry is the daily key of
**27 February 1942** (D33, D34, E72, D67; 970 letters). Message A115 of 16 June 1942 is in another daily key
(discriminator ARTTN) and has Bletchley's decrypt; it is a different cipher with its own page and folder,
`../orpo1942jun/` (`docs/orpo1942jun.html`), where `align115c.py`, `align115h.py` and `hsspf_decrypt_1.png` now
live. The A115 sections below are kept as the record of the attempt; `msgs.txt`, `dk.py` and `kpsolve.cs` stay here
and are shared. C43 (XOS = OSX) may be in the 27 Feb key, but its date is not verified, so it is not listed as a
document of this entry.

Source: Frode Weierud, *German Police Doppelkastenschlüssel Messages* (CryptoCellar, 5 Aug 2020;
`german-police-doka-messages.pdf`), from NARA RG 457 HCC Boxes 1386 and 202, posted by Schmeh on 30 Aug 2020.
It holds six messages, which `msgs.txt` transcribes with the discriminator group removed:

| id | date | route | letters (without discriminator) | discriminator |
|---|---|---|---|---|
| A115 | 16 Jun 1942 | SQF Mogilev (HSSPF Russland Mitte) → ALQ via DQH Berlin | 223 (odd, see below) | ARTTN |
| D33 | 27 Feb 1942 | SRS1 Rovno → DQH Berlin | 74 | KFWOJ |
| D34 | 27 Feb 1942 | SQF Mogilev → DSO Kommandostab RFSS | 160 + 86 | DNOSX / DRANR |
| E72 | 27 Feb 1942 | SRS3 Proskurov → SRS1, SRS2 Brest | 178 + 144 | SBWYY / LENRA |
| D67 | 27 Feb 1942 | SRS3 Proskurov → SRS1, SRS2 | 170 + 158 | OWQWJ / WNSXO |
| C43 | dated 28 Feb 1943 | SRS Kiev → SRS1 | 138 (part 2 lost) | SRXOS |

**Status then.** Message A115 has a plaintext: Bletchley's decrypt, reproduced in Hanyok, *Eavesdropping on Hell*
(NSA 2005). It reports the partisan ambush on the Bobruisk–Mogilev road (16 men of Pol. Batl. 51 killed) and the
destruction of the village of Borki, whose inhabitants were "liquidated". Hanyok leaves Borki unlocated; it is
Borki, Kirovsk district, Mogilev region, destroyed with six neighbouring settlements on 15 June 1942 by the
Dirlewanger battalion, Einsatzkommando 8 and police after partisan attacks on the Mogilev-Bobruisk road
(Dirlewanger's report: 2,027 dead; memorial on the site). Zhukov, *Okhotniki za partizanami. Brigada
Dirlevangera* (military.wikireading.ru/62640), gives the same 16 dead of Pol. Batl. 51. Pointed out by Ilya
(reader email, Sept 2026); also mogilev-region.gov.by and partizany.by/battles/tak-pogibla-derevnya.
Crib value for the 27 Feb traffic: none found (the DK layout makes isolated place names weak cribs); the
plaintexts of the February messages might survive in Belarusian/Russian archives, but none located. The five 27 February 1942 messages
remain unread, as they are in Schmeh's 2021 list of unsolved WWII ciphers ("partially solved" refers to A115).
The Bletchley decrypts of the February traffic would be in TNA HW 16/17 (verbatim German police messages; HW 16/18
is May–June 1942), which is not online.

### One key for 27 February

Weierud reads the discriminator as the last three letters in any order, and warns that O and Q are hard to tell
apart. Read that way, the 27 February parts use exactly four discriminators: WOJ (D33, and D67 part 1 read as
OWOWJ), OSX (D34 part 1, D67 part 2), ANR (D34 part 2, E72 part 2) and WYY (E72 part 1). That matches "four
discriminators per daily key" (Weierud; GPD note G). Parts of one message carry different discriminators, and
Mogilev and Proskurov traffic shares them, so all seven parts (970 letters) are one key. C43's XOS also
matches OSX, which suggests it is misdated or that a key ran over more than one day.

A115: the 228-letter count in both intercepts and in the German header leaves 223 after the discriminator. That
is odd, so the German clerk added or dropped a letter. The ciphertext only pairs up if the stray letter is among
the first ~9. Counted from the end, it has 25 repeated digraphs (19 digraph types repeat); counted from the start
it has 8, which is chance level.

### The system (checked against primary sources)

- `schluesselanleitung-dk-1940.pdf` (OKH draft, 2 Dec 1940) and `-1941.pdf` (OKW, Dec 1941): two 5×5 boxes; the
  plaintext is written in double lines of **17**; the pairs are the letters that stand one under the other; a
  remainder is split in half; each pair is enciphered **twice** with the same boxes. For same-row pairs, the cipher
  letter is the one to the right. In `dk.py`, both manuals' worked examples encipher letter for letter (the 1941
  manual's p. 5 misprints `tylhu` for `tvlhu`, which p. 6 has right). The spelling conventions: CH→Q, ß→SZ, the
  hyphen written STRIQ.
- NSA (Cryptologic Quarterly, "WWII German Army Field Cipher", from Wayback: `wb_world_war_II.txt`): the Army
  "NI" is the same scheme with **21-letter** lines and the **left** neighbour for same-row pairs. Its worked
  examples (EU→VR→QZ; en→FL→NC; ea→HK→TT) reproduce exactly. X marks numbers, names and sentences; ZWO; CH→Q.
- Hanyok: the police changed from double transposition to double Playfair in November 1941. So February 1942
  is double Playfair.
- A useful identity for the cross-row case of both passes. Write each letter as (A-row, A-col, B-row, B-col). The
  intermediate letters are v1 = A[B-row c1][A-col c2] and v2 = B[A-row c2][B-col c1]. Then p1 = A[B-row v1][A-col v2]
  and p2 = B[A-row v2][B-col v1].

### What was tried

| hypothesis / method | result |
|---|---|
| single encipherment, all seven parts pooled, line length 1–30, pair order as written and reversed | best −5.91/letter (German ≈ −3.9): **excluded** |
| single encipherment per part, and per discriminator group, L ∈ {1, 17, 21}, both pair orders | −5.0 to −5.6 (overfitting noise): **excluded** |
| double encipherment, simulated annealing on quadgrams (synthetic 970-letter test with known key) | never leaves noise (−6.0); from the true key with 4 swaps it does not climb back |
| staged unigram → bigram → quadgram; steepest-ascent ILS; parallel tempering; relabel moves; row/column product score; Sinkhorn relaxation on GPU; hard EM (plaintext as a variable) | all fail on synthetic data. The true key is the unigram optimum (−1.221), but its basin is only ~8–10 swaps; random starts stall at −1.39 to −1.42. The local optima share no row or column structure with the key (precision ≈ 1/6, chance) |
| same with the **true** τ (A-cell→B-cell map) fixed, searching only the letter labelling | still fails (−1.42): the difficulty is conjugation through a random cell permutation, not the key size |
| z3 SAT with 20–37 known pairs | no answer in 15 minutes per case |
| **known plaintext, meet-in-the-middle score** (`kpsolve.cs`: both intermediates compared row by row and column by column) | **solves 111/111 synthetic pairs from random starts in about a minute**; 80 pairs nearly (68/80); fails at ≤60 pairs or with 10% wrong pairs |
| aligning Bletchley's A115 text to its ciphertext, key-free (repeated cipher pairs ⇔ repeated plaintext pairs; exact backtracking over spellings, X separators, numbers, address/signature placement, Borki/Mohilew/Bobruiisk variants, 222 or 224 letters, L = 1–24) | **no consistent alignment**. The same search recovers a synthetic spelling in 35 s. So the enciphered wording differs from Bletchley's rendering (abbreviations, order, or extra matter), or the police layout differs from both manuals |

This matches the public record as far as it goes: single-pass double-box text is broken at 100–150 letters
(source for that figure not kept here), and no published attack breaks a double pass through the same boxes.
(Corrected 18 Sept: an earlier line cited Schmeh's 2 Aug 2020 challenge as double-pass; his 30 Aug post says it
used the most basic, Wikipedia-rules variant, so it is probably single-pass and not evidence either way.) The
second pass through the same boxes leaves a local search no gradient.

**Unchecked lead.** Weierud's scans of the five February sheets are stamped "G.P.D. 665", items 1–5; an example
sheet of 7/2/42 is G.P.D. 620, and Hanyok cites GPD 353/14.9.41 and GPD 467/30.11.41. At about two issues a day,
665 falls near 27 Feb 1942. If so, GPD 665 is the Bletchley decrypt issue to request under TNA HW 16, and C43
("28/2/43", item 1 of the same stamp) is really 28 Feb 1942, which fits its OSX discriminator. Inference from the
scans only; not verified.

### What would finish it

1. **About 80 plaintext/ciphertext pairs for one key.** `kpsolve.exe` then recovers the boxes. For 27 February
   that means Bletchley's decrypts (TNA HW 16/17) or a long stereotyped header. For A115 it means the exact
   German wording. Once aligned, A115 would also confirm the police layout (17 or 21, left or right). It would
   also show whether police boxes were random or keyword-built; keyword-built boxes would open a keyword search
   for 27 February.
2. Some genuinely new ciphertext-only idea for a second pass through the same boxes. Nothing tried here, and
   nothing published, provides one.

### Files

`msgs.txt` (ciphertexts; D67 group 2/6 corrected to ZAVGO per the operator's check line), `dk.py` (reference
implementation, verified on both manuals), `build_lm.py` (25-letter German n-gram tables), `dksolve2.cs`
(SA / ILS / tempering, staged scoring, same-row direction switch), `kpsolve.cs` (known-plaintext solver),
`emsolve.cs`, `relax.py` (failed attacks, kept for the record), `../orpo1942jun/align115c.py` / `align115h.py` (A115 aligners, moved 14 Oct 2026),
`mksyn.py` (synthetic test sets). Sources: Weierud's PDF, both German manuals, the Truppenschlüssel paper
(`mcts.pdf`), and the NSA articles (`wb_*.txt`, `eaves.txt`).
