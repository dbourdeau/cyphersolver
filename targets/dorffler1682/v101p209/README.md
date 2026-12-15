# dorffler1684: Simon Dörffler to King Charles XI of Sweden, Kraków, 9 December 1684, image 209 right (Riksarkivet 19/101)

> Round 34 (10 Dec 2026): filed in PR #1734 as its own folder (`dorffler1684`) and merged into `targets/dorffler1682/` as document `1684-12-09-v101p209` (one key, one folder); this file is the contributor's NOTES.md, kept as written. Paths below that start `targets/dorffler1684/` are now `targets/dorffler1682/v101p209/`. The review is in `../NOTES.md`; the hole's blocker is there relabelled no-key-material.

**Status:** Read with the known original Riksarkivet key (`key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and `key_corrections.tsv` (223 *wie*, 225 *wir*), both byte for byte the files of `targets/dorffler1682/`. 46 cipher words: 45 as the key gives them, no slip, 1 hole. Read share 45 of 46 (0.978). No digit of the transcription is changed. The class is the reviewer's to set.

This is the one cipher passage of the despatch, all of it on one right-hand page. A despatch of the same day to the Chancellor carries the same passage (image 206 right); it was transcribed separately as a witness and gives the same 138 groups.

Volume 19/101 has no catalogue entry that I could find (catalogue 1772 is 19/100, 1773 is 19/102). `catalogue.json` is not touched here.

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Kraków, 9 December 1684. The first page has "9. Dec. 1684" at its head; the despatch closes on image 211 left with "Crakow d. 9. Decembr. Anno 1684", the royal address and Dörffler's signature.
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/101` (`R0003595`), image `00209` (right)
  - Image 209: <https://sok.riksarkivet.se/bildvisning/R0003595_00209>
  - Image 206 (the despatch to the Chancellor, witness): <https://sok.riksarkivet.se/bildvisning/R0003595_00206>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003595/manifest>
  - Licence: Riksarkivet Public Domain Mark (no images committed; linked only).
- **Contemporary witness:** a decipherment stands between the lines above the cipher on both pages. It did not decide a digit in the frozen transcription. Compared afterwards, it has *correspondentz* (209) and *correspondence* (206) at the hole, *enthaltenden* on both pages where the key gives *enthaltenden*, *sofort* run together on 209 and *so* / *forth* over a line break on 206.
- **The despatch to the Chancellor:** image 206 right opens a despatch to "Hochgebohrner H. Graf, Königlicher Raht und Canzler", marked as presented at Stockholm on 5 January 1685, closing on image 208 left with the same place, date and signature. Its opening and its cipher passage are those of the despatch to the King; the rest of the two letters was not compared.

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20.
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (CC BY 4.0); `key.tsv` and `key_corrections.tsv` are the files of `targets/dorffler1682/`, byte for byte.
- **223 and 225:** only 225 occurs, once, in 225.17 (*wird*; the hand between the lines has *wird* on both pages). With `key.tsv` alone it is *wied*, and 225 for 223 would then be a one-digit slip inside a word, so the count is 45 of 46 either way.

## Prior-Print Check

Searched 10 Dec 2026: Google Books full text and archive.org full text for the despatch's distinctive phrases and names ("Dörffler" with "Jaworow" and "Zolkiew"; "esclattire" with the two names; "Posten von Wien" with "Lemberg" and "sehr unrichtig eingelaufen"; "zu Lemberg sich aufhaltenden"; "Simon Dörffler" Resident). No edition or quotation of this despatch found. Dörffler is cited from the archive in Den svenska utrikespolitikens historia (1952), Karolinska förbundets årsbok 1950 and H. Droste, Im Dienst der Krone (2006). The calendars named in the checker (CSP, Bain, Forbes, Fraknoi, Nuntiaturberichte, Politische Correspondenz) do not cover Swedish despatches from Poland and were not searched.

## What it says

The clear opening of the despatch reports that the posts from Vienna and Lemberg come in irregularly, and that the court has moved the day the ordinary post leaves Lemberg from Wednesday to Monday, so that an answer to a letter now takes 14 days and not 8. The cipher gives the reason people assign: it is done so that the correspondence of the foreign ministers staying at Lemberg is somewhat delayed and the court has the advantage, because the court is by now unwilling to see that whatever is done and transacted at Jaworów or Żółkiew comes out in Vienna at once. (Jaworów and Żółkiew as residences of John III Sobieski, and Lemberg as Lwów, are my identifications.)

## Contributor

Andrew Aymeloglu (<https://github.com/aaymeloglu>), with Claude (Claude Code sessions): blind transcription passes, key application, reading and translation by AI sessions. Two independent AI reviews before submission, read-only, files against the images: Codex (OpenAI) and Gemini 4 Neon through Antigravity. No person compared the transcription with the image. The same work is in <https://github.com/aaymeloglu/unsolved-ciphers/tree/main/dorffler-1684>.

## Method

See `VERIFY.md`. In short: two blind passes of each page by separate pairs of readers, the counted page fixed beforehand, majority rule fixed and the text frozen and hashed before decoding (`work/transcription.txt`); `transcription_1684-12-09.txt` is that text with one reading per group. Nothing is altered, so `decryption_1684-12-09.txt` is the unedited output of `key.tsv` with `key_corrections.tsv`.

The page was chosen from Mike German's list of the coded pages: a right-hand page with the whole passage on it. His rough transcription of both pages and its decode were seen by the coordinating session before the freeze; the readers had neither.

## Marks in the reading

The clear words of the main hand that stand in the cipher lines, and the clear clause before them, are loosely read (after Mike German's rough transcription) and are not counted; they are in {braces}, as in the transcription. [?word] is a hole with the word the sense and the interlinear hand give. There is one: [?Correspondence], where the key output is *correrpondenhabe* (74 *co*, 32 *r*, 122 *re*, 58 *r*, 119 *po*, 28 *n*, 157 *den*, 172 *habe*). The word wants 59 (*s*) for 58, one digit off, and 72 (*ce*) for 172, a digit too many, which is more than the one-digit-slip rule allows. No word is read with a slip. The spelling of the reading is lightly normalised: umlauts are supplied (*hält*, *auswärtigen*, *möge*; the key output is *halt*, *ausswartigen*, *moge*, and both readers saw two ticks over 109, *mo*), *iaworow* is given a *J*, and nouns their capitals.

*sich enthaltenden* is counted as read: *sich enthalten* is the older word for *sich aufhalten* (Grimm, DWB, *enthalten* C 1: "sich enthalten, das heutige sich aufhalten", with Luther's "als ich zu Wartburg mich enthielt"), and the interlinear hand writes the same word. *so forth* is counted as two words; the interlinear hand has *sofort* run together on image 209 and *so* at the end of one line, *forth* at the start of the next, on image 206. As one word the count would be 44 of 45 (0.978).

## Transcription doubts

Independent transcription: Mike German's one-pass transcription of the same pages (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`, a model reading strips of each page), made before this one and not seen by the readers, agrees with `transcription_1684-12-09.txt` at 132 of 138 groups on image 209 (leaving out his row 21, which repeats row 22) and 128 of 138 on image 206. What it has at each doubt is given below. The second independent transcription is the pair of readers of image 206, who never saw image 209.

- 58 (R03, 18th group) - read: 58 (r), a hole with 172; checked: image, decode, transcription; image (both readers of 209 and both of 206 read 58; both reviewers read 58 on both pages), decode (co-r-re-r-po-n-den > the s of Correspondence wants 59), transcription (Mike German has 58 on both pages); the digits are sure, the word is not
- 172 or 112 (R03, 22nd group) - read: 172 (habe), a hole with 58; checked: image, decode, transcription; image (reader A of 209 allows 112; reader B and both readers of 206 read 172; both reviewers read 172 on both pages), decode (neither 172 habe nor 112 ne ends the word; ce is 72), transcription (Mike German has 172 on both pages); the digits are sure, the word is not
- 151 or 157 (R03, 1st group) - read: 151 (auss); checked: image, decode, transcription; image (both readers of 209 read 151 first; both readers of 206 read 151 with no alternative), decode (auss-wa-r-ti-ge-n), transcription (Mike German has 151); sure on the second page
- 33 or 133 (R03, 9th group) - read: 33 (s); checked: image, decode, transcription; image (reader A allows 133 for a pale stroke before it; reader B and both readers of 206 read 33), decode (mi-ni-s-t-re-s), transcription (Mike German has 33); sure on the second page
- 212 or 112 (R04, 17th group) - read: 212 (vor); checked: image, decode, transcription; image (both readers of 209 read 212 first; both readers of 206 read 212 with no alternative), decode (vor-zu-g), transcription (Mike German has 122 on 209 and 212 on 206); sure on the second page
- 109 or 119 (R05, 5th group) - read: 109 (mo); checked: image, decode, transcription; image (reader B allows 119; reader A and both readers of 206 read 109), decode (mo-ge), transcription (Mike German has 109); sure on the second page
- 22 or 27 (R05, 12th group) - read: 22 (h); checked: image, decode, transcription; image (reader B allows 27; reader A and both readers of 206 read 22), decode (me-h-r), transcription (Mike German has 22); sure on the second page
- 215 or 115 (R07, 13th group) - read: 215 (und); checked: image, decode, transcription; image (both readers of 209 read 215 first; both readers of 206 read 215 with no alternative), decode (gethan und gehandelt), transcription (Mike German has 215); sure on the second page
- 346 or 34 and 6 (R06, 3rd group) - read: 346 (wien); checked: image, decode, transcription; image (all four readers note the digits stand close with no dot they can see, and all four read 346; both reviewers read 346), decode (in Wien; 34 and 6 would give t and a null), transcription (Mike German has 346 on both pages); probable

## Remaining gaps

- one word that does not read as written (correrpondenhabe, for Correspondence) - blocker: illegible; the digits are sure on both pages (58 and 172) and the word wants 59 and 72, so the fault is the writer's and not a reader's
- a person's check of the transcription against the image - blocker: needs-physical-access; the transcription is by AI sessions and no person compared it

Outside this text: the other coded pages of 19/101 are open. On the left-hand pages looked at (images 219 and 223) the last group of many cipher lines is in the binding.

## Escalation

- [x] siblings: `targets/dorffler1682` and `targets/dorffler1689` read with the same key; the rest of 19/100-103 is open
- [x] clear-pages: clear words stand in the lines and an interlinear decipherment is on the page; compared afterwards. The despatch to the Chancellor of the same day (image 206) carries the same passage and was read separately
- [x] known-keys: the original key (Chifferklaver vol. 3, III:20) is the key applied, with the two values exchanged as accepted in round 32
- [x] print: Google Books and archive.org full text searched, no edition of the despatch found (see Prior-Print Check)
- [x] key-rebuild: not needed, the original key reads the cipher
- [x] retry: the two blind passes of the counted page agree at every group; a second pair of readers read the other despatch; two independent AI reviewers read the files against the images

## Credits

Key: Mike German (Steps Ventures), transcription of the original key, CC BY 4.0, and his transcription of the coded pages, from which this page was chosen and the clear words are taken. Layout and `decode.py`: minimumnz, `targets/dorffler1682` (PR #1439). Transcription, decipherment, reading and translation: Andrew Aymeloglu with Claude; contemporary decipherment: the interlinear hand on both pages.
