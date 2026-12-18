# dorffler1682 p326: Simon Dörffler to King Charles XI of Sweden, Warsaw, 5 March 1683, image 326 right (catalogue 1772)

**Status:** Read with the known original Riksarkivet key (`key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and `key_corrections.tsv` (223 *wie*, 225 *wir*), both byte for byte the files of `targets/dorffler1682/`. 202 cipher words: 193 as the key gives them, 4 with a one-digit slip inside a word, 5 holes. Read share 197 of 202 (0.975). The class is the reviewer's to set.

**Two things for the reviewer to judge.**

- *The closing word.* The page ends inside a word: 14.41.181.35.19.82 (*a-b-kan-u-f-fe*), and the next page begins 28.140.32.77 (*n-wu-r-de*). With 101 (*la*) for 181 it is *ablauffen würde*. It is counted here as read with a one-digit slip. The slip rule asks that the corrected groups spell the whole word, and the last letter of this one stands on the next page (frozen with the page in `work/edges.txt`). As a hole: 196 of 202 (0.970).
- *Weil.* The sixth group of R19 is crossed by descenders from the line above. Readers A and B both read 229 (*zwar*) first, and B allowed 220 (*weil*); 220 is taken (`work/edits.tsv`, kind `alt`). It is a group that stands for a whole word. As a hole: 196 of 202 (0.970).

`python3 work/variants.py` prints the count with each thing it rests on taken away:

| | words | share |
|---|---|---|
| as counted | 197 of 202 | 0.975 |
| no one-digit slip counted as read | 193 of 202 | 0.955 |
| the closing word, which ends on the next page, as a hole | 196 of 202 | 0.970 |
| *weil*, a reader's second reading, as a hole | 196 of 202 | 0.970 |
| *desssen* and *Ambassadur* as holes | 195 of 202 | 0.965 |
| *Afaire* and *Schazmeister* (twice) as holes | 194 of 202 | 0.960 |
| all five of those spellings as holes | 192 of 202 | 0.950 |
| the six second readings (kind alt) as holes | 191 of 202 | 0.946 |
| those five as holes and no slip counted as read | 188 of 202 | 0.931 |
| with `key.tsv` as transcribed (223 *wir*) | 195 of 202 | 0.965 |
| all of these together | 185 of 202 | 0.916 |

The page stays at or above 0.95 with any one of these taken away. It goes under if all six second readings are refused (191 of 202, 0.946), if the five spellings and either flagged word are refused (191 or 190), or if the spellings and the slips are both refused (188, 0.931).

This is one page of the despatch, not all of its cipher. The cipher on the facing page (image 326 left) and on the next (image 327 left) is not read here.

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 5 March 1683. The despatch opens in clear on image 325 right and ends on image 327 right with the place, the date and Dörffler's signature. Cipher stands on three of its pages: image 326 left, image 326 right (this page, 27 lines, 616 code groups) and image 327 left.
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`), image `00326` (right)
  - Image 326: <https://sok.riksarkivet.se/bildvisning/R0003594_00326>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003594/manifest>
  - Licence: Riksarkivet Public Domain Mark (no images committed; linked only).
- **Contemporary witness:** the Stockholm clerk's decipherment stands between the lines above the cipher. The text was therefore not unknown; what is new here is the transcription, the count, and the places where the cipher as written departs from his line. His line was used at two places (see "What the clerk's line decided").

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20.
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (CC BY 4.0); `key.tsv` and `key_corrections.tsv` are the files of `targets/dorffler1682/`, byte for byte.
- **223 and 225:** 223 is *wie* twice on this page; 225 does not occur. With `key.tsv` alone the two *wie* are whole-word groups one digit off, and so holes: 195 of 202 (0.965).

## What the clerk's line decided

The readers were told to leave the clerk's line out when deciding a digit, but it is on the crops they worked from and they wrote it down, so they were not blind to the German. The freeze shows only that no digit was changed afterwards. Two places lean on his line:

- **Weil** (R19, 6th group). See above. The reviewer, reading the line before opening any file, put 220 first and takes the tail of the last digit for a descender from the line above. Mike German's transcription has 259 (*Berlin*). The sentence wants *weil* and the clerk has it.
- **Vierzehen** (R08, 19th group). Both readers read 735 first, with 235 (*vier*) as their second reading; Mike German has 235. The key file notes every number from 349 up as a null, so with 735 the line reads *nur zehen Tage alt*, ten days, which is German too. The count is the same either way. Fourteen days rests on the second reading, on the clerk's *vierzehen* and on Mike German's 235.

