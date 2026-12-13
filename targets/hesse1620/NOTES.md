# hesse1620: a key "with Herr Philipps" and its worked example, Landgrave Moritz's chancery, about 1620-1622 (HStAM 4 d Nr. 1219, image 0030; HCPortal 519)

Status: in progress (the text reads in part; 12 Dec 2026). Frozen test passed. 19 cipher words: 11 read as transcribed and frozen (57.9%); **15 of 19 (78.9%)** by the strict count with the README one-digit rule, applied after the test (Brier, werden and Francfurt each one digit off the key's value, and bald, a group the settlement left open between 77 and 74). Under 80% with workable gaps, so not a finished read. Open: the end of one verb and one place name on the torn edge, the crescent sign's key entry, and "jubilirer" (three doubtful groups).

## The document
- Hessisches Staatsarchiv Marburg, Best. 4 d (Kanzlei- und Geheimeratskorrespondenz) Nr. 1219, "Chiffernschlüssel aus der Zeit des Landgrafen Moritz", image 0030. Historic Ciphers Portal cryptogram 519 ("Not solved", "Example of encryption", record by Eugen Antal; date given there about 1607). Images: HCPortal original https://api.hcportal.eu/media/1453/22421678547639.jpg (2722 x 4130, used for all readings); Arcinsys copy https://digitalisate-he.arcinsys.de/hstam/4_d/1219/hstam_4_d_nr_1219_0030.jpg. Not in the catalogue. DECODE lists Nr. 1219 only as key records (R4578-R4593, no names); whether one of them shows this image was not checked.
- One sheet. Top: a German heading and two short number lines (T1, T2). Middle: the clear address "Daniel Brier jubilirer zu Francfurt", with a partial letter gloss "D a a i e l" (both a's struck) over the first number line, and four number lines (C1-C4). Below a ruled line: the key, "Ciffer so mit Herr Philipps ... gehalten werden soll": three two-digit homophones per letter (a 11 21 31 ... z 19 29 39), ch and ph, nulls 10-90, and 41 signs for names (planet and zodiac signs and drawn signs) under "Caracteres".
- The right edge is torn and a strip is folded over: the ends of T1 and C3 are lost.

## How it was done, in order (12 Dec 2026, UTC; local log times, the RFC 3161 stamp the only external proof)
1. 03:52-03:56: number lines read by a blind AI helper (L1) from strips that showed no key; 04:01-04:10 a second blind helper (L2) read the same strips and then the key (key reading B, with two image details as proof of loading). The building agent read the key (reading A). Hashes of L1, L2 and key B: `verification/blind_letter/blind_readings.sha256`.
2. Key readings A and B agree on all 27 alphabet and syllable rows and the nulls row. The letters' differences were settled on crops (`verification/settlement/SETTLEMENT.md`), with one group left as a hole.
3. Plan written, hashed and time-stamped by DigiCert (RFC 3161) at **04:09:30 GMT**, before any decoding: `verification/freeze/` (PROTOCOL.md, MANIFEST.txt, MANIFEST.tsq, MANIFEST_digicert.tsr). The times "about 04:35/04:40 UTC" written inside settled.txt and PROTOCOL.md were the agent's estimates and are wrong; the stamp gives the time.
4. Run once: German word coverage **0.538** over 78 spelled letters against 1,000 shuffled keys (mean 0.049, maximum 0.267), z = 9.6. Pass mark (coverage at least 0.40 and above every shuffled key): **pass**. `verification/freeze/RESULT.txt`. The lexicon is rebuilt from the repository's `lang/lexicons/de.json.gz` by `verification/freeze/build_lex.py` (sha256 of the output f3914795..., as in MANIFEST.txt); it is not committed.
5. Read by hand: `reading_f30.txt`, `f30_en.md`.
6. Independent check, 12 Dec 2026: an AI agent that built none of this (Claude Opus 5.5) and one blind helper read the number lines and the key afresh from the Arcinsys image before opening these files, reran the scripts twice (same results), verified the DigiCert stamp and the manifest hashes, and recounted the words by the README rules (Strict count below).

Exposure before the freeze: the building agent read the key and settled the transcription, so the settlement was not blind to the key's shapes; it saw the clear address and the gloss "Daniel", so it expected C1 to encipher the address. No decoding with the real key was run before the stamp.

## What it says (read vs inferred)
- Read: T1-T2 "der {Keiser} rüs[..] sich", the Emperor is arming. C1-C2: the address "Daniel Brier, Jubilirer (jeweller) zu Francfurt", the clear line above enciphered (the cipher spells Francfurt, without k, as the clear line does). C3-C4: "{die Herren Staden?} werden bald uf zihen und {die Infantin} bey B[r]usel angreiffen", the States will soon march out and attack the Infanta near Brussels.
- Inferred: "die Herren Staden" (the crescent sign's key entry is hard to read); the Infanta Isabella Clara Eugenia; the date about 1620-1622, from the names in the key (Tilly, Spinola, Anholt, Christian of Anhalt, Bohemia, Transylvania, the Catholic League, the Protestant estates) and from the news of a Dutch attack in the Spanish Netherlands (the Twelve Years' Truce ended in April 1621). The names alone allow a wider span: "die päbstliche Liga" (the Catholic League, founded 1609) sets the earliest date, against HCPortal's "about 1607", and the Jülich and Cleves estates, Archduke Leopold and Archduke Charles in the key fit the Jülich crisis of 1609-1614 as well as the war years; only the news narrows it to 1621-1622, and on a worked example the news may be invented. That the sheet is a worked example rather than a sent letter is inferred from its layout. "Herr Philipps" is not identified.

## Strict count
Cipher words only; name signs count as words when their key entry is legible. 19 words (`reading_f30.txt`).
- As transcribed and frozen: 11 read (der, {der Keiser}, sich, Daniel, zu, uf, zihen, und, {die Infantin}, bey, angreiffen), 8 holes: 57.9%.
- **Strict count with the README one-digit rule (surviving period key): 15 read, 4 holes, 78.9%.** Applied after the test; the transcription and the frozen decode are unchanged. Added:
  - Brier: C1 92, settled as 9 by shape (reader L2 read 4?2); 92 is one digit off 42 = e, and the other groups give b-r-i-r. Either the writer slipped or this hand's 4 looks like a 9 here; by the rule the word counts either way.
  - werden: C3 95, settled as 9 (L2 read 4?5); one digit off 45 = n, the other groups give w-e-r-d-e.
  - Francfurt: C2 22, written clearly; one digit off 21 = a, the other groups give f-r-n-c-f-u-r-t. The cipher has no k: "Franckfurt" would supply a letter.
  - bald: C3 group 9, left open in the settlement between 77 and 74; 74 = l gives the word, so it counts either way.
- Holes in every count: rüs[tet] (torn), B[r]usel (one group on the torn edge), the crescent sign (key entry probable only), jubilirer (three groups would have to change: 17->14, 77->74, 82->83; with three corrections in one word the rule's condition that the other groups are read from the key does not hold).
- The test protocol said C1 (the address, a crib on the leaf) would be reported separately; RESULT.txt does not. Measured afterwards, not registered (`verification/check_parts.py`, same lexicon and 1,000 shuffled keys): C3-C4 alone 0.595 against a shuffled maximum of 0.415; C1-C2 alone 0.516 against 0.421; T1-T2 alone (10 letters) does not separate from the shuffled keys.

## Transcription doubts
- C1 g12 (in "Brier") - read: 92, alternative 42; checked: image, decode, transcription; L1 92, L2 4?2; round loop with a long tail, settled 9 before decoding; 42 = e would give the clear address's "Brier"; in the independent check both readers saw 9 (the same form as the 92 = f of Francfurt and angreiffen), so it counts under the one-digit rule
- C3 g6 (in "werden") - read: 95, alternative 45; checked: image, decode, transcription; L1 95, L2 4?5; settled 9; 45 = n would give "werden"; in the independent check one reader saw a pointed, filled top that could be either, the other a moderate 9; counts under the one-digit rule either way
- C3 g9 (in "bald") - read: open, 77 or 74; checked: image, decode, transcription; L1 77?, L2 74; left as a hole in the frozen decode; 74 = l gives "bald"
- C3 g22 (in "bey") - read: 42; checked: image, decode, transcription; L1 92, L2 4?2; blob with a bar, settled 4
- C1 g16, g22, g23 (in "jubilirer") - read: 17, 77, 82; checked: image, decode, transcription; L1 gave 14, 74, 83 as alternatives, L2 read 17, 77, 8?2?; 14, 74, 83 would give "jubilirer"; in the independent check of 12 Dec 2026 both readers saw a plain 17, read g22 as 74 (moderate; a bar running right past the stem) and g23 as 82 or 83 on the torn edge
- C1 '#'-like mark between i and e of "Daniel" - read: left out (possibly a struck group); checked: image, decode, transcription; pale, both readers saw it
- C1 g3, g4 (31, 65) - read: 31, 65; checked: image, decode, transcription; heavy ink over something earlier that cannot be read
- C3 last group, T1 last two items - read: holes; checked: image, decode, transcription; on the torn edge and the folded flap

## Remaining gaps
- End of T1 (after 27): one digit at the fold and "83?" on the folded flap - blocker: illegible
- Last group of C3 (in "Br?ssel") - blocker: illegible
- The crescent sign's key entry ("die her Staden?" / "der her S...z?") - blocker: illegible
- "jubilirer": groups 17, 77, 82 of C1 against 14, 74, 83 - blocker: workable (a person's look at the original or a sharper image)

## Escalation
- [x] siblings: Nr. 1219 images 0028-0032 looked at as thumbnails (0029 another name list, 0031 a key headed "Ciffer ..."); no other text in this key seen there; the rest of Nr. 1219 not paged
- [x] clear-pages: the clear address above C1 and the gloss "D a a i e l" used as the crib they are
- [x] known-keys: the key is on the same sheet
- [x] print: no edition found; HCPortal lists the sheet as not solved
- [ ] key-rebuild: not done (the period key is on the sheet; only the 71 under both b and c is unclear)
- [ ] retry: a sharper image or a person's reading of the doubtful 4/7/9 groups

## Credits
- The chancery of Hesse-Kassel under Landgrave Moritz: the key and the worked example (writer not identified); a contemporary or later hand wrote the partial gloss "D a a i e l".
- Hessisches Staatsarchiv Marburg (Arcinsys digital copies) and the Historic Ciphers Portal (Eugen Antal and Pavol Zajac's HCPortal; record 519 by Eugen Antal) for the images and the record.
- Andrew Beling (ajbeling), with AI agents (Claude Opus 5.5; two blind helper readers): transcription, frozen test and reading, 12 Dec 2026.
