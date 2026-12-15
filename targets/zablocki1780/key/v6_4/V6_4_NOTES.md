# Zabłocki Berlin code: key v6.4 notes

Version 1.0, 3 Dec 2026 (built 2026-12-03 between 12:17Z and 12:28Z by the sandbox clock). Made by an AI agent. No person has checked it. PRIVATE: nothing sent, posted or filed. No image opened, no cipher read. No frozen file edited; new files only.

## Bottom line

- Key v6.4 is built: **2,049 codes: S 392, P 628, T 929, N 100** (v6.3: 1,703 codes: S 392, P 477, T 710, N 124). S+P rises from 869 to 1,020 (+151).
- It is the v6.3 evidence, byte for byte, plus No 301's aligned groups, plus the readers' guesses from 39 pieces of 1792 that have no clear copy.
- **140 of the 628 P values need a reader's guess to reach two contexts** (129 rest on guesses alone, 11 on one aligned context plus a guess). None is S. These are the weak part of the key.
- Leave-one-out gauge (training only, no claim): No 301 **353/403 = 87.6%** (v6.3: 347/403 = 86.1%); No 303 **323/381 = 84.8%** (v6.3 without No 303: 312/381 = 81.9%).
- The No 301 line is the useful one. The readers never saw No 301. Six groups of No 301 take a value that comes from the readings alone, and all six match the clear copy (Wurtemberg, veuille, fils twice, chez, femme). No new miss.
- **Key v6.4 has no held-out test yet.** The test set was drawn and frozen before the build: Nos 70 and 309 (`HELDOUT_v6_4.md`).
- 24 values of S/P codes changed (listed below). The ones to look at: 1010 -cki to Potocki, 2325 celui to cent, 3078 an opening/closing group now -ente.

## Held-out draw (made first)

- `HELDOUT_v6_4.md`, frozen at 2026-12-03 12:17:32 UTC, md5 fd057e78acc201ceedea3df9c6fb894a (`FREEZE_HELDOUT_v6_4.txt`). Script `scripts/draw_v6_4.py`, run twice, same output.
- 64 candidates. `random.seed(20261204); random.sample(candidates, 2)` gave **[309, 70]**.
- No 70: Berlin 16 Jan 1790, cipher ZbPop 14 s11-12 (ends on s13 left page), clear copy ZbPop 372 s332-334.
- No 309: 23 Feb 1793, loose clear sheet ZbPop 21 s30, cipher beside it (scans not recorded).
- Replacement rule: a pair whose headers fail at full size is replaced from `random.seed(9)`; that order begins 254, 211, 155.
- Nothing of Nos 70 or 309 was opened. The review lists were opened only after the freeze.

## Build

Command (run once, exit 0):

```
python3 -I -B scripts/build_v6_4.py v6_4 --p 66,83,96,111,121,131,151,160,180,188,214,224,236 --mode syll_init --protect 4
```

Outputs in `key/`: `key_v6_4.tsv` (the audited key: decode with this one), `_preaudit`, `_evidence` (every new group and every reading context, one row each), `_changes` (every code that differs from v6.3), `_inputs` (77 input files with md5), `_report`. By hand: `key_v6_4_reading_hand.tsv` (71 reader proposals that carry no tag), `key_v6_4_decoder_notes.tsv`, `key_v6_4_LOO_gauge.tsv`.

Check tool: the folder has no check tool for a key build. The regression is the check: `--leave 301 --noread` reproduces `key_v6_3.tsv` and `key_v6_3_preaudit.tsv` with **0 differing rows** (1,704 rows each, run to /tmp).

Other checks run by the script: every v6.3 input matches its md5 in `key_v6_3_inputs.tsv`; the No 301 ledger and clear input match the test folder's manifests; every reading file matches its batch's `FREEZE_READING` file; every hand row names a code that stands in the notes of the despatch named.

## How the new evidence was read (rules E1 to E9 in the script head)

| kind | rule | conf |
|---|---|---|
| No 301 hit | the key v6.3 value was matched in the clear copy by scorer A | P |
| No 301 slot | a sure group alone between two hits takes the clear text between them | T |
| reading tag, gap | `<word?|code>` on a sure group with no key value | T, one per despatch |
| reading tag, T replaced | `<word?|Tcode>`: the reader put a word in place of a T value | T, one per despatch |
| reading hand row | a reader's proposal in the notes, no tag in the text | T, one per despatch |
| tag on a doubtful group | `<word?|?code>` | no evidence |
| T value the reader kept (°) | the reader saw that value | no evidence |

