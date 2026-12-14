# PREREG v1 — Penn LJS 51, f. 30v l. 7-13 (chain 30v.7): free decipherment, exploratory

Written 29 Nov 2026 by Brice Dudout (with Claude Opus 5.5), BEFORE any solver run on 30v.7 or on its witnesses.
No letter value has been assigned to any sign of 30v.7 by any program before this freeze.

## 0. Prior work (cited, not repeated as new)
- Daniel Bourdeau, `targets/ljs51corpus/keys_eye/30v.7.json` (commits 9bdbf7b019, d2548784c7): by-eye inventory,
  81 signs, 19 shapes, 20 groups; the 30r.4 key tested on the shared shapes gives no reading; a search of 1,034 passages
  of the volume found no plaintext matching the group lengths (catalogue no. 3943, status open).
- Our earlier test (dudout, 27 Nov 2026, manifest sha256 462bc50b…): the key of 30r.4 transferred by shape to 30v.7
  FAILED (S = 9/16 groups, rank 188/200). Hypothesis H1 (shared alphabet with 30r.4) is burnt for 30v.7.
- Codicology (dudout, branch dudout/ljs51-codicologie, 28 Nov 2026): the catchword at the foot of 30v is a sign of this
  cipher and 31r opens a new item, so at least one leaf is lost after 30v. The block is therefore probably TRUNCATED
  and the compiler's solution ("fa-ḥalaltuhu …") is probably lost. There is no plaintext and no held-out portion.

