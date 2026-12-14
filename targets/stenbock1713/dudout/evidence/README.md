# Files behind the three figures of PR #645 (filed 3 Dec 2026)

Daniel Bourdeau's review of PR #645 (15 Nov 2026) asked for the files behind three figures. They are filed here as they were
written at the time: protocols and comments in French, unchanged, because they were frozen before the measurement; this page is
the English guide. Every script reproduces its `.out` file exactly (checked on 3 Dec 2026 with `python3 -I`). No image.

Honest limit common to all three: the protocols were written and the tables frozen **on our machine only** (file times, and for
the 11 Nov measurement a SHA-256 manifest). None of them left the machine before the measurement (no pushed freeze commit, no
RFC 3161 timestamp, no hash posted in an issue): they predate the holdout convention of PR #1014. Read them as "by our record".

## 1. Lit. L check, 62 of 63 (`litL/`)

- `PROTOCOL_fr.md`: written 27 Oct 2026 04:36 CET, before any decoding. Thresholds fixed in advance: >= 90% agreement = key
  validated on this witness; negative control (cipher shifted by one word) must fall below 30%.
- `transcr_litL_p377.txt`: **the two cipher lines** (L5 and L8 of Lit. L, p. 377, image R0000422_00144 right; letter of
  21 July 1714 to Malmberg at Lübeck) as shape labels, with Erlund's German words after `||`. Not blind: Erlund's text was
  visible under the cipher (stated in the file header).
- `decode.py` -> `decode_c01.out`: applies the key `../../key_litF.json` (Lit. F, p. 160, image 86) and aligns sign by sign.
  `python3 -I decode.py ../../key_litF.json transcr_litL_p377.txt`
- Result: 62/63 sure signs agree (0.984), 67/77 all signs (0.870); shifted control 0/40. All disagreements fall on shapes
  marked doubtful (f, p/d, n/u, r, l). A verification of a period decipherment on two lines, not a new reading.

## 2. Held-out p. 705 (`c03/` for 14 of 16; `fable_lot5/` for W 0.213 against 0.067)

**First test, 27 Oct 2026 (C03), 14 of 16.**
- `c03/PROTOCOL_fr.md`: written 27 Oct 08:55 CET, after the transcription and before any computation. § 0 declares what was
  seen while transcribing (p. 705 had been read during the transcription; the test is mechanical). p. 705 is held out:
  no value is taken from it.
- `c03/train_pairs.tsv`: the frozen training table (pairs group -> value from pages other than 705, with A/B/C reliability).
- `c03/holdout_705.tsv`: fixed before computation: (a) the 16 groups >= 450 under which Erlund writes one clear word,
  (b) 5 spans of groups < 450.
- `c03/transcription_697-707.txt`: the transcription the script reads.
- `c03/analyze_h1.py` -> `c03/analyze_h1.out` (`python3 -I analyze_h1.py`): H1 one-part test (rho = 1.000 on 44 pairs,
  10,000 permutations), synthetic positives, then the held-out score: (a) 14 of 16 of Erlund's words fall at or inside their
  alphabetical interval from the training table alone (0.875; permuted control mean 0.112, 97.5% 0.312; threshold 0.80
  written before); (b) 14/14 letters of the known spans (shifted-table control 0/14). The two misses: 997 (Erlund "på",
  table "til") and 803 (Erlund "penningar", outside [802 persohn; 892 sätt]).

**Second measurement, 11 Nov 2026 (Fable's proposal), W 0.213 against 0.067.**
- `fable_lot5/PREREG-FABLE-LOT5.md`: written 11 Nov c. 18:00 CET before decoding p. 705 with Fable's table; criteria:
  W >= 0.15 and >= max of 200 shuffled tables + 0.10; Ha >= 0.80 with >= 8 of 16 valued; Hb >= 0.80.
- `fable_lot5/PREREG-FABLE-LOT5.sha256`: SHA-256 of the prereg, of Fable's table and of the reserve files (`shasum -a 256 -c`
  passes on these copies).
- `fable_lot5/KEY-PROPOSAL.tsv`: Fable's table as measured (unchanged; SHA de0f0ee4...). p. 705 had been removed from every
  file sent to Fable.
- `fable_lot5/mesure/reserve-705.txt` (p. 705 cut unchanged from the C04 transcription), `reserve-holdout_705.tsv` (= the
  C03 holdout file above), `mesure_lot5.py` -> `MESURE-705.out`:
  `cd fable_lot5/mesure && python3 -I mesure_lot5.py reserve-705.txt 705 reserve-holdout_705.tsv`
  Result: W = 16/75 = 0.213 (200 shuffled tables: mean 0.019, max 0.067); Ha 8/10 = 0.800 (10 of 16 valued); Hb 0.944.
  The comparator (our C03/C04 table as sent, `../envoi-fable-lot5/`): W 0.187, Ha 7/9.
  `etalonnage_apprentissage.out` is the calibration on the training pages, done before the prereg (not probative).
- `fable_lot5/CORRECTIONS-copie.tsv`: Fable's list of numbers taken to be miscopied (used in reading v2).

## 3. Malmström crib, 115 of 139 (`c04/`)

- `c04/PROTOCOL_fr.md` § 4: the crib was added during the session, when Malmström 1901 was found in the prior-art step; the
  table it measures is the C03 table frozen before Malmström was read (`../c03/train_pairs.tsv` + `../c03/recon_pairs.tsv`).
- `c04/crib_malmstrom.py` -> `c04/crib_malmstrom.out` (`python3 -I crib_malmstrom.py`): each word Malmström quotes is split
  into the code groups of the same line, with the value his word requires; result 139 groups: 115 right, 10 wrong, 14
  unresolved (92% of the groups that had a value). The 24 misses are listed in the `.out` file.
- **The crib passages.** O. Malmström, *Magnus Stenbock i fångenskapen* (Stockholm 1901), KB Digitalt,
  https://data.kb.se/dark-22872376/PDF%2F000556729.pdf (free access), PDF pp. 39, 43, 44 and 47; each passage is footnoted
  "M. Stenbock till Karl XII, d. 1 maj 1714. Danska r. arkiv" (p. 39 adds "Handlingar rörande Fredrik IV:s historia").
  They cover petition lines 700.9-700.14 ("svenska ... nationen ... obeskrifligt ... skamlösa segervisor ... Gud stäcke ...
  föraktliga högmod"), 702.3-702.6 ("baron Görtz kokat för det holsteinska interesset ... Tönning ... i grund raseradt ...
  konungen af Danmark"), 703.8-703.13 ("tigga fred är nesligt ... hofvet ... alltför stolt till dato ... prostituera ...
  gloire ... min mun ej öppna velat") and 706.2-706.8 ("min undanflykt ... torde E. K. M:s rätt i något mål skada ... jag
  ser ... mitt fångenskap ... min välfärds och lyckas ... min likkista"). The word-by-word alignment is the list `W` at the
  top of `crib_malmstrom.py`.
