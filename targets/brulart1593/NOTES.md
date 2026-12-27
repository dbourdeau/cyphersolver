# Brulart de Sillery to the Duke of Nevers, March and July 1593: two letters in Nevers key no. 40

Status: no write-up. Satoshi Tomokiyo had already paired the key with these letters and given a value for each sign; results record and SOLVED_CATALOGUE row only, no page (24 Dec 2026).

**State:** both letters read with the period key sheet. The cipher is very short: 50 signs, 18 words, of which 16 are sure and 2 probable. This is not a first break: the key is a sheet of the time, and Satoshi Tomokiyo paired it with these letters and decoded the July cipher sign by sign before this work.

| Document | Where | Date | Cipher |
|---|---|---|---|
| f198 | BnF Français 3984 no. 98, f. 198r, [Gallica f364](https://gallica.bnf.fr/ark:/12148/btv1b9060633d/f364.item), address f365 | 25 July 1593 | 45 signs, 15 words, in 2 passages |
| f196 | BnF Français 3983 no. 101, f. 196r, [Gallica f337](https://gallica.bnf.fr/ark:/12148/btv1b9059406b/f337.item) | Solothurn, 28 March 1593 | 5 signs, 3 words |
| key | BnF Français 3995 no. 40, f. 75r, [Gallica f148](https://gallica.bnf.fr/ark:/12148/btv1b525085665/f148.item); cover f. 74r, f147; f149 is the blank back | cover: "+ Donchery 1591 20[?] Aoust, Chiffe" | 195 entries |

The writer signs "Brulart". The BnF inventory and Tomokiyo identify him as Nicolas Brulart de Sillery, the King's ambassador to the Swiss. The key sheet agrees: "Mr de Silery" (lix) is the only name on it with a drawn cross, and the same cross stands on the cover.

## What was known before

- **Satoshi Tomokiyo**, Cryptiana, ["Catalogue of Ciphers (Mainly Related to Duke of Nevers)"](https://cryptiana.web.fc2.com/code/nevers.htm) no. 40, and ["fr. 3974-3994"](https://cryptiana.web.fc2.com/code/league.htm): pairs key no. 40 with f. 198 and prints a value for each of its signs. For f. 196 he gives "D. de Savoye, d, e, s, Suisses", with the remark that this "does not sound right". He gives no running text, clear text or translation.
- The letters carry no decipherment of the time: no gloss between the lines or in the margin of either.
- A web search and the project's files showed no printed text. The *Mémoires de Nevers* (1665) were not paged through, so a print there is not excluded.
- Project: no target, issue or pull request; no catalogue number. `research/hunt_2026-12-21/fr_nl_de/held.json` lists f. 198 as held because of Tomokiyo's note.

## What is new here

1. Full transcription and translation of both letters, clear text included.
2. The complete key sheet as a file (`key.tsv`), transcribed twice.
3. Two differences from Tomokiyo's sign list for f. 198:
   - the fourth sign of the second passage is **35** (r), not 31 (i): "leur passage";
   - the end of the first line is read **xxvi** (Roy), not xx (Duke of Mantua) + 61 (soldiers): "un regiment de Suisses au Roy". This is probable, not sure; see below.
4. The March passage does make sense in its sentence: "On poursuit maintenant plus ouvertement pour [D. de Savoye] des [Suisses]", that is, Swiss troops were being sought for Savoy. The next sentence is about "ces pratiques" and about taking "pour nous ce qui seroit poursuivy pour autres".

## Content

In March Sillery warns from Solothurn that Savoy is openly seeking Swiss troops and that he can do nothing without money. In July he hopes soon to send one Swiss regiment to the King (probable), one to Provence and one to Dauphiné, tells Nevers so that he can use "their passage", and offers soldiers for the garrison of Nevers.

## System

Homophonic substitution with two to four signs a letter (figures and symbols; 57 signs), ten nulls, Arabic numbers 53-100 for ranks, peoples and provinces, Roman numerals x-iiii^xx ix for persons and towns. Oddities of the sheet: 95 stands for both Champaigne and Picardie (96 is missing); Guienne has 92 and 100; lxi-lxiiii are blank.

## Method and order of work

1. f. 198 was transcribed before the key sheet, Tomokiyo's page or any project file on the letter was opened: `passes/blind_transcription_f198.txt`, SHA-256 `1e838398567f6183827f5654baf0c10ff19d79015bd4bf8ecbf756a98b30401f`.
2. The key sheet was transcribed twice from different enlargements: `passes/key_pass1.tsv` (`ff4a9afb4961577ab5a36cd6c0e78dd80b0ac9b949dc8b45b5fe83ce4cf3d188`) and `passes/key_pass2.tsv` (`20793ff0fcd6b82491bbebe8f86be341dbb6543a1c94c42b8cc5e5b2b314d650`). The signs of all 195 entries agree; 5 values differ, four only in capitals or u/v and one in how a doubtful ending is given (xlii). Both passes are by the same reader minutes apart, so the agreement says little about shared errors.
3. Limits of the blind step: the sheet is easy to read, and the sense of f. 198 was already seen while the sheet was being transcribed, before the key files were hashed. The hash of the letter does come before the sheet was opened. The order rests on our own record.
4. Then `decode.py`, and after that Tomokiyo's pages and f. 196, which is therefore not blind.

Two signs of the blind file were changed after the key was known; both are marked `?` in `transcription_f198.txt` and count as probable, not sure.

## How much this proves

Little by itself, because the text is so short. `docs/_validate.py` returns "too short" (76 letters). In `control.py`, the sheet's key turns 12 of the 13 letter-spelled words into words of the period word list (the 13th is "regimen", without its t); 20,000 shuffled keys give 0.94 on average, 6 at best, and none reaches 12. The word limits are those of the reading, and the test includes the changed sign NAB, so it supports the pairing of key and letters, not each value. Only 21 of the 57 letter signs and 5 word signs occur; the rest of the sheet is untested here.

## Transcription doubts

- NAB? (f198 l. 17, after 37 32 18) - read: a blot, blind "TB?" (e); now NAB (n); checked: image, decode; the blot fills a triangular shape under a bar, which fits the sheet's sign for n as well as its sign for e. "un en Provence" matches "un en Daulfiné" later in the line. Probable. Tomokiyo also has n.
- xxvi? (f198 end of l. 16) - read: blind "xx 61"; now xxvi (Roy); checked: image, decode; the sheet writes v in a 6-like form. (By issue #3824 the open bowl proves nothing, because the sixes of 16, 26 and 36 are as open; that issue sees the curled v of the sheet in the xvii of f. 196 as well.) Against: the letter leaves a gap after xx, and the v in xvii of f. 196 has a different form. "au Duc de Mantoue soldatz" gives no sentence with what follows. Probable, from shape and context together.
- 35 (f198 l. 18, "leur") - read: 35; checked: image, decode; the same 5 as in 35 of l. 16. Sure.
- regimen (f198 l. 16) - read: 35 18 22 26 30 18 32 16; checked: image, decode; there is no sign for t between 32 and 16, so the writer left it out.
- Nevers (f198 l. 20, clear) - read: Nevers; checked: image; the capital is unusual, the other letters are clear. Probable.
- Cepo (f196 l. 4, clear) - read: Cepo; checked: image; a personal name with no other witness.
- xlii (key) - read: Mareschal de Mont[morency?]; checked: image; raised ending unclear. Not used in the letters.
- z (key, signs 52 and 29) - read: z; checked: image; the heading letter looks like a T, its place after y speaks for z. Not used in the letters.

## Remaining gaps

- The word sign at the end of l. 16 of f. 198 (Roy, probable): illegible beyond doubt on the microfilm copy; a look at the original would settle v against 6.
- The blotted sign in l. 17 of f. 198 (probable n): the same.
- Other letters in this key: Tomokiyo's list of fr. 3974-3994 and the BnF inventory entries marked "avec chiffre" gathered by the project name only these two for Sillery. The volumes were not paged through. Tomokiyo reports another cipher for a "Memoire de Mr de Silery" in fr. 3633 f. 122; it was not opened here.
- Whether the letters are printed in the *Mémoires de Nevers* (1665) or elsewhere: not settled.

## Files

`transcription_*.txt`, `key.tsv`, `decode.py` (writes `decryption_*.txt` and `validation.tsv`; `--check` compares), `reading_*.md`, `translation_*.md`, `control.py`, `passes/`.

## Credit

Pairing of key and letters, and the first sign-by-sign decode of f. 198: Satoshi Tomokiyo. Key: a sheet of the Nevers chancery, 1591. Transcription, reading and translation: KubaFracek with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz, 24 December 2026. No human palaeographer has checked it. Images: Gallica, BnF; none are stored here.
