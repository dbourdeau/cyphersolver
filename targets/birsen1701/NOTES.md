# birsen1701 — Treaty of Birsen (Biržai), Peter I and Augustus II, March 1701: Danish cipher copy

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
- The sign transcribed "9" covers three shapes: the digit 9, a g-like sign, and a barred q (D). 19 isolated "9" re-read on the image:
  13 barred q, 6 g. In keinerley and Parthey (254R-L16/L17) the sign is not a D but the barred ♀ = Y (blind plate, see below): both words sure.
- Re-readings made AFTER the printed text was seen, so not blind: 256-L20 "630" (frozen: 600), 254R-L25 "7?6", 260D-L13 "21?", 255D-L27 "43?".
  Three of them were then settled blind on the plate (below): 254R-L25 = 776 (as frozen), 260D-L13 = 213, 255D-L27 = 435. 256-L20 was not
  settled (thumbnail badly framed) and stays doubtful: "6?0", 630 "oder" or 600 "meldung".
- Inside the counted image 259, three re-readings were also made AFTER the print was seen (not blind): 259-L10 the illegible group `[?]`
  read as a struck-through group (Republic), 259-L24 "9" = D (Feldzugs), 259-L28 "9" = U (vertrauliche); 259-L13 was re-read too, without
  effect. They make these 3 words "sure" in the reader's count; decode.py does not apply them.
- Mediator in § 9 (260G-L21): the frozen transcription has 158* (Cologne, doubtful), so decode.py outputs `158=[Chur-]Cöllnisch*`. On the
  blind plate the third digit was read 3: 153 "[Chur-]Brandenburgisch", as in the print. The reading now has {[Chur-]Brandenburgische} read
  on the image (probable), no longer a restoration from the print.
- Digits under stains: 254R-L25, 259 ([Est]land, [glück]licher).
- Blind shape plate (Brice Dudout, 1 Dec 2026): 10 targets + 3 hidden controls, scoring rule hashed before the thumbnails (our
  planche-birsen-0112, answers SHA-256 fb63cdf3…). Controls 3/3. Results: 153 (Brandenburg) read; 435 "fe" (ohngefehr, probable) read;
  776 "secours" (frozen) confirmed; 213 "sechsten" confirmed (the date gap with the print stays); 607 "nichts" stays; 289 and 798 confirmed
  as written (slips for 287 "biß" and 799 "theil" kept); both "9" signs of 254R-L16/L17 = barred ♀ = Y (keinerley, Parthey sure);
  630/600 not decided ("cannot tell", remark: badly framed) — no second plate on the same target. No count was changed (one measure only).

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
