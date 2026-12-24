# Seven General Staff telegrams to the military attaché at Athens, November 1915 to January 1916: a simultaneous and independent reading

Status: no write-up (parallel to PR #3548; the maintainers decide how the two are recorded). Six telegrams are read in part, one (f. 521) is decoded but not read. Catalogue 12028.

These are the seven telegrams of NARA RG 242, T1022, roll 854, ff. 280, 410, 443, 457, 477, 521 and 539. OrjanLax345 reads the same seven in PR #3548 (`athen1915-06` to `-12`). We read them on the same day without having seen his reading. This folder records what we had before his pull request was opened, with its errors. It makes no claim of priority and changes nothing in `targets/athen1915`.

243 of 286 words are sure by our own rule (85.0%). No person has checked the readings.

## What happened when

All times are UTC, 24 December 2026.

| Time | Event | Who can confirm it |
|---|---|---|
| 05:41 | #3490 and #3427 list the seven sheets as still open; the maintainers invite OrjanLax345 to send a second pull request | GitHub |
| 08:33 | Our transcription and rule are frozen | our local hashes only |
| 08:34 | Our earlier partial reading: 185 of 286 words sure. **It starts from the key table of PR #3490 by OrjanLax345** | our local files only |
| about 13:56 | We look up our 85 open groups in George Lasry's published book; 59 have a value | our local files only |
| 14:01 to 14:04 | Rule for the second pass hashed, sense test, final counts and text: 243 of 286 | our local hashes only |
| 14:05 | The text is sent to George Lasry by e-mail | **a third party** |
| 14:31 | PR #3548 is opened (commit 14:31:37) | GitHub |
| after 14:31 | We compare the two readings | this folder |

Only the e-mail of 14:05 can be confirmed by someone else. Our hashes have no outside timestamp. OrjanLax345's work was of course done before he opened his pull request; we do not know when.

"Independent" means that our reading was made before #3548 was public, and that ours was not public either. We had seen the comments of 05:41, so we knew that the sheets were open and that he had been invited; we did not know whether he had begun. It does not mean separate sources: both use George Lasry's book, and we started from OrjanLax345's key table for five other telegrams of the roll.

## Who did what

- **George Lasry**: the reconstruction of the code book, on which every reading here rests ([Satzbuch Mackensen](https://ww1ciphers.com/chapter/satzbuch-mackensen), [letter groups](https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups), The WWI Cipher Repository).
- **OrjanLax345**: PR #3490, with the key table we started from, the completed letter key, the page match 416 = 414 (68841 = *Pass-*) and the rule for telling 3 from 8; PR #3548, the parallel reading, and the corrections listed below.
- **Daniel Bourdeau**: catalogue entry 12028 and the survey of T1022 that located the frames and tied them to this code.
- **Brice Dudout, with Claude agents**: the transcription of these seven telegrams, the readings, the proposed values and the checks in this folder.

## Method

1. **Transcription.** One agent copied the groups from the screen of the NARA viewer. The repeats of ff. 410, 445, 457, 521 and 539 were compared by the same agent. Frames 280-281 and 477 have no repeat that we saw.
2. **Code.** Athens variant of the Yellow Mackensen Satzbuch: full stop = 25742; page = figures 4, 5, 1; line = figures 2, 3; `4nn92` is the number *nn*. A word beginning with `qe` is spelled in cipher letters.
3. **Earlier pass.** Only the key table of PR #3490. Controls: of 278 five-figure groups 172 have a value; the 119 other orders of the figures give 30 at most, and 1000 keys with random lines give 35 at most. This tests the code and the variant, not the sense.
4. **Second pass.** Our 85 open groups looked up in the published book. The rule and the exceptions were hashed after we had seen the values, so this pass was not blind.
5. **States.** *Sure*: a value from the book, or a cipher-letter word, that fits the sentence. *Probable*: our proposal, or a book value that does not fit well. *Open*: the rest. Only sure words count: 95% is "read", 60% "read in part", less is "decoded, not read".

## Result, as it stood at 14:04 UTC

A word is one code group or one word in cipher letters.

| Frames | Date | Sure, earlier pass | Sure, second pass | Sure / probable / open | State |
|---|---|---|---|---|---|
| 280-281 | 3 Nov 1915 | 26/57 (45.6%) | 44/57 (77.2%) | 44 / 5 / 8 | read in part |
| 410 | 29 Nov 1915 | 10/14 (71.4%) | 12/14 (85.7%) | 12 / 2 / 0 | read in part |
| 443-444, repeat 445 | 13 Dec 1915 | 55/86 (64.0%) | 75/86 (87.2%) | 75 / 11 / 0 | read in part |
| 457 | 16 Dec 1915 | 15/17 (88.2%) | 15/17 (88.2%) | 15 / 2 / 0 | read in part |
| 477 | 30 Dec 1915 | 48/59 (81.4%) | 56/59 (94.9%) | 56 / 2 / 1 | read in part |
| 521 | 14 Jan 1916 | 7/14 (50.0%) | 7/14 (50.0%) | 7 / 5 / 2 | decoded, not read |
| 539 | 18 Jan 1916 | 24/39 (61.5%) | 34/39 (87.2%) | 34 / 5 / 0 | read in part |
| All | | 185/286 (64.7%) | 243/286 (85.0%) | 243 / 32 / 11 | |

Without names the total is 224 of 266 (84.2%). Address and signature formulas raise all these figures.

## Our errors, found thanks to PR #3548

They are left in the text and in the counts above.

- **33995 (f. 539)** is a code group. We took it for a number in clear. OrjanLax345 reads it as **639** (page 953, the numbers 600 to 699): *Nr. röm. 6 - 639*.
- **0158 (f. 280)** is the sign of the past participle, so *er ... gereist*. We had left it open.

With these two corrections our count would be 245 of 287. We do not use that figure as ours.

OrjanLax345 also corrects three groups of his earlier key table (30753, 36553 and 38453, with 3 for 8). None of them stands in these seven telegrams.

## The two readings compared

Of 287 code groups, **274 have the same value in both readings**, 11 have a value given differently, one was copied differently and one is 33995. Of the 274, 242 are sure by our rule. The two transcriptions agree in 286 of 287 groups.

Agreement mostly shows that both sides copied the same figures and used the same book. It does not confirm the values separately.

`comparison_3548.tsv` lists every difference. The main ones:

- **78084 or 73084 (f. 443).** We have 78084 = *Schweiz*; he has 73084, an unknown place in *Sch-*. He worked from full-size scans, we from the screen. After #3548, another of our agents looked at f. 445 again, at screen resolution, and found that it supports the 8. The point is still open until someone checks the scan.
- **37153 (f. 477).** The same guess, *überwiesen*. The page (533 = 538) is his.
- **11448 + 03817 (f. 521).** He proposes a place, *Service*. We had no reading.
- **54078 (f. 280).** Open in both. His placing of the page weakens our guess *Konstantinopel*.
- **f. 457.** He gives it as read in full. We count it as read in part, because the word that matters, the telegraphic address, is made of three groups we only call probable (*Kraft-in-ob*).

## Remaining gaps

- 11 open words: 30637, 54078 (twice), 68336, 56068, 0158, 47241 and 65357 (f. 280), 37153 (f. 477), 11448 and 03817 (f. 521) - blocker: open-codes; #3548 gives 0158 and proposals for others
- 32 probable words - blocker: open-codes; our proposals, or book values that do not fit the sentence well

Six groups have a published value that seems loose in the sentence: 67427 *genutzt* (f. 443, where *zugesandt* would fit), 10215 *Bescheid* (f. 443, *Beschäftigten*?), 72254 *unserem* (f. 280, *unserer*), 56647 *sein* (f. 280, *seine*), 23013 *ausgesandt* (f. 280, *ausgeführt*?) and 83654 *unverzüglich* (twice in the middle of a sentence in f. 443). The sentence may be loose, not the book.

## Transcription doubts

- `f443`, "78084" - read: `78084`; checked: image, repeat on f. 445 at screen resolution, decode; #3548 has `73084`, not settled
- `f443`, "68811" - read: `68811`; checked: image, repeat on f. 445, decode; taken as a slip of the sender for `68841` (*Pass-*), as in #3548
- `f410`, "55949" - read: `55949`; checked: image, decode; perhaps `55849`; #3548 also has `55949`
- figures 3 and 8 - read: as in `frozen/TRANSCRIPTION.tsv`; checked: image, repeats where there are any; one reader for the text and the repeat

## Checks, including what failed

- **Guesses made before we saw the published values.** We had written down guesses for 20 groups. The book has 12 of them; 11 agree, allowing for endings. The wrong one is 13358, where we had *weiter* and the book has *wichtigst(e)*. The best of 10,000 shuffles among groups with the same initial letter gave 9. The guesses had used alphabetical position, so the test is not fully independent.
- **Sense.** A second AI model that had not seen the readings chose between the book value and a random one at 60 places: 51 right (85%; threshold 80%). It missed the only place in f. 457 (*Kraft*) and the only one in f. 521 (*Auto*). By our rule both words are therefore only probable.
- **An earlier version of that test gave away answers.** We replaced it before anyone took it (`frozen/ECART-C4.md`).
- **Not done.** No specialist in German of the period has checked the readings. We found no contemporary plaintext next to the telegrams.

## Files

| File | Content |
|---|---|
| `reading_de.md`, `translation_en.md` | German reading and English working translation, as they were at 14:04 UTC |
| `decryption.txt` | word for word, with the state of each word |
| `key_attested.tsv` | the 160 code groups of these seven telegrams, and no others, with page, line, value, source and state |
| `letter_pairs.tsv` | the letter pairs used here |
| `comparison_3548.tsv`, `compare_3548.py` | the differences from PR #3548, and the script that counts them |
| `verify_restes.py` | checks files and counts against each other (standard library only) |
| `frozen/` | our working files, unchanged and in French, with `SHA256SUMS` |

In `frozen/`, *sur* is sure, *irresolu* is open, *clair* is text in clear; `etat_v1` is the earlier pass and `etat_final` the state at 14:04 UTC. `TRANSCRIPTION.tsv` (`6149f37b…`) and `REGLE.md` (`2ebc182e…`) are those of 08:33 UTC; the other files are those of 14:01 to 14:04 UTC. `c4_feuille.py` writes the sheet of the sense test (SHA-256 `99a82757194e5955910eef9fadf5dc04bde79accf5e90711fb1033a89e16e7c9`) and `c4_note.py` its score (`4277fbe756ac7d3f15eaf1f62071f23802cdd4e30d675b85c4f7c024da9156c8`); run them on a copy, since `c4_feuille.py` and `final.py` write files.

The text sent at 14:05 UTC has the SHA-256 `2467c775694ca8b07dd6abd53e05de34dd52edaf3c26d1d4b56c099a12744eee`. It is not here in full, because it quotes neighbouring entries of the book that do not stand in these telegrams. The same holds for our lookup list (`229716c02d7ffd5b83eb238110cf191e05965e51b4cff02cf32fb1549721298c`) and our list of decisions (`205ef2b17bfb6c4e2318fcb828b69f233185407b6169cfebdc3eef1390fa14f5`). The key table we started from is `targets/athen1915/athen1915_key_attested.tsv` (`30cbc164b0729272ae2ec3dd20b26c8520f51119d8a1a0fb3b9f448467510ee3`).

## Images

NARA, RG 242, T1022, roll 854, NAID 336609854. We read the frames on the screen of the NARA viewer and downloaded none, so **we have no image hashes of our own**. The hashes below are those that OrjanLax345 gives in PR #3548 for the full-size TIFF files; we have not verified them. No image is in this folder.

| Frame | SHA-256 of the TIFF, from PR #3548 |
|---|---|
| [280](https://catalog.archives.gov/id/336609854?objectPage=280) | `196cee5ddaa82be2f907ffee461283c642dcf2dc180827213af71bceda95134d` |
| [281](https://catalog.archives.gov/id/336609854?objectPage=281) | `3c3ed0be6c2d6a623d6ded667a72257a32e14ac3170d0f716349752ebfcd3659` |
| [410](https://catalog.archives.gov/id/336609854?objectPage=410) | `30a2dafa0717d1fc6324767d69ac527975a030f7e1587a4388d79439746b9c2b` |
| [443](https://catalog.archives.gov/id/336609854?objectPage=443) | `3c76bf5d2a9053d90ab408890986bb7162e421a3ea0cb663fe6557756baa900d` |
| [444](https://catalog.archives.gov/id/336609854?objectPage=444) | `961224ba6aa57c7a26f28ac6d7cab64d8e5944b6266c37804cfc166d4298d5fe` |
| [445](https://catalog.archives.gov/id/336609854?objectPage=445) | `2fb75f9529959e04ffff31e7b4abd50ee4e0e733f57df1917a21ca7a7bd46626` |
| [457](https://catalog.archives.gov/id/336609854?objectPage=457) | `36cfdc227741c6160df79f13daa2a79264adf2c2279e1ff1babe20fa49b65fd5` |
| [477](https://catalog.archives.gov/id/336609854?objectPage=477) | `e92a98ce3d1dc274362c56eab1159f2f8a56104f28fcac93fde3c59a66ac3f21` |
| [521](https://catalog.archives.gov/id/336609854?objectPage=521) | `84b63ce7247ae2e6d82fcd887945fa79ded1b41e0e88a042b97beb8eab0b26b3` |
| [539](https://catalog.archives.gov/id/336609854?objectPage=539) | `0b03d7a8abd2b85d30852835215864de1bfa03e699f3eee6e9a8d6bf795e182e` |

## Escalation

- [x] siblings - the five other Athens telegrams of the roll, PR #3490
- [x] clear-pages - the sheets next to the telegrams were looked at; no draft or decipherment found
- [x] known-keys - the published Mackensen Satzbuch
- [ ] print - printed editions not searched
- [x] key-rebuild - no new page established here
- [x] retry - open words tried by alphabetical position and sentence

Prepared with Claude agents, for Brice Dudout.
