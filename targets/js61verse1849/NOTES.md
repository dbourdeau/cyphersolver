# js61verse1849: the end of a verse and the signatures B.B.S. in a number alphabet, JS 61 4to, 1849

Status: read. **From the image alone 14 of 23 cipher words (60.9%); with doubtful signs settled by context (26 Dec 2026 rule), 22 of 23 (95.7%).** The one hole is the last letter of *mót*.

Reykjavík, Landsbókasafn Íslands, JS 61 4to, a verse manuscript dated 1849. On f. 42r (handrit.is image 84) a quatrain begins in clear and ends in numbers; the scribe's initials stand in the same numbers after it and on three other pages (one of them f. 42v). Seen on handrit.is only.

[Transcription](transcription.tsv) · [key](keys/number_alphabet.tsv) · [decryption](texts/decryption.txt) · [reading](texts/js61_42r_reading.md) · [translation](texts/js61_42r_translation.md) · [doubtful signs](doubts.tsv) · [words](words.tsv) · [checks](verification/README.md)

This folder is one of four split from pull request #4594, one folder per key. The others: `lbs526rune1781` (runes), `ib25sign1850` (Greek letters and runes), `lbs2121steingrimsson1745` (a rune row and the Yraletr table).

## Reading

- **Record:** "Afgangurinn af vísunni er með dulmálsletri" (the rest of the verse is in cipher). The record also reads the signature "2.2.18." on image 79 as "B.B.s. (Björn Björnsson?)", gives "2.2. [eða D].18." for 42r, and marks the initials of 42v and 58v as cipher. **The signature reading is the cataloguer's; the verse is read here.**
- **Signs:** `[clear: Markús finna fýsti snót, Fryg-] 7.4.1.17. S9.13̄.9. U1.6.9.13̄. Sú U1.17. k21.9.13̄= / 1. u12̄. k21.1.4.1.17. m14.18. K1.12̄.2.1. S10.9.13= / 9. U1.6.9.13.13. — 2.D.18.`
  - 38 numbers in the verse and 12 in the signatures: 2.D.18 (42r), 2.2.18 (image 79), 2.2. (image 85, f. 42v), 2.2. and 1+1.1+1 (image 117, f. 58v).
- **Key:** a=1 without j (`keys/number_alphabet.tsv`), chosen among the standard variants by fit (`python3 scripts/decode.py --variants`; see Limits). 4 stands for d and ð. 13 with an overline = nn; 12 with an overline is the m-stroke. Some initials stay in clear: S, U (= v), k, m, K.
- **Reading:**

  > «Markús finna fýsti snót, Fryg-»
  > gðar sinni vafinn, «sú» var kvinna um kvaðar mó[t]
  > kamba skini vafinn.
  > B. B. S. — B. B. S. — B. B. — B. B. — B. B.

  - The g of "Fryg-" is written again across the line break.
  - "skini" has one n, as the cipher gives it; the standard spelling is "skinni".
- **Translation:** "Markús longed to find the maiden, wrapped in a lustful mind; she was a woman [...] wrapped in comb-skin (?)." The sense of "um kvaðar mót / kamba skini" is not clear to us; it may be a kenning.
- Image 79 has "Endað 18/3 1849 B.Bjarnason" in clear. The record places that on 37v, so the folio of image 79 is not settled. B.B.S. fits Björn Bjarnason as well as Björnsson.

## mós or mót (looked at again after the review of #4594)

The maintainer pointed out that line 1 ends in *snót*, so line 3 should rhyme with it (a ferskeytla rhymes lines 1 and 3, 2 and 4), and that 14.19 would give *mót* where 14.18 gives *mós*.

- **The rhyme:** only *mót* rhymes with *snót*. *mós* (genitive of *mór*, peat or heath) makes no sense in the line. So the sense asks for 19.
- **The image, looked at again** (handrit.is image 84 at its own resolution, the group enlarged six times beside the 9 of "S10.9.13" on the same line and the 8 of the signature "18"):
  - the sign has a narrow, pointed top loop, and its lower stroke turns left into a small bowl, as the 8 of the signature does;
  - this hand's 9 is g-like: a round, closed bowl with a straight or hooked descender;
  - the "long tail" the blind copy saw is the comma after the group: it starts at the right of the sign, below the top loop, and runs down to the left below the line.
  - So the image favours 8. 9 cannot be ruled out at display resolution, and is listed as an alternative in `doubts.tsv`.
- **Decision under the 26 Dec 2026 rule:** the rule counts a doubtful sign when the image limits it to a few shapes written down before decoding, the key is independent of the passage, and only one shape makes sense. The second and third conditions hold. The first does not: 9 was not among the shapes written down before decoding (the transcription listed only splits of "m1418", and the blind copy described the 8 with a tail). So the reading prints **mó[t]** and the word is a hole. Either the writer wrote 18 for 19, or a full-resolution scan would show a 9.

## Counting

`python3 scripts/recount.py` reads every figure from the files: `transcription.tsv`, `doubts.tsv`, `words.tsv`, the reading and the key in `scripts/decode.py`. It checks that the words of `words.tsv` are those of the reading, that every word whose key output differs from the reading is bracketed in it, that every doubtful sign in the transcription has a line in `doubts.tsv`, and that `profile.json` gives the same counts (`--check` exits 1 if not). `python3 scripts/recount.py -v` lists each word.

- **The unit is the cipher word:** a word with at least one cipher number. Clear words ("Markús finna fýsti snót, Fryg-", "Sú") are not counted. Each initial of a signature is counted as a word: 11 verse words and 12 initials, 23 in all.
- **A word is a hole** when the reading brackets a letter of it: lost or illegible signs, key output that makes no word, writer's slips.
- **From the image alone:** read words none of whose signs is doubtful in `doubts.tsv`.
- **With context:** read words whose doubtful signs are settled by the 26 Dec 2026 rule: the image allows only a few shapes, listed before decoding; the key is independent of the passage; and only one shape gives a word in the sentence.

