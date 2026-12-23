# Grete Kottler to August Frieß, 29 October 1900

The cipher face of Museumsstiftung Post und Telekommunikation **4.2019.875** carries a note sent from Beuren to Stuttgart. Grete Kottler acknowledges August Frieß’s card, regrets that he had to walk, and asks him to write more indirectly. A fixed lookup gives letters for all 140 transcribed numeral positions. The text has 27 words, 25 of them unaffected by the overwrite or possible cancellation. [October catalogue record](https://onlinesammlung.museumsstiftung.de/detail/collection/1869fad4-c721-4368-be62-17e356594cb6) · [Cipher face](https://onlinesammlung.museumsstiftung.de/iiif/iiif/2/5d9d4222-837f-4ea0-8b94-07078394a593/full/max/0/default.jpg) · [Literal reading](reading.md) · [English](translation.md).

## Key and replay

The Museumsstiftung documents the consecutive numeric alphabet with I and J sharing position 9 on a card to Kottler catalogued under August Friehs postmarked 13 November 1900, **4.2019.873**. Its catalogue gives the reading of that card and names no individual decipherer. In the October card we used the same rule unchanged, retaining the cipher’s `MISSEN`, `HETTEST`, `VERBLIMTER` and other spellings. The records give the two directions of the Stuttgart–Beuren route, 15 days apart. The October addressee appears as August Frieß, the November sender as August Friehs. The shared route, name and addressee suggest the same correspondence. The decoding does not require the two spellings to identify one person. The contribution covers the October document. The November object supplies the alphabet. [Museum key witness](https://onlinesammlung.museumsstiftung.de/detail/collection/c51fa687-4c66-4765-8bde-f730cea22b40) · [Key](key.md).

`python3 -I replay.py` checks the whole transcription against the joined reading, including the two uncertainty marks. The four margin strings `PLATTDEUTSCH`, `NIMMER`, `GRUSS` and `KUSS` all match. The unmerged A1–Z26 alphabet gives zero matches. Of 999 alphabet permutations with the same separators and positions, none gives more than one match. The strings were selected during preliminary reading, so this control measures agreement with observed text. The separate museum card supplies the independent alphabet. Run `python3 -I replay.py --decryption` for its line-by-line output.

## Transcription doubts

- Main line 8, figure 4 - read: `17?`; checked: image, decode, transcription; The final figure of `ABE[R]` is overtraced. Our image reading is 17, which yields R.
- Right line 2, figure 10 and following mark - read: `18` and a possible cancelled 4; checked: image, decode, transcription; Both readers see 18, giving S. A crossed mark follows the 8. Counting it as a live 4 gives `PLATTDEUTSDCH`. We treat it as cancelled and mark the adjacent letter to flag that decision.
- Main line 9 - read: `VERBLIMTER`; checked: image, decode, transcription; A comma-like mark interrupts this word. Lines also break words including `KARTE`, `ERHALTEN`, `BEDAUREN`, `DASS` and `WINSCHE`. The transcription retains these breaks and marks. The running reading joins words and supplies sentence punctuation.

## Remaining gaps

- In `ABE[R]` the R is tentative. In `PLATTDEUT[S]CH` the S is legible and the uncertainty concerns the following mark. Both words count as holes in the conservative 25/27 word share.
- The literal sense of *Plattdeutsch* is Low German. Kottler’s request for less direct wording also supports a figurative reading, which the English renders as “plainly.”

## Sources and credit

Andrew Beling directed the research. Two OpenAI Sol (high) image readers transcribed the October card on 12 December 2026. The dates, correspondents and routes are from the museum records. The exact October plaintext was absent from the museum entry and the prior-art sources checked. Credit the Museumsstiftung Post und Telekommunikation for the published alphabet and November reading. The museum credits its catalogue reproductions as CC BY-SA 4.0. [Prior art](PRIOR_ART.md).

## Second transcription

The [image-only reading](blind_transcription.txt) was hashed locally before the second reader saw the first transcript or key. Its SHA-256 is 7f92e9f43dfd86788509166ef361fb75d619527412659698f8e3d521efd8c234. This records the original comparison and carries no external timestamp. Of 140 aligned groups, 127 agreed in digits and grouping on the first pass. Of the first reader's 212 digits, 200 agreed, ten differed, one was missed and one was uncertain. A possible cancellation is listed separately. [Groups](position_replay.tsv) · [Digits](digit_comparison.tsv)

The second reader initially separated 1 and 3 in the opening word. The separator is on the card (seen again on the image in issue #3094, 22 Dec 2026): as written, 9.1.3.5 gives DEIACE; joined, 13 gives DEINE. No figure is changed; DEINE is an editorial join and is counted as read. Nine 17s looked like 14, and a 7 like 4. On the first right-margin line, compare groups 8 and 10. The rising hook of the former contrasts with the cross stroke of the latter, supporting 17 and 14 respectively. In the last numeral of main line 6 a slant beside the loop supports 19. In main line 8, the overtraced second digit of 17 remains context dependent. The right margin contains the possible cancellation described above. The two affected words are excluded from the strict count.