## Prior-Print Check

Searched 10 Dec 2026: Google Books full text and archive.org full text for the names and phrases of the page ("Dörffler" with Warschau, 1683, Morstin, Chiffre; "Schatzmeisterin" with Chiffre; "Morstin" with "Chiffre" and "ins Feuer"; "Cron Schatzmeister" with "Chiffre" and "verbrandt"; "Dörffler" with Krockow; Morsztyn 1683 with szyfr). No edition or quotation of this despatch was found. The calendars named in the checker (CSP, Bain, Forbes, Fraknoi, Nuntiaturberichte, Politische Correspondenz) do not cover Swedish despatches from Poland and were not searched.

## What it says

Someone sent to fetch a cipher did not come back and has given himself out as ill ever since. The Crown Treasurer's wife then told the Grand Chancellor that she had thrown the cipher into the fire with other papers three weeks before; asked how that could be, the letter being only fourteen days old, she had no answer. The Imperial ambassador told Dörffler the King must hold the key to the letter, since he had dared to call the Crown Treasurer to account so sharply. The Treasurer is said to have written that the King was so ill and swollen in the feet that he would hardly live two years, and that France should think in good time of a successor who would depend on it. Dörffler concludes that the Treasurer must have a bad conscience, since he refused to hand over the cipher, and reports that the Brandenburgers, whose friend he has always been, are alarmed; their ambassador von Krokau could not hide it and asked the Imperial envoy how the affair would end for the Treasurer.

Who was sent for the cipher, and whose letter the King holds, stand on the facing page, not read here. The Crown Treasurer in March 1683 was Jan Andrzej Morsztyn and the Crown Grand Chancellor Jan Wielopolski; both are from general knowledge and were not looked up in a reference work. *Krokau* is presumably a von Krockow. *Ihm nichts Gutes bewust seyn* is rendered "a bad conscience"; that is the translator's rendering.

## Contributor

