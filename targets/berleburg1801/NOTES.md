# berleburg1801 — Baron de Reube, Paris, to the Princess of Sayn-Wittgenstein-Berleburg, April-June 1801 (catalogue 2436, system A)

Status: in progress (15 Dec 2026): system A decoded, not read; letter key recovered and independently reproduced, NOT validated (held-out margin 0.2545 < 0.30); view 009 deciphered at the time (existing). Next step: find the source of the word-code triplets, or a glossed letter of Reube using them.

Contributed by Brice Dudout (GitHub @bdudout), 15 Dec 2026; the work was done by AI agents run by him (Claude Opus 5.5), with an independent blind re-reading by a second model (Claude Fable 5.2). Earlier notes: issue #367 (9 Nov and 15 Dec 2026).

## Documents
- Landesarchiv NRW / Vereinigte Westfälische Adelsarchive, Fürstlich Sayn-Wittgenstein-Berleburgsches Archiv, Ber.A - M 20, "Pariser Korrespondenz, mehrteils in Chiffren", 234 views, digitised by the LWL (links in catalogue 2436). Writer: le Baron de Reube, Paris; recipient: "Madame", the Princess regent of Sayn-Wittgenstein-Berleburg, from Sept. 1802 "Monseigneur". Reports of 1801-1803/04 on the indemnities of the German princes (Lunéville, Reichsdeputation).
- **System A** (this folder), views 006-009 only:
  - letter of 16 April 1801, views 006 right, 007 left and right, 008 left: French letter with cipher passages in German; clear dateline "à Paris ce 16 avril 1801", signed le Baron de Reube;
  - letter of 2 June [1801], view 009 (view 010 is its verso, signed Reube): German letter whose cipher lines have German clear lines written between them at the time.
- **System B** (not in this folder): four-digit code, May 1802 to 1803/04 (views 002 right, 067-234), about 9,000 groups, interlinear decipherments of the time on several letters; see issue #367.
- No image is included: the LWL images are free online, but the METS file states no licence.

## System
- Letters: 19 three-digit numbers in alphabetical order: 110-115 = a-f, 180 g, 181 h, 190 i/j, 192 l, 193 m, 196 n, 198 o, 200 p, 214 r, 216 s, 300 t, 312 u/v/w, 320 z; ü is written ui, ä ae, k c, ß sz. No value seen for k, q, x, y. Commas join the numbers of a word, a dot ends it (on 009 a dot follows every number).
- Words: triplets of small numbers a,b,c (a 1-158, b 2-20, c 1-9; 57 of 60 runs of small numbers are multiples of 3), probably page, line and word of a book or table; about 45 distinct groups. Seven times a triplet is followed by letters with no dot (‹25,3,2›handlung, ‹11,3,2›en ...): stem from the code, ending in letters.
- Two bare numbers, 81 and 91, stand before "caralin" (Carolin, a gold coin): amounts?

## Method and tests
1. Protocol written and hashed before any transcription (measurement/PROTOCOLE.md, French), amendment after the inventory (AVENANT-1.md). Rule for the held-out portion H, applied mechanically: the cipher passages from the end of the file backwards, view 009 excluded, until H holds at least 25% of the groups: H = 008 + 007 right (110 letters), transcribed and frozen before any attack (H-CHIFFRE.txt). Attack portion T = 006 + 007 left + 009 (T-CHIFFRE.txt).
2. Attack on T: annealing with a French model gave nothing; with a German model German came at once. The 19 values follow the alphabet. The clear German lines of 009 were then seen to be its decipherment of the time.
3. Key frozen (KEY.json with decode.py, measure.py, parse.py), then **one measurement on H: FAIL**. Route B (share of the decoded letters covered by a German and French lexicon, plus the clear words of the file transcribed before the freeze), 200 permuted-key controls (seed 1801): 0.9636 against a best control of 0.7091, margin **0.2545 < 0.30** (bar: 0.85 and best control + 0.30). Words, not decisive: 0.84. The lexicon route is permissive on 110 letters (short German words cover up to 71% of a permuted decode). H is burned, and system A has no other passage in the file: no fresh portion is left.
4. Independent blind re-reading (14-15 Dec 2026): a second model (Claude Fable 5.2, by API) was given the images of 006-009 only, with no key, no reading and no hint of ours. It transcribed the passages, then searched all 657,800 alphabetically ordered keys on 006-008 alone with a bigram score: our key came first (-5.344 per symbol; best of 20 shuffled controls -6.173). Applied to 009, it gives 97 letters that follow the interlinear except one e. Its own caveats: one by-eye transcription; it had read the 009 interlinear before the search; its bigram corpus was a small German text it wrote itself (to be rerun with a third-party corpus). This is a cross-check, not a validation; the status stays "not validated".
5. Reading (reading.md), merged from both readers: 006-008 = 105 cipher words, 36 sure, 14 probable (13,4,3 = zu x8, 4,13,4 = ich x4, Carolin x2), 3 restored, 52 unresolved. Recount: `python3 scripts/count_reading.py reading.md`. Decode: `python3 scripts/decode_a.py ciphertext.txt key.tsv > decryption.txt`.