## 1. Hypothesis H2 (a priori, from the context only)
30v.7 is Shihāb al-Dīn's reply ("thumma kataba lahu baʿda dhālika") to al-ʿAlāʾī's answer to 30r.4, in verse, in the
meter **wāfir** (that of 30r.4, rhyme -jad / -jdī: al-mustajadi / Najdi), probably on the rhyme letter د. The repeated
frame HB ZZ HB _ _ HB DSL/VSL (groups 7, 12, 18; noted by Daniel) is the best hold (saj' or rhyme words).
Plain monoalphabetic substitution of invented signs, word dividers kept (DIV), homophones allowed (30r.4 has one pair).

Declared contamination: the author of this PREREG has seen the transcription and noticed, by eye, that the frame
HB ZZ HB _ _ HB DSL is compatible with forms such as ا ل ا _ _ ا د (e.g. al-amjād), that HB (16/81 = 19.8 %) is a
candidate for alif and the two-sign group ZZ HB for lā. NONE of these values is fixed in the solver; they are recorded
here so that a result that reproduces them is not presented as a surprise.

## 2. Frozen data
- `T_30v7.txt`: our arbitrated transcription (two blind transcriptions A ⟂ B, 96/101 tokens before arbitration),
  81 signs, 20 groups, 21 classes; sha256 5f776fd0… identical to the copy frozen on 27 Nov.
- `ct_30v7.txt`: the same, as class ids (made by `prep.py`). DECISIVE run.
- `ct_30v7_db.txt`: Daniel's 19-shape transcription (keys_eye/30v.7.json, groups as given). SECONDARY run, reported,
  non-decisive (50 witnesses). The two transcriptions differ (our EPS/EBAR/X1 vs his S6/S15, ESS vs S7/S17, etc.).
- Language model `lm4.bin`: character 4-gram with word boundaries, interpolated absolute discounting (D = 0.75),
  trained ONLY on the 16,955 hemistichs of Ṣafī al-Dīn al-Ḥillī's Dīwān (OpenITI 0750SafiDinHilli.Diwan.JK007639-ara1),
  independent of LJS 51. Built by `prep.py`; sha256 in `DATA-SHA256.txt`.
- Attestation lexicon `BIGLEX.tsv` (258,795 skeleton forms, frequency >= 3) from 24 OpenITI texts (Lisān al-ʿArab, Tāj
  al-ʿarūs, al-Ḥillī, Ibn Nubāta, al-Ṣafadī, al-ʿUmarī, Qalqashandī, Maqrīzī, Ibn Ḥajar, Ibn Taghrībirdī, …), none
  derived from LJS 51. Built by `build_biglex.py`; source hashes in `DATA-SHA256.txt`. Normalisation: 28-letter
  skeleton, ة→ه, ى→ي, hamza → seat, lām-alif = two letters.

## 3. Procedure (frozen code: `solver.c`, `measure.py`)
Simulated annealing over class → letter keys (28 letters, at most 2 classes per letter), score =
LM log10-probability + β·(attested groups − unattested groups) + μ·M, with β = 1.0, μ = 2.0;
M = number of complete wāfir hemistichs scanned in one run (start at any word, end free: the block is truncated).
Scanner: hemistich = F F C, F ∈ {//0///0 mufāʿalatun, //0/0/0 mufāʿaltun}, C = //0/0 faʿūlun; permissive ʿarūḍī rules
(hamzat al-waṣl may drop, unwritten shadda, tanwīn/ishbāʿ at word end). Checked BEFORE the freeze on al-Ḥillī: 85 % of
400 wāfir hemistichs scan, 38 % of 400 ṭawīl/kāmil/basīṭ/khafīf hemistichs also scan (weak discrimination, declared).
20 restarts × 600,000 iterations, T 3.0 → 0.03 geometric; seed 3007 (real block); witness w uses seed 3007 + w.
Command (once, after the manifest hash is public on issue #1023):
```
cc -O2 -o solver solver.c -lm
python3 -I measure.py ./solver ct_30v7.txt lm4.bin BIGLEX.idx.txt RESULT_v1.json --witnesses 200 --restarts 20 \
  --iters 600000 --beta 1.0 --mu 2.0 --maxhom 2 --seed 3007 --jobs 7 --margin-sd 2.0
python3 -I measure.py ./solver ct_30v7_db.txt lm4.bin BIGLEX.idx.txt RESULT_v1_daniel.json --witnesses 50 \
  --restarts 20 --iters 600000 --beta 1.0 --mu 2.0 --maxhom 2 --seed 3007 --jobs 7 --margin-sd 2.0
```
Witnesses: the 81 signs of the block permuted at random (Python `random.Random(3007 + w)`), group lengths kept, then
the SAME procedure.

## 4. Criteria (fixed now; C1-C3 thresholds from the campaign brief, definitions and margin calibrated on 30r.4 only)
- C1 meter: M >= 2 (two complete wāfir hemistichs in one run). Also a manual vocalised scansion is written in the reading
  sheet (reported).
- C2 words: >= 80 % of the 20 decoded groups found in BIGLEX.
- C3 unique key: share of the 21 classes on which >= 10 of the 20 restarts give the best restart's letter >= 0.70.
- C4 score: best score >= max of the 200 witness best scores + 2.0 × their standard deviation.
SUCCESS iff C1 ∧ C2 ∧ C3 ∧ C4. Success only admits the reading to the 95 % reading rule (sheet: sure / {probable} /
[restored] / ‹unresolved›, each case justified); it is NOT a validation on held-out text (none exists).
FAILURE is a result and will be published as such. No change of transcription, model, parameters or criteria after the
measurement; 30v.7 is burnt for this procedure family (any v2 must say so and cannot reuse these runs as evidence).

## 5. Calibration and power (done before the freeze, on 30r.4 only — the known neighbouring block, not measured)
Files `CAL2_30r4_full.json`, `CAL2_30r4_prefix.json` (20 witnesses each, same parameters, CLE = our 30r.4 key):
| block | signs | sign accuracy of best key | M | C2 | C3 | best − witness max | verdict |
|---|---|---|---|---|---|---|---|
| 30r.4 full | 111 | 0.90 | 6 | 0.96 | 0.80 | +34.0 (8.5 sd) | SUCCESS (true text recovered) |
| 30r.4 first 17 groups | 84 | 0.50 | 5 | 0.82 | 0.27 | +18.8 (5.2 sd) | FAILURE (word salad) |
(The calibration binary was built from `solver.c` before the calibration-only "key" scoring mode was added; the
annealing and scoring code is unchanged. An earlier calibration with a smaller lexicon and 200,000 iterations gave the
same picture and is superseded: the lexicon of 27 Nov attested only 71 % of the true 30r.4 words, so it was replaced
by BIGLEX, which attests 96 %.)
On the 84-sign prefix the TRUE key scores −73.4, below the best key found (−67.8): at this length the model prefers a
wrong key (below the unicity distance). Hence, declared in advance:
- **expected outcome for 30v.7 (81 signs): FAILURE, by C3**; the "word salad" risk (cf. f. 12v) is real and C3 is the
  criterion meant to catch it;
- C1 and C2 have little power on their own (witnesses reached M up to 7 and word shares up to 0.82);
- C4 shows that a text is language-like (real text vs permuted signs), not that the key is right.

## 6. Reported, non-decisive
Best decoded text, rhyme of hemistich ends (د or not), reading of the three frame groups, Daniel-transcription run,
convergence per class, 30r.4 key letters that happen to coincide (no claim).
