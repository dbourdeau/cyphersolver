# R3-019 RESULT v1.0: cipher passages in the Edizione Nazionale of Mazzini's Epistolario (12 Dec 2026, about 05:15 Brisbane)

AI work (Claude Opus sub-agent). No person checked each record by hand. A LEAD, never a find. Nothing filed or sent.

## Bottom line
- Census (automated first pass, figure of record): 57 Epistolario volumes on archive.org; 476 numeric-cipher passages flagged, 429 unique after dedup; 253 BARE, 8 NOTE, 168 INLINE. L band (40+ groups): 26 bare, 1 note, 19 inline [measured: s2_census/SUMMARY_auto_v1_0.txt].
- After AI review of the L band: 20 bare long passages in Mazzini's letters remain (1859-1872), plus one in an editors' note [measured: s7_compare/REVIEW_L_BAND_v1_0.md].
- One bare passage read in part: vol. 65 (Epistolario XXXVIII) p.216, end of a letter of Nov 1859, "Indirizzi, se non li aveste." (74 groups). Key: Dante, Inferno I lines 1-13 (the key the editors name for another letter on p.192). Reading: cover addresses "Mariana Simoni, Luigia Zappa, Caterina Broggi, Maria Fraschina ... all at Lugano" (the first three names, and Maria Fraschina, appear in clear elsewhere in vol. 65; the editors' index does not list p.216 for any of them) [derived].
- Premise of the row holds: bare passages are many, not few.

## Kill test
Did not fire: text route 18.20 MB (< 25 MB cap); numeric runs in 46 of 57 volumes.

## Controls
- Census positive control 3/3 (pass 3/3): vol. 65 p.192 (NOTE), p.193 (INLINE), vol. 79 leaf 227 (NOTE + INLINE).
- Census precision, L band: 26/26 real cipher.
- Held-out decode (glossed p.192, words 3-16, key from words 1-2 only): 60/86 = 0.6977 letters (pass line 0.65). Key shuffles: 0/5000 >= real at seed 20261112 (best 30/86) and 0/5000 at seed 7 (best 31/86). Ciphertext shuffles: 0/5000 at both seeds (best 46/86). Rank 1 in all four.
- Bare decode (p.216), bigram statistic real -1.1517: key shuffles >= real 2/5000 (seed 20261112) and 1/5000 (seed 7); ciphertext shuffles >= real 5/5000 and 0/5000. Ranks 3, 6, 2, 1 (all better than 99.8%).
- Comparison with the clear-text names (made after the decode, so a check, not a blind test): v1.0 decode 36 of 48 decoded letters match = 0.750; v1.1 (lines 5, 7 emended from the glossed p.192 passage: "questa selva", "Tanto è amara") 47/48 = 0.979.

## Figure of record (v1.0, Gutenberg text of Inferno I as is)
marianasimoniaseaszappacaterinabro | iaearauareelchiccv | itdrri | (tutti) asie
Secondary v1.1 (not figure of record): marianasimoniluigtzappacaterinabro | ggimariafraschiccv | itdrri | (tutti) luga[no]
Unread: 14 of 62 letters (the line 3, 8 and 13 groups: "ccv", "itdrri"); line 8 does not fit the Gutenberg spelling of Inferno I.8.

## Stamps (Sectigo RFC 3161 ok each time; FreeTSA http 500 each time; OpenTimestamps submitted, pending)
- s0_kill prior art CLEAR: manifest de19c5e9...7eb295, 2026-12-11 19:07:15 UTC
- s1_freeze design: ecbf7497...2d1906, 19:07:18 UTC
- s2_census automated pass + controls: a22a30c8...eb94b, 19:08:53 UTC
- s4_keyfreeze key + transcriptions: c9da0c08...c3897, 19:12:55 UTC
- s3_transcribe image hashes: 19:13:02 UTC
- s5_decode held-out + bare v1.0: 8d76b585...c565a, 19:13:51 UTC
- s6_emend v1.1 secondary: 19:14:10 UTC
- s7_compare names + L review: 966b7a49...b03c5, 19:15:22 UTC

## Not checked / limits
- DECODE (login redirect) and HathiTrust/Google Books not reached; Cyphersolver checked by code/issue search only (0 Mazzini census). Live checks in Malcolm's Chrome before any filing.
- Transcription of p.216 and p.192 is one AI reading of the page images; no blind second reader yet.
- The edition of Dante Mazzini used is not identified; v1.1 emendations are inferred.
- M and S band bare passages not reviewed one by one. Volumes not on archive.org (Epist. L and everything after Scritti vol. 94) not covered. The vol. 87/89 duplicate letter is unverified.
- UTC dates in PRIOR_ART.md say 2026-12-12; the true UTC date of those queries was 2026-12-11 (Brisbane 12 Dec).
