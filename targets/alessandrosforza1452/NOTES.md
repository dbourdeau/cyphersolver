# alessandrosforza1452: Alessandro Sforza's cipher postscript signed "Idem A. Sfortia" (Milan State Archives, Carteggio Visconteo-Sforzesco cart. 1597 no. 140; DECODE R5447), read with his key of 1 August 1452 in Cremona, ms. Albertoni 97

Status: read with the key of 1 Aug 1452, written up 14 Dec 2026 (reading_review B from the maintainers' PR review). Printed Sforza correspondence of 1452-53 has not been checked for a contemporary decipherment.

**Result first.**
- **Registered test.** The frozen test passed in both blind arms. Character-trigram score of the decode: reader F -2.487, reader G -2.499; none of 1,000 shuffled keys reached either (z 3.4 and 3.3). The pass mark, written and time-stamped by DigiCert at 07:41:45 GMT on 14 Dec 2026 before decoding, was p <= 0.05 in both arms and p <= 0.01 in at least one.
- **Reading.** 213 words: 211 are the key's output (99.1%), 1 carries a marked emendation, 1 stretch is unread; `docs/_replay.py`: reproduces. Fourteen of the 211 rest on two value choices made after the test (below); without them 197 of 213 (92.5%). `docs/_validate.py`: pass (random keys z 8.1; a key refitted to shuffled text stays far below).
- **Content.** Alessandro asks for money to bring his negotiations to an end, or he will lose his credit; the enemy is "in su gli ochi", holding a strong mountain position, foraging and supplied by land and water without escort and waiting to grow stronger; his own side can neither flee without disgrace nor stand without great danger; "Signore, pensate et conmandate quello havemo a fare, et presto presto."

## The documents
- **Letter:** Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 no. 140 (DECODE record 5447, image 30479, 1678 x 1422 px). Clear "Post data", 21 lines of cipher, clear "data ut in l(itte)ris hora 18", signed "Idem A. Sfortia". No address, date or decipherment on the leaf. In the repository it was listed in sign family E1 of cart. 1597 (`targets/sforza1597/`), which a ciphertext-only attempt (Prabal Gupta, PR 494) did not read; it is one of six records (R5437, R5443, R5444, R5445, R5447, R5467) in catalogue entry 2403, which the maintainers will split because R5447 has its own key.
- **Key:** Biblioteca Statale di Cremona, ms. Albertoni 97 (the Milanese chancery's key register, 1444-1466), DECODE record 2853, PDF page 55, right half (foliated 42): "MccccLij die primo augusti prope Quinzanum / Zifra novissima cum Illustri domino Alexandro Sfortia". Homophonic alphabet (two or three signs a letter), 10 word signs (qua, que, qui, che, nuy, la Signoria vostra, per, non, come, la Excellentia sua), 6 nulls, 59 vowel-consonant syllables (ab-au, eb-ex, ib-ix, ob-ox) and 34 names (King Ferdinand, Count Jacopo, Count of Urbino, Duke of Lorraine, ... Pope, Emperor, Charles, Dukes of Asti, Genoa and Savoy, Kings of France, René and Aragon, the Marquises of Mantua, Ferrara and Montferrat, Florentines, Venetians, Genoese, Sigismondo Pandolfo, Malatesta, the lords of Forlì, Faenza and Imola, horse, foot, treaty, accord, peace, league, kingdom of Naples). A second key with him, 26 Oct 1460 (PDF p. 127 right), was not tried.
- **Who read them before.** Nobody found: DECODE gives the letter no names, date or decipherment, and the key volume no names; the repository's family E1 attempt found no key; no pairing with Albertoni 97 in the repository, its pull requests or issues (14 Dec 2026).

## How it was done, in order (14 Dec 2026, UTC)
1. **Sweep.** 89 unread Milan cipher records of cart. 1597-1598 (DECODE images through Andrew Beling's reader session) were viewed for signatures and headings. R5447 is the one signed by Alessandro Sforza. Of the two Albertoni keys with him, the 1452 key was chosen before decoding because its rows hold the letter's most distinctive signs (pz, v with dot, pi with ring, t with bar, the lying 8, ll, ff).
2. **Key labels** (builder; `verification/freeze/VALUES.tsv`). Doubtful: the last three alphabet columns (read et, con, rum). The syllable ox and the name Bononienses fell outside the readers' crops.
3. **Two blind readers** (`verification/blind_F/`, `verification/blind_G/`; separate AI agents, Claude Opus 5.5, high effort), each with label-free crops of the key's signs and the letter's 21 lines, naming key and letter signs with one catalogue. Neither saw values or the other's work.
4. **07:41:45 GMT: plan frozen and stamped** (`verification/freeze/`: `PROTOCOL.md`, `MANIFEST.sha256`, DigiCert `FREEZE_digicert.tsr`, verified with the token's certificates). Calibration before the freeze: plants of 330 letters, clean z 4.4; 15% damage p 0/200 in both arms; 30% damage p 1/200 and 17/200. `it_lexicon_top30000.tsv` is not committed: `make_lexicon.py` rebuilds it from `lang/lexicons/it.json.gz` with the recorded hash.
5. **Run once** (`RESULT.txt`, `DECODES.txt`): pass in both arms.
6. **Settlement after the test** (`verification/settlement/align.py`, `align_FG.txt`): 32 difference blocks between the two decodes, settled on the key image and by sense, base reader F (`transcription_r5447.txt`). Reader G was followed for commoditade, scorta, staessemo, la, a le, mille, inimici, se senteriano; reader F for the rest. Two value choices were made that neither reader had:
   - the double long f with hooked head, which both readers matched to the alphabet's r (A1.16), is entered as the word sign per (B07): it stands where per is needed in all eleven places (assai per mano, perche, perdiro, per altre, per essere, per terra, per aqua, per respecto, perderessemo, pero che, and L06);
   - three small round o-signs, which both readers matched to the alphabet's x (A1.20), are entered as a (dinari, a fine, a le mano).
7. **Reading** (`reading_r5447.md`), translation (`translation_en.md`), replay (`replay.py`; reproduces), validation (`validation.tsv`).

## What the letter says (read vs inferred)
- Read: the whole text in `reading_r5447.md`, apart from "con l[...]" in line 9.
- Inferred: the writer is Alessandro Sforza (signature "Idem A. Sfortia", key heading); the recipient addressed as "Signore" and "Vostra Signoria" is presumably his brother Francesco Sforza; "la Excellentia Sua" (the key's word sign) is then a third person, whose "rocca" is at stake. The date lies after 1 Aug 1452 (the key) and within the war with Venice of 1452-54 is likely, but place and date are not named.

## Transcription doubts
- one sign between p and ratiche (L01) - read: left out; checked: image (both blind readers' crops), decode, transcription (F a new shape, G `ooo` = u, so the two disagree); the word reads "pratiche" without it, so it is dropped and not counted as read
- per (L06 "presta, per sera bona") - read: per as decoded; checked: image (blind readers' crops), decode, transcription (both readers); the per may be a slip for pero, kept as decoded and not emended
- l che roi / l il che roi (L09, "con l[...]") - read: unread; checked: image (blind readers' crops), decode, transcription (F "l che roi", G "l il che roi"); no word forms, so the stretch stays `[...]`
- extra a and "del la" (L15, "a la roca a del la Excellentia") - read: as decoded; checked: image (blind readers' crops), decode, transcription (both readers); kept as the scribe's spelling, not emended
- the last three alphabet columns of the key (et, con, rum) - read: values uncertain; checked: image (key crop), decode; none of these three signs occurs in the letter as settled
- the double long f with hooked head and the three small round o-signs - read: per (B07) and a, not r (A1.16) and x (A1.20) as both blind readers matched them; checked: image (key crop, in the settlement), decode (sense at all eleven and three places), transcription (both readers); chosen after the frozen test, so 14 words rest on them; a better image of the key page would settle them
- every sign (whole letter and key) - read: as transcribed; checked: image (the two blind readers, independent of each other and of the settlement), decode, transcription; the settlement and key labels are one reader's (the building agent, Claude Opus 5.5) and no person compared them with the DECODE images (letter 1678 x 1422 px, key opening 1754 x 1197 px; DECODE records need a free account and no image is kept in this folder)

## Rules of the key, as used
- One token per sign, compound syllable signs as one token; token to value by `key_albertoni97_alessandro1452.tsv` (position, reader F's token, value, shape); the first position holding a token wins; nulls read as nothing; spans the scribe struck through are dropped; clear text kept apart.

## Remaining gaps
- L09 "l[...]": a short stretch not understood - blocker: workable
- two value choices made after the test (per; a), consistent at every occurrence - blocker: workable (a better image of the key page)
- date, place and covering letter not identified - blocker: workable
- printed Sforza correspondence of 1452-53 not checked - blocker: needs-physical-access

## Escalation
- [x] siblings: the 89 unread Milan cipher records of cart. 1597-1598 were swept for signatures; R5447 is the only one signed by Alessandro Sforza
- [n/a] clear-pages: the leaf carries no decipherment, only the clear "Post data" and "data ut in litteris hora 18"
- [x] known-keys: the key of 1 Aug 1452 in Albertoni 97 found and applied (frozen test passed); the key of 26 Oct 1460 with him was not compared
- [ ] print: printed Sforza correspondence of 1452-53 not checked
- [n/a] key-rebuild: the key was read from the manuscript, not rebuilt; two sign values were fixed by sense after the test and are listed above
- [n/a] retry: one stretch of line 9 is unread and no further key material exists to retry it
