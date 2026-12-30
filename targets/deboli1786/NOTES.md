# deboli1786: Deboli to King Stanisław August, St Petersburg, 12 Sep 1786, first page in table 3865 (AGAD Zbiór Popielów 2)

Status: read in part (Brice Dudout, 10 Nov 2026; partial reading explained: 219 groups, 169 certain, 37 probable, 8 restored, 5 unresolved; 206/219 = 94.1% read by sense without the restored groups, under the 95% rule (196/219 = 89.5% before the K3 addendum of 18 Dec 2026); key K3 partial by our protocol, 0.645 on a held-out page against at most 0.020 for 200 shuffled keys).

Contributed by Brice Dudout (L'Europe chiffrée), with Claude Opus 5.5 agents. Catalogue entry **415** (Deboli 1786, AGAD Zbiór
Popielów sygn. 2). Related: `targets/deboli1787` (our #293, the pieces of 1787 in the older code ZbPop 444), `targets/deboli1788`
(our #169), deboli1789-1791 (Daniel). The Deboli entries, the 1788-91 work and the leads that pointed us to AKP 269 are Daniel's.

## What this folder is, and is not

A **partial reading explained**, at Brice Dudout's request. The key (K3) is **ours**, learnt on pairs of cipher despatches and
the cabinet's clear texts of the time; it is **not validated**: on a held-out page it reads 0.645 of the words, far above chance
(margin 0.625) but under the 0.85 we set. The **content is existing**: the cabinet's clear of this despatch is in AGAD,
Archiwum Królestwa Polskiego 269 (scans 253 right - 254). What is new is the system (table 3865, used by Deboli in 1783-87,
with no key of the time found), the key as a reusable table, and the check of the reading against the clear.

## Document

AGAD Warsaw, Zbiór Popielów (zesp. 12), sygn. 2, "Deboli 1786", scan 146 right: Antoni Augustyn Deboli, Polish envoy at
St Petersburg, to King Stanisław August, 12 Sep 1786, first page (16 lines, 227 groups), a fair copy without corrections,
in table 3865 from end to end (opening "3865 9"). The despatch goes on on scan 147 (not transcribed, not read). Images on
szukajwarchiwach, **not reproduced here** (private research only). Clear of the time: AKP 1/11/0/-/269, scans 253 right - 254
(header "St Petersbourg ce 12. 7bre 1786. reçue le 22."), used for the measurement and the restorations only, not published here.

## System and key (`key/key3865_K3.tsv`)

Table 3865: a one-part code of 1-4 digit groups for letters, syllables, endings, words and names, with nulls (3865 and 9 as
openers, 7, 12 ...) and suffixed variants (a, b, x, z: 1504z differs from 1504). Its alphabet has no j, v or y (i = j = y,
u = v). No key of the time was found (AGAD ZbPop 453/454 checked). K3 (1,287 entries, SHA-256 bcb2bfc2...) was learnt by script
on 16 pieces paired with their clears, 13 in AKP 269 and three of 1783 in ZbPop 402 (listed in the key's header and in `evidence/pairs_3865.tsv`), with variants "v1|v2" and nulls learnt without
feedback; predicted coverage 0.918 (cross-validation). It was frozen and hashed before the page was transcribed.

## Tests of the key (`validation.txt`)

Four pre-registered rounds, one measurement each: R1 0.591 and R2 0.598 (against 0.60), R3 0.519 (the held-out Z2-023 is a
corrected draft whose cipher follows the struck-out first state), **R4 0.645 on this page**, controls at most 0.020: **partial**.
On clean copies K3 levels off at 0.63-0.65: the misses are truncated values (reso, exe, uau) and variants (auoit/avois), not
wrong values, which is why the reading by sense below is much higher than the measure.

## Reading (`transcription/`, `decryption/`, `reading/`, `translation.md`)

Re-read group by group before publication (10 Nov 2026): **certain** = the K3 value equals the aligned letters of the clear;
anything read only by sense is **probable**; groups without a K3 value, or whose value the clear contradicts, are **restored**
and not counted. 219 groups: 163 certain, 33 probable, 17 restored, 6 unresolved. New values suggested by the clear (not added
to K3): 1647 ViceChancelier, 2255 so, 3551a uniformité, 429 conçue, 631 dimanche, 3778 y (a null in K3).

Update of 18 Dec 2026 (Brice Dudout with Claude Opus 5.5 agents, issue #2513, PR #2674). The 17 restored and 6 unresolved groups
were checked against the 18 other cipher/clear pairs of table 3865 (`evidence/pairs_3865.tsv`; Z2-146 and its clear excluded),
aligned with K3 by the aligner that learnt it. A value is taken only where other pieces attest it. Ten groups move into the count,
with their values in `key/key3865_K3_addendum_2026-12-18.tsv` and every occurrence in `evidence/k3_addendum_occurrences.txt`:
1647 ViceChancelier (x2; 51 of 75 exact in 15 pieces), 3778 y (x2; a null in K3; the next span starts with "i" in 45 of 54),
682 egard (2/8), 1411 à la (4/18) certain; 631 dimanche (both spans end in "dimanche", none exact), 429 conçue (1/5), 2174 remis
(1/9), 3527 très (2/6) probable. 219 groups: 169 certain, 37 probable, 8 restored, 5 unresolved = 206/219 = 94.1%. K3 is not
modified and not re-measured; this is a review of the reading, not a validation. The clears are not republished, so the counts
can be recounted from the extract but the alignment cannot be rerun from the repository. Three groups may be digit misreadings
(974/774, 1059/1039, 2084/2064); a blind sheet was answered by the contributor alone, so they stay uncounted (209/219 would need
a second reader).

Content: Deboli has handed Vice-Chancellor Ostermann his written observations on Prince Czartoryski's memorandum (the
Branicki-Czartoryski affair) and sends them to the King, with a passage added for Ambassador Stackelberg, whose agreement is
the condition for success in St Petersburg; Sedler presented the memorandum only on the Sunday.

Count in words of 30 Dec 2026, first page (scan 146 right) only (Brice Dudout with Claude Opus 5.6 agents, `evidence/word_count_2026-12-30/`; rule hashed before the count; alignment redone alone by a new agent, then counted by program). The 94.1% above counts groups and includes the probable ones. By words, with probable words as holes: **156/200 = 78.0%** by the key alone; **191/200 = 95.5%** with the words given by the cabinet's clear of the same message, nine contradicted words not counted; the margin is one word. Our two earlier counts (154/198 and 188/198, then 156/200 and 191/200 after correcting two alignment slips) are kept in the folder as a record. Of the 37 probable groups 32 agree with the clear; 714 (ete / entier), 1516 (nat / n'est), 475e and 316 (in correction) and 654 (en / on) do not. A blind reading of three possibly misread numbers (774, 1039, 2064) was invalid, so they stay as transcribed, marked doubtful. Status, class and read share are left as they were, for the maintainers to set.

## Key K4 and the despatches of 1783 (`k4/`, 23 Dec 2026)

Brice Dudout with Claude Opus 5.6 agents. **K4 is proposed, not validated.** It was learnt on 19 cipher/clear pairs (the 16 of K3
plus the three pieces K3 was tested on) by a new aligner that keeps word boundaries and gives each group a distribution of values,
with bounds taken from the alphabetical order of the code, and it is read with a beam decoder and a character language model
(`k4/tools/k4lib.py`; the driver that ran the measurements is not published because it holds a local path; its hash is in
`k4/GEL-1-prereg-cle.sha256`). The protocol (`k4/PREREG-K4.md`, in French) was hashed before any test piece was transcribed.

- **Test A**, the held-out despatch of 10 Nov 1786 (ZbPop 2 scans 183 right - 184 left, 490 groups), against the cabinet's clear in
  AKP 269 (scans 325 right - 327 left), opened after the decoding was hashed: **0.751** of the words, best of 200 shuffled keys
  0.016: **partial** (K3 on the same piece: 0.646). The clear was transcribed a second time, blind, after the measurement: 686 of
  689 words agree.
- **Test B**, three despatches of 1783 in AGAD Zbiór Popielów 9 (12 Aug, 19 Aug, 10 Oct 1783; 389, 533 and 542 groups) with no clear
  opened: the decoding beats all 200 shuffled keys in language-model likelihood on all three. This shows running French; it does
  not measure accuracy. The decodings are in
  `k4/decodage/*.dec` (unknown values in brackets).
- **Test against the clear** (`k4/PREREG-265.md`, `k4/VERDICT-265.md`). A reading by sense of the three despatches was written from the
  decodings alone and hashed; only then was the cabinet's clear in AKP 265 opened, and transcribed by an agent that had seen neither.
  One measurement: K4 reads **0.623** of the words (764/1227), best of 200 shuffled keys 0.017: **partial, not validated**. The reading,
  counting only certain and probable words, gets **0.859** (12 Aug), **0.800** (19 Aug) and **0.683** (10 Oct). The first two are **read in
  part**; the third has holes in most sentences and stays **decoded, not read**. Certain groups were right 952 times out of 1037, probable
  130/164, restored 54/71 (counted afterwards). No value was corrected after the clear was seen.

The content is **already known in clear**: AKP 265 (scans 660-661, 670-671, 740-741) holds the cabinet's text of all three. Its headings
confirm the dates. What is added here is the key and the check. The clear is not reproduced. For 10 Oct the register has a copy with
pencil corrections and a fair copy that follows them; the cipher follows the ink text before the corrections. The birth announced on 12 Aug
is that of Alexandra Pavlovna (29 July 1783 Old Style, 9 August New Style).

Values the clear suggests for a next key, **not** in K4 and not tested: 390 difficile (we restored "circonspect"), 3110 Suede, 3180 chargé,
387 dict-, 2008 precaution.

## Remaining gaps

- 5 unresolved groups (774, 77x, 1039, 2036a, 279) and 8 restored (1602, 1165, 2255, 3551a, 1162, 1593b, 106, 2064) - blocker: open-codes; no usable attestation in the 18 other pairs; three possible digit misreadings (974, 1059, 2084) need a second reader of the scan
- K3 not validated (0.645 against 0.85); K4 not validated either (0.751 on Z2-183, 23 Dec 2026) - blocker: open-codes; a K5 needs new pairs and a new held-out piece
- the three 1783 despatches: two read in part (0.859, 0.800), one decoded, not read (0.683) - blocker: open-codes; a K5 may learn from them, but they can no longer serve as a test; no second reader of the cipher transcriptions
- the rest of the despatch (scan 147) and the other 3865 pieces of ZbPop 2 and 3 - blocker: open-codes; K3 is partial, and unread pieces are kept unopened as held-out material for the next key

## Escalation

- [x] siblings: ZbPop 2 (1786) and ZbPop 3 (1787) sorted piece by piece by opening group; 3865 pieces typed, 9933 headings followed by 3865 found (Z2-023, Z2-119)
- [x] clear-pages: AKP 269 holds the cabinet's clears of 1786-87 (header index made); used as pairs for learning and, after hashing, for the held-out measurements
- [x] known-keys: ZbPop 444 (older code, targets/deboli1787), 451, 445/452, 453/454 (key collections 1765-1792), deboli1788 K4 and deboli1789 keys: none is table 3865
- [x] print: the IH PAN edition of Deboli's reports (Zielińska and Danilczyk) stops at 1782; no edition of 1786-87 found
- [x] key-rebuild: K1, K2, K3 learnt on growing sets of pairs (16 pieces for K3, predicted coverage 0.918)
- [x] retry: four pre-registered rounds (0.591, 0.598, 0.519, 0.645), one measurement each; R4 on a fair copy after R3 failed on a corrected draft
