# Two telegrams in Slater's code with the private number 1000 + the day: Macdonald to Sir Adolphe Caron, probably 21 July 1890, and Victor Chateauvert to Macdonald, 1 March 1891

Status: read (second telegram added 2 Jan 2027). 12 of 15 code words (80%) in 2 telegrams: 9 of 11 (1890) and 3 of 4 (1891).

| Telegram | Image | Private number | Code words | Read | Holes | Method | Contributed by |
|---|---|---|---|---|---|---|---|
| Macdonald to Caron, probably 21 July 1890 | e008465999 | 1021 | 11 | 9 | 2 | key recovered from ciphertext-only | Craig Vander Galien, PR #1984 |
| Chateauvert to Macdonald, 1 March 1891 | e008635907 | 1001 | 4 | 3 | 1 | read with known key | Mikael Hammarlind, issue #6127 |

## Macdonald to Caron, probably 21 July 1890

> Subject will be submitted to Parliament next session. ⟦You can [?say] election of [?opponent] will not improve chance⟧ of ⟦success⟧.

Nine cipher words read, two holes out of eleven (0.818). The short-text floor applies. The offset rests on seven words alone. *You* and *success* have additional support from an unprompted transcription. The two guesses in `reading_caron.md` remain holes even though the assumed spellings in `decryption_caron.txt` mechanically give words.

## Document

[Library and Archives Canada, e008465999](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008465999), MG 26 A, vol. 530, letterbook 27, reel C-36. The press copy addresses Sir A. P. Caron at Quebec. It precedes the Macdonald–Bowell wire of 21 July. The “of” before the last word is clear. No McGee instruction appears here.

## How the offset was recovered

**Key recovered from ciphertext-only.** The published table is Robert Slater's. A sweep on *cobalt, fallacious, petal, Winchester, penetrated, jargon, concludes* put 1021 first. The code words were selected from the initial readings. Readers disagreed on other words and one witness agreed on only four of these seven. The fixed seven-word test excludes the four positions most open to a choice made with the key. The printed [1888 page](https://archive.org/details/telegraphiccodet00slatuoft/page/n143/mode/1up) reads *Jargon* 12424. The OCR reading *Argon* is wrong.