Reproducing the measurement: `measurement/scripts/measure.py` is kept byte-identical to the frozen file; it reads the repository lexicons `lang/lexicons/de.json.gz` and `fr.json.gz` through a path of our original layout, and a file CLAIRS.txt (the clear passages of the file transcribed before the freeze, about ten lines) that is not shipped here because it is the letters' clear text. SHA-256 of the frozen files are in measurement/hashes.txt.

## Reading
Readable stretches of 006-008: "eben habe {ich} die ‹…› handlung erhalten", "izt gleich ‹81› {Carolin}", "Auszahlung ‹…› ‹91› {Carolin}", "Zusiche[r]ung hierüber", "alle Personen dieser Unterhandlung", "solche diejenigen sind", "stärksten Einfluss", "zuhoffenden Remuneration", "Erreichung ‹…› End[z]wecks [n]ötig", "anders anrathen", "Opfer {zu} bringen", "eine Anweisung auf ‹…›". The subject is Reube's negotiation for the indemnity of the house and the payments to persons of influence it requires. No sentence is free of holes, so the text state is "decoded, not read" and no reading_review is given.

View 009, decoded with the same key: "werde ich so viel als möglich Zeit zu gewinnen suchen, indessen bitte ich doch zu eilen, da d[e]r Moment sehr dringend ist" — the interlinear of the time says the same (contemporary_009.txt): existing, and not independent of the key because 009 was in the attack portion.

## Files in French
measurement/ holds the frozen records in French, byte-identical to their recorded SHA-256 (measurement/hashes.txt): PROTOCOLE.md (protocol), AVENANT-1.md (amendment: H and T), H-CHIFFRE.txt and T-CHIFFRE.txt (the two transcriptions; ciphertext.txt is the same numbers in page order with an English header), KEY.json (frozen key), MESURE.json (result: car = share covered, marge = margin, temoins = controls, verdict ÉCHEC = fail), scripts/ (decode.py, parse.py, measure.py).

## Remaining gaps
- Validation of the letter key - blocker: too-short; the only held-out portion (110 letters) failed by 0.05 and is burned; system A appears on views 006-009 only.
- Word code of triplets (about 45 groups) - blocker: no-key-material; the book or table is not in the file; 13,4,3 = zu is probable, 4,13,4 = ich to be checked.
- 81 and 91 - blocker: open-codes; amounts or code numbers.
- Independent human transcription and the doubtful signs below - blocker: workable; the LWL images are online.
- System B (four-digit code, 1802-1804) - blocker: no-key-material; no table; about 155 of about 9,000 groups have an aligned clear text of the time (issue #367).

## Escalation
- [x] siblings: the whole file (234 views) paged; system A only on 006-009; 002 right holds rules and an appended series of system B, not a key for A.
- [x] clear pages: the 009 interlinear of the time used as a check; the French clear words beside some groups noted, not used for the key.
- [ ] known-keys: no search yet of other Berleburg files (Ber.A) or of the Reube correspondence elsewhere for the triplet book.
- [ ] print: no edition of Reube's reports found (two web searches, 9 Nov 2026); a printed source for the Berleburg indemnity negotiation not checked.
- [ ] retry: no fresh portion of system A exists; a validation would need another letter in the same cipher.

## Transcription doubts
- 25,3,2 / 25,3,3 (006-02, before "handlung") - read: 25,3,2; checked: transcription (second reader reads 25,3,3); not settled on the enlarged image.
- 110 / 198 (007 left line 4, first number of "alin": caralin or carolin) - read: 110; checked: transcription (second reader: 110 or 198), decode (the coin is Carolin); unresolved.
- 4,13?,4 / 4,1,3,4 (007 left line 10) - read: 4,13,4 (doubtful); checked: transcription (second reader: 13 or 1,3); unresolved.
- 216 / 196 (007 right line 7, last number of "enduecs") - read: 216; checked: transcription (second reader: 216 or 196), decode (196 would give "Endzweck nötig" with one letter restored instead of two); unresolved.
- 193? (007 right line 4, "rem?uneration") - read: 193 (m); checked: decode (Remuneration), transcription (second reader 193).
- 15? (007 right line 3, first number of a triplet) - read: 15; checked: transcription (second reader 15).
- 193? 198? 190 (009 line 7, "Moment") - read: 193, 198, 190; checked: transcription (second reader 193, 198, 193 or 190), decode and interlinear (Moment needs 193 for the third number); the third number is probably 193.
- French clear words beside the groups (006, 007) - read: assuré, désir de votre altesse, votre altesse, objets de dédommagement, procurer or Prouver, Mémoire, promets or prouvé, Courrier or Connoit, en égard, Certes, Ce qui; checked: transcription (the two readers differ on three words and on whether these are clear words of the sentence or a second hand's glosses); not used for the key.
