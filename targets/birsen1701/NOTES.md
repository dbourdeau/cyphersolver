# birsen1701 — Treaty of Birsen (Biržai), Peter I and Augustus II, March 1701: Danish cipher copy

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Brice Dudout with Claude (Opus 5.5 agents), 1 Dec 2026. Status: **read in part**; independent text review by a Claude agent that had not made the reading: grade **B** (1 Dec 2026).

## Documents
- **a2**: Rigsarkivet, TKUA Alm. del 3 nr. 112 "Chiffer" (unit 260610), images 254 right page (id 48691729), 255 (48691730),
  256 (48691731), 259 (48691734), 260 (48691735). German, about 150 lines of numeric code with letter signs, sections "1" to "10".
  Danish copy (Copenhagen chancery) of the alliance treaty between Tsar Peter I and King Augustus II, dated in the cipher
  "den {sechsten} Martii st. n. 1701", done "auf dem Schlosse zu Birse[n]". Images are not reproduced here (Rigsarkivet, private research copy).
- Image 257 is a Danish page in clear (not part of the cipher); image 258 is another key.

## Earlier work
- The printed text of the treaty: Pis'ma i bumagi imperatora Petra Velikogo, vol. 1 (St Petersburg 1887), no. 365, pp. 435-439,
  a Russian text reprinted from N. Ustrjalov, Istorija carstvovanija Petra Velikogo, IV/2, pp. 15-19. Not found by us in German in
  open-access collections (Lünig, Lamberty, Dumont, Theatrum Europaeum, Google Books); Dresden and Copenhagen editions not seen.
- The cipher copy itself: no reading found. In Daniel Bourdeau's catalogue the unit appears only as a key lead (targets/biermann1675,
  keyhunt), which flagged these leaves.
- Kapt. A. Tuxen's key reconstruction in the same unit (images 087/088/091) was tried on A2 under a pre-registered rule and failed
  (40.9 % of the frequent codes, step 1); a second key (images 303-304) failed too (58.6 %). Negative results, kept in our files.

## System and key
- Nomenclator "S" of images 232 + 231 + 230 of the same unit: German-French, letters 2-29, names 37-235, syllables and words 236-989,
  plus two rows of letter signs per letter in the header of 232 (homophones: A/O = n, W/L = e, T/‡ = r, d/R = s, C/K = t, H/α = b, X/Z = p).
- key.tsv = our transcription of key S from the images (1041 code rows + 23 sign rows), with 49 corrections made after a first pass.
  **Twelve of those corrections were decided with the help of A2 itself (outside image 259)**: 357 ("Crohn", "Creyß" in the first pass),
  407, 486, 487, 540, 555, 562, 705, 737, 866, 884 (and 883, left doubtful). They are flagged in the `source` column. The 21 cipher-sign
  rows also say "A2 context outside image 259 used to decide": the sign values were partly calibrated on the neighbouring pages. For images
  254-256 and 260 these values are therefore not independent evidence; only image 259 was held out. Four of the twelve values (357, 486,
  487, 555) are used in image 259 (5 words).
- 324 of the 989 code values are Kurrent word readings marked probable (status column).
- Open on the key: 470 ("geheim"; "vorigen" expected), 300 ("berichte?"; "aufbrechen" expected), 534, 883 (Kurrent words), and the
  sign ♀: settled by the blind plate (1 Dec 2026): ♀ with one bar = Y (keinerley, Parthey), ♀ with two bars = Z (Rendezvous, Schantz-);
  the key rows s1:Y / s1:Z are right, our earlier note "♀ = z" held only for the two-bar form. The frozen transcription writes "♀" without
  counting the bars (255D-L06 twice, 255D-L16) and "9" at 254R-L16/L17, so decode.py still prints `♀=z?` and `9=C` there; the plate
  results are applied in the reading only, like every other image re-reading.
- decode.py applies key.tsv to texts/a2_signs.txt and writes texts/a2_decryption.txt (code=value groups). It applies no image re-reading
  and no slip correction: those are in the reading only.

## Files
- Frozen transcription hashes (our files): image 254R SHA-256 ea3fb2ef…, images 255-260 SHA-256 c388243e…; key S as first
  transcribed 81fe6f87… (key.tsv here is the corrected version, with its changes in the source column).
- key.tsv (code, kind, value, status, source), decode.py, texts/a2_signs.txt (frozen transcription, line ids), texts/a2_decryption.txt
  (output of decode.py), texts/a2_reading.md (German reading, English translation, notes, count).