- A reading context counts once per code, despatch and value. A group that recurs in one despatch counts once.
- **P at most.** A code is S only with an S alignment and two agreeing contexts that are not readings.
- Guesses repeated across batches get no extra weight. The count is distinct despatches.
- The alphabetical audit is unchanged: `syll_init`, `--protect 4`.

Choices made here that the task did not fix. Each is a judgement call for the main session to confirm or reverse:

1. Both guess classes count: B (key order and sentence agree) and W (sentence only, tagged `??`). Six P values need a W context: 1134a -ré-, 1172 retraite, 1300 serment, 1315 sistème, 1628 vingt, 3263 fonction.
2. Forms of one word are merged inside a code (officier, officiers, offici-). The key takes the form most despatches have. 21 contexts were merged this way. A reading value is never merged with an aligned value by prefix, only by equality.
3. The hand list (`key_v6_4_reading_hand.tsv`) is my reading of the readers' notes: 28 rows on T values, 29 on S/P values, 14 on lettered groups (28 + 29 + 14 = 71). Four more rows were cut before the build because the code did not stand in that despatch's own notes (136 in No 262; 2826 in Nos 258, 259, 262).
4. T values that the readers kept as fitting were NOT counted as contexts. Counting them would raise many more T values to P on key-led reading. Left for the main session to decide.
5. Reading-batch despatches were treated as training when the held-out candidates were listed (this took out Nos 247 and 257).
6. In the held-out draw, Nos 118, 175 and 177 stayed candidates (neighbours of spent tests that never went into a key), and Nos 71 and 208 were left out as partly opened.

## Counts

No 301 (scored groups = all groups less stops and marks):

| despatch | scored | hit | slot | hand | unsure | N | X | check |
|---|---|---|---|---|---|---|---|---|
| No 301 | 403 | 357 | 27 | 0 | 7 | 8 | 4 | 357 + 27 + 0 + 7 + 8 + 4 = 403 |

Slots: 12 on groups with no v6.3 value, 15 on valued-but-unmatched groups. 12 + 15 = 27. 29 stops and marks skipped.

Tokens: v6.3 had 15,999 counted. Add No 301: 403 less 7 unsure = 396. Total 16,395. Used with a value: 15,286 + 384 (357 + 27) = 15,670.

Reading contexts:

- Files read: 39 (b1 7, b2 11, b3a 12, b3b 9). 7 + 11 + 12 + 9 = 39.
- Tags: 1,105 = 369 on doubtful groups (no evidence) + 641 gap + 95 T replaced. 369 + 641 + 95 = 1,105.
- Hand rows: 71 = 28 + 29 + 14.
- Items: 641 + 95 + 71 = 807. Contexts entered: 735 (gap 585, T replaced 79, hand 71). Not counted, same code and value again in one despatch: 72. 735 + 72 = 807.
- Codes with a reading context: 422.

Key against v6.3:

| | codes | S | P | T | N | S+P |
|---|---|---|---|---|---|---|
| v6.3 | 1,703 | 392 | 477 | 710 | 124 | 869 |
| v6.4 pre-audit | 2,049 | 403 | 667 | 879 | 100 | 1,070 |
| v6.4 (audited) | 2,049 | 392 | 628 | 929 | 100 | 1,020 |
| change | +346 | 0 | +151 | +219 | -24 | +151 |

- New codes 346: P 103, T 240, N 3, S 0. 111 carry a letter under the group. Lettered codes 426 (v6.3: 315). No code lost.
- New codes by source: readings only 334 (P 99, T 235); No 301 only 8 (T 5, N 3); both 4 (all P).
- Status changed on 61 old codes: raised 60 (T to P 33, N to P 16, N to T 11), lowered 1 (1737 W-, P to T, by the audit).
- Audit: 958 bare S/P codes, longest run 828, 90 off the run, 40 kept by protect 4, 50 dropped to T (v6.3: 828, 720, 82, 35, 47).

Where the 1,020 S/P values stand:

| group | codes |
|---|---|
| no reading context among the agreeing ones | 878 |
| a reading context agrees, but two aligned contexts stand without it | 2 |
| one aligned context plus a reading | 11 |
| readings only | 129 |
| total | 878 + 2 + 11 + 129 = 1,020 |

Of the 129 on readings only: 66 rest on two despatches, 63 on three or more. 19 come from a single batch, 110 from two or more batches.

Raised by No 301 alone (10 old codes to P): 176 justi-, 262 liaisons, 324 Madame, 517 neuve, 534 -nonc-, 832 préjudic-, 1087 reconcili, 1164 ressort, 2451 connoiss-, 3040 effectu-. New from No 301: 325 Mademoiselle, 860 probabil, 1617y Veu, 2027c accou, 258 (a rough slot), all T.

