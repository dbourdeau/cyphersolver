# Stöcken's despatches from The Hague, 1704-1705 (Rigsarkivet, TKUA): key rebuilt from the period glosses, two failed held-out measures, no reading claimed (Brice Dudout, Europe chiffrée)

Brice Dudout with Claude (Anthropic), 2 Dec 2026. Text files only: **no image is committed**. The scans are the
Rigsarkivet's (Arkivalieronline) and stay private; this folder cites units and image numbers only.

This is a companion to PR #1163 (`research/dudout_tkua_copenhagen_2026-12/stoecken1700/`, Stöcken 1699-1702). It is a
separate folder by the owner's choice.

| | |
|---|---|
| Pieces | Rigsarkivet, TKUA Speciel del, Nederlandene: unit **262119** (1705, 333 images), **262118** (1705, 400 images), **262116** (1704, 569 images) |
| Writer | Heinrich (Henrik) von Stöcken, Danish envoy to the States General, to Frederick IV, in French. 262119 image 246 left ends a letter "à la Haye ce 17 de Novembre 1705" and is signed "H. v. Stöcken". 262116 is Stöcken's according to Daniel Bourdeau's sweep (not re-checked here) |
| Cipher | French number nomenclator: 1-4 digit groups for letters, syllables, words and names, plus a λ sign. Examples: 439 de, 770 la, 771 le, 958 que, 1003 se, 93 France, 132 les États généraux, 600 paix, 1108 pour |
| Period decipherment | Interlinear, over most cipher lines. **The content is existing**: it was deciphered at the time, on the sheet |
| Key | 225 values from the training pages (`haye1704-1705/key/KEY-TRAIN.json`); 251 values after the first measure (`key/KEY-ALL.json`, in English in `KEY.json`) |
| Measure 1, 262118 (1705) | S = **0.796**, best of 200 controls 0.381 → **FAIL** (bar 0.85 missed; margin +0.415 held) |
| Measure 2, 262116 (1704) | S = **0.748**, best of 200 controls 0.361 → **FAIL** (bar 0.85 missed; margin +0.386 held) |
| Reading claimed | **None** beyond the period glosses. Fewer than 300 characters are truly unglossed, so the 95 % bar does not apply |

Pre-registered bar for both tests: **S ≥ 0.85 AND S ≥ best of 200 controls + 0.30**. One measure each, and the
held-out portion is burnt afterwards. Controls: the key's values permuted between its numbers, seed 20261202. The
statistic is the one in #1163 (Stöcken 1700). Each held-out page is aligned monotonically (dynamic programming, frozen
key, unvalued numbers free) to the letters of its glosses. Then S = 1 − Σ edit distance(value, aligned gloss
span) / Σ max(lengths), over the valued numbers.

## Credits
- **Daniel Bourdeau's TKUA paging sweep of 11 Nov 2026** (`research/sweep_2026-11-11_tkua_paging_4/README.md`). It
  listed 262118 and 262119 under "Sheets made, not viewed", and 262116 and 262117 (1704) as "deciphered between the
  lines". No catalogue row and no key were made.
- The cipher views were found by **TAMIS (our visual sieve)**: 57 glossed views in 262119, 25 in 262116 and 13 in
  262118. The sieve missed at least one, 262119 image 244 left, which has about 22 glossed cipher lines.
- Transcriptions, keys and measures: Claude agents (Opus) under Brice Dudout. The number transcribers and the gloss
  transcribers were separate agents.

## What was done
1. **Training** (262119, 12 half-pages: images 39, 120, 126, 168, 242 and 243, left and right; 239 lines, 1,461
   groups).
   - Blind transcription of the numbers: `transcription/tA`, `tB`. The agents were told not to read the glosses, which
     are visible on the image.
   - Glosses aligned to the numbers by other agents: `gA`, `gB`.
   - Canonical text `T-TRAIN.txt` (`tools/merge.py`): the blind reading. A doubtful blind group is replaced by the
     gloss pass's reading when the line has the same length.
   - The key was built by hard-EM alignment (`tools/build.py`, 6 iterations, starting from glosses that sit over a
     single number).
2. **Cross-validation** (training only, `measure/calib.log`): four pages left out in turn gave S 0.74-0.87 (mean 0.81).
   The tests therefore had **low power**, and the PREREGs say so.
3. **Test 1** (`measure/PREREG-H1705.md`): the held-out portion is in **another unit**, 262118 images 182 left/right,
   183 left/right and 184 right (215 groups, 517 letters of gloss). The builder did not read its glosses; the gloss
   transcriber's report gave counts only. Result in `measure/MEASURE-H1705.txt`: S 0.7956, controls max 0.3811 →
   FAIL. Per page: 0.62-1.00.