## Transcription doubts
- "9" (19 isolated signs; 254R-L16/L17 and others) - read: 13 barred q (D), 6 g; in keinerley and Parthey (254R-L16/L17) the barred ♀ = Y; checked: image, decode; the 19 were re-read on the image, the two of 254R-L16/L17 settled on the blind plate (decode.py still prints `9=C` there; the reading carries the plate result); no independent transcription; both words sure.
- 256-L20 "6?0" (§ 6) - read: unresolved, 630 "oder" or 600 "meldung" (frozen: 600); checked: image, decode; the re-reading "630" was made after the printed text was seen (not blind) and the blind plate's thumbnail was badly framed ("cannot tell"); no second plate on the same target; stays doubtful.
- 254R-L25 "7?6", 260D-L13 "21?", 255D-L27 "43?" - read: 776 "secours", 213 "sechsten", 435 "fe" (ohngefehr, probable); checked: image, decode; re-readings made after the print was seen (not blind), then settled blind on the plate (776 as frozen, 213 and 435 confirmed); the date gap with the print stays.
- 259-L10 `[?]`, 259-L24 "9", 259-L28 "9" (inside the counted image) - read: a struck-through group (Republic), D (Feldzugs), U (vertrauliche); checked: image, decode; re-readings made after the print was seen (not blind), not applied by decode.py; counted sure in the reader's count and probable in the independent count; 259-L13 was re-read too, without effect.
- 260G-L21 mediator in § 9 (frozen 158*) - read: 153 "[Chur-]Brandenburgisch"; checked: image, decode; blind plate: the third digit is 3; decode.py still prints `158=[Chur-]Cöllnisch*`; the print also has Brandenburg; probable (read on the image).
- ♀ (255D-L06 twice, 255D-L16) - read: one bar = Y, two bars = Z; checked: image, decode; blind plate; the frozen transcription writes ♀ without counting the bars, so decode.py prints `♀=z?`; applied in the reading only.
- digits under stains (254R-L25; 259 [Est]land and [glück]licher) - read: restored or probable, marked [ ] in the reading; checked: image, decode; the stained digits cannot be read, the letters are supplied by sense and the decoded neighbours (the raw decoding of [Est]land already gives e-st-land); stay marked.

Blind shape plate (Brice Dudout, 1 Dec 2026): 10 targets + 3 hidden controls, scoring rule hashed before the thumbnails (our
planche-birsen-0112, answers SHA-256 fb63cdf3…). Controls 3/3. Results: 153 (Brandenburg) read; 435 "fe" (ohngefehr, probable) read;
776 "secours" (frozen) confirmed; 213 "sechsten" confirmed (the date gap with the print stays); 607 "nichts" stays; 289 and 798 confirmed
as written (slips for 287 "biß" and 799 "theil" kept); both "9" signs of 254R-L16/L17 = barred ♀ = Y (keinerley, Parthey sure);
630/600 not decided ("cannot tell", remark: badly framed) — no second plate on the same target. No count was changed (one measure only).

## Count of image 259 (our count)
Image 259 (L01-L28: § 7 and the beginning of § 8) is the only counted portion: chosen in the pre-registration before the key
corrections, but its raw decoding had been seen, so it is not blind. 176 words, about 1,250 letters of clear text. Word by word
in texts/a2_reading.md. Two counts, both by Claude agents:

| count | sure | probable | restored | unresolved | sure share | read by sense |
|---|---|---|---|---|---|---|
| reader (with the 3 image re-readings of 259) | 160 | 11 | 4 | 1 | 0.909 | 175/176 = 0.994 |
| independent reviewer, from the raw decoding, values decided with A2 context excluded | 149 | 22 | 3 | 2 | 0.847 | 174/176 = 0.989 |
| the same, the strict rule applied to the 21 cipher signs too | 109 | 62 | 3 | 2 | 0.619 | 0.989 |

- Reader: probable (11) nichts, erkennen, anzuwenden, aller, überlassen, gemachet, disseits, Abreise, haben (152), dar immer,
  nachgelebet; restored (4) [Est]land, [glück]licher, [als], [in]; unresolved (1) ‹Armistitium› (248: no sense here);
  Careelen* counted sure. Sensitivity (not a new count): Hauptkriegsrecht and Careelen as probable → 158/176 = 0.898.
- Independent reviewer, differences from the reader (12 words): nichts (2) unresolved (607 "nichts?" doubtful in the key,
  against the sense); Crohn (31), habenden (60), haben (124), abzuhalten (127), zuzulassen (135) probable (357, 486, 487, 555
  decided with A2 context); ihre (63), Operationes (123) probable (groups `*` or `?` at the freeze); Republic (68), Feldzugs (150),
  vertrauliche (174) probable (image re-readings of 259 made after the print was seen, not applied by decode.py); Hauptkriegsrecht
  (145) probable ("Kriegsrath" expected); [Est]land (52) probable instead of restored (the raw decoding already gives e-st-land).
- The profile carries the independent count (0.847), with the reader's 0.909 beside it (Daniel's decision, 1 Dec 2026). Neither
  reaches 95 % of sure words: read in part either way. Kurrent key values of status probable are admitted as sure in both counts
  (excluding them too: 27/176 sure). Images 254R-256 and 260 are not counted (key partly fitted on them).

