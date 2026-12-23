# Held-out test C4, the Constable of Castile's cipher: key v3 on his letter of 9 May 1674 (written 2026-12-20T20:41:15Z, before any transcription of it)

By an AI agent (Claude Opus 5.5) for Andrew Beling. Local only.
- **Key:** condestable1675 `verification/key_v3.tsv` (frozen 6 Dec 2026, built from 11 Sep 1675, 9 Oct 1675 and 25 Oct 1673), unchanged.
- **Held-out:** Mss/2409 no. 74 (Inventario VII: the Constable, Madrid, 9 May 1674, "parte en cifra, con su traducción"): every
  legible cipher group on volume 2 image 117 right that the translation on image 116 right renders; reference = that translation,
  in the order of the cipher. No agent has transcribed or decoded these pages; the lead agent saw them at viewing size only.
  If image 116 R is not the translation of the 117 R cipher, or fewer than 40 groups are covered, C4 is reported as not run.
- **Readers:** helper AI reader X (blind to every key, decode and reading of this cipher; pivot) and the lead agent (has not
  seen the Constable keys in this session; shapes only). Differences settled on the image by the lead agent under the rule
  of monterrey1675 SETTLE_RULE_v7.md (pivot stands unless the ink clearly excludes it) before any decode.
- **Metric and bar:** char; pass = score >= 0.70 and >= best of 200 shuffled-key controls + 0.30; seed 16740509. A fail is reported first.
- **Use:** if C4 passes, the 13 Sep 1673 letter is counted with key v3 (its 6 Dec re-read), and the 9 May 1674 pair is added to the
  Constable key (key v4), which is not counted until it passes a further held-out test.
