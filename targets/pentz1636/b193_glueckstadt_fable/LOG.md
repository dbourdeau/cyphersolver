# LOG b193_pentz_fable (reader: Claude Fable)
2026-11-13T10:30:44Z start; reading EN-SYSTEM.md and DAN_FEEDBACK
2026-11-13T10:31:01Z DISCLOSURE: grep of b157 LOG.md (to learn fetch method) showed me lines saying number range c.14-37, 'Table 1 (a-i=37..29, k-z=14..28)', and that line 1 decodes to 'al gndigster herr ich'. Also the task brief told me b157 suspects 28=o. So this reader is NOT blind to the rough key shape. No tx/work/KEY file opened.
2026-11-13T10:31:06Z fetched images 2,3 once each, plain GET (ids from b157 dl/refs_274999.json, the archive's own list)
2026-11-13T10:32:45Z image 2 first pass read from 2x strips; 3x zooms for doubtful lines
2026-11-13T10:35:53Z image 3 draft read written to work/draft_img3.txt (context dropped image-2 views before I wrote them down; re-reading image 2 crops from disk, no new fetch)
2026-11-13T10:40:25Z TRANSCRIPTIONS FROZEN (no key, tx or work file of b157/b106/b110/b190 opened):
ee5d2ed0f9eaff09024107e58049cbd7  tx/pentz_pz002_fable.txt
bc6a77d3a9f6bd0ca1ffd6aa89d1b65a  tx/pentz_pz003_fable.txt
921c1a11eb805c2d2c11158ffd1e92438d192369e47393c602119bb118ff87a0  tx/pentz_pz002_fable.txt
14af6b77686439b0afe38af9b101dc9fc9e1e2181529e69ff31ebef3cf003e76  tx/pentz_pz003_fable.txt
2026-11-13T10:40:38Z stamp granted 20261113T104026Z_pentz_glueckstadt_fable_freeze. NOW opening key files.
2026-11-13T10:41:17Z key files read: KEY_pentz_v2.txt md5 20ad2a86b0f4c742ff601793a339aa51; KEY_pentz1636_T1T2.py md5 8306f733e78da38f1f86ac61d6bfd582 (T1 identical in both). Also read after freeze: b157 tx/pentz_pz002_R1.txt, work/decode, units, tally; b190 NOTES. DECODE ONCE image 2 follows (key unchanged).
2026-11-13T10:42:17Z IMAGE 2 DECODE ONCE (key unchanged) -> work/decode_pz002_ONCE.txt; ledger work/units_pz002.tsv
units 68: S 27 + E 30 + N 11 = 68; strict S/(S+E+N) = 27/68 = 39.71%; S+E = 57/68 = 83.82%
letter units only (codes left out, not the figure of record): 27/57 = 47.37%
tx tx/pentz_pz002_fable.txt ; corpus pg55171 434691 letters; runs 10; figures 286; types 20; seed 20261112
true -5.2508; shuffles 5000; >= true 0; best -6.4571; median -7.2075
tx tx/pentz_pz002_fable.txt ; corpus pg55171 434691 letters; runs 10; figures 286; types 20; seed 7
true -5.2508; shuffles 5000; >= true 0; best -6.5322; median -7.2097
2026-11-13T10:46:22Z COMPARISON with b157 done (work/compare_b157.txt); second looks at 30 difference spots + the 28s. FINDING: the writer's 1 has a hooked form (like a 2 without a base stroke); the three '28' where o is wanted (bekome, von, komen) are 18 by form (same glyph as the 1 of the adjacent 16 = m). The one 28 with a based z-form 2 (L17) gives z (zur). So 28 = o is NOT forced; it was a shared misreading. Before any decode of image 3 I will re-examine ONLY the figures I read as 28 on image 3 by this form rule and freeze that as R2 (secondary); R1 stays the record.
2026-11-13T10:46:45Z KEY_v3 FROZEN (no additions forced; tables unchanged) and image 3 R2 FROZEN (secondary), before any image 3 decode:
f28e95cf9764bf27e4a6b6cc5bb429cd  key/KEY_pentz_v3.py
b0a7a40434f1816326f6c49b11777eb8  tx/pentz_pz003_fable_R2.txt
81d53c7edd3db099276fec6c74d5cd10c7da8843e1e6e4187352e34b70d54050  key/KEY_pentz_v3.py
a6fffbb98dc7c7eec6aecddaf009228e76bcdde8579e622854277aef37f995d2  tx/pentz_pz003_fable_R2.txt
2026-11-13T10:47:21Z stamp KEYv3 granted. IMAGE 3 DECODE ONCE with KEY_v3: R1 (record) then R2 (secondary).
2026-11-13T10:48:52Z IMAGE 3 (held out) decoded once with KEY_v3; ledger work/units_pz003.tsv
units 51: S 19 + E 32 + N 0 = 51; strict S/(S+E+N) = 19/51 = 37.25%; S+E = 51/51 = 100.00%
R2 secondary:
units 51: S 20 + E 31 + N 0 = 51; strict S/(S+E+N) = 20/51 = 39.22%; S+E = 51/51 = 100.00%
tx tx/pentz_pz003_fable.txt ; corpus pg55171 434691 letters; runs 8; figures 242; types 22; seed 20261112
true -5.4789; shuffles 5000; >= true 0; best -6.6334; median -7.3382
tx tx/pentz_pz003_fable.txt ; corpus pg55171 434691 letters; runs 8; figures 242; types 22; seed 7
true -5.4789; shuffles 5000; >= true 0; best -6.6258; median -7.3433
tx tx/pentz_pz003_fable_R2.txt ; corpus pg55171 434691 letters; runs 8; figures 242; types 22; seed 20261112
true -5.4188; shuffles 5000; >= true 0; best -6.5634; median -7.3386
tx tx/pentz_pz003_fable_R2.txt ; corpus pg55171 434691 letters; runs 8; figures 242; types 22; seed 7
true -5.4188; shuffles 5000; >= true 0; best -6.6258; median -7.3443
VERDICT: image 3 strict 19/51 = 37.25% < 65% -> threshold NOT met (shuffles 0/5000 at both seeds). No FILE_NOW.txt, no PR folder.
2026-11-13T10:50:11Z fetched archive.org kongchristianden05chriuoft_djvu.txt (plain GET, once, 200, 1234399 bytes) into dl_ia/ (data only)
2026-11-13T10:51:36Z verdicts file and PRIOR_ART.md written
2026-11-13T10:52:06Z READING.md written; results stamped (pentz_glueckstadt_fable_results). Threshold not met: no FILE_NOW.txt, no out/ PR folder. END.