The rule emerged after the sweep. Matthew Brown’s list gives 1002 for the [2 January 1891 Caron wire, row 115](https://docs.google.com/spreadsheets/d/11pTqYziadc-C-Qvfzzqve-0Ho_ifUOAdGVIhZy5-lFo/edit#gid=0&range=B115:G115) and 1013 for the [13 February 1891 wire, row 123](https://docs.google.com/spreadsheets/d/11pTqYziadc-C-Qvfzzqve-0Ho_ifUOAdGVIhZy5-lFo/edit#gid=0&range=B123:G123). Subtracting the day gives 1000 in each case. In the 2 January 1891 wire, *Mecca* for *Writ* gives 24936 − 23934 − 2 = 1000. The [13 February press copy](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008466396) actually begins *Valparaiso. Coasting.* Brown's *you can* gives 24991 − 23978 − 13 = 4443 − 3430 − 13 = 1000. The same first two plaintext words fit *Zion. cobalt.* on the July copy at 1021. The uncertain July date cannot serve as an independent proof. See `KEY.md` and `sweep_out.txt`.

Joseph Pope’s confirmations for Captain Colville give two checks on 1000 plus the day. The [5 July 1889 telegram](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008465405) and [Pope’s accompanying text](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008465406) give 1005. [Pope’s second copy](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008465428) quotes the code and plaintext together and gives 1010. See Prabal Gupta’s [first comparison](https://undeciphered.ca/ciphers/macdonald-colville-1889-jul05-lac555945/) and [second comparison](https://undeciphered.ca/ciphers/macdonald-colville-1889-jul11-lac555988/). This folder is for that key: other telegrams in it would belong here. The telegram to Bowell (5299) uses a fixed 300 and has its own folder, `macdonald1890`.

## Victor Chateauvert to Macdonald, 1 March 1891

> Have you received my cypher message? Awaiting answer. ⟦Can't work without [?it]⟧.

Contributed by Mikael Hammarlind, with OpenAI AI agents ([issue #6127](https://github.com/dbourdeau/cyphersolver/issues/6127), 2 January 2027). Library and Archives Canada, MG 26 A, vol. 498, f. 249665, [e008635907](https://central.bac-lac.gc.ca/.item?app=fonandcol&id=e008635907&op=jpg), Quebec, 6 pm, to Ottawa, to be forwarded. Undeciphered.ca (Prabal Gupta) lists it as unsolved, according to the contributor.

**The key.** 1000 + the day, so 1001. The same sender's telegram of 28 February 1891 ([e008635799](https://central.bac-lac.gc.ca/.item?app=fonandcol&id=e008635799&op=jpg)-800) begins "Read with Sir A.P. Caron cypher telegram" and has a clear copy of the time ([e008635801](https://central.bac-lac.gc.ca/.item?app=fonandcol&id=e008635801&op=jpg), f. 249560-61). The contributor matched five words of it at 1028. The review looked up 16 words at 1028 in the `hill1893` index, and all agree with the clear copy: suffuse Sir, attachment aid, imbecility grand, wholly trunk, cock Canadian, poignant Pacific, blower assistance, disobey damage, refiner prospect, chide bright, cobalt campaign, rome written, raphael unqualified, stupidity signed, mountainous made, abrenunciation Hector. That telegram was deciphered in 1891; it is a control here, not a reading. Its subject is government aid for the Quebec bridge (contributor).

**The code words.** Coemption 04481 - 1001 = 03480 cant; Cologne 24866 - 1001 = 23865 work; Belgrade 24830 - 1001 = 23829 without. All three were seen on the page images of the 1888 printing.

**The last word** is not in the book as written. The contributor reads *bessom* and leaves it open. At the review the first letter looked like l, not like the b of *belgrade* in the same line: *lessom*. *Lissom* is then one letter away (in Morse e is one dot, i is two). Lissom 13386 - 1001 = 12385 "it": "Can't work without it". This is probable, but it is a correction of a whole word from the book, so it is a hole. 3 of 4 code words is exactly the bar of 75%.

Not checked at the review: the last word by a blind reader; the page images for Lissom and It; the page at Undeciphered.ca; Brown's sheet.

## Transcription doubts

- Day (line 1) — read: 21(?) July, checked: image, decode, transcription. 20 is possible. One reader also suggested 28. The offset and sequence favour 21.
- First code word — read: Zion, checked: image, decode, transcription. One blind reading clearly favours Zion. Bison would give *artery*. The February parallel supports *you*.
- Third code word — read: sluttish(?) → [?say], checked: image, decode, transcription. Blind readings included shuttle, shuttlecock and shuttled. Sluttish was chosen with the offset known.
- Sixth code word — read: pieced(?) → [?opponent], checked: image, decode, transcription. The alternatives are *pieced* and *pierced*. The latter gives *opportunity*. The sense favours *opponent* but the ink cannot decide.
- Last code word — read: unbrotherly, checked: image, decode, transcription. A blind reader chose it with high confidence. The initial reading also considered unbrokenly. The combination *chance of success* fits the clear “of”.
- 1 March 1891, last code word — read: lessom → [?it], checked: image, decode, transcription. The contributor reads bessom. Hole.

## Remaining gaps

- **illegible** — positions three and six need a clearer impression or a contemporary reading.
- **needs-physical-access** — the initiating message, election and subject have not been identified. A received copy or incoming Caron letter could resolve these questions.
- **no-key-material** — the last code word of 1 March 1891 (*lessom*): not in the book as written, and no clear copy or reply is known.

## Escalation

- [x] siblings: compared the 1891 Caron messages, neighbouring July letterbook pages and Pope's confirmations of Colville telegrams on 5 and 10 July 1889.
- [x] clear-pages: no accompanying decryption was seen. The LAC catalogue refused scripted access. The desired Caron correspondence was not found on the accessible reels.
- [x] known-keys: compared 300, 1020, 1021 and 1022 in the full offset search. The seven-word result survives removing each word in turn.
- [x] print: checked Pope's 1921 correspondence and the sources in `PRIOR_ART.md`.
- [x] key-rebuild: compared printed Slater rows including both readings of the sixth code word.
- [x] retry: compared enlarged crops and blind readings. Both holes remain.

## Prior work and credit

Matthew Brown identified Macdonald's use of Slater and published both 1891 Caron parallels. Prabal Gupta's Undeciphered.ca records Joseph Pope's contemporary Colville readings. The reproducibility check uses Brice Dudout's hill1893 index and corrections and the Cyphersolver English lexicon. Library and Archives Canada supplied the telegram images. The Internet Archive hosts the University of Toronto Slater copy. Craig Vander Galien contributes the telegram of 1890 and its reading. Mikael Hammarlind contributes the telegram of 1 March 1891 (issue #6127).

## AI disclosure

Claude Fable 5.2 produced the reading and initial search. Gemini 4 Hydrogen screened pages and Gemini 4 Neon supplied blind transcriptions. OpenAI GPT-6.2 Sol provided blind readings and review. OpenAI GPT-6.3 Astra reviewed the evidence and prepared the package. Claude Opus 5.5 rechecked prior art, ran the gates and opened the pull request. Craig Vander Galien directed the work. No human image check or maintainer review is claimed.