## Remaining gaps
- Codes 470 ("geheim"; "vorigen" expected), 300 ("berichte?"; "aufbrechen" expected), 534, 883 - blocker: open-codes; Kurrent
  words of key S not read with certainty; they need a reader of Kurrent (324 of the 989 code values are Kurrent readings marked
  probable).
- 256-L20 "6?0" in § 6 (630 "oder" or 600 "meldung") - blocker: illegible; re-read 630 only after the print was seen; on the blind
  plate the thumbnail was badly framed and the answer was "cannot tell"; the rule allows no second plate on the same target.
- Date in § 10 - blocker: needs-physical-access; the copy reads "den sechsten Martii st. n. 1701" (code 213, its digit
  confirmed on the blind plate), the print 9 March n.s.; the gap is in the copy, not in our reading; only the German original or another
  copy (Dresden, Moscow) can show whether the Copenhagen copyist or the print is wrong. "9 read as 6 in the draft" is a hypothesis only.
- Omitted clause in § 9 - blocker: needs-physical-access; the print adds that the King's electoral and hereditary lands in
  Germany would then be included, the copy goes on with no gap visible on the image (260G-L19/20); explained as an eye-skip of the
  copyist, which is only plausible; another copy of the German text would settle it.
- Sign ♀ and "9" and the mediator 158* in the frozen transcription - blocker: open-codes; at 255D-L06 (twice), 255D-L16,
  254R-L16/L17 and 260G-L21; settled on the blind plate (♀ with one bar = Y, two bars = Z; 153 = Brandenburg), but the frozen transcription does
  not carry them, so decode.py still prints `♀=z?`, `9=C` and `158=[Chur-]Cöllnisch*`; they are applied in the reading only, like
  every image re-reading.
- Images 254R-256 and 260 (§§ 1-6, 8-10) - blocker: no-key-material; read by sense, not counted: 12 key values (357, 407, 486,
  487, 540, 555, 562, 705, 737, 866, 884, 883 doubtful) and the sign values were decided with the help of these pages, and no text
  outside A2 in key S is known to us to test them independently; only image 259 was held out.
- A German print of the treaty - blocker: needs-physical-access; not found in the open-access collections (Lünig, Lamberty,
  Dumont, Theatrum Europaeum, Google Books); the Dresden archive and Danish and Russian collections in German (Bantyš-Kamenskij)
  not seen. "New" holds only for the sources we could search and for this catalogue.

## Escalation
- [x] siblings: unit 260610 worked through (with the biermann1675 keyhunt): 254-256 and 259-260 are one text in 10 sections;
  254 left page = a copy of the name list 251-253; 257 = a Danish page in clear; 258 = another key; key S = images 230-232.
- [x] clear-pages: image 257 (Danish clear) is not a decipherment of A2; no contemporary decipherment of A2 found in the unit.
- [x] known-keys: five candidate keys of the volume tried under a pre-registered rule, all failed at the coverage step
  (Kapt. A. Tuxen's reconstruction, images 087/088/091: 40.9 % of the frequent codes; images 303-304: 58.6 %); key S fits.
- [x] print: the Russian text (Pis'ma i bumagi Petra Velikogo vol. 1, 1887, no. 365 = Ustrjalov IV/2) compared article by
  article (10 articles identified; 7 without a gap, 3 with one: mediator, omitted clause, date); German print not found (above).
- [x] key-rebuild: key S transcribed (1041 code rows + 23 sign rows) and corrected in 49 places after a first pass; the 12
  values decided with A2 context are flagged in key.tsv.
- [x] retry: the doubtful groups and signs retried on the blind shape plate birsen-0112 (10 targets + 3 hidden controls,
  controls 3/3; results under "Transcription doubts"); 630/600 stays open.

## Review
- Independent text review (1 Dec 2026) by a Claude agent that had not made the reading: reading_review grade **B** (profile.json).
  Two counts of image 259 (176 words): reader 160 sure = 0.909, by sense 175 = 0.994 (with the 3 image re-readings of 259); independent
  reviewer from the raw decoding 149 sure = 0.847, by sense 174 = 0.989 (0.619 sure if the strict rule is applied to the 21 cipher signs,
  whose key rows all say "A2 context ... used to decide"). Both by-sense rates are above 95 %; the class stays **read in part**.
- Hostile self-audit done (our AUDIT-HOSTILE-A2): circularity of 12 key values, non-blind held-out page, single count, restorations
  from the Russian print. The reading was corrected accordingly (all restorations from the print in [ ] and said so).

## Credits
- Rigsarkivet (Danish National Archives), TKUA unit 260610: images of the cipher and of the key.
- Daniel Bourdeau, cyphersolver keyhunt biermann1675: lead to the unit.
- Kapt. A. Tuxen (key reconstruction in the unit): tried, does not fit A2.
- Pis'ma i bumagi Petra Velikogo vol. 1 (1887) no. 365 / Ustrjalov IV/2: control of the reading (Russian text).
- Brice Dudout with Claude Opus 5.5 agents: transcription of key S and of A2, decipherment, reading, translation.
