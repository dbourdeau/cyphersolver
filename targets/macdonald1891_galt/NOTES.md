# Sir John A. Macdonald to Sir Alexander Galt, London, 6 February 1891

Status: read in part (2 Jan 2027). 4 of 5 code words (80%). Above the bar for "read", but held one state lower: the private number rests on these five words alone.

Contributed by Mikael Hammarlind (AI-assisted): [issue #6158](https://github.com/dbourdeau/cyphersolver/issues/6158), [DOI 10.5281/zenodo.25900925](https://zenodo.org/records/25900925), CC BY 4.0.

## Document

Library and Archives Canada, Sir John A. Macdonald fonds (MG 26 A), vol. 530, letterbook 27, press copy, [e008466365](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008466365). [Undeciphered.ca](https://undeciphered.ca/ciphers/w3-s3-1891-feb06-macdonald-galt-parliament-dissolved-codebook/) published an earlier transcription and lists the telegram as open.

## Method

**Key recovered from ciphertext-only.** The book is Slater's Telegraphic Code (1888), which Matthew Brown identified in Macdonald's telegrams in 2021. The private number for Galt was not known. The contributor tried all 25,000 shifts. With 100 the telegram reads "Instruct Elliot to [?contribute] liberally". His language model ranks this shift fourth of the 25,000, so the score alone does not prove it. What speaks for it is the sense, the round number and the name: by the Dictionary of Canadian Biography, which he cites, Elliott Galt was the son and business partner of Alexander Galt (not checked here). Undeciphered.ca reports that an earlier search of 25,000 shifts failed.

## Transcription doubts

- cook - read: cook? -> [?contribute]; checked: image, decode, transcription; two of the contributor's three readers have cost and cork or cost. Undeciphered.ca had cook before any key was known, and the review also reads cook.

## Verification

- At the review (2 Jan 2027) the press copy was opened and the five pairs of numbers were checked in `targets/hill1893/slater1890_index.json`.
- `python replay.py` checks the arithmetic and the count.
- Not checked: the page images of Slater; the ranking of the shifts; the copy received in London; Elliott Galt's part in the matter.

## Remaining gaps

- [?contribute] - blocker: illegible; the press copy does not settle cook against cost or cork

## Escalation

- [x] siblings: Macdonald's other telegrams of 1890 and 1891 held here use other private numbers. By the contributor's account a cable of 1882 to Galt does not read with 100.
- [x] clear-pages: the clear words of the telegram were used.
- [x] known-keys: the code book is known; the numbers of the sibling telegrams do not fit.
- [x] print: no print of the telegram was found in this repository or on Undeciphered.ca; other places were not searched.
- [x] key-rebuild: the book is complete.
- [x] retry: the fourth word was read again on the image.
