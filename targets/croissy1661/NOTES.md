# Notes — `croissy1661` (BnF MS Baluze 178, `f309`–`f310`, `f314`–`f315`)

## Historical Context

During late 1660 and early 1661, Charles Colbert de Croissy (brother of Jean-Baptiste Colbert) was on a diplomatic mission in Italy on behalf of Cardinal Mazarin and Louis XIV, negotiating the Duchy of Modena / Castro dispute with Pope Alexander VII (Fabio Chigi) and Cardinal Flavio Chigi.

- **Letter 1 (`f309`–`f310`, fols. 128r–128v, undated, just before 10 January 1661):** Colbert reports what Cardinal d'Este (named in clear on fol. 128r) told him: if the King only makes simple offices to the Pope for the Duke of Modena, the Duke will accept whatever settlement the Pope offers; but if the King means to make his pressure effective, d'Este's nephew the Duke should give up nothing he can justly claim and should be ready to back his right by force. Colbert then reports the Spanish side: France must act with His Catholic Majesty, and the Spanish ambassador says Madrid will not let him displease the Pope while Spain is at war with Portugal.
- **Letter 2 (`f314`–`f315`, fols. 130v–131r, Rome, 10 January 1661):** Reports two intelligence items to Colbert / Mazarin: (1) Pope Alexander VII's continuing illness—according to Abbé Elpidio Benedetti, a stomach looseness causing dysentery alongside a recurrent flatulent dropsy, though Croissy notes he does not yet trust his informants enough to relay these reports directly to Mazarin (`S. E.`); and (2) clandestine contacts between Cardinal Chigi and agents of the exiled Cardinal de Retz (`le sieur l'Avocat` and `le sieur Chassebras`), confirmed by Abbé de Bourlemont, including a papal letter to Retz containing the Latin sentence *"aegre patimur quod semper eximia virtus tua persecutionem patiatur"* ("We suffer with grief that your singular virtue always endures persecution").

## Method, tools and checks

- **Blind transcription:** Two independent blind readers transcribed all 4 scans (`f309`, `f310`, `f314`, `f315`) seeing only the BnF IIIF images and a neutral digit-copying prompt (no key, no decode, no prior transcription). Across 799 aligned numeric token slots (65 cipher-bearing lines), the two blind readers agreed exactly on **769 / 799 (96.25%)** and differed on **29** positions. A third blind tie-breaker inspected 3x–4x zoomed crops of all 29 disputes under randomized `X`/`Y` labels and resolved all 29 (`Reader A` won 23, `Reader B` won 6; `0` neither, `0` unsure). Zero digits were altered after the blind merge to make words fit.
- **Key source and gloss check:** The base key is S. Tomokiyo's published **Colbert–Croissy Cipher (1660–1661), `DE=91`** (`louisxiv_0croissy1660.png` on Cryptiana). A full 528-canvas sweep of BnF Baluze 178 (`f001`–`f528`) confirmed **16 of 17** previously unlisted or uncertain codes directly from contemporary interlinear glosses on sister `DE=91` leaves (`f261`–`f487`), plus `73=bo` (`f479`, `f487`). Only `52` remained unconfirmed by a primary gloss and is therefore omitted from `key.tsv`.

- **Human eye check:** W. Williams checked 11 doubtful groups by eye on a blind sheet (whole line with a red arrow, two example digits cut from the same hand, A/B shuffled, no words named). Results are given under each doubt below.
- **Control:** `control.py` shuffles the single-letter values (codes 20–64) 1,000 times. With the key, 93.8 % of decoded letters fall in French words (lexicon `lang/lexicons/fr.json.gz`); the shuffles reach at most 79.6 % (mean 72.7 %, z = 8.87). Output in `control_out.txt`.
- **Tools and AI:** Google Gemini (prior-art search, the two blind transcriptions and the tie-breaker as separate sessions, the gloss sweep, the first draft of the package) and Anthropic Claude (audit of the package against the images, spot-checks of the glosses for 312 and 392 on f261 and f367, the eye-check sheet, corrections after the eye check). BnF Gallica IIIF images; `replay.py`; `control.py`.

## Transcription doubts

Every blind-merged token where the mechanical key output departs from expected 17th-century French/Latin spelling—either from a 17th-century digit look-alike (`1`/`2`, `4`/`7`) or an original scribal slip—is retained verbatim in `transcription.txt`, bracketed in `reading.md`, and listed here for human eye-check against the BnF IIIF scans:

- `154 60 29` (`f309.L01` pos 7–9) - read: `vou[loit]` (`ne s t`); checked: image, decode, transcription; both blind readers read `154 60 29` (`vo u ne s t`) where context expects `vouloit` (`142 24 29`), likely scribal slip or `142`/`154` ink confusion.
- `177` (`f309.L04` pos 9, `f309.L09` pos 7, `f309.L15` pos 3, `f309.L16` pos 10) - read: `qu'il`; checked: image, decode, transcription, human eye; both blind readers wrote `147` (`me`), but W. Williams's blind eye check (example 4 and 7 from the same hand, A/B shuffled) read the middle digit as `7` in all four; corrected to `177` (`qui`) in `transcription.txt`.
- `268` (`f309.L08` pos 15) - read: `[po]int`; checked: image, decode, transcription; blind dispute D09 (`168` vs `268`, tie-breaker chose `268` on curved foot of first digit); `168=po` gives `point`, while `268` is unmapped in `key.tsv`. Eye check (W. Williams): first digit is `2`; kept `268`, still unmapped.
- `189` (`f309.L10` pos 2) - read: `p[r]etendre` (`p se te n d re`); checked: image, decode, transcription; both blind readers read `189` (`se`) where `183` (`re`) gives `pretendre`.
- `177` (`f309.L13` pos 3) - read: `par [le]s voyes` (`par qui s vo y e s`); checked: image, decode, transcription; both blind readers read `177` (`qui`) where `137` (`le`) gives `les`.
- `298` (`f309.L13` pos 12) - read: `jus[ti]ce`; checked: image, decode, transcription; blind dispute D11 (`198` vs `298`, tie-breaker chose `298`); `198=ti` gives `justice`, while `298` is unmapped in `key.tsv`. Eye check (W. Williams): undecided; left open.
- `27` (`f309.L17` pos 7) - read: `presser`; checked: image, decode, transcription, human eye; blind dispute D13 (`24` vs `27`, tie-breaker chose `24`); W. Williams's blind eye check read the second digit as `7`; corrected to `27=p`.
- `49` (`f309.L18` pos 13) - read: `re[su]lta[t]` (`l ta u`); checked: image, decode, transcription; both blind readers read `49` (`u`) at end of `resultat` where `29`/`61` (`t`) is expected.
- `197` (`f310.L02` pos 13) - read: `ce[tte]` (`ce te`); checked: image, decode, transcription, human eye; blind dispute D16 (`197` vs `297`, tie-breaker chose `297`); W. Williams's blind eye check read the first digit as `1`; corrected to `197`. The spelling `cete` is the cipher's; the reading marks `[tte]`.
- `49` (`f310.L16` pos 5) - read: `fu[st]` (`fu u`); checked: image, decode, transcription; both blind readers read `49` (`u`) where `48 29` (`st`) is expected.
- `79` (`f310.L17` pos 7) - read: `offriroi[t]` (`o f f ri ro i ce`); checked: image, decode, transcription; both blind readers read `79` (`ce`) where `29`/`61` (`t`) is expected.
- `17 6` (`f315.L01` pos 1–2) - read: `[que]`; checked: image, decode, transcription; blind dispute D29 (`17 6` vs `146`, tie-breaker chose `17 6` noting a visible gap between `17` and `6`); likely split writing of `176=que`, left unmapped in `key.tsv`. Eye check (W. Williams): two groups with a gap; kept as written.
- `57` (`f315.L07` pos 4) - read: `persecutione[m]` (`ti o ne o`); checked: image, decode, transcription; both blind readers read `57` (`o`) where `45` (`m`) is expected for Latin accusative `persecutionem`.
- `198` (`f315.L08` pos 3) - read: `de ce[tte] cour` (`de ce ti co u r`); checked: image, decode, transcription; both blind readers read `198` (`ti`) where `197` (`te`) is expected.

