# dorffler1689p540: Simon Dörffler to King Charles XI of Sweden, Warsaw, 22 July 1689, images 540 right and 541 left (catalogue 1773)

> Round 32 (9 Dec 2026): filed in PR #1640 as its own folder (`dorffler1689p540`) and merged into `targets/dorffler1689/` (one key, one folder); this file is the contributor's NOTES.md, kept as written. The exchange of 223 and 225 was accepted and is now also in `dorffler1689/key_corrections.tsv`; the count and class used by the target are in `dorffler1689/NOTES.md` and `dorffler1689/profile.json`.
>
> 10 Dec 2026: `targets/dorffler1689/` was merged into `targets/dorffler1682/` (the maintainer's decision: one key, one folder); this folder is now `targets/dorffler1682/p540/`, and `dorffler1689/...` above and below means `dorffler1682/...` (the key files were identical and were kept once).

**Status:** Read in part with the known original Riksarkivet key (`key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0), with two of its values exchanged (`key_corrections.tsv`: 223 *wie*, 225 *wir*). 121 cipher words: 105 as the key gives them, 8 with a one-digit slip inside a word, 8 holes. Read share 113 of 121 (0.934), under the read bar. The sense is continuous and the clerk's line has the word wanted at seven of the eight holes.

Two of the eight holes are one digit from the word wanted but are whole-word groups, which the slip rule does not take: 123 for 223 (*wie*) and 117 for 317 (*König*). A third is a digit hidden in the binding fold (31?, *Holstein* is 314). If the maintainers count those three, the share is 116 of 121 (0.959).

All the cipher of this despatch is on these two pages.

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 22 July 1689. A different despatch from the one in `targets/dorffler1689` (17 May 1689).
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`), images `00540` (right) and `00541` (left)
  - Image 540: <https://sok.riksarkivet.se/bildvisning/R0003596_00540>
  - Image 541: <https://sok.riksarkivet.se/bildvisning/R0003596_00541>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003596/manifest>
  - Licence: Riksarkivet Public Domain Mark (no images committed; linked only).
- **Contemporary witness:** the Stockholm chancery's interlinear decipherment stands above the cipher lines. It did not decide a digit in the frozen transcription. Compared afterwards (by the two AI reviewers; the readers' own records of it in `work/blind/` are rougher), it has the expected word at the slips and at seven of the eight holes; it has no word at *selbst*.

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20.
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (CC BY 4.0); `key.tsv` is the file of `targets/dorffler1682/`, byte for byte.

## The key: 223 and 225

`key.tsv` is Mike German's transcription of the original key, byte for byte the file of `targets/dorffler1682/`. It has 223 *wir* and 225 *wie*. `key_corrections.tsv` exchanges the two, and `decode.py` applies both files. The grounds:

- The word list around them is alphabetical: 222 *wer*, 224 *will*, 226 *wür*. That puts *wie* at 223 and *wir* at 225.
- Use. In `research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl` (Mike German's one-pass transcription of the coded pages of 19/100-103 with the clerk's glosses), 223 with 156 (*der*) stands under the clerk's *wieder* or *wider* about 30 times, and 223 alone under *wie* nine times (*wie auch*, *wiewol*, *wie die Sache*). 225 with 17 (*d*) stands under *wird* seven times, 192.225 under *damit Wir*, and 151.225.16.97 under *auswircken*. No 223 stands under *wir* and no 225 under *wie*. The glosses there are rough and some lines have none.
- No image of the key is held here, so whether the exchange is in the key sheet or in the transcription is not known. It is an inference from order and use.

The other targets read with this key are not touched by this pull request. The maintainers decide whether the exchange is accepted and where it belongs.

Neither code occurs on these two pages as written. The exchange matters here only for the hole *wie*: the ink has 123, one digit from 223.

## Prior-Print Check

