# dorffler1682 v101p277: Simon Dörffler to King Charles XI of Sweden, Warsaw, 9 March 1685, image 277 right (no catalogue entry for volume 19/101)

**Status:** Read with the known original Riksarkivet key (`key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and `key_corrections.tsv`, both byte for byte the files of `targets/dorffler1682/`. 210 cipher words: 192 as the key gives them, 10 with a one-digit slip inside a word, 8 holes. Of the 8, 4 do not read as written and 4 read only if a doubtful digit is taken the second way a reader saw it; those are probable and are counted as holes (README Conventions, only sure words count). Read share 202 of 210 (0.962). The figure depends on the ten slips: without them it is 192 of 210 (0.914). At three of them (197, 299, 133) two reviewing models disagree on the digit in the ink; if those three are held to be probable and counted as holes, it is 199 of 210 (0.948), under the bar. The class is the reviewer's to set.

What the figure rests on (`work/variants.py`):

| | words | share |
|---|---|---|
| as counted | 202 of 210 | 96.2% |
| the four second readings counted as read | 206 of 210 | 98.1% |
| the closing word, which ends on the next page, as a hole | 201 of 210 | 95.7% |
| *hete* as a hole | 201 of 210 | 95.7% |
| *hete*, *verhutten* and *euserst* as holes | 199 of 210 | 94.8% |
| the three slips the reviewers are divided on as holes | 199 of 210 | 94.8% |
| no one-digit slip counted as read | 192 of 210 | 91.4% |
| second readings read, no slip counted as read | 196 of 210 | 93.3% |
| every one of these against the page | 188 of 210 | 89.5% |

The second line counts a reader's second reading as read, as `p303/`, `p386/` and `p540/` of this target do. The page is over the 95% bar as counted. Two reviewing models recounted it: one has 202, the other 201, with *hete* as a hole. It is under it if the ten one-digit slips are refused, if the three slips on which the reviewing models are divided are, or if the three spellings below are.

**The slips.** Ten words read only with one digit changed, which is many for one page: *gar* (59 for 58), *Methode* (197 for 107), *verantworten* (299 for 209), *Spesen* (29 for 28), *wolte* (133 for 132), *schlecht* (41 for 42), *darauss* (33 for 32), *würde* (126 for 226), *Alliirten* (21 for 25) and *Printz* (35 for 39). In each the other groups of the word read, and the clerk's line has the word (for *schlecht* the readers could not make his word out). Mike German's transcription has the same digit as the readers at seven of the ten. At *verantworten* he has 209, the value wanted; at *Methode* he has 187 and at *Alliirten* 28, neither of which gives the word. Some of the ten may be the readers' misreadings and not Dörffler's slips. Two reviewing models read these groups from the image before opening any file. At six both see the digit the readers saw. At *Alliirten* one sees the readers' 21 and the other reads 28, as Mike German does; neither gives the word, and both are one digit from 25. They are divided at three, where a loop of the hand between the lines runs into the digit: at *verantworten* one read 209 and the other calls it open between 209 and 299; at *wolte* one read 132 and the other 133; at *Methode* one favours 107 and the other 197. If those three are the readers' misreadings, the words rest on a digit no reader set down and a model's later look at the image, and only a person's call on the shapes can make them sure; counted as holes until then, the page is 199 of 210 (94.8%).

**The page turns.** The page begins inside a word and ends inside one. Before any reading it was fixed that the groups carrying the other halves would be read by the same readers and frozen with the page (`work/edges.txt`), and that a split word counts as read only if both readers give the same completing groups, whole, and it then reads by the usual rule.

- The opening word. The last line of the facing page ends 192.102 (*mit le*) at the binding and this page begins 87.54 (*ge-n*). The clerk's line has *ledigen*, with empty hands; *le-gen* lacks the *di*. Both readers note that a short group hidden in the fold cannot be ruled out. A hole either way.
- The closing word. This page ends 159 (*die*) and the next begins 127.33 (*se-s*), which both readers give alike: *dieses*. It is counted as read.

**The four second readings.** *rathsamsten* (line 16: 134 and 133 first, 34 and 132 taken; the first readings give *ratohsamstin*), *gerechnet* (line 18: the three readers gave 84, 34 and 134 first; 84 gives *gerechnefo*), *bey* (line 22: 153, *biss*, first; 152 taken) and *eine* (line 29: readers A and B read 48, which gives *einh*; reader C read 18 first). Mike German has the reading taken at three of the five groups (34, 132, 152) and the first reading at two (84, 48).

**Brandenburg.** The nineteenth group of line 17 was read 361 by both readers; one reviewing model favours 261 on enlargement, the first digit having the shape of the 2 in the next group, and the other 361. The key has no value for 361 and its note makes every number from 349 up a null. 261 is *Brandenburg*, which is what the clerk wrote and what Mike German's transcription has. One digit off and a whole word by itself: a hole. No edit is made; the group stands as `_` in `work/decryption.txt`.

**Spellings.** A word is counted as read in the writer's spelling when he uses that spelling elsewhere or print of the time has it. His other pages are counted in Mike German's rough transcription of the four volumes (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`); print is the [Deutsches Textarchiv](https://www.deutschestextarchiv.de/), 1600 to 1720, searched on 18 December 2026.

- *frantzösche*: *frantzös-c-he* stands in five other places in his hand (once as *frantzöschen*) and *frantzös-i-s-c-he* once.
- *wol*: *wo-l* stands 42 times in his hand, by itself and in longer words such as *gleichwol*; *wo-h-l* never.
- *hete* for *hette*: once in his hand, on this page, against *he-t-te* thirteen times, six of them in *hetten* (one is on this page). Print has *hete* for *hätte* twice (a newspaper of 1609 and Calvi 1627). One reviewing model accepts it and the other would make it a hole, as a dropped *t*; the table gives the count both ways.
- *verhutten*: the single letters and syllables of the key have no umlauts. Once in his hand; print has *verhütten* 32 times.
- *euserst*: once in his hand; print has it 40 times (Fleming 1642, Spee 1647).
- *alsden*: once in his hand; print has it 28 times.

*Eine*, where readers A and B take the clerk's word for *keine* (Mike German reads it *eine*). Line 29 has 231 (*ein*) and then *e* or *h*, with no *k* before it. The sentence is German without it: *eben so wenig ... eine frantzösche Königin in Pohlen leyden könnte*.

The transcription is by AI sessions; no person has compared it with the image. The cipher on the other three pages of the despatch is not read here.

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 9 March 1685. The despatch begins on image 276 right and ends on image 278 left with the place, the date and Dörffler's signature. Cipher stands on four of its pages; this is the third (31 lines, 562 code groups).
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/101` (`R0003595`), image `00277` (right)
  - Image 277: <https://sok.riksarkivet.se/bildvisning/R0003595_00277>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003595/manifest>
  - Licence: Riksarkivet Public Domain Mark (no images committed; linked only).
- **Contemporary witness:** the Stockholm clerk's decipherment stands between the lines above the cipher, and it was on the crops the readers worked from. The text was therefore not unknown; what is new here is the transcription, the count, and the places where the numbers as read depart from his line.

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20.
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (CC BY 4.0); `key.tsv` and `key_corrections.tsv` are the files of `targets/dorffler1682/`, byte for byte.
- **223 and 225:** neither code occurs on this page, so the exchange does not come into the count.

## Prior-Print Check

Google Books and the archive.org full text were searched on 18 December 2026 for the names and phrases of the page ("Dörffler" with Warschau, 1685, Bethune, Legation; "Mademoiselle de Bourbon" with "Printz Jacob" and Bethune; "Dörffler" with "Mademoiselle de Bourbon"; "frantzösische Königin in Pohlen"; "Breza" with "König Michaels" and Auxilia). No edition or quotation of this despatch was found. The calendars named in the checker (CSP, Bain, Forbes, Fraknoi, Nuntiaturberichte, Politische Correspondenz) do not cover Swedish despatches from Poland and were not searched.

## What it says

The Imperial minister at Warsaw tells Dörffler he will get nowhere with empty hands, and describes what the Queen plans at Béthune's prompting: an embassy to France, on the ground that Poland cannot raise the infantry for the coming campaign. To forestall it the Emperor and his allies should give a corps of eight to ten thousand men, and Charles XI the auxiliaries promised under King Michael. The chief aim of the embassy is a marriage of Prince Jakub with a Mademoiselle de Bourbon. Neither Sweden nor the Emperor could suffer a French queen in Poland, and he asks whether Dörffler has orders to work with him against it. The full text is in `reading_1685-03-09.md` and `translation_1685-03-09.md`.

The speaker is the Imperial minister at Warsaw: the facing page, not read here, brings him in in clear as *dem alhiesigen Käyserlichen Ministro* (Mike German's rough transcription and a reviewing model's reading of the image). "To help thwart" is on the next page. *Sich mit ihm anzuspannen* is to harness oneself beside him; it is rendered "pull together". The Queen is Marie Casimire, Béthune the French diplomat and her brother-in-law, Prince Jakub her eldest son, King Michael Michał Korybut Wiśniowiecki (1669 to 1673).

## Contributor

Andrew Aymeloglu (<https://github.com/aaymeloglu>), with Claude (Claude Code sessions): blind transcription passes, key application, reading and translation by AI sessions. Two independent AI reviews before submission, read-only, against the image: Gemini 4 Neon through Antigravity, and a GPT model through Codex. No person compared the transcription with the image. The same work is in <https://github.com/aaymeloglu/unsolved-ciphers/tree/main/dorffler-1685>.

## Method

See `VERIFY.md`. In short: two blind passes of the whole page, a third on the lines where they differed, majority rule fixed and the text frozen and hashed before decoding (`work/transcription.txt`, with the groups either side of the page in `work/edges.txt`); `transcription_1685-03-09.txt` is that text with one reading per group. The slips are not altered in the transcription, so `decryption_1685-03-09.txt` is the unedited output of `key.tsv` with `key_corrections.tsv`; the reading marks them. `work/verify.py` uses `work/keyread.py`, copied from the contributor's repository, which counts a word that rests on a reader's second reading as a hole.

## Marks in the reading

The clear words of the main hand stand in the lines, are loosely read and are not counted; they are in {braces}, as in the transcription. Letters in [brackets] inside a word are letters the numbers as read do not give: at the ten one-digit slips the letters the wanted digit gives (counted as read under the one-digit-slip rule), and in the last word, *die[ses]*, the letters that stand on the next page. `[?word]` is a hole, with the word the clerk's line or the sense has at that place. A word followed by a star (`word*`) reads only if a doubtful digit is taken the second way a reader saw it: probable, and counted as a hole. The translation stars the same words. The spelling is lightly normalised: nouns have capitals, umlauts are added, *Inconvenientien* has v for the u of the cipher and *Jacobum* J for its i. In `decryption_1685-03-09.txt` the group read 361 prints as nothing, because `decode.py` takes every number from 349 up for a null; `work/decryption.txt` prints `_` there.

The sentence runs on over the page, where the cipher goes on *dieses Werck hin*[*tertreiben*]. Of the clear words, *stünde mir nicht*, *undt* and *er* follow reader B where reader A has *stunde nur nicht*, *endt* and *Er*. *Un* and *wissen* are neither reader's: both read *an*, and A has *reisen*, B *wißen*; *Un* is taken from the sense and is uncertain. Reader B has *glaubte* for *glaubt*, and one reviewing model reads *Ad hoc ille* for *Ad haec ille*. The rest are reader A's, with capitals changed.

The holes, shown here as the key gives them:
- `gen` is the end of *ledigen*, begun on the facing page (above).
- `_` is the group read 361, which has no value; 261, *Brandenburg*, is wanted (above).
- `ta` (131) stands where the clerk has *ein*, which is 231. A whole word, one digit off.
- `g` (47; a reader's second reading is 17, *d*) stands where the clerk has *de*, which is 77. Mike German has 87 (*ge*).

*Nachzufolgen*, *anzuspannen* and *zurechte* are one word each here, though the hand between the lines writes *zu folgen* and *zu rechte* apart; as two each the count is 205 of 213 (96.2%). Four cipher words are parts of words finished in clear on the page: *der*gleichen, oft*mahls*, Un*kosten* and *aufzu*bringen. Each is counted as one cipher word and each reads; without them it is 198 of 206 (96.1%).

## Transcription doubts

Independent transcription: Mike German's one-pass transcription of the page (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`, a model reading strips of the page), made before this one and not seen by the readers, has 582 groups and agrees with the frozen first readings (`work/transcription.txt`) at 530 of the 562. What it has at each doubt is given below. Every group that carries a reader's second reading in the frozen text, or an edit, is listed.

