# charles1677 — notes

**Document.** Riksarkivet, Stockholm, Originaltraktater med främmande makter, Tyskland II (Kejsaren), Fredsfördrag med tillägg,
SE/RA/25.3/4/II/7/B, item b: full power of Charles XI for Bengt Oxenstierna and Johan Paulin Olivecrantz (spelt "Johannem Paulin Olive Krantz" in the
1677 power, "Johannis Paulin Olive Krantz" in 1676), Swedish plenipotentiaries at the congress of Nijmegen, "in castris Nostris
ad Nääs", 6 May 1677. Latin, 3 pages, sealed, signed *Carolus*, countersigned (hand not identified). Catalogue entry 454. Item a in the same folder is the clear full power of
12 April 1676 (Stockholm), which serves as a formula crib.

**Images.** Reproduction ordered from Riksarkivet by Brice Dudout, received 9 Dec 2026 (6 TIFF, 0001–0006: 0001 folder cover,
0002–0003 the 1676 power, 0004 left: a loose sheet; its date "6 Maij 1677" is in pencil, in a later hand (probably an archivist), not a date of the time; 0004 right and 0005: the 1677 power; 0006 back cover).
Original in the Swedish National Archives (Riksarkivet), SE/RA/25.3/4/II/7/B. No image is included in this tree.

**Cipher.** 445 numbered groups (1–3 figures, plus one written 1296) in nine passages inside the clear Latin, 169 distinct
groups (transcription_charles1677.tsv). Without the two groups 185.445 of P8a, which the sheet does not give, 443 groups and
168 distinct: the alignment and the counts below use these 443. A syllabic nomenclator with homophones: single letters, two- and three-letter syllables (ss, st, chi, iu, idu, eui,
yri), many nulls. Large parts follow alphabetical order (200 m, 201 ma, 202 me, 203 mi, 204 mo, 207 n, 208 na, 209 ne, 210 ni,
211 no, 212 nu; 277 p, 278 pa, 279 pe, 283 po, 284 pr; 289 r, 290 ra, 291 re, 292 ri, 293 ro; 310 te, 311 ti, 312 to, 318 tu),
with homophones elsewhere in the range (e.g. a = 11, 42; e = 76, 80, 110; u = 322, 342). No Swedish chancery key of the 1670s
is online (SE/RA/202 Chifferklaver not digitised), so the key was not checked against an archive key.

**Plaintext of the time.** The loose sheet (0004 left) gives the Latin of every passage, with the clear words of the document
underlined between them. The cipher follows the sheet letter by letter, including its odd spellings (Electi for Electum,
Wirtembarga Esitackae), except where noted in reading_charles1677.md (ac for et; the Lusatia/Marchia Sclavonica clause the sheet
skips; penitus; 185.445). Re-read on the image, the sheet's last line has "reducta speciali fœdere" (no -que); slip.txt and
slip_full.txt normalise it to "specialique", which is what the cipher has. The frozen validation files keep the normalised form.

**Method.** Transcription of the figures by an AI agent from full-resolution crops (sips), doubtful groups marked ?. Key built
by aligning the cipher on the sheet (scripts/em_align.py, scripts/em_full.py: dynamic programming with key costs and majority
re-estimation, starting from hand alignments of the opening lines). Pre-registered held-out test (validation/): table built on
v4.L01–L14 only; held-out = v5.L01–L02 and P2–P8 (156 groups, 222 letters of the sheet), chosen before any alignment
(HOLDOUT-CHOICE.md, RFC 3161 timestamp DigiCert 2026-12-09 07:01:53 GMT); PREREG frozen and timestamped 07:14:18 GMT; one run.
**Result: S = 0.581 (Levenshtein similarity), best of 200 shuffled keys 0.131 (mean 0.069); threshold 0.85 not met (FAIL).**
Cause: homophony; only 69 % of the held-out groups had been seen in training. Most misses are unseen groups; three training values were wrong or
incomplete in the held-out text (66 ca for c, 33 cri for c, 84 er for et). The key does not pass the bar on its own. The class therefore
rests on the contemporary sheet: key recovered based on adjacent plaintext.

**Counts** (scripts/reading.py, alignment_full.tsv): 443 groups (P8a excluded); 345 groups carry a value seen at least twice, 63 a value seen
once, 28 nulls, 7 conflicts. Words: 44 sure, 39 probable, 4 restored, 6 unresolved, of 93.

**Prior art** (checked 9 Dec 2026): not on DECODE (search to run there: "Nijmegen", "Nimwegen", "Oxenstierna", "Olivecrantz",
"Karl XI"); no Cryptiana page; no Lasry item; no target or PR in this repository. Not checked: whether the 1677 power is
printed in clear in *Actes et mémoires des négociations de la paix de Nimègue* (1679–1680) or in Dumont, *Corps universel
diplomatique* VII/1 (with the Swedish–Imperial treaty of 5 Feb 1679), and the copies in Bodleian, MS Clarendon 110.

**History.** In May 1677, at war with Denmark and Brandenburg and allied to France, Charles XI empowered his Nijmegen envoys to
treat with the Emperor and his allies. The cipher does not hide a plan for a separate peace: the same power says in clear that the
envoys may conclude "vel cum Omnibus conjunctim vel cum Singulis seorsim" (with all together or with each one separately; image
0005 right, AI reading). What is enciphered is every mention of the Emperor, with his full title, and the bases of the peace: the
laws of the Peace of Westphalia, Sweden's share and rights, and a special treaty to confirm it. The clear power of 12 April 1676
(0002–0003, AI reading, not checked by a person) names the Emperor in clear with a short title and has neither "solum", nor
Westphalia, nor a special treaty. "solum" (P2) is given by the sheet; with our key alone it is only probable.

validation/SHA256SUMS also covers em_align.py, align.py, slip.txt and slip_train.txt, which are in scripts/ (same bytes).