Searched 9 Dec 2026: Google Books full text and archive.org full text for the despatch's distinctive phrases and names (Dörffler with Stallmeister Sapieha, Schwedischen Trouppen, Zierowski, Nostitz, Altona, Karl XI, Warschau). No edition of this despatch found. Dörffler's reports are cited from the archive (RA, Polonica) in Historisk tidskrift 1895, Karolinska förbundets årsbok 1950 and H. Droste, Im Dienst der Krone (2006); Urkunden und Actenstücke zur Geschichte des Kurfürsten Friedrich Wilhelm mentions him in Brandenburg reports. The calendars named in the checker (CSP, Bain, Forbes, Fraknoi, Nuntiaturberichte, Politische Correspondenz) do not cover Swedish despatches from Poland and were not searched.

## What it says

A royal rescript has told Dörffler to go carefully in what touches the Elector of Brandenburg's interest at the Polish court and to hold back what he had earlier said in the Elector's favour. He had already thought it needless to say more, having learned what the lords and the King declared on the security of Ducal Prussia to the Elector's ministers at the last diet. Six weeks ago the Imperial minister in Stockholm, Count Nostitz, told Baron Zierowsky that Brandenburg's conduct in the Holstein affair looked suspect to Sweden; that distrust is now lifted by the treaty concluded at Altona. The men are taken to be Johann Christoph Zierowsky (Imperial resident in Poland) and Anton Johann von Nostitz (Imperial ambassador at Stockholm); the Altona settlement of 1689 restored the Duke of Holstein-Gottorp. Zierowsky and Altona are from the contributor's AI session's own knowledge and were not checked.

## Contributor

