# Charisius 1659-60, Rigsarkivet TKUA Nederlandene unit 261383 (Brice Dudout, 2-4 Dec 2026)

One lead, `candidates.json`. Peder Charisius, Danish resident at The Hague, wrote his despatches of 1659-60 in an
indicator cipher. Most of the cipher pages carry the chancery's interlinear decipherments, so they are existing. The
lead is the system and its key, which is not filed anywhere yet, and the one unglossed page.

- **Pages** (Arkivalieronline unit 261383; g/d = left/right half): glossed v200g, v223d, v224d, v238d, v240d, v242g,
  v246d, v251g, v251d (used to build the key) and v247g, v250d (held out, now used); unglossed v111d. v358g, v360d,
  v361g and v365g are in the K3 system of unit 261375 (issue #1193), not this one.
- **System** (`key/FAMILLE-INDICATEURS.md`, `key/CLE-CHARISIUS-v2.tsv`): 24-letter alphabet (i = j, u = v) in three
  shifted series, A a = 5 ... z = 28, B a = 4, C a = 3 (but C's a is written 34); an indicator number before a word picks
  the series (1-3 A; 35-38 B; 30-33 and 39 C) and stays active until the next one; a 3-4-digit code list for words and
  names. Built only from the period glosses (existing-based).
- **Test** (`measure/`): pre-registered, manifest time-stamped by freetsa (2 Dec 2026 19:56:05 GMT), one run on the
  held-out glossed pages v247g + v250d: 0.682 against a best of 0.109 among 200 shuffled keys (margin +0.573), **FAIL**
  on the 0.85 bar. Letters 0.795; codes 17 of 37, with 15 codes missing from the key. The system is right; the code
  list is too short.
- **Key v3** (`key/CLE-CHARISIUS-v3.tsv`, `key/DECISIONS-v3.md`, in French as frozen): v2 plus code readings proposed by
  Fable 5.2 through the API from the glosses (775 hand, 777 hannem, 798 her, 799 herfra, 358 continuere, 422 dage,
  1150 mig, 1250 ordre and others). Lecture Fable (API), indépendante, non relue par une personne: an independent AI
  reading, not checked by a person. v3 has not been tested; there is no fresh glossed page left in the unit.
- **Related**: the 1656 postscript of unit 261381 (image 524) uses the same construction with another key; catalogue
  2542 (Charisius 1655, unit 261381) is a different system with signs.
- **Prior art checked** (2 Dec 2026): catalogue.json, leads.json, unsolved.htm, targets/, open PRs; DECODE
  "Charisius": 0 records.

No image, crop or derivative: the Rigsarkivet scans stay private. Shelfmarks and image numbers are enough to look.

Brice Dudout (with AI agents, Claude)
