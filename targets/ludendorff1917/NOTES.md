# Chef des Admiralstabs to Ludendorff, 17 December 1917 (catalogue 12036)

Status: in progress. Decoded in part, not read. 77 of 95 code groups (81.1%) have a word with some support (18 of them George Lasry's values, counted 31 Dec 2026), 26 an uncertain word, 10 none.
Key state: partial. The change inside the groups is known; of the code book only two numbers are known entries.

NARA RG 242, microfilm T1022, roll 948, frames 787-789 ([catalogue](https://catalog.archives.gov/id/336699062?objectPage=787)), K.Z. 75811, B 43721 B IV. German clear text with 95 five-figure groups for the important words. The images are linked, not copied.

[Groups](transcription.txt) · [every group with its grade](groups.tsv) · [values](key.tsv) · [output](texts/decryption.txt) · [German draft](texts/reading.md) · [English draft](texts/translation.md)

## What it seems to say

The chief of the naval staff sets out why the navy wants a base in Flanders after the war, and how: by lease, with a frontier drawn west of Ostend and along the canal to Bruges, and with Belgium occupied until then. The subject is sure from the clear text and the known entries. The details are proposals.

## The code

The code book is the *Verkehrsbuch* (VB). The last two figures of a VB number are put in front: VB 46853 (*Kanal*) is sent as 53468. George Lasry's WWI Cipher Repository describes this as [Code IIa](https://www.ww1ciphers.com/chapter/verkehrsbuch-transposition-within-a-codegroup). Gustav Fagerlind found it here from the middle figure, which is 1 to 6 in all 77 different groups.

## How the words were found

| Grade | Meaning | Groups |
|---|---|---|
| K | known entry: *Kanal*, *Ostende* (twice) | 3 |
| B | the context fits, and the word falls between two known entries in the alphabet | 56 |
| C | context only, uncertain | 26 |
| - | unread | 10 |

The known entries are George Lasry's values, as quoted in [kz2208](../kz2208/NOTES.md), [brugge1914](../brugge1914/NOTES.md) and [dresden1913](../dresden1913/NOTES.md) and on two pages of his site ([Kanal](https://www.ww1ciphers.com/message/tna-adm223-780-19151007-bnr553-vb), [Ostende](https://www.ww1ciphers.com/message/nara-rg242-t1022-r1122-0764-vb)). His tables are not copied.

## What was checked

- The review of 25 December 2026 ran the rule on all 95 groups: every VB number is right. The groups are the same as our own transcription of 22 December (nara242b-004).
- All proposed words stand in alphabetical order within the two parts of the book (places, then the rest). The words were chosen under this order, so this is no independent proof.
- The frames were not opened again. No person has checked the words.

## Transcription doubts

- group 50, 93286 written under a struck 68671 - read: 93286; checked: image (second reader, 22 December 2026).

## Remaining gaps

- 26 uncertain and 10 unread groups - blocker: workable (more VB values from other telegrams; 10043, 13900, 28693, 29848, 42952, 44875, 52451, 55089, 66522 have no word)
- 13900 - blocker: workable (*deutsch* fits the sentence; the contributor rejects it, because *Dover* and *Dünkirchen* come before 13900)

## Escalation

- [x] siblings: kz2208, brugge1914 and dresden1913 used for the neighbours
- [x] clear-pages: no clear copy found on ff. 770-800 or by number in rolls 660-1033
- [ ] known-keys: check the proposed words against all VB values on the WWI Cipher Repository
- [ ] print: memorandum B 36232 of 28 October 1917 to the Chancellor, for the same demands in clear
- [ ] key-rebuild: more VB numbers from other telegrams in Code IIa
- [ ] retry: after the steps above

## Provenance and licence

Solution: Gustav Fagerlind with Claude, issue #3343, CC BY 4.0 (stated on 25 December 2026). VB values: George Lasry.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- NARA, RG 242, T1022, roll 948, frame 0788, December 17, 1917: https://www.ww1ciphers.com/m/8296 (Groups read: ww1ciphers 94, Cyphersolver 59 of 95 (K, total 95). Credit asked: Modern decryption by Gustav Fagerlind and George Lasry, December 2026 (54 groups from the VB values of this site, 40 from proposals of Gustav Fagerlind)

## Verification of George Lasry's readings (30 December 2026)

His 35 values for the groups we left uncertain or unread were checked (`lasry_verification.tsv`,
`lasry_verification.md`): none is given by a key held here or stands in a second telegram of ours, so none is counted
(ours before / his claim / verified: 59 / 94 / 0 on 30 Dec; 18 counted on 31 Dec 2026, below). A harvest of his VB message pages found 18
of them with the same meaning in other decrypted messages of his site, which would give 77 of 95; they are not counted
because his robots.txt asks AI agents not to use the site (`ai-input=no`), seen only after the harvest. One B word of
ours (43622 *Grenze*) he reads as *holländisch*; ours kept.

### Counted, 31 December 2026

George Lasry gave written leave on 31 Dec 2026 (ww1ciphers.com/terms#cyphersolver) for this repository to retrieve his
pages by automated means to compare readings and credits, and allowed these matches. The VB message pages were fetched
again: all 18 values recur with the same meaning in other decrypted messages (ids in `lasry_verification.tsv`). They are
counted as consistency: 77 of 95 groups (0.811). The telegram stays decoded, not read.
