# German cipher telegram from Kain (Qaen) to Isfahan, east Persia, about 27 July 1915 (signed Fischer)

Status: read in part. Key recovered from the ciphertext alone (12 Dec 2026). 18 of 27 words are sure, 6 more are
probable, and 3 are unread. Work by AI agents (Claude Opus 5.5). No person has checked the reading. The Russian
authorities partly deciphered this telegram in August 1915 (p. 71 of the file); their decipherment has not been found
and was not used.

## Result
- **Registered misses come first.**
  - A first frozen plan, time-stamped by DigiCert at 04:12:56 GMT on 12 Dec 2026 (`verification/earlier_plan/`), tested a
    two-figure substitution. Its solver failed its planted control: it got 98 of 170 letters right, and its score ranked
    wrong text above the true text. Under that plan's rule the solver was never run on the target.
  - That miss belongs to the tool, not to the message.
- **Second frozen plan** (`verification/PLAN_kain1915_v2.md`, DigiCert 04:47:09 GMT, 12 Dec 2026).
  - **The system.** The figures form a 3 x 9 grid, row figure (1-3) first. The first group, 16193, is left out as an
    indicator. One figure in the run 7 1 1 1 1 7 at figures 49-54 is removed as a probable transmission slip (removing any of the four 1s gives the same cells; the solver chose among the six candidate parses by score, -725.7 against -736.1 and -741.4). The break falls inside ZWISCHAL, the word with letters missing.
  - **The plants.** The tool recovered 12 of 12 planted German messages at 98.8-100%.
  - **The target, run once.** It scored 11.0 standard deviations above the best of 20 shuffles of the same cells (pass
    mark 3). It reads as German: "...ANGEBLICHACHTZIFKOSAKENZWEIKANONENNACHTURBATVORGENUCKTICHZIEHEERKUNDIGUNGENEINHIERALLESINORDNUNG..." (ACHTZIF and VORGENUCKT become ACHTZIG and VORGERUCKT with the page's corrections). Pass marks 2 and 3 of the plan (8 or more German words in sequence; a connected stretch of 40 or more letters) are met, for example by the 42 letters ICHZIEHEERKUNDIGUNGENEINHIERALLESINORDNUNG.
- **What it says.** Someone (two names, garbled) arrived without incident(?) and a telegram(?) was sent. Reportedly eighty(?)
  Cossacks with two guns have advanced(?) to Turbat. The writer is making enquiries; all is in order at Kain. It is signed
  "Fischer, Kain". The whole reading is in `reading.md`.
- **Confirmation in the same NAI file, seen after the reading.** Page 69: telegram from the Foreign Secretary, Simla, to the
  Consul for Sistan and Kain, No. 859 S., 21 Aug 1915: "Who was the person to whom German telegram from Fischer was sent?
  ... with reference to your telegram 178 C. of 13th instant" (178 C. is the covering telegram of these figures, page 67).
  Page 70: both telegrams, with the figures, went to the India Office, London, under the Foreign Secretary's letter No. 36 M
  of 27 Aug 1915. Page 67 sends copies also to the General Staff Branch. Page 62: Simla's telegram 771-S of 4 Aug 1915
  asks the consul to "send if possible the original or a copy of the cypher telegram sent by German called Fischer"
  (referring to his telegram 152 of 28 July).
- **A partial Russian decipherment of 1915, reported in the same file (p. 71), seen after the reading.** The Consul for
  Sistan and Kain, telegram 189-C, 24 Aug 1915 (received 27 Aug), answering 859 S.: the telegram "was addressed to German
  Consulate at Ispahan in the Persian language and not by name to any person. I learn from Samsonoff that the Russian
  authorities have decyphered it partly and that message contained a query as to what action should be taken if
  Cossacks were to attack." The Russian decipherment itself has not been found and was not used. It fits our reading
  only in part: the Cossacks are there, but our reading has no question; the nearest words are "Ich ziehe Erkundigungen
  ein" (I am making enquiries). The opening words, which we cannot read, are names.
- **Outside confirmation, found after the reading (India Office Records, Qatar Digital Library, Open Government Licence).**
  - Consul for Sistan and Kain (Prideaux), telegram P. No. 152 C., dated and received 28 July 1915: "The German
    who sent a cypher message to Ispahan from Kain yesterday signed himself Fischer or a name somewhat similar"
    (IOR/L/PS/10/473, ff. 84r-v: the heading, item 180, on f. 84r; the sentence on f. 84v, image 177:
    https://www.qdl.qa/en/archive/81055/vdc_100071866358.0x0000b2). Our decrypt ends FISCHER KAIN; both readers had read
    FISCHER before this telegram was found. It supports cell 15 = F, and so EINGETROFFEN; because that cell was changed by
    reading after the run, FISCHER and EINGETROFEN are still counted as probable.
  - Vice-Consul H. H. New's report on events at Kain, with the Telegraph Master's statement, enclosed in Prideaux's
    No. 184 C. of 21 Aug 1915 (IOR/L/PS/10/490, ff. 217r-221r, images 438-446, e.g.
    https://www.qdl.qa/en/archive/81055/vdc_100044312165.0x00002b). Two Germans with about 20 sowars sent "a cypher
    telegram to Ispahan" on the third day after their arrival and got no reply. The Russian party that later reached Kain
    "consisted of 80 Cossacks". New sent the Russian officer Samsonoff "a copy of the cypher telegram sent by the Germans
    while at Kain". This fits the reading: "angeblich achtzig Kosaken", sent from Kain to Isfahan.
  - So the message is the one cipher telegram the Germans sent from Kain, to Isfahan (the German consulate there, as the consul's
    telegram 189-C reports, p. 71), about 27 July 1915.
- **The test the key did not see.** The page carries two red-ink corrections on the British copy, and the solver
  ran without them.
  - 83616 -> 82616 turns ACHTZI- + F into ACHTZIG.
  - 26143 -> 26142 turns VORGENUCKT into VORGERUCKT.
  - The plan named this check before the run.
  - The doubtful group 13231 is settled the same way: the typed 3 gives KANONEN, a 2 would give KANOREN, a 1 KANOAEN.

## The document
- **Where it is.** National Archives of India, Foreign and Political Department, Cypher Confidential 1915, File 101/134
  (Abhilekh Patal PR_000004052138, 87 pp.; duplicate record PR_000006079429), page 68 (file folio 66).
- **What the file says about it.** It is headed "figures of a German cypher message sent from Kain telegraph office". It
  was enclosed with the telegram of HBM Consul Sistan, 178-C of 13 Aug 1915 (page 67).
- **The copy.** It is a typed copy made by the British. The original message is not in the file.
- **Upstream lead.** Lead 2470 lists the file by title only. It comes from the maintainers' Abhilekh Patal sweep of
  11 Nov 2026 (PR #395) and is marked "not viewed".
- **Context.** A German party with Bakhtiari sowars held Kain in late July 1915 and fled toward Tun when Cossacks arrived
  (IOR/L/PS/10/490, above). The British telegrams call them the first German party on the way to Afghanistan
  (IOR/L/PS/10/473); the Niedermayer-Hentig expedition crossed into Afghanistan in August 1915. Turbat is probably
  Turbat-i Haidari (the British papers name Cossacks coming from Turbat). Fischer himself is not otherwise identified.

## Transcription
- **How it was made.** `transcription.txt` was transcribed twice, by reader A and by blind reader B (both AI agents),
  across all nine telegrams of the file. The two readings agreed on 371 of 384 groups, and the 13 differences were
  settled on 4x enlargements. On this page the readers agreed on every group.
- **The images.** Page renders came from the Abhilekh Patal viewer. The images are not in this folder.

## Transcription doubts
- 13231 (row 5, column 6; the fourth figure is a 3 struck in the same place as another figure, read as 2, 1 or 8 by different readers) - read: 3; checked: image, decode, transcription; reader B read it the same; the typed 3 gives KANONEN, a 2 would give KANOREN, a 1 KANOAEN
- 83616 (row 4, column 8; red-ink 2 over the second figure) - read: 83616 typed, 82616 corrected; checked: image, decode, transcription; the typed figure was used for the key, the correction is used in the reading and gives ACHTZIG
- 26143 (row 6, column 5; red-ink 2 over the last figure) - read: 26143 typed, 26142 corrected; checked: image, decode, transcription; the typed figure was used for the key, the correction gives VORGERUCKT
- 11112 (row 5, column 8; typed 1112 with a small 1 in front, raised half a line, apparently typed in the same face) - read: 11112; checked: image, decode, transcription; the frozen run used this added 1 (unlike the red-ink corrections); without it the row-first parity breaks there; with it KANONEN NACH reads

## System (as measured)
- 340 figures in 68 groups. At alternate positions only 1, 2 or 3 occur. The parity breaks once, inside the run 7 1 1 1 1 7 at figures 49-54.
- Read as row-column pairs: 167 cells, 23 of the 27 cells used, index of coincidence 0.068. The result is a simple
  substitution of letters by the cells of a 3 x 9 grid (26 letters and one spare cell).
- The key in `key.tsv` has 18 cells grade C and 5 cells grade M (15, 18, 23, 29, 36).
- Rows 1 and 3 seem to run alphabetically (A C D E F K L M / N O . S T . . Z), with R U V W B G H I J in row 2. That
  pattern is an inference from the key, not a key sheet. It is what made cells 15 = F and 18 = M likely.

## Method
1. **Structure study** before any decoding: digit counts by position and parity, and the parity break.
2. **Language model.** Letter 4-grams from 6.3 million letters of German Project Gutenberg prose; the book numbers are in
   `verification/README.md`. One book was held out for plants.
3. **Solver** (`verification/code/`): hill climbing over swaps with random restarts and perturbation, over every
   zero-violation parse.
4. **Plants and nulls** as in the plan. **The target was run once** (`verification/results/`).
5. **Reading by two AI readers.** Reader B was blind: it saw the cells, the key and the two corrections, but no image and
   no other file. Both readers agree on every word; they differed on one status (reader B counted ACHTZIG as sure).
6. **Key changed after the run, by reading.**
   - Cell 15 changed from M to F (EINGETROFEN, FISCHER; the solver's M gave EINGETROMEN, MISCHER and DJEMAL-). Later
     confirmed from outside by the telegram of 28 July 1915 naming the sender Fischer.
   - Cell 18 changed from P to M (TELEGRAM).
   - Cell 36 is set to unknown, because its only occurrence is the typed figure that the red ink corrects.
   - These changes are not covered by the frozen test. `decode.py` prints the reading with the frozen key and with the
     reading key, each with and without the corrections.

## Checks with and without
- **Frozen solver key, typed figures.** "...ANGEBLICHACHTZIFKOSAKENZWEIKANONENNACHTURBATVORGENUCKTICHZIEHE
  ERKUNDIGUNGENEINHIERALLESINORDNUNGMISCHERKAIN": all 18 sure words already read; EINGETROFEN, FISCHER, TELEGRAM, ACHTZIG and VORGERUCKT do not; ZWISCHAL is the same in every version.
- **Frozen key with the corrections.** ACHTZIG and VORGERUCKT read.
- **Reading key with the corrections.** EINGETROFFEN, TELEGRAMM and FISCHER read as well (`reading.md`).
- **Statistical validation.** `docs/_validate.py` on `validation.tsv`; the result is in `profile.json` `outcome.validation`.
- **Cold check.** A third AI agent of ours (Claude Opus 5.5, 12 Dec 2026), which had not built the package, transcribed
  the page blind (with a blind helper; both agree with `transcription.txt` on all 68 groups), recovered the key again
  with its own hill-climbing solver and 4-gram model from its own transcription, and reached the same 23 cells as the
  frozen solver, including M, P and F at cells 15, 18 and 36. Its own null (8 shuffles of the cells) and plants (6 of 8
  recovered at 97.6-100%, 2 search failures) agree with the frozen test. It reran the frozen scripts twice with
  byte-identical results.

## Prior work and credits
- **Before us.** The British copied the figures at the time: the Kain telegraph office, Vice-Consul New, Consul Prideaux
  (telegram 178-C, 13 Aug 1915), and the copyist whose red-ink corrections are on the page. The British knew the sender's
  name (Fischer) and destination (Isfahan) from the telegraph office. Vice-Consul New gave a copy to the Russian officer
  Samsonoff, and the Russian authorities deciphered it partly in August 1915 (NAI file p. 71, telegram 189-C); only its
  gist is reported ("a query as to what action should be taken if Cossacks were to attack"), and their decipherment has
  not been found. No decipherment is in the NAI file or in the India Office pages read; our key was recovered without
  the Russian work. Whether Room 40, Room 47 or the Indian intelligence branch read this message is not known. Kelly (Cryptologia 37:1, 2013, "Room 47") describes British
  success against German codes and ciphers in Persia; his article was not read in full.
- **Elsewhere.** Nothing on DECODE or upstream, as far as checked on 12 Dec 2026: catalogue.json, leads.json, PRs and
  issues searched for Kain, Isfahan, Persia and the PR number.
- **Credit.** To the National Archives of India for the file (PR_000004052138). Lead 2470 comes from the maintainers' own
  sweep, so no outside finder credit is proposed.

## Remaining gaps
- **Opening words EDE and HAHHAH** (cells 1-3 and 7-12). Blocker: needs-physical-access. The cells are well fixed, but
  the letters are garbled in this copy. Other copies may give the true figures: the India Office copy sent under the
  Foreign Secretary's letter No. 36 M of 27 Aug 1915, the General Staff Branch copy (cf. TNA HW 3/183), and the copy
  Vice-Consul New gave the Russian officer Samsonoff.
- **ZWISCHAL for Zwischenfall** (cells 17-24), with three letters and an L missing. Blocker: needs-physical-access, for
  the same reason.
- **DJEFALSADEH** (cells 50-60), a name ending -zade. Blocker: too-short. Cells 15 and 29 occur three times and once.
  "Djemalsadeh" would need cell 15 = M at this one place.
- **Probable words EINGETROFEN and FISCHER.** Blocker: too-short. Cell 15 (three occurrences) was set to F by reading
  after the run; FISCHER is named by the British telegrams of 28 July, 4 Aug and 21 Aug 1915, which counts as probable,
  and EINGETROF[F]EN has a supplied letter.
- **The partial Russian decipherment of August 1915.** Blocker: needs-physical-access. Known only from its gist (p. 71);
  the query it reports is not in our reading. The Russian papers (Samsonoff's party, Khorasan, 1915) were not searched.
- **Probable word TELEGRAM.** Blocker: too-short. Cell 18 occurs once; a second message in the same grid would settle it.
- **Probable words ACHTZIG and VORGERUCKT.** Blocker: needs-physical-access. They rest on the copyist's corrections, and
  the source he corrected from is not in the file.
- **The indicator 16193.** Blocker: needs-physical-access. Not explained in the papers seen.

## Escalation
- [x] siblings: all nine telegrams of File 101/134 and of Cypher Confidential 1916 File 72/81 (PR_000004051912, lead 2470's other file) transcribed; the eight others are in German Foreign Office codes (indicators 92705 and 1303 seen), not in this grid
- [x] clear-pages: pages 62-74 viewed in the whole-file PDF (12 Dec 2026): p. 62 (771-S, 4 Aug) asks for the cypher telegram "sent by German called Fischer"; the covering telegram 178 C. (p. 67) gives no clear text ("Here comes the figures of German Cypher"); p. 69 asks who received the telegram from Fischer; p. 70 sends the papers to the India Office; p. 71 (189-C, 24 Aug) reports that the Russian authorities deciphered it partly, with only the gist; no decipherment in the file
- [x] known-keys: no German field grid key of 1915 found in print or upstream; the code lists of Mendelsohn 1937 do not apply to a grid
- [x] print: India Office Records L/PS/10/473 and 490 on the Qatar Digital Library (signature Fischer, destination Isfahan, 80 Cossacks; no decipherment), Kelly 2013 (abstract only), van Kampen and Lasry 2026 (Cryptologia, German WWI diplomatic codes; Persian traffic in codes 92705 and 1303, no field grid), web searches on Kain, Fischer and Turbat 1915: no reading found
- [x] key-rebuild: the frozen key and the two reading changes cover every cell that occurs; the unused cells (19, 33, 37, 39) cannot be fixed from this text
- [x] retry: the unread words were re-read with the reading key; no one-cell change makes EDE or HAHHAH read

## Write-up pass (12 Dec 2026)
- Key replay added (`replay.py`, `replay.tsv`, `replay.json`; `python docs/_replay.py kain1915`): key.tsv applied to
  transcription.txt with the two red-ink corrections, against `reading.md` with the three unread words sized to their
  letters. 147 of 167 cells and 21 of 27 words are the key's output exactly; ZWISCHAL, EINGETROFEN and TELEGRAM differ
  only inside marked brackets; 20 cells are unread; no difference is unmarked. The reading verdict is "accepted in part".
- Correction: the destination "German consulate at Isfahan" was marked "inferred" above and in the profile; the consul's
  telegram 189-C (p. 71) says the telegram "was addressed to German Consulate at Ispahan", so it is reported, not inferred.
- No further escalation was run in this pass: the Russian decipherment, the India Office and General Staff copies of the
  figures and the Russian papers were not searched. The NAI images were not opened again, and no crop of page 68 is
  published because the reuse terms of Abhilekh Patal images were not checked.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Kain (Qaen) to Isfahan, July 1915](https://www.ww1ciphers.com/m/4075). 78% of the words of his text stand without brackets. Our own key on our own transcription gives 78% letter for letter. State kept: the folder counts sure words by its own rule, agreed by two readers.
