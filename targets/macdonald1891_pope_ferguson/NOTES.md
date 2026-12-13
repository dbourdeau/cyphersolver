# Joseph Pope to Donald Ferguson, 6 February 1891

**Read in part under a proposed key.** With Slater offset −970, Pope appears to relay Howlan’s preference for Jenkins over the Speaker. Seven of nine cipher words are unbracketed (0.778). The two doubtful words count as holes. The offset itself has no second witness, so the short-text floor is not used.

## Document

Library and Archives Canada, Sir John A. Macdonald fonds (MG 26 A), vol. 530, letterbook 27, reel C-36, press copy, [e008466361](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008466361).

The [Dictionary of Canadian Biography](https://www.biographi.ca/en/bio/6566) identifies Patrick Blake as the Speaker and says he ran with Ferguson in Queens in 1891. The proposed reading gives Jenkins’s surname alone. No source located in the [campaign and press search](PRIOR_ART.md) confirms Howlan’s preference.

## Method

Matthew Brown identified Slater’s codebook in this correspondence. His two April Pope–Ferguson offsets fit a line that gives **+970** for day 6. The proposed reading requires **−970**. [The row differences](KEY.md) show why that comparison cannot establish the key.

“Much [?more] strong” is awkward. [Slater’s printed entries 21751–21754](https://archive.org/details/telegraphiccodet00slatuoft/page/n236/mode/1up) run from *Strolling* through *Strong* and *Strongly* to *Strove*. There is no *Stronger* in that sequence. This could explain a two-word comparative. “Speaker Assembly” still requires an implied “of the”. Both phrases are left as the key gives them.

## How much the rank tells us

The [original frequency bands](sweep.py) put −970 first of 25,000 offsets on the seven clearer groups. In 24 of 499 random samples an offset scored at least as well. The [maintainer’s other lexicon](https://github.com/dbourdeau/cyphersolver/pull/1998#issuecomment-7675723195) gave rank 2 and 131 of 300 controls. The maintainer reported grade C for the independent reading.

The [additional rule](SCORING.md) was committed before running the log-count check, with the proposal and earlier results already known. It puts −970 first without a tie, but **159 of the same 499 controls** match or beat its score. These tests ignore word order. The rank alone gives little assurance, and the new run is a sensitivity check on the same material.

Run `python3 sweep.py` and `python3 sensitivity.py` here with NumPy. Compare with [the original output](sweep_out.txt) and [the new output](sensitivity_out.txt). The folder supplies the two columns used from the [1888 Slater OCR](https://archive.org/details/telegraphiccodet00slatuoft) in `slater_index.tsv` and the first 20,000 rows of [Peter Norvig’s word counts](https://norvig.com/ngrams/count_1w.txt) in `count_1w_top20000.tsv`. Later ranks have zero weight. The script lists the corrections from the printed pages.

## Transcription doubts

- bigness and sensuality - read: Candidate and Speaker; checked: image, decode, transcription; Both readers preferred these spellings over the earlier highness and season[?]ity.
- madder (end of body line 2) - read: madder? → [?more]; checked: image, decode, transcription; The initial resembles that of *maligner*. The tall strokes meet the descenders of *strongly* above. The ending is too crowded to distinguish a final *er* like that in *maligner*. Slater 13720 gives *More* 14690. The earlier suggestion *meddle* 14072 gives *Negotiated* 15042. The sense favours the first without settling the ink.
- Encamp (end of body line 4) - read: Encamp? → [?Fearing]; checked: image, decode, transcription; The last stroke descends like the *p* in *spareness*. The tail of *sensuality* crosses the joined middle strokes. The clear words *I agree with him* precede it. The dot after it is visible. Slater 07922 gives *Fearing* 08892.
- Weather (start of body line 5) - read: Weather, provisionally clear; checked: image, decode, transcription; A dot follows this word too. On [25 April](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008468491) Pope also punctuates the apparently clear opening *Saturday night*. If it is a tenth group, [Weather 23642](https://archive.org/details/telegraphiccodet00slatuoft/page/n255/mode/1up) gives [Belfast 24612](https://archive.org/details/telegraphiccodet00slatuoft/page/n265/mode/1up). [McAlpine’s 1881 directory](https://www.islandregister.com/alpines.html) lists Belfast in Queens County. Geography alone cannot decide between “Fearing Belfast” and “Fearing weather”. The punctuation joining the latter to the departure is editorial. The count assumes nine groups.

## Remaining gaps

- [?more] and [?Fearing] - blocker: illegible; The ink of the code words madder and Encamp cannot be settled from the press copy.
- The offset −970 - blocker: no-key-material; No other February 1891 Pope–Ferguson telegram at this offset or contemporary key slip was located.

## Escalation

- [x] siblings: The adjacent [6 February letter](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008466359) to [Howlan](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008466360) discusses the tunnel across the Strait. It names neither candidate. In the parallel letterbook [Pope’s 7 February wire to J. S. Tupper](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008467828) gives “Tell Boyd To Run” at Brown’s +1822 and “Abbey Banded Accurse Track” at −970.
- [x] clear-pages: compared the clear and cipher lines on the press copy. No gloss or received form was available.
- [x] known-keys: checked the published correspondence offsets against the Slater rows.
- [x] print: searched the published materials listed in PRIOR_ART.md.
- [x] key-rebuild: compared the numbered words with the printed 1888 page images.
- [x] retry: checked the whole transcription against the 1000 × 1577 image again on 13 December. Enlarged the right ends of lines 2 and 4 without an overlay. The recheck was made with the proposed reading in view. Both holes remain.

## Credit and AI disclosure

Robert Slater supplied the printed vocabulary. Brown established the use of Slater’s book in this correspondence. His sheet lists other Ferguson offsets. The manuscript reading and the proposed −970 for this telegram are the contribution. Prabal Gupta’s Undeciphered.ca documents Brown’s work and related telegrams. OpenAI GPT-6.3 Astra made the initial transcriptions, offset searches and readings. Claude Opus 5.5 collated the press copies and printed codebook rows and tested the offsets. OpenAI GPT-6.2 Sol re-read the disputed Tupper and Van Horne groups and all nine Pope groups, then checked sources and packaged the readings. The second reader had six proposed spellings in view. OpenAI GPT-6.3 Astra also rechecked the press copy, parallel letterbooks, historical sources and offset arithmetic and ran the log-count test. Craig Vander Galien directed the work. The image checks were performed by the named models.
