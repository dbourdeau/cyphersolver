# Grete Kottler to August Frieß, two cards in numbers: 29 October 1900 and 7 February 1901

Status: read (second card added 2 Jan 2027). 38 of 41 words (92.7%) in 2 cards: 25 of 27 on the card of 29 October 1900 (4.2019.875), 13 of 14 on the card of 7 February 1901 (4.2019.870). One key, published by the museum.

| Card | Date | Numbers | Words | Read | Holes | Contributed by |
|---|---|---|---|---|---|---|
| 4.2019.875 | 29 October 1900 | 140 | 27 | 25 | 2 | Andrew Beling, PR #2092 |
| 4.2019.870 | 7 February 1901 | 76 | 14 | 13 | 1 | Mikael Hammarlind, issue #6126 |

## Card of 29 October 1900 (4.2019.875)

The cipher face of Museumsstiftung Post und Telekommunikation **4.2019.875** carries a note sent from Beuren to Stuttgart. Grete Kottler acknowledges August Frieß’s card, regrets that he had to walk, and asks him to write more indirectly. A fixed lookup gives letters for all 140 transcribed numeral positions. The text has 27 words, 25 of them unaffected by the overwrite or possible cancellation. [October catalogue record](https://onlinesammlung.museumsstiftung.de/detail/collection/1869fad4-c721-4368-be62-17e356594cb6) · [Cipher face](https://onlinesammlung.museumsstiftung.de/iiif/iiif/2/5d9d4222-837f-4ea0-8b94-07078394a593/full/max/0/default.jpg) · [Literal reading](reading.md) · [English](translation.md).

## Card of 7 February 1901 (4.2019.870)

Contributed by Mikael Hammarlind, with AI-assisted transcription and verification ([issue #6126](https://github.com/dbourdeau/cyphersolver/issues/6126), 2 January 2027). [Museum record, both sides](https://onlinesammlung.museumsstiftung.de/detail/collection/94c07d90-4359-47b5-918f-17e0bc3ca3b2) (CC BY-SA 4.0 by the museum; linked, not copied). The museum's record gives no reading. The card went from Tübingen-Lustnau to Beuren.

> WERDE SONNTAG VORMITTAG ZEHN UHR IN METZINGEN WEGGEHEN. KOMME ENT[GEG]EN. GRUSS UND KUSS. DEIN

"Shall leave Metzingen on Sunday morning at ten. Come [to meet me]. Greetings and a kiss. Yours". The museum's alphabet gives a letter for all 76 numbers. Files: `transcription_870.tsv`, `decryption_870.txt`, `reading_870.md`, `translation_870.md`.

- **Sender.** The museum names Grete Kottler as the sender. The card has no signature, and *Dein* is the masculine form. So we say "sender according to the museum".
- **ENT[GEG]EN.** As first read the numbers give ENTFEDEN: 5.13.19.**6**.5.**4**.5.13. The fourth number does not look like a clear 6: it is a heavy slanting stroke with a crossbar on a rubbed spot. A similar crossed stroke stands under the 4. Both may be corrections to 7, which would give ENTGEGEN. This is not secure, so the word is one hole.
- The contributor had three transcriptions of the images made, one of them by a reader who did not know the key; 75 of 76 numbers agree in all three. The review (an AI agent, 2 January 2027) opened both sides of the card and decoded the 76 numbers again.

## Key and replay

The Museumsstiftung documents the consecutive numeric alphabet with I and J sharing position 9 on a card to Kottler catalogued under August Friehs postmarked 13 November 1900, **4.2019.873**. Its catalogue gives the reading of that card and names no individual decipherer. In the October card we used the same rule unchanged, retaining the cipher’s `MISSEN`, `HETTEST`, `VERBLIMTER` and other spellings. The records give the two directions of the Stuttgart–Beuren route, 15 days apart. The October addressee appears as August Frieß, the November sender as August Friehs. The shared route, name and addressee suggest the same correspondence. The decoding does not require the two spellings to identify one person. The contribution covers the October document. The November object supplies the alphabet. [Museum key witness](https://onlinesammlung.museumsstiftung.de/detail/collection/c51fa687-4c66-4765-8bde-f730cea22b40) · [Key](key.md).

`python3 -I replay.py` checks the whole transcription against the joined reading, including the two uncertainty marks. The four margin strings `PLATTDEUTSCH`, `NIMMER`, `GRUSS` and `KUSS` all match. The unmerged A1–Z26 alphabet gives zero matches. Of 999 alphabet permutations with the same separators and positions, none gives more than one match. The strings were selected during preliminary reading, so this control measures agreement with observed text. The separate museum card supplies the independent alphabet. Run `python3 -I replay.py --decryption` for its line-by-line output, and add `--card 870` for the card of 1901.

## Transcription doubts

- Main line 8, figure 4 - read: `17?`; checked: image, decode, transcription; The final figure of `ABE[R]` is overtraced. Our image reading is 17, which yields R.
- Right line 2, figure 10 and following mark - read: `18` and a possible cancelled 4; checked: image, decode, transcription; Both readers see 18, giving S. A crossed mark follows the 8. Counting it as a live 4 gives `PLATTDEUTSDCH`. We treat it as cancelled and mark the adjacent letter to flag that decision.
- Main line 9 - read: `VERBLIMTER`; checked: image, decode, transcription; A comma-like mark interrupts this word. Lines also break words including `KARTE`, `ERHALTEN`, `BEDAUREN`, `DASS` and `WINSCHE`. The transcription retains these breaks and marks. The running reading joins words and supplies sentence punctuation.
- Card of 1901, top line 1, fourth and sixth number of the second word - read: `6?` and `4?`; checked: image, decode; both may be corrected to 7 (see above). Hole.
- Card of 1901, top line 2, first number of KUSS - read: 10, K; checked: image, decode; one of the contributor's three readers had 16. The zero has the same form as in the 20s beside it. Not a hole.
- Card of 1901, bottom line 2 - read: a comma after 20.8.17, which divides UHR and IN; checked: image, decode; it is missing in the contributor's transcription.

## Remaining gaps

- In `ABE[R]` the R is tentative. In `PLATTDEUT[S]CH` the S is legible and the uncertainty concerns the following mark. Both words count as holes in the conservative 25/27 word share.
- The literal sense of *Plattdeutsch* is Low German. Kottler’s request for less direct wording also supports a figurative reading, which the English renders as “plainly.”
- `ENT[GEG]EN` on the card of 1901 - blocker: illegible; the two numbers on the rubbed spot need a second, blind reading or the card itself.

## Sources and credit

Andrew Beling directed the research. Two OpenAI Sol (high) image readers transcribed the October card on 12 December 2026. The dates, correspondents and routes are from the museum records. The exact October plaintext was absent from the museum entry and the prior-art sources checked. Credit the Museumsstiftung Post und Telekommunikation for the published alphabet and November reading. The museum credits its catalogue reproductions as CC BY-SA 4.0. [Prior art](PRIOR_ART.md).

Mikael Hammarlind found and deciphered the card of 7 February 1901 with the same alphabet (issue #6126). He credits the museum for the key, and Andrew Beling and Brice Dudout for the card of October 1900.

## Second transcription

The [image-only reading](blind_transcription.txt) was hashed locally before the second reader saw the first transcript or key. Its SHA-256 is 7f92e9f43dfd86788509166ef361fb75d619527412659698f8e3d521efd8c234. This records the original comparison and carries no external timestamp. Of 140 aligned groups, 127 agreed in digits and grouping on the first pass. Of the first reader's 212 digits, 200 agreed, ten differed, one was missed and one was uncertain. A possible cancellation is listed separately. [Groups](position_replay.tsv) · [Digits](digit_comparison.tsv)

The second reader initially separated 1 and 3 in the opening word. The separator is on the card (seen again on the image in issue #3094, 22 Dec 2026): as written, 9.1.3.5 gives DEIACE; joined, 13 gives DEINE. No figure is changed; DEINE is an editorial join and is counted as read. Nine 17s looked like 14, and a 7 like 4. On the first right-margin line, compare groups 8 and 10. The rising hook of the former contrasts with the cross stroke of the latter, supporting 17 and 14 respectively. In the last numeral of main line 6 a slant beside the loop supports 19. In main line 8, the overtraced second digit of 17 remains context dependent. The right margin contains the possible cancellation described above. The two affected words are excluded from the strict count.