4. **Test 2** (`measure/PREREG-T1704.md`):
   - The frozen key `key/KEY-ALL.json` (251 values, 1705 only) was chosen before anyone looked at 262116.
   - The PREREG was stamped **before** 262116 was transcribed. Its rule fixed the held-out portion as the first 8 of
     the 25 glossed half-pages: images 44 left/right, 45 left/right, 46 left, 60 left/right and 72 left (785 groups,
     about 2,000 letters of gloss).
   - Freeze `measure/FREEZE2.sha256`. Result in `measure/MEASURE-T1704.txt`: S 0.7478, controls max 0.3614 → FAIL.
     Per page: 0.65-0.82.

## Same nomenclator as Stöcken 1700 (descriptive, after the measures, not pre-registered)
- `measure/COMPARAISON-STOECKEN.txt`: the 1705 training key (225 values) and the Stöcken 1700 key of #1163
  (`stoecken1700/measure/KEY-ALL.json`, 241 values) share **105 numbers**.
  - 42 have the same value and 42 a close one (inclusion, or edit distance ≤ 1).
  - Permuting the 1700 values gives at most 34 matches in 200 trials.
  - The 1700 key used unchanged on the 1705 training pages scores S 0.814 (controls 0.326), the level of the 1705 key
    itself.
- `measure/POSTHOC-FUSION-T1704.txt`, on the burnt 262116 portion:

  | key | S | coverage |
  |---|---|---|
  | 1700 key alone | 0.758 | 0.70 |
  | fusion, 1705 values first | 0.703 | 0.84 |
  | fusion, 1700 values first | 0.743 | 0.84 |

  The keys are one nomenclator from 1700 to 1705. Merging them covers more numbers but does not raise agreement,
  because the values are noisy. None reaches 0.85.
- `tools/compare_stoecken.py` and `tools/posthoc_fusion.py` read the 1700 key at `../stoecken-1700/measure/KEY-ALL.json`
  (our local layout). In this repository it is the file in #1163.

## Why the measures fail, as we read it
The glosses are often shifted half a group to the right, or written over the next line. The ends of the left-hand
lines are lost in the binding. Homophones and syllables seen once are noisy (for example 504 came out as "ensaxe"
where it means "e"). The alignment statistic punishes all of this. The keys are **not validated**. Because the content
is glossed, nothing is lost for the history; what is open is the key as a tool for unglossed letters of the series.

## Freezes and timestamps
| file stamped | SHA-256 | freetsa time (GMT) | what it fixes |
|---|---|---|---|
| `haye1704-1705/measure/PREREG-H1705.md` | `0a0ccda0e55d2ce47d60afcf9dfa10f7c613b92e96abea6edddca824e98ea052` | 2026-12-02 12:35:33 | protocol, freeze manifest `measure/FREEZE.sha256` (`96f928e8…0129`), training key `KEY-TRAIN.json` (`96b87c18…8662`) |
| `haye1704-1705/measure/PREREG-T1704.md` | `5eb7472f50f123b284826ea3864a4f703a29b92e99ca68c65a742fa80cb4c172` | 2026-12-02 12:57:47 | protocol, frozen key `KEY-ALL.json` (`e5325266…63cd`), the rule choosing the 262116 portion; stamped before transcription |

Each stamp is the `.tsq` / `.tsr` pair beside the stamped file. To check one:
`openssl ts -verify -in <file>.tsr -queryfile <file>.tsq -CAfile cacert.pem -untrusted tsa.crt`. Both printed
`Verification: OK` on 2 Dec 2026. The manifests verify with `shasum -a 256 -c measure/FREEZE.sha256` (and
`FREEZE2.sha256`) from `haye1704-1705/`.

These freezes are **not in the `tools/holdout` format** and were **not posted to the freeze registry (#1023)**, so
under CONTRIBUTING they are notices. The order "frozen, then measured" rests on the RFC 3161 stamps and on our record.

The protocol files, transcription briefs and logs are in **French** and stay as written, because they are hashed.
This README is the English account of them; `KEY.json` is the key in English with attestations.

## Not done
- About 45 glossed half-pages of 262119 (and image 244 left), the other 17 of 262116, and 262118 images 185 and 200-202 were
  not transcribed.
- 262117 (1704) and 262120 / 262123 (1706-07) were not looked at.
- No catalogue row is proposed here, and no lead: the files were deciphered at the time.
