# Held-out decode, ZbPop 423 scan 243 (leaf 318), System A, key v1 (frozen 2026-12-03T05:57:44Z)

Choice: scan 243 was fixed before the freeze as the bare System A page with the most cipher lines. Scans 35 and 115
are System B (letters to a minister) and cannot test this key. On decoding, 243 proved not bare: the clear French
around the box (and on 242, where the cipher starts) is the decipherment of the time written out as running text.
It was not used to build the key, so it is a held-out test with a reference plaintext.

## Figure of record (first pass, decode/ledger_243_pass1.txt), 262 groups
- S (key value matches the plaintext of the time): 127 = 48.5%  [measured]
- E (key gives a value that does not match, or no plaintext unit): 40 = 15.3%
- N (no value in key): 95 = 36.3%
- Precision of the key where it gives a value: 127/167 = 76.0%
- By key status: S-values 90/109 right (82.6%); P 20/26 (76.9%); T 17/32 (53.1%).
- Per line (S/E/N): see the ledger; lowest H09 2/0/10, highest H12 and H15 11 of 16 and 15.
- Our 65% line: NOT met (48.5% < 65%). Status: key recovered in part from adjacent plaintext; page decoded in part.

## Emendations
None. No group was re-read or changed after the decode. Scoring calls that gave S to a syllable match rather than
an exact word: 3014 en = Hen(kel); 1060 -ri = (Hen)ri; 2710 croi- = croy(ant); 546 -nt = (convain)cant(es);
1037 -re = (ar)re(ter); 846 prétent- = prétend; 1235 -se = sé(jour); 1033 -r = -ra; 320 me- = me(née); 484 -né = (chagri)né.
Scored the other way (E) would give 117/262 = 44.7%.

## Controls (decode/controls_243.json; scripts/controls.py)
Scorer A = mechanical match of key value to the plaintext unit (123/262 = 46.9% for the real key; rule is
slightly stricter than the manual pass).
- 5,000 key shuffles (codes keep their places; the frozen values are permuted among the coded groups):
  seed 20261112 mean 2.75, max 16, shuffles >= real: 0 (rank 1 of 5,001); seed 7 mean 2.79, max 16, 0 (rank 1).
- 5,000 ciphertext shuffles (real key, group order shuffled): seed 20261112 mean 3.29, max 11, 0 >= real;
  seed 7 mean 3.26, max 11, 0 >= real.
Scorer B = French word model, share of decoded words found in Cyphersolver lang/lexicons/fr.json.gz
(43,518 word types, 4,012,633 tokens; provenance not stated in the repo; read as data, its code not run):
real 0.763; key shuffles >= real 314/5,000 (seed 20261112) and 314/5,000 (seed 7); ciphertext shuffles >= real
4,079 and 4,063 of 5,000. Scorer B does NOT separate the key from noise: a word-list model cannot see order, and
the key's values are mostly common words and syllables. Only scorer A (against the plaintext of the time) is evidence.

## What the decode shows
H01 '...-né [Mr] ... -tz- -berg , est [du] même [auteur]' = '...chagriné Mr Hertzberg, est du même auteur.'
H06-H07 'ces jour(s) -ci ... beaucoup encore a [été] me-née à [Spandau]'
H12 '; mais il me dit en même [tems] qu'il se-r(a) [relâ]-ché'
H17-H18 '[prier Votre Excellence] de voul(oir) bien le [man]-der très [humble]-ment à Sa [Majesté] de ma part .'
