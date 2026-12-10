# dorffler1683p386: Simon Dörffler to King Charles XI of Sweden, Warsaw, 18 June 1683, image 386 right (catalogue 1772)

> Round 32 (9 Dec 2026): filed in PR #1639 as its own folder (`dorffler1683p386`) and merged into `targets/dorffler1682/` (one key, one folder); this file is the contributor's NOTES.md, kept as written. The exchange of 223 and 225 was accepted and is now also in `dorffler1682/key_corrections.tsv`; the count and class used by the target are in `dorffler1682/NOTES.md` and `dorffler1682/profile.json`.

**Status:** Read with the known original Riksarkivet key (`key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0), with two of its values exchanged (`key_corrections.tsv`: 223 *wie*, 225 *wir*). 123 cipher words: 114 as the key gives them, 4 with a one-digit slip inside a word, 5 holes. Read share 118 of 123 (0.959). **This depends on the exchange.** With `key.tsv` as transcribed, *wieder* (three times) and *wie* (once) do not read and the share is 114 of 123 (0.927), read in part. The maintainers decide.

This is the last page of the despatch: the cipher ends in the middle of a sentence that runs on in clear to the subscription.

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 18 June 1683. The page begins inside a sentence (the facing page ends with 156, *der*). The earlier pages of the despatch, the left-hand page of image 386 among them, are not read here; they name the speaker whose advice this page reports.
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`), image `00386` (right)
  - Image 386: <https://sok.riksarkivet.se/bildvisning/R0003594_00386>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003594/manifest>
  - Licence: Riksarkivet Public Domain Mark (no images committed; linked only).
- **Contemporary witness:** the Stockholm chancery's interlinear decipherment stands above the cipher lines. It did not decide a digit in the frozen transcription. Compared afterwards, it has *Clausul*, *Littower*, *dem* and *Geschrey* at the four slips, *spargiren* and *Teuffel* where the cipher has *spargire* and *Teffel*, *das Geschrey* where the fifth slip would give *ein*, and no word at the hole *sake*.

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20.
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (CC BY 4.0); `key.tsv` is the file of `targets/dorffler1682/`, byte for byte.

## The key: 223 and 225

`key.tsv` is Mike German's transcription of the original key, byte for byte the file of `targets/dorffler1682/`. It has 223 *wir* and 225 *wie*. `key_corrections.tsv` exchanges the two, and `decode.py` applies both files. The grounds:

- The word list around them is alphabetical: 222 *wer*, 224 *will*, 226 *wür*. That puts *wie* at 223 and *wir* at 225.
- Use. In `research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl` (Mike German's one-pass transcription of the coded pages of 19/100-103 with the clerk's glosses), 223 with 156 (*der*) stands under the clerk's *wieder* or *wider* about 30 times, and 223 alone under *wie* nine times (*wie auch*, *wiewol*, *wie die Sache*). 225 with 17 (*d*) stands under *wird* seven times, 192.225 under *damit Wir*, and 151.225.16.97 under *auswircken*. No 223 stands under *wir* and no 225 under *wie*. The glosses there are rough and some lines have none.
- No image of the key is held here, so whether the exchange is in the key sheet or in the transcription is not known. It is an inference from order and use.

The other targets read with this key are not touched by this pull request. The maintainers decide whether the exchange is accepted and where it belongs.

## Prior-Print Check

Searched 9 Dec 2026: Google Books full text and archive.org full text for the despatch's distinctive phrases and names (Dörffler with Stallmeister Sapieha, Schwedischen Trouppen, Zierowski, Nostitz, Altona, Karl XI, Warschau). No edition of this despatch found. Dörffler's reports are cited from the archive (RA, Polonica) in Historisk tidskrift 1895, Karolinska förbundets årsbok 1950 and H. Droste, Im Dienst der Krone (2006); Urkunden und Actenstücke zur Geschichte des Kurfürsten Friedrich Wilhelm mentions him in Brandenburg reports. The calendars named in the checker (CSP, Bain, Forbes, Fraknoi, Nuntiaturberichte, Politische Correspondenz) do not cover Swedish despatches from Poland and were not searched.