Andrew Aymeloglu (<https://github.com/aaymeloglu>), with Claude (Claude Code sessions): blind transcription passes, key application, reading and translation by AI sessions. One independent AI review before submission, read-only, against the image: Gemini 4 Neon through Antigravity. No person compared the transcription with the image. The same work is in <https://github.com/aaymeloglu/unsolved-ciphers/tree/main/dorffler-1683-03>.

## Method

See `VERIFY.md`. In short: two blind passes of the whole page, a third on the six lines where they differed, majority rule fixed and the text frozen and hashed before decoding (`work/transcription.txt`, with the groups either side of the page in `work/edges.txt`); `transcription_1683-03-05.txt` is that text with one reading per group. The four slips are not altered in the transcription, so `decryption_1683-03-05.txt` is the unedited output of `key.tsv` with `key_corrections.tsv`; the reading marks them.

The page was chosen from Mike German's list of the coded pages: a right-hand page from the same volume and key as two pages already read. His rough transcription of the page and its decode were seen by the coordinating session before the freeze, and so was the page with the clerk's line; the readers had neither file.

## Marks in the reading

The clear words of the main hand stand in the lines, are loosely read and are not counted; they are in {braces}, as in the transcription. A word in [brackets] is one the key gives only with one digit changed, inside a word whose other groups the key reads (the one-digit-slip rule). [?word] is a hole with the word the sense or the clerk's line suggests. The spelling of the reading is lightly normalised: nouns have capitals, umlauts are added, and *Clavem* and *Visite* have v for the u of the cipher. The words are divided as the clerk divides them: *herzugeben* is one word and *ieder Zeit* two; the other way about, the count is the same to a tenth of a percent. *Cron Schatzmeister* and *Gros Cantzler* are two words each (284 is *cron* by itself).

The four slips, each one digit off inside a word: [daneben] for da-le-be-n (102 for 112), [dürffen] for du-r-e-fe-n (18 for 19), [seyn] for se-y-o (29 for 28) and [ablauffe] for a-b-kan-u-f-fe (181 for 101). At all four Mike German's transcription has the same digit as the readers here. At *daneben* the middle digit is filled with ink; both readers, Mike German and the reviewer take its round shape, with no dot above it, for 0.

The five holes:

- [?Hause]: the key output is *use*. The last line of the facing page ends 159.16.93.20.122.211 (*die Chifre von*) and one more group that runs into the binding: a 9 stands at the crease and nothing after it can be seen. *Hause* wants 91 (*ha*). A word resting on a digit hidden in the fold is a hole.
- [?geschrieben]: the key output is *gechrieben* (87.16.22.123.18.67.28), without its s. The clerk has *geschrieben*.
- [?gar]: the key output is *rar* (121.32). The clerk has *gar*, with *derer* added above the line before it; the relative pronoun the sentence wants is not in the cipher. Reader B and the third reader allow 124 for the first group (*ror*); Mike German has 131 (*tar*). None gives a word.
- [?Partisan]: the key output is *partisant*. The form stands once in his hand, and no German use of the time was found (one French one, "Le fameux Partisant Davia", in Leibniz's *Sämtliche Schriften*, archive.org `samtlicheschrift0021leib`).
- [?Cron]: the key output is *tausend*, 248, where the other three places on the page that name the Crown Treasurer have 284 (*Cron*): two digits changed places. It is a whole word and two digits off.

Spellings counted as read. A word is counted as read in the writer's spelling when he uses that spelling elsewhere or print of the time has it. His other pages are counted in Mike German's rough transcription of the four volumes (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`).

- *Chifre* (twice): *c-hi-f-re* stands three times there and *Chiffre* never.
- *Schazmeister* (twice): three times there, twice on this page, against *Schatzmeister* five times. German print has *Schazmeister* often.
- *Afaire*: once in his hand. German print has it ("in dieſer Afaire", archive.org `11064058bsb`; "dieſe Afaire", `11123080bsb`).
- *desssen* with three s: his habit; the despatch of 22 July 1689 (`p540/`) has it too, and it was counted as read there.
- *Ambassadur*: *ambassad-u-r* stands five times in the rough transcription and *ambassad-e-u-r* never, though the key has 168 for *eur* and he writes *Ambassadeur* in clear on this page.

The reviewer would count *desssen* and *Ambassadur* as holes, which gives 195 of 202 (0.965).

Of the clear words, *schwerlich* is reader B's reading (reader A has *ehrlich*), and *Es sagte* and *dahmit* are taken from the image after the reviewer questioned the readers' *Er sagte* and *Dieweil*; the reviewer reads the second *Doch mit*. The rest are reader A's. `work/transcription.txt` keeps reader A's clear words as frozen.

## Transcription doubts

Independent transcription: Mike German's one-pass transcription of the page (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`, a model reading strips of the page), made before this one and not seen by the readers, has 616 groups and agrees with `transcription_1683-03-05.txt` at 606 of them. What it has at each doubt is given below. Every group that carries a reader's second reading in the frozen text, or an edit, is listed.

- 60 or 80 (R02, 8th group) - read: 60 (t); checked: image, decode, transcription; image (reader A 60 or 80; reader B 80; reader C 60), decode (ma-c-h-t-die-s-c), transcription (Mike German has 60); first reading kept; probable
- 145 or 125 (R02, 26th group) - read: 145 (zu); checked: image, decode, transcription; image (reader A 145; reader B 145; reader C 145 or 125), decode (ra-u-f-zu-de-m-g), transcription (Mike German has 145); first reading kept; probable
- 93 or 53 (R03, 20th group) - read: 53 (m); checked: image, decode, transcription; image (reader A 53 or 93; reader B 93 or 53; reader C 93), decode (si-e-de-m-selb-e-n; de-m-selb-e-n (reader A first, reader B second)), transcription (Mike German has 93); a reader's other reading taken (work/edits.tsv, kind alt); probable
- 101 or 201 (R03, 30th group) - read: 101 (la); checked: image, decode, transcription; image (reader A 101; reader B 201; reader C 101), decode (d-ge-k-la), transcription (Mike German has 101); first reading kept; probable
- 102 (R04, 4th group) - read: 112 (ne); checked: image, decode, transcription; image (reader A 102; reader B 102), decode (g-t-da-ne-be-n-zu; da-le-be-n > daneben; the clerk's line reads daneben; the middle digit is filled with ink and its round shape looks like 0), transcription (Mike German has 102); one-digit slip inside a word; the transcription keeps 102 and the reading marks the word
- 33 or 83 (R06, 4th group) - read: 33 (s); checked: image, decode, transcription; image (reader A 33; reader B 83 or 33; reader C 33 or 83), decode (s-i-n-s-fe-u-er), transcription (Mike German has 33); first reading kept; probable
- 82 or 86 (R06, 5th group) - read: 82 (fe); checked: image, decode, transcription; image (reader A 82; reader B 82; reader C 82 or 86), decode (i-n-s-fe-u-er-ge), transcription (Mike German has 82); first reading kept; probable
- 108 or 103 (R07, 12th group) - read: 103 (li); checked: image, decode, transcription; image (reader A 108; reader B 108 or 103), decode (dass-mo-g-li-c-h-we; mo-g-li-c-h (reader B second)), transcription (Mike German has 103); a reader's other reading taken (work/edits.tsv, kind alt); probable
- 735 or 235 (R08, 19th group) - read: 235 (vier); checked: image, decode, transcription; image (reader A 735 or 235; reader B 735 or 235), decode (e-f-nur-vier-zehen-ta-ge; vier-zehen (readers A and B second); the key file calls everything from 349 up a null, so the first reading leaves nur zehen), transcription (Mike German has 235); a reader's other reading taken (work/edits.tsv, kind alt); probable
- 30 or 38 (R09, 11th group) - read: 30 (p); checked: image, decode, transcription; image (reader A 30 or 38; reader B 30), decode (s-zu-re-p-li-ci-re), transcription (Mike German has 38); first reading kept; probable
- 76 or 86 or 46 or 96 (R11, 4th group) - read: 76 (da); checked: image, decode, transcription; image (reader A 76; reader B 86 or 46; reader C 76 or 96), decode (m-zu-ge-da-c-h-te), transcription (Mike German has 76); first reading kept; probable
- 63 or 33 or 83 (R12, 7th group) - read: 33 (s); checked: image, decode, transcription; image (reader A 63 or 33; reader B 63 or 83), decode (so-er-n-s-t-lich-zu; er-n-s-t-lich (reader A second)), transcription (Mike German has 63); a reader's other reading taken (work/edits.tsv, kind alt); probable
- 18 (R12, 20th group) - read: 19 (f); checked: image, decode, transcription; image (reader A 18; reader B 18), decode (n-du-r-f-fe-n; du-r-e-fe-n > durffen; the clerk's line reads dürffte), transcription (Mike German has 18); one-digit slip inside a word; the transcription keeps 18 and the reading marks the word
- 39 or 34 (R13, 6th group) - read: 39 (z); checked: image, decode, transcription; image (reader A 39 or 34; reader B 39), decode (s-c-ha-z-me-i-s), transcription (Mike German has 39); first reading kept; probable
- 147 or 142 (R16, 9th group) - read: 147 (als); checked: image, decode, transcription; image (reader A 147; reader B 147; reader C 142 or 147), decode (de-soll-te-als-o-franckreich-bey), transcription (Mike German has 147); first reading kept; probable
- 301 or 391 or 381 (R16, 11th group) - read: 301 (franckreich); checked: image, decode, transcription; image (reader A 301; reader B 391 or 301; reader C 301 or 381), decode (te-als-o-franckreich-bey-ze-i), transcription (Mike German has 301); first reading kept; probable
- 23 or 73 or 93 (R16, 14th group) - read: 23 (i); checked: image, decode, transcription; image (reader A 23 or 73; reader B 23; reader C 93), decode (franckreich-bey-ze-i-te-n-a), transcription (Mike German has 23); first reading kept; probable
- 38 or 28 (R19, 2nd group) - read: 38 (y); checked: image, decode, transcription; image (reader A 38 or 28; reader B 38), decode (se-y-n-mu-s), transcription (Mike German has 38); first reading kept; probable
- 29 (R19, 3rd group) - read: 28 (n); checked: image, decode, transcription; image (reader A 29; reader B 29), decode (se-y-n-mu-s-weil; se-y-o > seyn; the clerk's line reads sein), transcription (Mike German has 29); one-digit slip inside a word; the transcription keeps 29 and the reading marks the word
- 229 or 220 (R19, 6th group) - read: 220 (weil); checked: image, decode, transcription; image (reader A 229; reader B 229 or 220), decode (n-mu-s-weil-er-die-c; weil (reader B second); the first reading 229 is zwar; the reviewer, before opening any file, read 220 first), transcription (Mike German has 259); a reader's other reading taken (work/edits.tsv, kind alt); probable
- 20 or 28 or 29 (R19, 11th group) - read: 20 (f); checked: image, decode, transcription; image (reader A 20 or 28; reader B 20 or 29), decode (die-c-hi-f-re-he-r), transcription (Mike German has 36); first reading kept; probable
- 121 or 124 (R22, 16th group) - read: 121 (ra); checked: image, decode, transcription; image (reader A 124; reader B 121 or 124; reader C 121 or 124), decode (die-brandenburg-er-ra-r-g-ro), transcription (Mike German has 131); first reading kept; probable
- 48 or 43 (R22, 27th group) - read: 43 (d); checked: image, decode, transcription; image (reader A 43; reader B 48 or 43; reader C 48 or 43), decode (re-u-n-d; f-re-u-n-d (reader A first, readers B and C second)), transcription (Mike German has 43); a reader's other reading taken (work/edits.tsv, kind alt); probable
- 54 or 34 (R25, 12th group) - read: 54 (n); checked: image, decode, transcription; image (reader A 54; reader B 54 or 34), decode (s-si-o-n-so-we-ni), transcription (Mike German has 54); first reading kept; probable
- 181 (R27, 17th group) - read: 101 (la); checked: image, decode, transcription; image (reader A 181; reader B 181), decode (r-a-b-la-u-f-fe; a-b-kan-u-f-fe > ablauffe; the clerk's line reads ablauffen), transcription (Mike German has 181); one-digit slip inside a word; the transcription keeps 181 and the reading marks the word
- 9? (the last group of the facing page, image 326 left, before R01) - read: not read, a hole; checked: image, decode; image (readers A and B and the reviewer see a single 9 at the crease and nothing after it), decode (the word begun there ends on this page as u-se; *Hause* wants 91); the second digit is in the binding
- 87.16.22.123.18.67.28 (R14, 4th to 10th groups) - read: as written (*gechrieben*), a hole; checked: image, decode, transcription; image (readers A and B agree at every group), decode (*geschrieben* without its s), transcription (Mike German has the same seven groups); the digits are sure, the word lacks a letter
- 248 (R27, 5th group) - read: as written (*tausend*), a hole; checked: image, decode, transcription; image (readers A and B read 248), decode (the sense wants 284, *Cron*), transcription (Mike German has 248); a whole-word group two digits off

## Remaining gaps

- five words that do not read as written (use, gechrieben, rar, partisant, tausend) - blocker: illegible; the first lacks a group hidden in the binding of the facing page, and rar is a doubtful first digit under the clerk's line; gechrieben, partisant and tausend have sure digits and are the writer's own slips
- the sixth group of R19 (229 or 220, *weil*), the ink-filled middle digit of the fourth group of R04 (*daneben*) and the nineteenth group of R08 (735 or 235) - blocker: needs-physical-access; the scan does not settle them
- a person's check of the transcription against the image - blocker: needs-physical-access; the transcription is by AI sessions and no person compared it

Outside this text: the cipher on image 326 left and image 327 left, the other two pages with cipher of this despatch, is open under catalogue 1772.

## Escalation

- [x] siblings: the other pages of `targets/dorffler1682` are read with the same key; the rest of 19/100-103 is open
- [x] clear-pages: clear words stand in the lines and the clerk's interlinear decipherment is on the page
- [x] known-keys: the original key (Chifferklaver vol. 3, III:20) is the key applied, with the two values exchanged as accepted in round 32
- [x] print: Google Books and archive.org full text searched, no edition of the despatch found (see Prior-Print Check)
- [x] key-rebuild: not needed, the original key reads the cipher
- [x] retry: the six lines where the two blind passes differed were read by a third; an independent AI reviewer read the files against the image

## Credits

Key: Mike German (Steps Ventures), transcription of the original key, CC BY 4.0, and his transcription of the coded pages, from which this page was chosen. Layout and `decode.py`: minimumnz, `targets/dorffler1682` (PR #1439). Transcription, decipherment, reading and translation: Andrew Aymeloglu with Claude; contemporary decipherment: the interlinear hand on the page.
