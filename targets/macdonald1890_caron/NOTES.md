# Macdonald to Sir Adolphe Caron, probably 21 July 1890

> Subject will be submitted to Parliament next session. ⟦You can [?say] election of [?opponent] will not improve chance⟧ of ⟦success⟧.

Nine cipher words read, two holes out of eleven (0.818). The short-text floor applies. The offset rests on seven words alone. *You* and *success* have additional support from an unprompted transcription. The two guesses in `reading_caron.md` remain holes even though the assumed spellings in `decryption_caron.txt` mechanically give words.

## Document

[Library and Archives Canada, e008465999](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008465999), MG 26 A, vol. 530, letterbook 27, reel C-36. The press copy addresses Sir A. P. Caron at Quebec. It precedes the Macdonald–Bowell wire of 21 July. The “of” before the last word is clear. No McGee instruction appears here.

## How the offset was recovered

**Key recovered from ciphertext-only.** The published table is Robert Slater's. A sweep on *cobalt, fallacious, petal, Winchester, penetrated, jargon, concludes* put 1021 first. The code words were selected from the initial readings. Readers disagreed on other words and one witness agreed on only four of these seven. The fixed seven-word test excludes the four positions most open to a choice made with the key. The printed [1888 page](https://archive.org/details/telegraphiccodet00slatuoft/page/n143/mode/1up) reads *Jargon* 12424. The OCR reading *Argon* is wrong.

The rule emerged after the sweep. Matthew Brown’s list gives 1002 for the [2 January 1891 Caron wire, row 115](https://docs.google.com/spreadsheets/d/11pTqYziadc-C-Qvfzzqve-0Ho_ifUOAdGVIhZy5-lFo/edit#gid=0&range=B115:G115) and 1013 for the [13 February 1891 wire, row 123](https://docs.google.com/spreadsheets/d/11pTqYziadc-C-Qvfzzqve-0Ho_ifUOAdGVIhZy5-lFo/edit#gid=0&range=B123:G123). Subtracting the day gives 1000 in each case. In the 2 January 1891 wire, *Mecca* for *Writ* gives 24936 − 23934 − 2 = 1000. The [13 February press copy](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008466396) actually begins *Valparaiso. Coasting.* Brown's *you can* gives 24991 − 23978 − 13 = 4443 − 3430 − 13 = 1000. The same first two plaintext words fit *Zion. cobalt.* on the July copy at 1021. The uncertain July date cannot serve as an independent proof. See `KEY.md` and `sweep_out.txt`.

Joseph Pope’s confirmations for Captain Colville give two checks on 1000 plus the day. The [5 July 1889 telegram](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008465405) and [Pope’s accompanying text](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008465406) give 1005. [Pope’s second copy](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008465428) quotes the code and plaintext together and gives 1010. See Prabal Gupta’s [first comparison](https://undeciphered.ca/ciphers/macdonald-colville-1889-jul05-lac555945/) and [second comparison](https://undeciphered.ca/ciphers/macdonald-colville-1889-jul11-lac555988/). This folder is for that key: other telegrams in it would belong here. The telegram to Bowell (5299) uses a fixed 300 and has its own folder, `macdonald1890`.

## Transcription doubts

- Day (line 1) — read: 21(?) July, checked: image, decode, transcription. 20 is possible. One reader also suggested 28. The offset and sequence favour 21.
- First code word — read: Zion, checked: image, decode, transcription. One blind reading clearly favours Zion. Bison would give *artery*. The February parallel supports *you*.
- Third code word — read: sluttish(?) → [?say], checked: image, decode, transcription. Blind readings included shuttle, shuttlecock and shuttled. Sluttish was chosen with the offset known.
- Sixth code word — read: pieced(?) → [?opponent], checked: image, decode, transcription. The alternatives are *pieced* and *pierced*. The latter gives *opportunity*. The sense favours *opponent* but the ink cannot decide.
- Last code word — read: unbrotherly, checked: image, decode, transcription. A blind reader chose it with high confidence. The initial reading also considered unbrokenly. The combination *chance of success* fits the clear “of”.

## Remaining gaps

- **illegible** — positions three and six need a clearer impression or a contemporary reading.
- **needs-physical-access** — the initiating message, election and subject have not been identified. A received copy or incoming Caron letter could resolve these questions.

## Escalation

- [x] siblings: compared the 1891 Caron messages, neighbouring July letterbook pages and Pope's confirmations of Colville telegrams on 5 and 10 July 1889.
- [x] clear-pages: no accompanying decryption was seen. The LAC catalogue refused scripted access. The desired Caron correspondence was not found on the accessible reels.
- [x] known-keys: compared 300, 1020, 1021 and 1022 in the full offset search. The seven-word result survives removing each word in turn.
- [x] print: checked Pope's 1921 correspondence and the sources in `PRIOR_ART.md`.
- [x] key-rebuild: compared printed Slater rows including both readings of the sixth code word.
- [x] retry: compared enlarged crops and blind readings. Both holes remain.

## Prior work and credit

Matthew Brown identified Macdonald's use of Slater and published both 1891 Caron parallels. Prabal Gupta's Undeciphered.ca records Joseph Pope's contemporary Colville readings. The reproducibility check uses Brice Dudout's hill1893 index and corrections and the Cyphersolver English lexicon. Library and Archives Canada supplied the telegram images. The Internet Archive hosts the University of Toronto Slater copy. Craig Vander Galien contributes this telegram and reading.

## AI disclosure

Claude Fable 5.2 produced the reading and initial search. Gemini 4 Hydrogen screened pages and Gemini 4 Neon supplied blind transcriptions. OpenAI GPT-6.2 Sol provided blind readings and review. OpenAI GPT-6.3 Astra reviewed the evidence and prepared the package. Claude Opus 5.5 rechecked prior art, ran the gates and opened the pull request. Craig Vander Galien directed the work. No human image check or maintainer review is claimed.