- 140 or 148 (R02, 1st group) - read: 140 (wu); checked: image, decode, transcription; image (reader A 140; reader B 140 or 148), decode (wu-s-te-ga), transcription (Mike German has 140); first reading kept, the one most readers gave
- 59 (R02, 5th group) - read: 58 (r); checked: image, decode, transcription; image (reader A 59; reader B 59), decode (s-te-ga-r-wo-l-die; ga-s > gar; the clerk's line reads gar), transcription (Mike German has 59); one-digit slip inside a word; the transcription keeps 59 and the reading marks the word; two reviewing models, reading the group from the image before opening any file, both see the readers' digit
- 197 (R02, 9th group) - read: 107 (me); checked: image, decode, transcription; image (reader A 197; reader B 197), decode (wo-l-die-me-t-ho-de; noch-t-ho-de > methode; the clerk's line reads methode), transcription (Mike German has 187); one-digit slip inside a word; the transcription keeps 197 and the reading marks the word; two reviewing models read the group from the image: one favours 107 and the other 197, a loop of the hand between the lines running into the digit, so this may be the readers' misreading
- 34 or 84 (R02, 19th group) - read: 34 (t); checked: image, decode, transcription; image (reader A 34 or 84; reader B 34), decode (der-er-po-t-ent-a-te), transcription (Mike German has 34); first reading kept, the one most readers gave
- 108 or 198 (R03, 2nd group) - read: 108 (mi); checked: image, decode, transcription; image (reader A 108 or 198; reader B 108 or 198), decode (n-mi-ni-s-t), transcription (Mike German has 188); first reading kept, the one most readers gave
- 299 (R05, 8th group) - read: 209 (ver); checked: image, decode, transcription; image (reader A 299; reader B 299), decode (es-auch-nicht-ver-a-n-t; fortifi-a-n-t-wo-r-te-n > verantworten; the clerk's line reads verantworten), transcription (Mike German has 209); one-digit slip inside a word; the transcription keeps 299 and the reading marks the word; two reviewing models read the group from the image: one read 209 and the other calls it open between 209 and 299, so this may be the readers' misreading
- 188 or 198 (R06, 11th group) - read: 188 (lich); checked: image, decode, transcription; image (reader A 188 or 198; reader B 188), decode (ver-ge-b-lich-e-n-s), transcription (Mike German has 108); first reading kept, the one most readers gave
- 29 (R06, 17th group) - read: 28 (n); checked: image, decode, transcription; image (reader A 29; reader B 29), decode (s-pe-se-n-und-ko-s; s-pe-se-o > spesen; the clerk's line reads spesen), transcription (Mike German has 29); one-digit slip inside a word; the transcription keeps 29 and the reading marks the word; two reviewing models, reading the group from the image before opening any file, both see the readers' digit
- 132 or 133 (R07, 6th group) - read: 132 (te); checked: image, decode, transcription; image (reader A 132; reader B 132 or 133), decode (ver-le-i-te-n-wo-l), transcription (Mike German has 132); first reading kept, the one most readers gave
- 133 (R07, 10th group) - read: 132 (te); checked: image, decode, transcription; image (reader A 133; reader B 133), decode (n-wo-l-te-doch-g-le; wo-l-ti > wolte; the clerk's line reads wolte), transcription (Mike German has 133); one-digit slip inside a word; the transcription keeps 133 and the reading marks the word; two reviewing models read the group from the image: one read 132 and the other 133, so this may be the readers' misreading
- 76 or 46 (R08, 15th group) - read: 76 (da); checked: image, decode, transcription; image (reader A 76; reader B 76 or 46), decode (re-und-e-da-mit-zu-ma), transcription (Mike German has 76); first reading kept, the one most readers gave
- 41 (R09, 6th group) - read: 42 (c); checked: image, decode, transcription; image (reader A 41; reader B 41), decode (c-h-le-c-h-t-zu; s-c-h-le-b-h-t > schlecht), transcription (Mike German has 41); one-digit slip inside a word; the transcription keeps 41 and the reading marks the word; two reviewing models, reading the group from the image before opening any file, both see the readers' digit
- 132 or 133 (R09, 13th group) - read: 132 (te); checked: image, decode, transcription; image (reader A 132; reader B 132 or 133), decode (re-c-h-te-ko-m-me), transcription (Mike German has 132); first reading kept, the one most readers gave
- 195 or 198 (R11, 15th group) - read: 195 (nach); checked: image, decode, transcription; image (reader A 195 or 198; reader B 195), decode (le-ga-tion-nach-franckreich-zu-po), transcription (Mike German has 195); first reading kept, the one most readers gave
- 306 or 206 (R12, 10th group) - read: 306 (fussvolck); checked: image, decode, transcription; image (reader A 306 or 206; reader B 306 or 206), decode (re-so-viel-fussvolck-als-zu-r), transcription (Mike German has 206); first reading kept, the one most readers gave
- 16 or 46 (R14, 15th group) - read: 16 (c); checked: image, decode, transcription; image (reader A 46; reader B 16; reader C 16 or 46), decode (b-er-su-c-he-n-mu), transcription (Mike German has 16); first reading kept, the one most readers gave
- 33 (R15, 2nd group) - read: 32 (r); checked: image, decode, transcription; image (reader A 33; reader B 33), decode (da-r-auss-er-fo; da-s-auss > darauss; the clerk's line reads daraus), transcription (Mike German has 33); one-digit slip inside a word; the transcription keeps 33 and the reading marks the word; two reviewing models, reading the group from the image before opening any file, both see the readers' digit
- 126 (R16, 7th group) - read: 226 (wür); checked: image, decode, transcription; image (reader A 126; reader B 126; reader C 126), decode (t-te-n-wür-de-ra-t; sa-de > würde; the clerk's line reads würde), transcription (Mike German has 126); one-digit slip inside a word; the transcription keeps 126 and the reading marks the word; two reviewing models, reading the group from the image before opening any file, both see the readers' digit
- 134 or 34 (R16, 10th group) - read: 34 (t); checked: image, decode, transcription; image (reader A 134; reader B 34 or 134; reader C 134 or 34), decode (wür-de-ra-t-h-sa-m; ra-t-h-sa-m (reader B first, reader C second)), transcription (Mike German has 34); a reader's other reading taken (work/edits.tsv, kind alt); probable, and the word is counted as a hole
- 133 or 132 (R16, 15th group) - read: 132 (te); checked: image, decode, transcription; image (reader A 133; reader B 133 or 132; reader C 133 or 132), decode (sa-m-s-te-n-s-ein; s-te-n (readers B and C second)), transcription (Mike German has 132); a reader's other reading taken (work/edits.tsv, kind alt); probable, and the word is counted as a hole
- 21 (R17, 8th group) - read: 25 (l); checked: image, decode, transcription; image (reader A 21; reader B 21), decode (e-n-a-l-li-i-r; a-g-li-i-r-te-n > alliirten; the clerk's line reads Allijrten), transcription (Mike German has 28); one-digit slip inside a word; the transcription keeps 21 and the reading marks the word; of two reviewing models reading the group from the image, one sees 21 and the other 28; neither gives the word
- 76 or 46 (R18, 9th group) - read: 76 (da); checked: image, decode, transcription; image (reader A 76 or 46; reader B 76 or 46; reader C 76), decode (la-n-d-da-zu-ge-re), transcription (Mike German has 76); first reading kept, the one most readers gave
- 122 or 22 (R18, 12th group) - read: 122 (re); checked: image, decode, transcription; image (reader A 122 or 22; reader B 122 or 22; reader C 122 or 22), decode (da-zu-ge-re-c-h-ne), transcription (Mike German has 122); first reading kept, the one most readers gave
- 84 or 34 or 134 (R18, 16th group) - read: 34 (t); checked: image, decode, transcription; image (reader A 84 or 34; reader B 34; reader C 134 or 34), decode (c-h-ne-t-ta-co-r; ge-re-c-h-ne-t (reader B first, readers A and C second)), transcription (Mike German has 84); a reader's other reading taken (work/edits.tsv, kind alt); probable, and the word is counted as a hole
- 54 or 84 (R19, 6th group) - read: 54 (n); checked: image, decode, transcription; image (reader A 54 or 84; reader B 54), decode (tausend-ma-n-n-zu-die-se), transcription (Mike German has 84); first reading kept, the one most readers gave
- 23 or 83 (R21, 18th group) - read: 23 (i); checked: image, decode, transcription; image (reader A 23 or 83; reader B 23 or 83), decode (h-er-ein-i), transcription (Mike German has 23); first reading kept, the one most readers gave
- 153 or 152 (R22, 9th group) - read: 152 (bey); checked: image, decode, transcription; image (reader A 153; reader B 153 or 152), decode (welche-si-e-bey-könig-s-mi; bey (reader B second); the first reading gives biss), transcription (Mike German has 152); a reader's other reading taken (work/edits.tsv, kind alt); probable, and the word is counted as a hole
- 58 or 68 or 38 (R24, 7th group) - read: 58 (r); checked: image, decode, transcription; image (reader A 58 or 68; reader B 58 or 38), decode (n-die-se-r-le-g-ation), transcription (Mike German has 58); first reading kept, the one most readers gave
- 47 or 17 (R25, 16th group) - read: 47 (g); checked: image, decode, transcription; image (reader A 47 or 17; reader B 47), decode (se-l-le-g-bo-u), transcription (Mike German has 87); first reading kept, the one most readers gave
- 23 or 83 (R26, 7th group) - read: 23 (i); checked: image, decode, transcription; image (reader A 23 or 83; reader B 23 or 83), decode (welche-die-könig-i-n-für-den), transcription (Mike German has 23); first reading kept, the one most readers gave
- 34 or 94 (R26, 14th group) - read: 34 (t); checked: image, decode, transcription; image (reader A 34; reader B 34 or 94), decode (p-ri-n-t-z-i-a), transcription (Mike German has 34); first reading kept, the one most readers gave
- 35 (R26, 15th group) - read: 39 (z); checked: image, decode, transcription; image (reader A 35; reader B 35), decode (ri-n-t-z-i-a-co; p-ri-n-t-u > printz; the clerk's line reads Printz), transcription (Mike German has 35); one-digit slip inside a word; the transcription keeps 35 and the reading marks the word; two reviewing models, reading the group from the image before opening any file, both see the readers' digit
- 231 or 281 (R29, 4th group) - read: 231 (ein); checked: image, decode, transcription; image (reader A 231; reader B 231; reader C 281 or 231), decode (s-ein-es-ein-e-frantzös-c), transcription (Mike German has 231); first reading kept, the one most readers gave
- 48 or 18 (R29, 5th group) - read: 18 (e); checked: image, decode, transcription; image (reader A 48; reader B 48; reader C 18 or 48), decode (ein-es-ein-e-frantzös-c-he; ein-e (reader C first; readers A and B have 48, which gives einh)), transcription (no group of Mike German's aligns here); a reader's other reading taken (work/edits.tsv, kind alt); probable, and the word is counted as a hole
- 157 or 187 (R29, 17th group) - read: 157 (den); checked: image, decode, transcription; image (reader A 187 or 157; reader B 157; reader C 157 or 187), decode (pohlen-le-y-den-könn-te), transcription (Mike German has 187); first reading kept, the one most readers gave
- 15 or 18 or 16 (R30, 11th group) - read: 15 (b); checked: image, decode, transcription; image (reader A 15 or 18; reader B 18; reader C 15 or 16), decode (nach-zu-o-b-ich-o-r), transcription (Mike German has 15); first reading kept, the one most readers gave
- 361 (R17, 19th group) - read: 361, which has no value in the key; a hole; checked: image, decode, transcription; image (readers A and B 361; of two reviewing models one favours 261 on enlargement, the first digit having the shape of the 2 in the next group, and the other 361), decode (261 is brandenburg, the clerk's word), transcription (Mike German has 261); a group that is a whole word, so it is a hole whichever digit stands there

## Remaining gaps

- one word at the head of the page (*gen*, the end of *ledigen*) - blocker: needs-physical-access; it begins on the facing page, where a short group may be hidden in the binding
- three groups that are whole words or single letters one digit from the clerk's word (361 for 261 *Brandenburg*, 131 for 231 *ein*, 47 for 77 *de*) - blocker: illegible; the readers agree at 131 and 47 and the reviewers are divided at 361; a group that is a whole word cannot count as a slip
- four words that rest on a reader's second reading (*rathsamsten*, *gerechnet*, *bey*, *eine*) - blocker: illegible; the scan does not settle the digits for an AI reader, and no person has made a blind call on the shapes

Outside this text: the cipher on image 276 right, 277 left and 278 left, the other three pages with cipher of this despatch, is not read.

## Escalation

- [x] siblings: the other pages of `targets/dorffler1682` are read with the same key; the rest of 19/100-103 is open
- [x] clear-pages: clear words stand in the lines and the clerk's interlinear decipherment is on the page
- [x] known-keys: the original key (Chifferklaver vol. 3, III:20) is the key applied, with the two values exchanged as accepted in round 32
- [x] print: Google Books and archive.org full text searched, no edition of the despatch found (see Prior-Print Check)
- [x] key-rebuild: not needed, the original key reads the cipher
- [x] retry: the lines where the two blind passes differed were read by a third; two independent AI reviewers read the files against the image

## Credits

Key: Mike German (Steps Ventures), transcription of the original key, CC BY 4.0, and his transcription of the coded pages, from which this page was chosen. Layout and `decode.py`: minimumnz, `targets/dorffler1682` (PR #1439). Transcription, decipherment, reading and translation: Andrew Aymeloglu with Claude; contemporary decipherment: the interlinear hand on the page.
