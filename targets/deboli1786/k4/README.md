# k4/ - key K4 of table 3865 and its tests (23 Dec 2026)

Brice Dudout with Claude Opus 5.6 agents. Status: **key proposed, not validated** (partial by our protocol); of the three 1783 despatches, 12 and 19 Aug are
**read in part** and 10 Oct is **decoded, not read**; all three are already known in clear (AKP 265). Records are kept as written (in French) and are listed in the hash manifests; nothing here was edited
after it was hashed.

| file | what |
|---|---|
| PREREG-K4.md | protocol, written and hashed at 18:47 CET, before any test piece was transcribed |
| GEL-1-prereg-cle.sha256 | protocol, key, tools (K4.pkl, the driver k4final.py and measure_r3.py are not published: binary, local path, outside this folder) |
| key/K4.tsv | K4: group, weight, values with weights (`_` = written word boundary, NUL = null) |
| tools/ | k4lib.py (aligner, learner, decoder), cv4.py (cross-validation), pairs.sh (the 19 pairs) |
| transcription/, GEL-2 | the four test pieces as transcribed from the scans, hashed before decoding |
| decodage/, GEL-3 | K4 decodings (.dec text, .tsv group by group with source K/I/B/N/?), hashed before the clear was opened |
| GEL-4-clair-A.sha256 | hash of the transcribed clear of Z2-183 (AKP 269; the clear itself is not published) |
| MESURE-A-Z2-183.txt | test A: true key and 200 controls |
| MESURE-B-*.txt, GEL-5, VERDICT-K4.md | test B and the verdict |
| INFO-K3-sur-Z2-183.txt | K3 on the same piece, computed after the verdict, for information |
| lecture/, tools2/lecture.py | the reading by sense of the three 1783 despatches, group by group (S certain, P probable, R restored, U unresolved, N null), from the decodings alone |
| PREREG-265.md, GEL-6 | rule of the test against AKP 265, hashed with the reading before the register was opened |
| AMENDEMENT-265-1.md, GEL-7 | choice between the copies of 10 Oct, before the measurement; hashes of the clears (not published) |
| MESURE-265.txt, GEL-8, VERDICT-265.md, GEL-9 | the one measurement and its verdict; tools2/mes265.py is the script (it calls the unpublished k4final.py) |
| INFO-265-*.txt | computed afterwards, for information: accuracy by class, other copies of 10 Oct |

Results: test A 0.751 against at most 0.016 (partial); test B above all 200 controls on the three pieces of 1783.
Not verified: no second reader of the cipher transcriptions; the two tuning settings were chosen on the cross-validation pieces.
Against the clear of 1783: K4 0.623 of the words (controls at most 0.017), partial; reading 0.859, 0.800 and 0.683.