## Every value change of an S/P code (24)

Contexts are listed as despatch numbers. A bare number is an aligned token, h a scorer hit, s a slot, r a reading. 423sNNN is a glossed page.

| code | v6.3 | v6.4 | old value: agreeing contexts | new value: agreeing contexts | audit |
|---|---|---|---|---|---|
| 21 | -eu-/T | heure/P | 3: 201, 162h, 185h | 6: 248r 263r 265r 266r 279r 282r | kept |
| 136 | -mis-/T | Is-/P | 2: 151, 162h | 9: 160, 108s, 261r 263r 272r 274r 275r 282r 292r | off the run, protected |
| 147 | ici/T | Juillet/P | 1: 423s219 | 2: 202, 293r | kept |
| 181 | -kel/T | Ke-/P | 1: 423s243 | 2: 259r 260r | kept |
| 326 | nomm-/T | magasins/P | 1: 423s243 | 2: 285r 289r | kept |
| 466 | Mr/T | muni-/P | 1: 201 | 2: 270r 290r | kept |
| 517 | -neuf/T | neuve/P | 1: 131 | 2: 301s 301s | kept |
| 1010 | -cki/T | Potocki/P | 3: 423s253, 423s219, 302h | 9: 262r 263r 264r 270r 273r 279r 286r 297r 300r | off the run, protected |
| 1143 | répondu/T | répan-/P | 1: 121 | 2: 423s258, 294r | kept |
| 1171 | retour/T | retir-/P | 1: 151 | 2: 268r 291r | kept |
| 1266 | con-/T | Secrét-/P | 2: 423s253 twice | 3: 269r 280r 298b r | kept |
| 1338 | trouppes/T | sond-/P | 1: 162s | 2: 259r 298a r | kept |
| 1473 | -tes/T | terre/P | 1: 66 | 2: 180, 268r | kept |
| 1564 | -venus/T | us/P | 1: 224 | 7: 303s, 258r 262r 266r 272r 273r 290r | kept |
| 1736 | -c/T | Wi-/P | 3: 423s243, 303h twice | 4: 266r 273r 275r 288r | kept |
| 2065 | aill-/T | alli-/P | 1: 214 | 2: 224, 298a r | kept |
| 2114 | -ge-/T | argent/P | 3: 423s259, 162h, 185h | 5: 263r 266r 271r 285r 290r | kept |
| 2223 | beau/T | base/P | 1: 423s219 | 3: 272r 286r 293r | kept |
| 2325 | celui/P | cent/P | 2: 66, 121 | 8: 160, 260r 263r 270r 274r 275r 291r 293r | kept |
| 2375 | avoir/T | château/P | 1: 423s267 | 3: 111, 275r 294r | kept |
| 2383 | cher-/T | chez/P | 1: 83 | 3: 267r 268r 296r | kept |
| 2385 | frère/T | -chiffre-/P | 1: 423s253 | 2: 269r, slip of 8 Dec r | kept |
| 3354 | gouverne-/T | grâce/P | 1: 160 | 4: 259r 260r 273r 279r | kept |
| 3413 | quatorze/T | 12/P | 1: 180 | 3: 151, 260r 268r | not audited |

What to make of them:

- Only one code that was S or P in v6.3 changed its value: 2325 celui to cent. The other 23 were T in v6.3.
- No S value changed. No reading overturned an S value: 2826 devoit (S) keeps 5 contexts against devoir 4; 2703 Courier, 464 mouvement, 1505 tous, 365 mal, 284 lors- all stand, with the reader's word as an other value.
- 1010 Potocki: in the signature it is still -cki. The decoder needs a rule (note N11).
- 21, 1736, 2114 and 136 beat values that had scorer hits in Nos 162, 185 and 303. Hits on -eu-, -c, -ge- are one- or two-letter matches and can be chance.
- 517 neuve rests on two slots in the one despatch No 301. That is the v6.3 slot rule, not a reading.
- 1737 W- fell from P to T only because the longest alphabetical run moved (1736 is now Wi-).
- 1563 -us rose from T to P with no new context: the audit run moved the other way.

Nine more values changed on codes that are T in both keys: 171 o- to jusque, 744 promi- to patriot-, 765 peu to peuple, 803 Pologne to Polonois, 1146 répon- to repos, 1155 -eu to résist-, 1246 sauroit to savoir, 2242 -it to bruits, 3051 Electo- to elle. 1246 savoir and 2242 bruit reached two contexts and were then dropped to T by the audit.

