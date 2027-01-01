# giers1900: five telegrams of the Russian minister in Peking to the admirals off Taku, 30 May - 7 June 1900

Status: read in part, open avenues (205 of 232 words by the strict count).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

German Foreign Office, Political Archive (PAAA), RZ 201/18497, images 627-628, 650-651, 669-670, 675-676 and 684-685: forms of the Peking telegraph office, sent by Mikhail Giers. We have not seen the images. They are not copied here. The sources of the five transcriptions are in [INPUTS.md](INPUTS.md).

**Transcription and analysis: George Lasry**, The WWI Cipher Repository, where the five telegrams stand as not deciphered (24 December 2026): [627](https://www.ww1ciphers.com/message/paaa-rz201-18497-img627), [650](https://www.ww1ciphers.com/message/paaa-rz201-18497-img650), [669](https://www.ww1ciphers.com/message/paaa-rz201-18497-img669), [675](https://www.ww1ciphers.com/message/paaa-rz201-18497-img675), [684](https://www.ww1ciphers.com/message/paaa-rz201-18497-img684). He had found that four alphabets are used in turn and that the turn starts again after every word in clear. The key and the readings are ours.

## Key
One alphabet, the Latin letters set out in Cyrillic order ([key.tsv](key.tsv)):

```
plain   а б в г д е ж з и к л м н о п р с т у ф х ц ч ш щ я
cipher  a b w g d e v z i k l m n o p r s t u f h c x q y j
```

Each letter is replaced by the one 1, 7, 3 and 8 places further on, in turn, cyclically. George Lasry's four alphabets are this one in four positions. The plaintext writes и for й and ы, у for ю, leaves out ь and ъ, and sometimes writes a double letter once.

In image 650 the key jumps ahead one, one and two places at letters 16, 71 and 181, each time at the start of a group of five. **The text runs on at these places: no letter is missing.** Whether the clerk skipped, or something on the form explains it, needs the image.

`python decrypt.py --check` replays the five outputs.

## Readings
| Image | Date | To | Words | Holes | Read | |
|---|---|---|---|---|---|---|
| 627 | 30 May | Veselago, Tongku | 34 | 8 | 76.5% | [Russian](reading_627.md) · [English](translation_627.md) · [cipher](transcription_627.txt) · [output](decryption_627.txt) |
| 650 | 2 June | Veselago, Taku | 45 | 3 | 93.3% | [Russian](reading_650.md) · [English](translation_650.md) · [cipher](transcription_650.txt) · [output](decryption_650.txt) |
| 669 | 4 June | Veselago, Taku | 54 | 3 | 94.4% | [Russian](reading_669.md) · [English](translation_669.md) · [cipher](transcription_669.txt) · [output](decryption_669.txt) |
| 675 | 5 June | Veselago, Taku | 56 | 9 | 83.9% | [Russian](reading_675.md) · [English](translation_675.md) · [cipher](transcription_675.txt) · [output](decryption_675.txt) |
| 684 | 7 June | Giltebrandt, Taku | 43 | 4 | 90.7% | [Russian](reading_684.md) · [English](translation_684.md) · [cipher](transcription_684.txt) · [output](decryption_684.txt) |
| **All** | | | **232** | **27** | **88.4%** | |

Cipher words only. A hole is any word with a letter corrected or supplied, a supplied word, or a doubtful one. Of the 27, seven are the word *в* ("in"), absent from the cipher, 19 are words with one letter wrong or left out, and one is doubtful.

- **627**: do not leave before the landing parties are in Peking; the train must be ready at Tientsin tomorrow morning.
- **650**: at the Belgian minister's request, send Cossacks for thirty Europeans who have fled from Paotingfu.
- **669 and 675**: the text of the telegram the ministers agreed to send to their governments. The two are close but not identical: 675 leaves out "in Peking" once and has "may be", "other" and "those", which 669 lacks.
- **684**: seventy-five more sailors, the gun left at Tientsin, and a detachment for the Tientsin colony.

## The telegram of 4 June in print
Its substance was already known. We know of two versions in print:

- Pichon to Delcassé, no. 41, dated 3 June 1900 ([*Documents diplomatiques, Chine 1899-1900*, p. 30](https://archive.org/details/documentsdiplom37trgoog/page/n55)). He says that his colleagues are sending the same telegram. It has the same points in the same order: shut up in Peking, railway and telegraph cut, the insurrection master of the capital, instructions to the admiral in concert with the other squadrons, to free Peking.
- Conger to the Secretary of State, 4 June 1900 ([FRUS 1900, p. 141](https://history.state.gov/historicaldocuments/frus1900/d117)), without the insurrection.

This supports the key from outside: neither text was used to find it. **We have not searched Russian editions, so the Russian text may well be in print**, and so may the three other telegrams.

## Transcription doubts
We worked from the transcription only. These letters are wrong or absent for the sense; the image may settle them.

- 627 - read: затр[у]днении, деса{+н}тов, у{+х}одит, заяв[и]ли, б{+и}т, г{+о}тов; checked: decode (image not seen by the project); the key stays in step after the two absent letters, so they were left out before enciphering
- 650 - read: тридцат{+и}, {+в} before Тянцзин, е{+в}ропеици; checked: decode (image not seen by the project)
- 675 - read: {+д}ругими, послани{+к}ами, {+П}екине, сро{+ч}но, инст{+р}укциями, {+в}извани, об{+с}тоятелствами; checked: decode, transcription (image not seen by the project); 669 has the right letter in all seven
- 684 - read: матросо{+в}, воз{+м}ожност, Тян[ц]зине; checked: decode (image not seen by the project); one letter each

## Remaining gaps
- охрании (684, last words) - blocker: workable. Probably *охранный* with one н, "a guard detachment"; the blind reader left it open. Proposed when this folder was prepared.
- the 19 words with a letter wrong or left out, and the seven absent *в* - blocker: workable. They need the images.
- the three jumps of the key in 650 - blocker: workable. The same.

The names Раден and Вогаку are as the key gives them, and count as read. We take them for Baron Rahden, in command of the Russian sailors in Peking, and Colonel Vogak, the Russian military agent; no source is cited here.

## Open avenues
1. Check the letters above on the images.
2. Look for the telegrams in Russian print and in the Russian archives.
3. Have the Russian read by someone who knows the language of the period. No person has checked it.

## Escalation
- [x] siblings - the five telegrams are the whole of this series on George Lasry's site; the legation's other telegrams there are in codes
- [x] clear-pages - clear words on the forms used; a sibling copy (669 against 675) compared
- [x] known-keys - no key known for this system
- [x] print - French and American volumes searched; two web searches in Russian for the texts of images 650 and 684 at the review (24 Dec 2026) found no printed text; the printed Russian document collections themselves were not opened (Open avenues, 2)
- [x] key-rebuild - done
- [ ] retry - needs the images

## Prior work
On 24 December 2026 we found no reading of these five telegrams on George Lasry's site, in this repository (main, pull requests, issues) or in web searches. DECODE was not consulted directly. Issue #3531 reads two Japanese telegrams of the same volume (images 584 and 600), in another system.

The five transcriptions are copied with George Lasry's agreement of 24 December 2026; the cap of 50 in [research/ww1ciphers_full_cases](../../research/ww1ciphers_full_cases/README.md) does not apply to solved messages.

Tests: [verification/README.md](verification/README.md).
