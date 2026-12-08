# lasocki1771: Roch Lasocki (Pera) to Teodor Wessel, c. 1770-1771, system A (AP Łódź, Bartoszewicz family archive, 39/592/0/1.4/138)

Status: the code table is rebuilt from the period interlinear decipherment and tested once on a held-out glossed page (s138: 0.96 strict agreement on the whole page). A ten-page letter without gloss (s054-s063) is **decoded in part: about half the words are sure. This is not a claim of reading.** Contributed by Brice Dudout (L'Europe chiffrée), 8 Dec 2026.

**The transcriptions, alignments, tables, measurements and decodings were made by AI agents (Claude Sonnet 5.5; audit by Claude Opus 5.5) run by Brice Dudout. No person has checked them.**

## Source

Archiwum Państwowe w Łodzi, Archiwum rodziny Bartoszewiczów, Teki Wessla, 39/592/0/1.4/138: « Listy Rocha Lasockiego i J. Lasockiego do Teodora Wessla podskarbiego wielkiego koronnego », 154 scans (szukajwarchiwach.gov.pl, unit 6537284). Roch Lasocki was an envoy of the Bar Confederation at Constantinople. The volume uses two numerical systems:
- **system A** (this target): dotted numbers of 2-3 digits, French plaintext. It covers 22 pages: s054-s063, s067-s068, s070, s073-s077, s083, s087-s088 and s138.
- **system B**: three-digit numbers, Polish plaintext. It is used in the dispatches of 3 Oct and 18 Nov 1771, catalogue 4690 and 4691, and is not treated here.

**No image is in this repository**, and no crop. The re-use conditions of the AP Łódź scans were not checked.

## The code

The code is a nomenclator: one number for each unit of the plaintext. The units are letters (with homophones: i = 11/37/77), syllables (ra 49, en 52, que 23, ge 202), and words and names (cour 83, Russie 104, Vienne 205, la Porte 204, Confédération 808). On four pages (s067, s068, s083, s138) the period decipherer wrote the plaintext under each number. Some numbers have two or three values in that gloss: 103 Paix/Prusse/Pologne, 205 Vienne/Varsovie, 29 ment/m.

## Files

- `key.tsv`: table v2 as frozen (60 codes), built from the glosses of s067, s068 and s083.
- `candidates-not-validated.tsv`: values glossed by the period decipherer but added after the freeze and never measured: 105 Roi, 74 y, 75 z, 44 f, 17 com, 88 france, 29 m.
- `transcriptions/s054.txt` … `s063.txt`: the numbers, one line per manuscript line; `?` marks an illegible number.
- `decoding/chain_s054.txt` … `chain_s063.txt`: unedited output of `validation/dec.py` with table v2 + 17 + 88 (table_v3_proposee.json). Where a number has several values, the decoder prints the first one.
- `reading-s060.md`: strict word count on s060.
- `validation/`:
  - the pre-registrations PREREG.md and PREREG-2.md;
  - tables v1, v2 and the proposed v3;
  - the RFC 3161 requests and replies (`t.tsq/t.tsr` for v1, `t2.tsq/t2.tsr` for v2, DigiCert);
  - the control pairs `control_pairs.txt` (s067) and `ctrl138.txt` (s138, lines 1-9, contributor);
  - `my138.txt` (s138 whole page, audit), `measure.py` and its outputs.
  The files are in French.

## The held-out test (s138)

Table v2 was frozen at 17:43:08 GMT on 8 Dec 2026 (sha256 `c9d8b2fcf7bed02f95aa8b0ea4d5af0dbbac502e7621b050b7c90aa2dcfebc52`, DigiCert token `validation/t2.tsr`). PREREG-2 set the rule: agreement ≥ 0.85 and coverage ≥ 0.50, with 2000 permuted tables as controls. It is not timestamped itself; its hash is recorded.

| alignment | pairs | coverage | agreement (strict) | permuted tables: mean / best |
|---|---|---|---|---|
| contributor, lines 1-9 (`ctrl138.txt`) | 191 | 0.990 | 0.989 | 0.020 / 0.217 |
| audit, whole page (`my138.txt`) | 457 (10 excluded) | 0.976 | 0.960 | 0.019 / 0.209 |

Reproduce: `/usr/bin/python3 -I validation/measure.py validation/table_v2.json validation/my138.txt`. The script uses a fixed seed, so the best control shown above may differ with another seed.

## Doubts to keep in mind

- The reference is the **period decipherment**, not a clear copy. The test shows that the table reproduces it on a page that was not used to build it.
- The contributor's alignment covered only lines 1-9 of 23 and dropped about ten pairs without the `?` mark that PREREG-2 required. Some of the dropped pairs were disagreements. The audit re-aligned the whole page and found 0.960 strict agreement. That alignment was not blind either.
- s138 had been looked at during the screening, before the freeze (« La cour de Russie, Vienne, Berlin, Mr Lamb… »). Every value of v2 used on s138 is also glossed on s067, s068 or s083.
- The bar the audit applied (0.85, and +0.30 over the best control) was not pre-registered. PREREG-2 fixed 0.85 against the mean of the controls.
- Multi-valued entries make the agreement easier to reach. The controls permute whole value lists, so they get the same advantage.
- s058-s061 were transcribed by a sub-agent. An audit spot check of about 480 numbers against the images found 2 to 4 doubtful readings (7/1, 3/2).

## Decoding of s054-s063

French. The topics are clear: the Porte, a mediation, « le Roi de Prusse » and the Danzig affair, a subsidy to Russia, the French ambassador and Baron de Tott, the Russian fleet before the Dardanelles, and money for the confederates. The letter ends on s062 in Polish clear, signed Lasocki.

How much is read:
- An independent model reader, who saw the decoded strings only, estimated 49 % of 1,060 words readable.
- The audit's strict count on s060 gives 75 sure words of 109 (0.69): see `reading-s060.md`.
- **No page reaches the 95 % bar.**

Known faults of the decoding:
- the decoder prints 103 as « Paix » by default where the context gives « Prusse » or « Pologne »;
- 105 (= « Roi », glossed on s067), 74 (y), 75 (z) and 44 (f) are left as numbers;
- the homophones are not resolved.

## Next steps

1. Freeze a table v3 with the glossed candidates.
2. Test it once on another glossed page (s087 or s088).
3. Re-decode with homophones chosen word by word, and count sure words strictly on every page.
4. Transcribe s070, s073-s077, s087-s088.