Andrew Aymeloglu (<https://github.com/aaymeloglu>), with Claude (Claude Code sessions): blind transcription passes, key application, reading and translation by AI sessions. Two independent AI reviews before submission, read-only, files against the images: Codex (OpenAI) and Gemini 4 Neon through Antigravity. No person compared the transcription with the image. The same work is in <https://github.com/aaymeloglu/unsolved-ciphers/tree/main/dorffler-1689>.

## Method

See `VERIFY.md`. In short: two passes of both pages, a third on the disputed lines, majority rule fixed and the text frozen and hashed before decoding (`work/transcription.txt`); `transcription_1689-07-22.txt` is that text with one reading per group. The slips are not altered in the transcription, so `decryption_1689-07-22.txt` is the unedited output of `key.tsv` with `key_corrections.tsv`; the reading marks them.

## Marks in the reading

The clear words of the main hand stand in the lines, are loosely read and are not counted; they are in {braces}, as in the transcription. A word in [brackets] is one the key gives only with one digit changed, inside a word whose other groups the key reads (the one-digit-slip rule). [?word] is a hole with the word the sense or the clerk's line suggests; [?] a hole with none. E. K. Mt. is one code group (295) and is counted as three words, as in `targets/dorffler1682`. The eight slips: [gesprochen], [sprechen], [in], [Zierowski], [vorgekommen], [Weitrung], [einmahl], [glücklich]; the least sure is 56 for 58 in *Weitrung*. Mike German's transcription has 18 where this one has 16 in *Zierowski*, so that one may be this transcription's misreading. At the two whole-word holes it has 123 and 117, as here; at the fold it has 311. The eight holes, with the key output: [?wie] (*ri*), [?König] (*pe*), [?selbst] (*zwischenst*), [?letzten] (*letxrn*), [?Minister] (*minirte*), [?Holsteinschen] (*q*schen), [?Tractaten] (*tgctaten*), [?gehoben] (*gehodan*). *Churfürst Brandenburg Conduite* stands as the key gives it (261 and 269 are the bare names).

## Transcription doubts

Independent transcription: Mike German's one-pass transcription of the same page(s) (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`), made before this one and not seen by the readers, agrees with `transcription_1689-07-22.txt` on 330 of 340 groups. What it has at each doubt is given below.

- 36 (R06, 1st group) - read: 33 (s); checked: image, decode, transcription; image (the frozen majority reading is 36), decode (ge-w-p-ro-c-he-n > gesprochen; the clerk's line reads gesprochen), transcription (Mike German's one-pass transcription has 36); one-digit slip inside a word, transcription keeps 36
- 57 (R08, 10th group) - read: 56 (p); checked: image, decode, transcription; image (the frozen majority reading is 57), decode (s-q-re-c-he-n > sprechen; the clerk's line reads sprechen), transcription (Mike German's one-pass transcription has 57); one-digit slip inside a word, transcription keeps 57
- 123 (R11, 1st group) - read: 223 (wie); checked: image, decode, transcription; image (the frozen majority reading is 123), decode (ri auch der König > wie auch der König (223 is wie, see key_corrections.tsv); the clerk's line reads wie), transcription (Mike German's one-pass transcription has 123); one digit from the value wanted, but the group is a whole word, so it is counted as a hole; transcription keeps 123
- 117 (R11, 4th group) - read: 317 (könig); checked: image, decode, transcription; image (the frozen majority reading is 117), decode (pe > König; the clerk's line reads König), transcription (Mike German's one-pass transcription has 117); one digit from the value wanted, but the group is a whole word, so it is counted as a hole; transcription keeps 117
- 84 (R11, 9th group) - read: 54 (n); checked: image, decode, transcription; image (the frozen majority reading is 84), decode (i-fo > in; the clerk's line reads in), transcription (Mike German's one-pass transcription has 84); one-digit slip inside a word, transcription keeps 84
- 16 (L01, 9th group) - read: 18 (e); checked: image, decode, transcription; image (the frozen majority reading is 16), decode (Zi-c-ro-w-s-ki > Zierowski; the clerk's line reads Zierowsky), transcription (Mike German's one-pass transcription has 18); one-digit slip inside a word, transcription keeps 16
- 112 (L03, 15th group) - read: 212 (vor); checked: image, decode, transcription; image (the frozen majority reading is 112), decode (ne-ge-ko-m-me-n > vorgekommen; the clerk's line reads vorgekommen), transcription (Mike German's one-pass transcription has 112); one-digit slip inside a word, transcription keeps 112
- 56 (L06, 14th group) - read: 58 (r); checked: image, decode, transcription; image (the frozen majority reading is 56), decode (we-i-t-p-ung > Weitrung), transcription (Mike German's one-pass transcription has 56); one-digit slip inside a word, transcription keeps 56
- 54 (L07, 5th group) - read: 51 (l); checked: image, decode, transcription; image (the frozen majority reading is 54), decode (ein-ma-h-n > einmahl; the clerk's line reads einmahl), transcription (Mike German's one-pass transcription has 54); one-digit slip inside a word, transcription keeps 54
- 165 (L07, 14th group) - read: 105 (lu); checked: image, decode, transcription; image (the frozen majority reading is 165), decode (g-er-c-k-lich > glücklich; the clerk's line reads glücklich), transcription (Mike German's one-pass transcription has 185); one-digit slip inside a word, transcription keeps 165
- 24 or 34 (L02, 3rd group) - read: 34 (t); checked: image, decode, transcription; image (readers A, C), decode (ge-da-c-h-t), transcription (Mike German's one-pass transcription has 24); probable
- 24 or 28 (R02, 10th group) - read: 28 (n); checked: image, decode, transcription; image (reader A), decode (i-n-t-er-es-se), transcription (Mike German's one-pass transcription has 28); probable
- 177 or 127 (R05, 11th group) - read: 127 (se); checked: image, decode, transcription; image (reader B's second reading), decode (dess-se-n), transcription (Mike German's one-pass transcription has 127); probable
- 97 or 92 (R06, 5th group) - read: 92 (he); checked: image, decode, transcription; image (reader C), decode (c-he), transcription (Mike German's one-pass transcription has 92); probable
- 948 or 145 (R08, 8th group) - read: 145 (zu); checked: image, decode, transcription; image (reader C; the first glyph is under a clerk's stroke), decode (zu), transcription (Mike German's one-pass transcription has 141); probable
- 159 or 59 (R12, 3rd group) - read: 59 (s); checked: image, decode, transcription; image (readers A, B, C second reading; a blot stands before the 5), decode (securitati-s), transcription (Mike German's one-pass transcription has 59); probable
- 83 or 33 (R13, 17th group) - read: 33 (s); checked: image, decode, transcription; image (reader A's second reading), decode (er-s-c-hi-e-ne-n-e), transcription (Mike German's one-pass transcription has 83); probable
- 74 or 24 (R14, 17th group) - read: 24 (k); checked: image, decode, transcription; image (readers A, B), decode (er-k-la-re-t), transcription (Mike German's one-pass transcription has 24); probable
- 230 (R11, 5th group) - read: as written (*zwischen*-st), a hole; checked: image, decode; image (first reading 230, one reader also 280), decode (203, *selb*, is wanted: two digits exchanged; the clerk has no word here); not read
- 37.32 (R13, in *letxrn*) - read: as written, a hole; checked: image, decode; image (all passes), decode (39, z, and 132, te, are wanted: two errors in one word; the clerk has *letzten*); the digits are sure, the word is not
- 53.48.54.48.58.132 (L01, *minirte*) - read: as written, a hole; checked: image, decode; image (all passes), decode (58, r, where s is wanted, and the final r is missing; the clerk has *Minister*); the digits are sure, the word is not
- 31 and a stroke in the fold (L02, 16th group) - read: 31 (*q*), a hole; checked: image, decode; image (all three readers saw 31 and part of a further upright at the binding fold and none named the digit; one AI reviewer read it as a probable 4), decode (314 is *Holstein*, which the clerk has); a digit in the fold, not read
- 21 (L08, in *tgctaten*) - read: as written, a hole; checked: image, decode; image (all passes), decode (121, ra, is wanted: a digit dropped, which the slip rule does not take; the clerk has *Tractaten*); not read
- 76 (L09, in *gehodan*) - read: as written, a hole; checked: image, decode; image (all passes), decode (67, be, is wanted: two digits exchanged; the clerk has *gehoben*); the digits are sure, the word is not

## Remaining gaps

- five words garbled in the cipher itself (zwischenst, letxrn, minirte, tgctaten, gehodan) - blocker: illegible; the digits are agreed by all passes and no one-digit change gives the word, so they are taken as the writer's own errors
- two whole-word groups one digit from the word wanted (123 for 223 wie, 117 for 317 König) - blocker: illegible; the slip rule does not take a whole-word group
- the last group of L02 (31 and a digit in the fold, Holstein) - blocker: needs-physical-access; the digit is hidden in the binding fold of the scan
- a person's check of the transcription against the images - blocker: needs-physical-access; the transcription is by AI sessions and no person compared it

## Escalation

- [x] siblings: `targets/dorffler1682` (two pages) and `targets/dorffler1689` read with the same key; the rest of 19/100-103 is open
- [x] clear-pages: clear words stand in the lines and the clerk's interlinear decipherment is on the page; compared afterwards
- [x] known-keys: the original key (Chifferklaver vol. 3, III:20) is the key applied, with two values exchanged (above)
- [x] print: Google Books and archive.org full text searched, no edition of the despatch found (see Prior-Print Check)
- [x] key-rebuild: not needed, the original key reads the cipher
- [x] retry: the lines where the two blind passes differed were read by a third; two independent AI reviewers read the files against the image

## Credits

Key: Mike German (Steps Ventures), transcription of the original key, CC BY 4.0, and his transcription of the coded pages, from which this page was chosen. Layout and `decode.py`: minimumnz, `targets/dorffler1682` (PR #1439). Transcription, decipherment, reading and translation: Andrew Aymeloglu with Claude; contemporary decipherment: the Stockholm chancery.