## What it says

Sapieha, the Lithuanian Master of the Horse, has signed with a clause that Swedish troops are to be allowed no passage through Lithuania. The advice Dörffler then reports: Charles XI should have it given out everywhere that he means to come to Poland's help against the Turk with a considerable force; the King of Poland could take his ground on that and bring the Lithuanians to allow the march; once the troops were in Poland it could be said that, Brandenburg and Denmark having taken up arms against Sweden, they must turn back to meet the invasion; and under that pretext the expedition to Prussia could go forward. Tomorrow Dörffler goes with him to Villa Nova (taken to be Wilanów, John III Sobieski's residence; not checked) to learn how the King is minded.

## Contributor

Andrew Aymeloglu (<https://github.com/aaymeloglu>), with Claude (Claude Code sessions): blind transcription passes, key application, reading and translation by AI sessions. Two independent AI reviews before submission, read-only, files against the images: Codex (OpenAI) and Gemini 4 Neon through Antigravity. No person compared the transcription with the image. The same work is in <https://github.com/aaymeloglu/unsolved-ciphers/tree/main/dorffler-1683>.

## Method

See `VERIFY.md`. In short: two passes of the whole page, a third on the disputed lines, majority rule fixed and the text frozen and hashed before decoding (`work/transcription.txt`); `transcription_1683-06-18.txt` is that text with one reading per group. The slips are not altered in the transcription, so `decryption_1683-06-18.txt` is the unedited output of `key.tsv` with `key_corrections.tsv`; the reading marks them.

## Marks in the reading

The clear words of the main hand stand in the lines, are loosely read and are not counted; they are in {braces}, as in the transcription. A word in [brackets] is one the key gives only with one digit changed, inside a word whose other groups the key reads (the one-digit-slip rule). [?word] is a hole with the word the sense or the clerk's line suggests; [?] a hole with none. E. K. Mt. is one code group (295) and is counted as three words, as in `targets/dorffler1682`. The four slips: [Clausul] for clau-gegen-l (170 for 130), [Littawer] for möcht-t-ta-we-r (193 for 103), [Geschrey] for geschrex (37 for 38), [dem] for g-m (47 for 77). Mike German's transcription has 130 and 77 at the first and last, so those two may be this transcription's misreadings and not the writer's slips; the word is the same either way. The five holes: [?Littausche] (the key output is *ttausche*), [?dorten] (*dortern*), [?spargiren] (*spargire*), [?] (*sake*), [?ein] (*ta*; 131 is one digit from 231, *ein*, but the group is a whole word, and the clerk has *das*). *Teffel* is counted as read: the spelling is attested (Frühneuhochdeutsches Wörterbuch, s.v. Teufel).

## Transcription doubts

Independent transcription: Mike German's one-pass transcription of the same page(s) (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`), made before this one and not seen by the readers, agrees with `transcription_1683-06-18.txt` on 343 of 352 groups. What it has at each doubt is given below.

- 170 (R02, 3rd group) - read: 130 (su); checked: image, decode, transcription; image (the frozen majority reading is 170), decode (c-la-u-gegen-l > clausul; the clerk's line reads clausul), transcription (Mike German's one-pass transcription has 130); one-digit slip inside a word, transcription keeps 170
- 193 (R11, 6th group) - read: 103 (li); checked: image, decode, transcription; image (the frozen majority reading is 193), decode (möcht-t-ta-we-r > Littawer; the clerk's line reads Littower), transcription (Mike German's one-pass transcription has 183); one-digit slip inside a word, transcription keeps 193
- 131 (R14, 11th group) - read: 231 (ein); checked: image, decode, transcription; image (the frozen majority reading is 131), decode (ta > ein), transcription (Mike German's one-pass transcription has 131); one digit from the value wanted, but the group is a whole word, so it is counted as a hole; transcription keeps 131
- 37 (R14, 17th group) - read: 38 (y); checked: image, decode, transcription; image (the frozen majority reading is 37), decode (ge-s-c-h-re-x > Geschrey), transcription (Mike German's one-pass transcription has 37); one-digit slip inside a word, transcription keeps 37
- 47 (R16, 11th group) - read: 77 (de); checked: image, decode, transcription; image (the frozen majority reading is 47), decode (und g-m > und dem; the clerk's line reads dem), transcription (Mike German's one-pass transcription has 77); one-digit slip inside a word, transcription keeps 47
- 66 or 67 (R02, 11th group) - read: 67 (be); checked: image, decode, transcription; image (readers B, C), decode (unter-s-c-h-ri-e-be-n), transcription (Mike German's one-pass transcription has 67); probable
- 64 or 61 (R02, 23rd group) - read: 61 (u); checked: image, decode, transcription; image (readers A, B, C), decode (t-ro-u-p-pe-n), transcription (Mike German's one-pass transcription has 61); probable
- 40 or 48 (R05, 5th group) - read: 48 (h); checked: image, decode, transcription; image (reader A's second reading), decode (da-ma-h-l-s), transcription (Mike German's one-pass transcription has 40); probable
- 295 or 95 (R09, 7th group) - read: 95 (hu); checked: image, decode, transcription; image (reader C), decode (zu hu-l-f), transcription (Mike German's one-pass transcription has 95); probable
- 78 or 38 (R19, 19th group) - read: 38 (y); checked: image, decode, transcription; image (reader A's second reading), decode (se-y), transcription (Mike German's one-pass transcription has 38); probable
- 34.131.35.33.16.92 (R01, 1st to 6th groups) - read: as written (*ttausche*), a hole; checked: image, decode; image (all passes; the facing page ends with 156, *der*, and nothing is visible after it before the binding, though a group hidden in the fold cannot be excluded), decode (the *Li* of *Littausche* is not seen); the digits are sure, the word lacks a syllable
- 161.18.32.28 (R04, 3rd to 6th groups) - read: as written (*dortern*), a hole; checked: image, decode; image (all passes and both reviewers read 161.18.32.28), decode (*dorten* with a letter too many); the digits are sure, the word is not
- 33.116.58.88.122 (R07, 1st to 5th groups) - read: as written (*spargire*), a hole; checked: image, decode; image (first group 33, 38 or 88 by reader; the rest agreed), decode (the clerk has *spargiren*; the final n is not written); the word lacks a letter
- 126 or 176, then 97, 67 or 07 (R12, 1st and 2nd groups) - read: 126.97 (*sake*), a hole; checked: image, decode; image (the readers' alternatives stand in work/transcription.txt), decode (no reading gives a word; the clerk has none here); not read

## Remaining gaps

- five words that do not read as written (ttausche, dortern, spargire, sake, ta) - blocker: illegible; ttausche, dortern and spargire have sure digits and lack or add a letter, and may be the writer's own slips; sake and ta are doubtful digits under the clerk's line
- the exchange of 223 and 225 against the key sheet - blocker: needs-physical-access; no image of the key is held here
- a person's check of the transcription against the image - blocker: needs-physical-access; the transcription is by AI sessions and no person compared it

Outside this text: the earlier pages of the despatch of 18 June 1683 are open under catalogue 1772.

## Escalation

- [x] siblings: `targets/dorffler1682` (two pages) and `targets/dorffler1689` read with the same key; the rest of 19/100-103 is open
- [x] clear-pages: clear words stand in the lines and the clerk's interlinear decipherment is on the page; compared afterwards
- [x] known-keys: the original key (Chifferklaver vol. 3, III:20) is the key applied, with two values exchanged (above)
- [x] print: Google Books and archive.org full text searched, no edition of the despatch found (see Prior-Print Check)
- [x] key-rebuild: not needed, the original key reads the cipher
- [x] retry: the lines where the two blind passes differed were read by a third; two independent AI reviewers read the files against the image

## Credits

Key: Mike German (Steps Ventures), transcription of the original key, CC BY 4.0, and his transcription of the coded pages, from which this page was chosen. Layout and `decode.py`: minimumnz, `targets/dorffler1682` (PR #1439). Transcription, decipherment, reading and translation: Andrew Aymeloglu with Claude; contemporary decipherment: the Stockholm chancery.