The README points both ways: "Doubtful signs are checked, not carried" (20 Nov 2026: image, decoded text in context, independent transcription) supports the context figure; "Only sure words count as read" (19 Nov 2026) and the sign-check entry point to the image figure. Both are given.

| | Words | Read | % |
|---|---:|---:|---:|
| From the image alone | 23 | 14 | 60.9 |
| With context | 23 | 22 | 95.7 |

Words read by context: gðar, sinni, vafinn (twice), var, kvinna, skini, and the middle B of the 42r signature. Read from the image alone: um, kvaðar, kamba and the other eleven initials.

## Doubtful signs
Every place with its alternatives is in `doubts.tsv`, with where each alternative was seen (the transcription's comments, written before decoding; the blind copy; the checking agent's copy). In short:
- the first number, 7 or 4;
- 9 or g, in 7 places;
- 6 or b, in 2 places;
- the clear initial U or C, in 3 places;
- 1 or a struck 4 in "var";
- how to split "m1418" (14.18, 1.4.18 or 14.1.8);
- **18 or 19 in "m14.18" (the alternative 19 added after the review; see above);**
- "D" in the 42r signature, read as the looped 2 of image 79.

Each but 18/19 has one shape that makes sense.

## Transcription doubts

All places are in `doubts.tsv`; the "transcription" below is the blind copy or the checking agent's copy.
- 7 or 4 (first number) - read: 7; checked: image, decode, transcription; the sign has the shape of the 7 that ends the group, and 4 gives *ddar*.
- 9 or g (7 places) - read: 9; checked: image, decode, transcription; this hand's 9 is g-like, and g gives no word.
- 6 or b (2 places) - read: 6; checked: image, decode, transcription; b gives *vabinn*.
- U or C (3 clear initials) - read: U; checked: image, decode, transcription; C gives *cafinn*.
- 1 or a struck 4 in *var* - read: 1; checked: image, decode, transcription; 4 gives *vdr*.
- 14.18, 1.4.18 or 14.1.8 (*mó[t]*) - read: 14.18; checked: image, decode, transcription; no dot is seen between 14 and 18.
- 18 or 19 (the last sign of *mó[t]*) - read: 18; checked: image, decode, transcription; not settled, so the word stays a hole.
- 2 or D (the 42r signature) - read: 2; checked: image, decode, transcription; the looped 2 of the signature on image 79.

## Remaining gaps
- The last letter of "mót" (42r line 2, the sign read 18) - blocker: needs-physical-access; the key gives mós and the rhyme needs mót; on the display image the sign looks like this hand's 8, and a full-resolution scan of the leaf would show whether it is a 9 or the writer's slip.

Not a reading gap: the sense of "um kvaðar mót / kamba skini" (every word decodes; a reader of Icelandic verse could settle it).

## Escalation
- [x] siblings: the other pages with cipher initials named in the record were opened (images 79, 85, 117).
- [x] clear-pages: image 79 has "Endað 18/3 1849 B.Bjarnason" in clear; no clear copy of the verse was found.
- [x] known-keys: the standard number-alphabet variants were compared (`scripts/decode.py --variants`).
- [x] print: Hash 2017 (*Dark Letters, Illuminated*, University of Iceland MA thesis) lists Icelandic cipher tables but not this text; no printed reading was found.
- [x] key-rebuild: n/a, the key is a standard alphabet and gives every number.
- [x] retry: the doubtful signs were retried with the key and the rhyme after the review of #4594.

## Prior work
Checked on 27-28 Dec 2026:
- This repository: `gh search code` for villuletur, dulmálsletur, handrit and JS 61 finds nothing on this note before #4594.
- The handrit.is record of JS 61 4to reads the signature 2.2.18 as "B.B.s. (Björn Björnsson?)": credited as a prior solution of the signatures. It gives no reading of the verse.
- Hash 2017 catalogues key tables, not this text.

## Limits
- All images are handrit.is display images (about 1300-2000 px wide) seen in a browser; no full-resolution scan was seen.
- No person has checked the transcription or the reading. The blind copy, the checking agent's copy and the recount are by AI agents (`verification/README.md`).
- **The key choice** is by fit among standard variants: 5 of the 11 cipher words of the verse are Icelandic word forms with a=1 without j, against 0-2 of 11 for the other variants, with the small Icelandic word list `is-1830-1920` (`decode.py --variants`, rerun 28 Dec 2026). In #4594, with a 276,000-form Icelandic spelling dictionary checked outside the repository, 8 of 12 tokens against 1-2. The word list is not in this folder: it comes with its own pull request (`lang/lexicons/is.json.gz` and its `lang/sources.json` entry). Without it `decode.py --variants` stops with a message. `docs/_check_reading.py` gives the same line with or without it (clean share 0.167): the verse is short, its kennings and verse words are not in a prose word list, and the signatures are single letters.

## Files and tools
- `transcription.tsv`: the frozen copy. Its data rows are byte for byte the JS 61 rows of the joint transcription frozen before decoding for #4594 (SHA-256 a407f44f…); only the comment lines at the top were written when the folders were split.
- `doubts.tsv`: every doubtful sign. `words.tsv`: the reading word by word, with the numbers that carry each word.
- `scripts/decode.py`: the key on the transcription (`--variants` compares the alphabet variants). `scripts/recount.py`: the count. `replay.py`: the adapter for `docs/_replay.py`.
- `verification/`: the blind copy and the checks.
- Python 3, no other software. The work was done by Andrew Beling with AI agents.
