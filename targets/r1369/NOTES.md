# r1369: a Latin letter on French and German cavalry and the Rhine, HHStA Chiffrenschlüssel Kt. 14 f. 100 (DECODE R1369), decoded with the key on f. 98 (DECODE R1368)

Status: in progress. **Decoded, not read** (class "not read"; method: read after matching with key from external sources).

**Result first.**
- **Registered test.** The frozen test passed: Latin coverage 0.421, against a maximum of 0.139 for 1,000 shuffled keys. The pass mark was 0.40, and the test was written and time-stamped before the decode.
- **Strict share.** Only **63 of 135 cipher words (46.7%) read**, counting strictly after two transcriptions settled on the image. Another 10 decode completely, but in non-classical forms (d for t, e for i or ae), possibly due to spelling or sign errors.
- **Status.** The README's "read in part, open avenues" tier needs 80%, and the remaining gaps are workable. So the letter is classified as *decoded, not read*: passage B and parts of passage A build sentences, but too many holes remain.

## The documents

The [key, R1368](https://de-crypt.org/decrypt-web/RecordsView/1368) and [letter, R1369](https://de-crypt.org/decrypt-web/RecordsView/1369) were examined through authenticated DECODE access. Their image numbers are I6489–6490 and I6491 respectively. The images remain outside this dossier. The metadata assigns 1600–1799 and reports no inline cleartext. The readers transcribed interspersed Latin phrases, which they show separately from the decoded text. The earlier date proposed from the names is uncertain.

- **Letter:** Österreichisches Staatsarchiv, Haus-, Hof- und Staatsarchiv (HHStA), Staatskanzlei Interiora, Chiffrenschlüssel, Kt. 14, Fasc. 20, f. 100.
  - DECODE record 1369 (de-crypt.org/decrypt-web/RecordsView/1369), "Non-decrypted", undated.
  - One page in two passages marked A (10 lines) and B (13 lines), with clear Latin phrases mixed into the cipher.
  - No address, signature or date is on the page. DECODE did not photograph the reverse.
- **Key:** the same Karton, f. 98, DECODE record 1368.
  - A homophonic table for the 20 letters A-X: each letter has a number 1-19 and one to four small letters or graphic signs.
  - Under the table, Latin notes give the nulls and a doubling mark.
  - The back is endorsed "Ziffra missa e Spira" (cipher sent from Speyer).

## What the readable parts say
English in `R1369_en.md`, Latin in `reading_R1369.md`. Every point below rests partly on holes or inference, as marked.
- A duke written "Ma?neus" is said to be the object of some rivalry.
  - Inferred: "Ma?neus" is the Duke of Mayenne. The name has an unread sign (□).
  - "aemulationis" is itself a hole: a letter is missing.
- The duke "Mercur?" wanted someone to come with his legion. That man promised liberally but did not move from his place, and said that nothing had been ordered him by his lord.
  - Inferred: "Mercur?" is the Duke of Mercœur; the name has an unread sign (ϕ).
  - "did not move", "answered" and "ordered" are holes.
- Passage B: "burdened with heavy debt" (read), a possible sale for an uncertain amount, inferred from damaged words.
  - "sold", "county", "hundred" and "crowns" are all holes: the signs decode to uendcdet, comitatm, hentum and horonatrum.
  - "a certain" (quendam) and "thousand" (milibus) read.
- "if the German horse move, he at once opposes them with … of French horse": "move" and "at once" are holes.
- "They now think themselves far superior, and in their own opinion roam beyond and this side of the Rhine, ready to join battle wherever the occasion offers."
  - Read, except "Rhine" and "ready" (holes) and "think" (the writer's spelling arbetrantur).
- **The date is inferred, not read.** Mayenne and Mercœur, French against German horse and the Rhine point to the Wars of Religion in the 1580s, probably the German reiter invasion of France in 1587.
- The key's endorsement suggests a correspondent at Speyer. Neither writer nor recipient is named.

## How it was done, in order (times UTC, 11 Dec 2026; local log times, the RFC 3161 stamp the only external proof)
1. **22:06-22:33. The key was read twice.**
   - Reader A, the building agent: `verification/keyA/key_A.tsv`.
   - Reader B, a blind AI helper: `verification/blind_helper/key_B.tsv`. He proved he loaded the images by reading the endorsement and the folio number 100.
   - They agreed on every cell but two, settled on a crop as α and 8|. The settled key is `key_R1368.tsv`.
2. **22:07-22:33. Reader B transcribed the letter blind** (`verification/blind_helper/letter_R1369_B.txt`). The builder compared it with the image on two lines only.
3. **22:38:04 GMT. The test was frozen and stamped by DigiCert** (`verification/test/frozen/`).
   - Metric: Latin word coverage with lexicon words of 4+ letters in a best segmentation (the repository's `lang/lexicons/la.json.gz`), against 1,000 shuffled keys.
   - Pass mark: 0.40, and above all shuffled keys. Calibration: shuffled keys reach 0.139 at most; a planted Latin control scores 0.809.
   - **Registered result: 0.421, a pass** (`verification/test/result/`). The registered secondary arm, which reads the 7-like null as o, scored 0.399.
4. **After the test: two sign names settled on crops** (the small r-like sign is the key's V sign r, the long-tailed x the key's Q sign x). Coverage 0.482 (`verification/test/v2/`).
5. **22:44-22:56. Reader B's blind second look.** He looked again at about 140 positions the builder listed. They were chosen from words that did not read and from 2/Ꝛ and h/b signs, a selection that is a bias. 15 changes were applied. Coverage 0.503 (`verification/test/v3/`).
6. **About 23:15-23:35. A full transcription by the builder** (`verification/round2/letter_R1369_A2.txt`).
   - Made sign by sign from 2x crops of every line. It is **not blind**: the builder had seen reader B's files and the decodes.
   - Compared token by token with reader B's reading plus second look: 783 of 807 cipher tokens equal, 22 difference blocks (`diff_A2_B.tsv`).
   - Every difference was settled by shape on enlarged crops, before decoding (`verification/round2/SETTLEMENT.md`).
   - The x-like signs were classed by comparison with the key's glyphs. A further check of every 6-like sign against the key's C sign b (tall, straight back) and H sign 6 (curved top) changed nothing.
7. **The settled transcription was decoded once with the frozen key:** coverage 0.519, against a shuffled maximum of 0.162 (`verification/round2/RESULT_r2.txt`). This is a transcription improvement, not a new test; the stamped test of step 3 stands.
   - Strict share: 60 of 135 at step 5, 63 of 135 now.
   - Words gained: alienum, quendam, pervagantur. Word lost: vendidit, whose second sign was settled on the image as b (c).

The key is applied unchanged. Applying the volume's own key unchanged is not a held-out test: a pass says that this key fits this letter.

## Rules of the key, as used
- **Nulls:** ∩, ++ and ∞, plus the 7-like hooked sign (token ⊣), and any sign with two dots or a small circle above.
- **Doubled letters:** a sign with an apex stroke above stands for its letter doubled (suffix ~).
- **Not in the key:** □, ϕ and ·50·. These print '?'.

## Counting
- Cipher words only (`words_R1369.tsv`): R read, S decoded completely but only in a non-classical spelling (counted unread), H hole.
- **R 63, S 10, H 62, of 135.** Passage A: 26 R, 5 S, 28 H. Passage B: 37 R, 5 S, 34 H.
- Strict share: 63/135 = 0.467 (73/135 = 0.541 with the S words). Clear Latin words are not counted.

## Remaining gaps
- Signs □ (2), ϕ (6) and ·50· (1) are not in key R1368 - blocker: no-key-material. Observed, not applied (it was seen from the decode): ϕ read as u would make quia, cogatur and que read.
- 62 hole words. Both readers agree on most of their signs, but the signs do not give a word: hentum for centum, horonatrum for coronatorum, bfrader, percaineum and others. These are probably the writer's slips, or unrecognised words and names - blocker: workable (assumed-slip readings and a Latinist's reading; a corrected word still counts as a hole).
- 10 words in non-classical spelling - blocker: workable (whether d/t and e/i are the writer's spelling or slips).
- Two settlements stay doubtful: A1 sign 38 (b or h) and A9 sign 12 (a stroke above v, left out) - blocker: workable.
- Writer, recipient and date are not on the page, and the reverse of f. 100 was not photographed - blocker: needs-physical-access.

## Escalation
- [x] siblings: the letters of the same Karton on DECODE were opened. Kt. 14 ff. 174-212 (R1407-R1473) are other correspondences (Poland and Lithuania, 1574-75), already worked in this repository; R1325 (f. 3) is a French despatch of 1764. Keys R1366-R1373 next to f. 100 were opened; R1368 fits.
- [x] clear-pages: the clear Latin phrases on the page are used in the reading; no clear copy or decipherment was seen.
- [x] known-keys: key R1368 fits (frozen test passed).
- [ ] print: not done beyond a web search; Speyer and Imperial Chamber Court correspondence of the 1580s in print were not searched.
- [ ] key-rebuild: not needed (key on file); the three signs not in the key are open.
- [ ] retry: hole words not yet retried with assumed slips.

## Transcription doubts
- Every difference between the two readers and how it was settled: `verification/round2/SETTLEMENT.md` (22 blocks; A1 38 and A9 12 stay doubtful).
- Reader B's own list of doubtful signs: `verification/blind_helper/NOTES.md`, section 6; his second look: section 7 and `second_look.tsv`.
- The builder's round-2 reading was not blind: he had seen B's transcription and the decodes. The settlements record the shape seen at each place.

## Who read it before
- DECODE lists the letter as "Non-decrypted", with no transcription.
- Neither record number is cited in this repository's targets, pull requests or issues: we searched for 1368, 1369 and Kt. 14 f. 100.
- Catalogue 506 covers a different run, ff. 174–212. This is f. 100.
- The repository targets on the same dukes (mercoeur1586, mercoeur1587, mayenne1586c2) are other documents.
- We found no edition.

## Credit
- Images: DECODE (records 1368 and 1369), from the Austrian State Archives. The photographs are not included.
- The key table and letter are our transcriptions from DECODE records R1368 and R1369 respectively. Neither photograph is included. Record-specific publication clearance for these transcriptions is unconfirmed.
- Readers: AI agents of Andrew Beling's project (model Claude Opus 5.5), 11 Dec 2026, one of them blind. No person has checked the transcription, the key or the reading.