## Remaining gaps

- **Code `52` (`f309.L19`, `assem[52]lee`):** Context points to `b` (`assemblee`), consistent with single-letter homophone series (`40=b`), but no contemporary gloss for `52` was found across the inspected `DE=91` leaves of Baluze 178. Left unmapped in `key.tsv` and marked `[b]` in `reading.md`. Blocker: no gloss of `52` in the leaves inspected.
- **Code `194` (`f309.L18`, `re[194]ltau`):** Alphabetical syllable order (`192=so`, `196=ta`) and context (`resultat`) point to `su`, but `194` was not on the Step 3 gloss-verification list and has no confirmed primary gloss yet. Left unmapped in `key.tsv` and marked `[su]` in `reading.md`. Blocker: no gloss of `194` found yet.
- **Unmapped groups `268` (`f309.L08`), `298` (`f309.L13`) and `17 6` (`f315.L01`):** kept as written. The eye check confirmed `268` and the split `17 6`; `298` against `198` was left undecided. Blocker: none of these numbers occurs in the key chart or in any gloss seen, so they stay marked (`[po]int`, `jus[ti]ce`, `[que]`) as probable slips of the clerk.

## Escalation

- **Human eye check done (W. Williams, 19 Dec 2026):** 11 spots checked blind; six corrections applied (four `147`→`177`, `24`→`27`, `297`→`197`); `268`, `32` (f309.L04, a[c]comodement), `17 6` and `312` (f310.L03, glossed `audiance` on f261) confirmed as read; `298` (f309.L13) left open.
- **Optional gloss lookup for `52` and `194`:** Check the remaining uninspected glossed `DE=91` leaves in Baluze 178 (`f337`, `f373`–`f376`, `f430`, `f432`, `f477`) for contemporary interlinear glosses on `52` (`b`) and `194` (`su`).
- **Out-of-scope sister dispatches:** Additional bare `DE=91` dispatches exist in Baluze 178 (e.g., `f324`–`f327`, 17 Jan 1661, and `f299`–`f300`, `f331`–`f333`, `f359`–`f363`) and can be prepared as separate follow-on targets if desired.
