# Held-out tests of the key structure

Both rounds use one rule, written in `round1/PLAN.md` and not changed for round 2 (`round2/PLAN2.md`).

- Rule: for a held-out group, the label gives the page of the 1937 printing (labels 29-39: 40 − label; 49-58:
  70 − label; 00-09: 31 − label; pages above 35 are not predicted), and the row gives a window of 23 entries on that page
  (index −14 to +8). A hit is a clerk's gloss whose headword stands inside the window.
- Scored: in-domain groups whose gloss the blind helper rated medium or high. Null: every gloss against every other
  item's window. Pass: at least 5 scored items, a hit rate of at least 50%, and at least 5 times the null rate.
- Procedure: a blind helper agent (Claude Opus 5.5) transcribed the held-out pages into a groups file and a separate
  gloss file. The windows were computed from the groups file alone (`predict.py`), written into the plan, hashed and
  time-stamped (RFC 3161, DigiCert) before the gloss file was opened. Positions of the gloss words were then read on the
  1937 page images (`round2/score2.py` holds them).

| Round | Held-out telegrams | Stamp | Scored | Hits | Null | Verdict |
|---|---|---|---|---|---|---|
| 1 | b173-104-24 page 2, b173-106-03 | 12 Dec 2026 02:51:28 GMT | 4 | 3 | 0 of 12 | miss (fewer than 5 scored) |
| 2 | 11 telegrams of Benaki 173.103 (Epirus, Thrace, Preveza, 1928) | 12 Dec 2026 04:12:05 GMT | 41 | 28 (68.3%) | 103 of 1,640 (6.3%) | pass (10.9 × null) |

- Round 2 counts repeated groups once per occurrence, as the rule says (0604 εἰς three times, 06025/06026 εἰσαγγελεύς five
  times, 37053/3705/37066 αἰχμάλωτος six times). Counting each group once: 27 groups, 14 hits (51.9%), null 9 of 702
  (1.3%). This is a supplementary figure, not the registered one.
- Misses (13): five glosses are names or words that are not in pages 1-35 (Ἰωάννινα, Γούλα, καί, κύριος, τήν); two are
  ἀπό, which stands on page 10 of the 1937 printing outside both windows; others are glosses that probably belong to a
  neighbouring group (0681 glossed εἶναι; 09373 glossed ποσόν, while δραχμῶν stands over 09373 itself and ποσοῦ over the
  next group; 0335 εἰς), δι
  (syllable) falling one page off, ἐνόψει, and 25.000 (no headword for 25,000 in the window).
- Check the stamps: `openssl ts -verify -data PLAN2.md -in PLAN2.tsr -CAfile <system roots> -untrusted PLAN2_tsa_chain.pem`
  (the same for round 1). Rerun round 2: `python round2/score2.py` (from `round2/`).
- The plans name the work-folder paths of the time; the shipped copies have the same SHA-256: `../codebook/anchors_build.tsv`
  = `key/anchors_build.tsv`, `../codebook/codebook_1925.tsv` = `key/codebook_glosses_build.tsv`, `../heldout/` = `round1/`.
- Three scored groups were build anchors (0604 εἰς and 5156 διά, which hit; 0681, which missed): an anchor's window
  holds its word by construction. Without them round 2 gives 24 hits in 36 (66.7%), null 5.0%; counted once per
  group, 15 of 24 (62.5%; a group counts if any of its glosses hits) or 12 of 24 (50.0%; first occurrence only), null
  about 1%. The plan did not exclude them, so
  the registered figure stands. Cold check of the glosses and positions (NOTES, Transcription doubts):
  `python coldcheck_rescore.py` (from `round2/`; it reads `scorable.tsv`).