## Leave-one-out gauge (training only; no claim)

Scorer A read-only (md5 f6159b86220f9c0ecd87148df6452108), `python3 -I -B`, `--no-controls`, no `--glimpse`. Table in `key/key_v6_4_LOO_gauge.tsv`. R = S+P hits over scored groups, strict.

| despatch | key | R | precision | short values out |
|---|---|---|---|---|
| No 301 | v6.3 (reproduces the stamped held-out result) | 347/403 = 86.1% | 96.4% | 169/220 = 76.8% |
| No 301 | v6.4 without No 301 | 353/403 = 87.6% | 96.5% | 175/220 = 79.5% |
| No 303 | v6.3 without No 303 (reproduces the v6.3 gauge) | 312/381 = 81.9% | 94.8% | 154/216 = 71.3% |
| No 303 | v6.4 without No 303 | 323/381 = 84.8% | 95.9% | 160/211 = 75.8% |

Leave-out keys: `key_v6_4_LOO_wo301.tsv` (2,041 codes, S 392, P 617), `key_v6_4_LOO_wo303.tsv` (2,041 codes, S 391, P 618).

Reading the gauge:

- No 301: v6.4 without No 301 is v6.3 plus the readings, nothing else. The readers worked with key v6.3 and never saw No 301. So the +6 hits are an outside check of the reading values: 6 new groups valued, 6 hits, 0 new misses (misses stay at 13).
- The six: 1752 Wurtemberg, 1617 veuille, 3246 fils (twice), 2383 chez, 3236 femme.
- Six groups is a small sample. It says the first reading values tried are right; it does not measure the other 134.
- No 303: +11 hits. Eight groups gained an S/P value: 2346 Chancelier and 247 là-dessus from No 301; 1564 -us, 136 -is, 1736 Wi- (twice) and 2486 correspond- from the readings; 3236 Femme from both. Three groups turned from a miss to a hit because a hit in No 301 tipped the value (1818 -al-, 1466 tems twice). This line is not clean: the readers' key held No 303.
- The full key on its own training text gives 365/403 = 90.6% (No 301) and 335/381 = 87.9% (No 303). That is circular and is not a gauge.

## Notes for the decoder

Full list in `key/key_v6_4_decoder_notes.tsv` (12 rules). No decode script was changed: the old ones are frozen. A new one must apply these.

- **Dashes.** A dash written in the line is not a group. Skip it and keep it out of every count (4 places in batch b3a, more in b3b).
- **3382 and 3383** are opening and closing quotation marks. The key has had them as `"` (P) since v6.2; the decode script printed ":" and "?". 3374 and 3375 are brackets. 3373 is a question mark.
- **Lettered-code fallback.** A group with a letter under it and no key line of its own must not print the bare number's value as read. Show it as a gap with the bare value as a hint. Where the readers could tell, the lettered form was the opening letters of the bare word (868c pro-, 3166c ex-, 388d mécon-, 713a pai-). Key v6.4 gives 14 of these a T line of their own.
- Opening and closing groups stay outside the text. 3078 is one of them in ten aligned places and -ente (P) inside a sentence: rule N10.
- 1010 is Potocki as a surname and -cki after Zabło-: rule N11.
- 3 and 5, 0 and 5, and a dropped 0 are confused in these hands. Show one-digit neighbours of a doubtful group as hints only.

## Limits

- No held-out test of v6.4. Nos 70 and 309 are drawn, frozen and unopened.
- 140 P values need a reader's guess. A guess is made by an AI reader from a decode with key v6.3, with no clear copy and no scan. The later batches had the earlier lists in hand.
- 3078 -ente is P by the rule and is almost certainly an opening/closing group most of the time. A decoder that ignores rule N10 will print -ente at the head of despatches.
- 2325 cent replaces celui on seven reading despatches against two aligned tokens. The aligned tokens may be right for a second value. Check No 66 and No 121 on the scans.
- The No 301 report line says "no v6.2 value" where it means v6.3 (wording carried over from the v6.3 script).
- The ledger hits were found with the key of the time, so they confirm values and cannot find wrong ones. Only slots and readings can.
- The audit is not stable from build to build: 1737 and 1563 moved with no evidence of their own.
- One AI reader per pair, no person, scans behind the pairs deleted: the v6.2 and v6.3 limits stand unchanged.
- RUN_LOG.md, READING_TARGETS.tsv, STATE, DECISIONS and LESSONS were not updated (new files only; no access to project knowledge). READING_TARGETS still shows No 301 as unused.
