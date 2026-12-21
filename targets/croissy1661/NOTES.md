# croissy1661 — Charles Colbert de Croissy, Rome, January 1661: four letters in one key

BnF MS Baluze 178 (Gallica ark:/12148/btv1b9001581s). Four letters of Charles Colbert de Croissy's Roman mission, all in the Colbert–Croissy cipher (S. Tomokiyo, Cryptiana, DE=91), read with one `key.tsv`:

| Letter | Folios (canvases) | Date, addressee | Cipher runs |
|---|---|---|---|
| 1 | fols. 128r–128v (f309–f310) | duplicata of the letter to Mazarin of 10 Jan 1661 | runs 1–14 |
| 2 | fols. 130v–131r (f314–f315) | Rome, 10 Jan 1661 | runs 15–24 |
| 3 | fols. 135v–137r (f324–f327) | to J.-B. Colbert, Rome, 17 Jan 1661 | runs 25–49 |
| 4 | fols. 138r–139v (f331–f334) | duplicata to Mazarin, Rome, 17 Jan 1661 | runs 50–65 |

Letters 3 and 4 were first submitted as `croissy1661b` (PR #2828) and `croissy1661c` (PR #2894). They are combined here because the four letters share one key (review of 20 Dec 2026, "one key, one entry").

## Historical Context

During late 1660 and early 1661 Charles Colbert de Croissy, brother of Jean-Baptiste Colbert, was in Rome for Cardinal Mazarin and Louis XIV, dealing with the Duke of Modena's claims on the Apostolic Chamber, the Castro/Parma affair, and the nomination to consistorial benefices in Artois and Roussillon.

- **Letter 1 (10 Jan 1661, to Mazarin, duplicata).** Cardinal d'Este's view: if the King makes only simple offices for the Duke of Modena, the Duke will take whatever settlement the Pope offers; if the King means to press, the Duke should give up nothing he can justly claim and be ready to back his right by force. Croissy answers that France must act together with Spain. D'Este replies that the Spanish ambassador would speak for Modena, but that Madrid will not let him displease the Pope while Spain is at war with Portugal.
- **Letter 2 (10 Jan 1661).** The Pope's illness, which Croissy does not yet trust his informants enough to report to Mazarin, and the contacts between Cardinal Chigi and agents of the exiled Cardinal de Retz, with the Pope's Latin sentence to Retz: *aegre patimur quod semper eximia virtus tua persecutionem patiatur*.
- **Letter 3 (17 Jan 1661, to J.-B. Colbert).** Croissy's frank account of his handling of the Castro/Parma affair and his relations with Cardinal Antoine Barberini; Rome "poisoned" against France; the bull of incameration of Castro not yet published; the Abbey of Saint-Vaast d'Arras forced into Consistory, which Croissy thinks is the Pope's intention.
- **Letter 4 (17 Jan 1661, to Mazarin, duplicata).** D'Este advises against pressing Modena's four million écus now, with Spain tied up in Portugal and the Pope cool toward France; on Artois and Roussillon, d'Este thinks Brienne opened the matter to the Nuncio too early and proposes a trade (the King to accept Roussillon "by grace and indult" if the Pope yields on Artois). Mazarin died seven weeks later, on 9 March 1661.

## The contemporary decipherment of letter 1

Letter 1 is the end of a duplicata (fol. 126r is headed "Duplicata de la l.re de V.E. du Xe Januier 1661"). The original letter is at fols. 121r–125v (f297–f301), signed "A Rome le 10e Januier 1661" (fol. 125v). It is in the same cipher, and a clerk wrote the decipherment between the lines. Tomokiyo's note on the cipher lists it as "f.121 (undeciphered copy at f.126)". Dan Bourdeau pointed us to it in the review of PR #2822 on 20 Dec 2026, and we read it on 21 Dec 2026. The decipherment of the passage that letter 1 covers (fols. 124r–125r, f298–f300) is transcribed in `contemporary_letter1.md`.

Comparison, word by word, of `reading.md` (letter 1) with the clerk's decipherment:

- The two agree on every word except these: `vou[lust]`, `p[r]etendre`, `[le]s`, `resulta[t]`, `premier[e]`, `fu[t]`, `offriroi[t]`, `[po]int`, `a[c]comodement`, `lu[y]`, `ce[tte]`, `interest[s]` (the reading supplies the clerk's letters, marked), `peut` (clerk: `put`) and `l'ambassadeur` (clerk: `l'Amb.r d'espagne`, twice).
- Comparing the cipher of the two copies group by group at the doubtful places showed that the duplicata's writer made copying slips (`154` for `145`, `177` for `137`, `79` for `29`), and that three of our blind readings were wrong (`49` for `79`, `298` for `198`, and, on the original's evidence only, `268` for `168`). The first two are corrected in `transcription.txt`. `268` is kept because W. Williams's eye check read a `2`.
- The clerk's decipherment has no word that the key cannot produce. It gives no value for any code outside `key.tsv`.

## Method, tools and checks

- **Blind transcription.** Each letter was copied by two independent blind readers (no key, no plaintext) and a blind tie-breaker: letters 1–2, 769 of 799 groups agreed (96.25%); letter 3, 590 of 602 (98.01%); letter 4, from full-resolution IIIF region strips, 509 of 539 (94.43%). No digit was changed afterwards to make a word fit.
- **Human eye checks.** W. Williams checked doubtful groups by eye on blind sheets (whole line, red arrow from below, example digits from the same hand, A/B shuffled, no words named): 11 spots in letters 1–2 (19 Dec 2026), 9 in letter 3 (19 Dec 2026), 12 in letter 4 (20 Dec 2026). Results are under each doubt below.
- **Key.** S. Tomokiyo's chart for the Colbert–Croissy cipher (DE=91), extended with 24 codes read from contemporary interlinear glosses on other DE=91 leaves of Baluze 178 (16 in PR #2822, 8 in PR #2828; each row of `key.tsv` names its gloss). The glosses for `52` (`b`) and `194` (`su`) close two codes that were open in letter 1. No value comes from context alone.
- **Replay.** `docs/_replay.py croissy1661 --check` reproduces: 715 of 742 words exactly as the key gives them (96.4%), 27 marked, 0 unmarked, 0 unread; units 1,786 of 1,804 (99.0%). By letter: 1, about 192 of 204 words (94%); 2, 103 of 106 (97%); 3, 225 of 229 (98%); 4, 197 of 205 (96%).
- **Control.** `control.py` shuffles the single-letter values (codes 20–64) 1,000 times over all 65 runs. With the key, 92.5% of decoded letters fall in French words (lexicon `lang/lexicons/fr.json.gz`); the shuffles reach at most 80.3% (mean 73.7%, z = 8.21). Output in `control_out.txt`.
- **Tools and AI.** Google Gemini: prior-art searches, the blind transcriptions and tie-breakers (separate sessions), the gloss sweeps, first drafts of the packages. Anthropic Claude: audit of each package against the images, the eye-check sheets, corrections after the eye checks, the comparison of letter 1 with the original and its decipherment, and this combined target. BnF Gallica IIIF images; `replay.py`; `control.py`.

## Transcription doubts

Each entry gives the group as kept in `transcription.txt`, what the reading has, and what settled it.

### Letters 1–2 (f309–f310, f314–f315)

- `154` (`f309.L01` pos 7) - read: `vou[lust]`; checked: image, decode, transcription, contemporary decipherment; both blind readers read `154` (`ne`), and the duplicata has `154` in the ink (full-resolution crop); the original on fol. 124r has `145` (`lu`) at this place and the clerk glosses `voulust`. A copying slip of the duplicata's writer; the reading supplies `lust` from the clerk.
- `79` (`f309.L07` pos 7) - read: `que ce put estre`; checked: image, decode, transcription, contemporary decipherment; both blind readers read `49` (`u`); at full resolution the duplicata has `79` (`ce`), as the original on fol. 124r has, with the clerk's gloss `que ce put`. Corrected to `79`.
- `177` (`f309.L04` pos 9, `f309.L09` pos 7, `f309.L15` pos 3, `f309.L16` pos 10) - read: `qu'il`; checked: image, decode, transcription, human eye; both blind readers wrote `147` (`me`), but W. Williams's blind eye check (example 4 and 7 from the same hand, A/B shuffled) read the middle digit as `7` in all four; corrected to `177` (`qui`) in `transcription.txt`.
- `32` (`f309.L04` pos 2) - read: `a[c]comodement` (`a e co mo de me n t`); checked: image, decode, transcription, human eye, contemporary decipherment; W. Williams's eye check confirmed `32` (`e`); the original on fol. 124r has `31` (`c`) and the clerk glosses `accommodement`. A copying slip of the duplicata's writer.
- `268` (`f309.L08` pos 15) - read: `[po]int`; checked: image, decode, transcription, human eye, contemporary decipherment; blind dispute D09 (`168` vs `268`, tie-breaker chose `268`); W. Williams's eye check read the first digit as `2`, so `268` is kept as written. The original on fol. 124r has `168` (`po`) here and the clerk glosses `point`; the reading supplies `po` from the clerk.
- `189` (`f309.L10` pos 2) - read: `p[r]etendre` (`p se te n d re`); checked: image, decode, transcription; both blind readers read `189` (`se`) where `183` (`re`) gives `pretendre`. The original on fol. 124r has `183` here and the clerk glosses `pretendre`; the duplicata's third digit is a doubtful 9/3 at full resolution (not put to the eye check).
- `177` (`f309.L13` pos 3) - read: `par [le]s voyes` (`par qui s vo y e s`); checked: image, decode, transcription, contemporary decipherment; both blind readers read `177` (`qui`), and the duplicata's ink has `177` (full-resolution crop, its `3` in `38` beside it is distinct); the original on fol. 124r has `137` (`le`) and the clerk glosses `les`. A copying slip of the duplicata's writer.
- `198` (`f309.L13` pos 12) - read: `justice`; checked: image, decode, transcription, contemporary decipherment; blind dispute D11 (`198` vs `298`, tie-breaker chose `298`); W. Williams's eye check left it undecided. At full resolution (3,800 px a page) the first digit is this writer's plain `1`, and the original on fol. 124r has `198` (`ti`) with the clerk's gloss `justice`. Corrected to `198`.
- `27` (`f309.L17` pos 7) - read: `presser`; checked: image, decode, transcription, human eye; blind dispute D13 (`24` vs `27`, tie-breaker chose `24`); W. Williams's blind eye check read the second digit as `7`; corrected to `27=p`.
- `49` (`f309.L18` pos 13) - read: `resulta[t]` (`re su l ta u`); checked: image, decode, transcription, contemporary decipherment; both blind readers read `49` (`u`); the original has `49` too and the clerk glosses `resultat`. Kept as written; the reading supplies `t` from the clerk.
- `197` (`f310.L02` pos 13) - read: `ce[tte]` (`ce te`); checked: image, decode, transcription, human eye; blind dispute D16 (`197` vs `297`, tie-breaker chose `297`); W. Williams's blind eye check read the first digit as `1`; corrected to `197`. The spelling `cete` is the cipher's; the reading marks `[tte]`.
- `49` (`f310.L16` pos 5) - read: `fu[t]` (`fu u`); checked: image, decode, transcription, contemporary decipherment; both blind readers read `49` (`u`); the original has `105 49` too and the clerk glosses `fut`. Kept as written; the reading supplies `t` from the clerk.
- `79` (`f310.L17` pos 7) - read: `offriroi[t]` (`o f f ri ro i ce`); checked: image, decode, transcription, contemporary decipherment; both blind readers read `79` (`ce`) and the duplicata's ink has `79` (full-resolution crop); the original on fol. 125r has `29` (`t`) and the clerk glosses `offriroit`. A copying slip of the duplicata's writer.
- `17 6` (`f315.L01` pos 1–2) - read: `[que]`; checked: image, decode, transcription; blind dispute D29 (`17 6` vs `146`, tie-breaker chose `17 6` noting a visible gap between `17` and `6`); likely split writing of `176=que`, left unmapped in `key.tsv`. Eye check (W. Williams): two groups with a gap; kept as written.
- `57` (`f315.L07` pos 4) - read: `persecutione[m]` (`ti o ne o`); checked: image, decode, transcription; both blind readers read `57` (`o`) where `45` (`m`) is expected for Latin accusative `persecutionem`.
- `198` (`f315.L08` pos 3) - read: `de ce[tte] cour` (`de ce ti co u r`); checked: image, decode, transcription; both blind readers read `198` (`ti`) where `197` (`te`) is expected.
- `35 306` (`f310.L06`) and `383 25 306` (`f310.L15`) - read: `l'ambassadeur`, `Monsieur l'ambassadeur`; checked: image, decode, transcription, contemporary decipherment; the clerk glosses both as `l'Amb.r d'espagne` / `Mr l'ambassad.r d'Espagne`. `306` is `ambassadeur` on Tomokiyo's chart; the clerk's `d'Espagne` is his gloss from the context and is given in the translation in brackets, not added to the key.
- `165 49 29` (`f310.L10`) - read: `peut`; checked: image, decode, transcription, contemporary decipherment; the clerk writes `put`. The key gives `peut`, which is kept.

### Letter 3 (f324–f327)

- `319` (`f324.L27` pos 10) - read: `qui n'a pas beaucoup nuit`; checked: image, decode, transcription, human eye; blind dispute D01 (`329` vs `319`), tie-breaker picked out-of-key `329`; W. Williams's blind eye check (example 1 and 2 from the same hand, A/B shuffled) read the middle digit as `1`; corrected to `319=beaucoup` (gloss in the sibling key).
- `85` (`f324.L29` pos 6; 2000px box `[1213, 2360, 1280, 2420]`) - read: `c[e]te` (`co te`); checked: image, decode, transcription; both blind readers read `85` (`co`) before `197` (`te`) where French expects `79` (`ce`) for `cete`/`cette`. Eye check (W. Williams): first digit is `8`; kept `85`.
- `129` (`f325.L06` pos 12; 2000px box `[1493, 800, 1580, 867]`) - read: `et si [..] reussisois`; checked: image, decode, transcription; both blind readers read `129` (unmapped, not found on 45 glossed leaves) where `128` (`je`) fits French `et si je reussissois`. Eye check (W. Williams): middle digit `2`, last digit `9`; kept `129`, still unmapped.
- `77` (`f325.L23` pos 8; 2000px box `[1113, 2253, 1220, 2327]`) - read: `[c'e]st bien veritable` (`bu s t`); checked: image, decode, transcription; both blind readers read `77` (`bu`, verified on `f367 l.8` and confirmed in `la bulle` at `f326.L20`) where `79` (`ce`) gives `c'est` (`79 60 61`). Eye check (W. Williams): undecided; left as read.
- `61` (`f326.L02` pos 13) - read: `changement`; checked: image, decode, transcription, human eye; blind dispute D04 (`62` vs `61`), tie-breaker picked `62`; W. Williams's blind eye check read the last digit as `1`; corrected to `61=t`.
- `91 98 153 25 198` (`f326.L03` pos 1–5; 2000px box `[720, 565, 1140, 640]`) - read: `de nalti fera rien`; checked: image, decode, transcription; both blind readers agreed on `91 98 153 25 198` (`de [null] na l ti`), kept literally in `reading.md` as an unresolved phrase or proper name before `fera rien`. Eye check (W. Williams): the second group starts with `9`; kept `98`.
- `18 695` (`f326.L19` pos 11–12; 2000px box `[1453, 1980, 1847, 2087]`) - read: `m'int[..][..]isissent`; checked: image, decode, transcription; blind dispute D05 (`18 695` vs `186 95`), tie-breaker picked out-of-key split `18 695` on baseline spacing; `186 95` (`ro du`) gives `m'introduisissent`. Eye check (W. Williams): undecided where the gap falls; left as read.
- `95` (`f326.L24` pos 3; 2000px box `[733, 2456, 1047, 2560]`) - read: `et i[l]s veulent` (`i du s`); checked: image, decode, transcription; blind dispute D06 (`95=du` vs `85=co`), tie-breaker picked `95` while noting an open-left lower flourish that could also fit `35=l` (`ils`). Eye check (W. Williams): first digit is `9`; kept `95`.

### Letter 4 (f331–f334)

- `164` (`f331.L14` pos 15) - read: `ne jugeoit pas`; checked: image (W. Williams blind eye check, 20 Dec 2026: first digit is the writer's hooked 1), decode, transcription; both blind readers had `264` (unmapped).
- `189` (`f331.L16` pos 14) - read: `presser`; checked: image (W. Williams eye check: hooked 1), decode, transcription; blind dispute `189`/`289`, tie-breaker had picked `289`.
- `197` (`f331.L20` pos 16) - read: `porter`; checked: image (W. Williams eye check: middle digit 9), decode, transcription; blind dispute `197`/`177`, tie-breaker had picked `177`.
- `183` (`f332.L13` pos 14; `f332.L14` pos 7; `f332.L15` pos 4) - read: `conjoncture`, `faire`, `qu'a present`; checked: image (W. Williams eye check: hooked 1 in all three), decode, transcription; tie-breaker had picked `283`.
- `283` (`f331.L24` pos 4) - read: `d'emp[..]ssement`; checked: image (W. Williams eye check: first digit 2, as read), decode, transcription; `283` is not in the key; `183` (`re`) would give `d'empressement`, so a writer's slip is likely; left as a hole.
- `57` (`f332.L01` pos 8) - read: `si[m]ples` (`si o p le s`); checked: image, decode, transcription; both blind readers read `57` (`o`) where `45` (`m`) gives `simples`; scribal slip or `57`/`45` look-alike.
- `197` (`f332.L15` pos 14) - read: `justes`; checked: image (W. Williams eye check: hooked 1), decode, transcription; tie-breaker had picked `297`.
- `434` (`f332.L16` pos 3) - read: `preten[..]s`; checked: image (W. Williams eye check: last digit 4, as read), decode, transcription; `434` is not in the key (`437` = `tion` would give `pretentions`); likely a writer's slip; left as a hole.
- `2236` (`f333.L10` pos 10; `f333.L12` pos 12) - read: `Monsieur le cardinal d'Este [..] [..]vi` and `bri[..]ne`; checked: image, decode, transcription; both blind readers glued `22 36` (`e n` = `en`) as 4-digit `2236`; no code above 4xx exists in this key; spacing not put to the eye check, so left as written.
- `173` / `108` (`f333.L10` pos 11-12) - read: `[..] [..]ge`; checked: image (W. Williams eye check, 108 not 208, and the middle digit of 173 looked to him like neither 7 nor 9, possibly 3), decode, transcription; `173` stays open.
- `186` (`f333.L11` pos 5) - read: `auroit`; checked: image (W. Williams eye check: hooked 1), decode, transcription. `286` (`f333.L17` pos 5, `pour[..]it`) was not on the sheet and is kept as read; same look-alike, so probably `186` (`pourroit`).
- `58` (`f333.L13` pos 14) and `68` (`f333.L14` pos 5) - read: `[o]uvert` (`r u ve r t`) and `[que] luy` (`la lu y`); checked: image, decode, transcription; both blind readers agreed on `58` (`r`, vs `55`=`o`) and `68` (`la`, vs `176`=`que`); likely scribal encoding slips.
- `22` (`f333.L15` pos 2) and `32` (`f333.L15` pos 7) - read: `i[c]y` (`i e y`) and `a[c]cordant` (`a e co r da n t`); checked: image, decode, transcription; both blind readers agreed on `22`/`32` (`e`) where `c` (`26`/`30`) is expected; likely scribal `e`/`c` slips.

## Remaining gaps

- **Codes `364`, `368`, `371`, `388`, `418`, `129`** (letters 3–4): no gloss found on the DE=91 leaves inspected. Context suggests `grace` (`364`), `intelligence` (`368`), `Lio[ne]` (`371`), `nonce` (`388`) and `Roy d'Espagne` (`418`); these are given with a question mark in the translation only. Blocker: no primary gloss yet. Next step: the glossed DE=91 leaves of Baluze 178 not yet read for these codes (for example the duplicata of 20 Dec 1660 at fols. 142r ff., f339–f345, which carries an interlinear decipherment).
- **Digit groups kept as written: `268` (f309.L08), `17 6` (f315.L01), `283` (f331.L24), `434` (f332.L16), `173` (f333.L10), `286` (f333.L17), `2236` (f333.L10, f333.L12), `18 695` (f326.L19), `77` (f325.L23).** Blocker: confirmed as written by eye, or undecided by eye; for `268` the original has `168`. Each is marked in `reading.md`.
- **The 17 January originals.** Letter 3 is itself the original (clear opening and signature). For letter 4, a duplicata, we looked for the original with a decipherment in canvases f311–f351 and did not find it. The glossed letter at f339–f345 is the duplicata of 20 Dec 1660. Blocker: the rest of the volume has not been searched for it.

## Escalation

- **Siblings:** the four letters above; the glossed original of letter 1 (fols. 121r–125v) used for the comparison.
- **Clear pages:** clear text of each letter is in `transcription.txt` (quoted).
- **Known keys:** Tomokiyo's DE=91 chart, plus the glosses named in `key.tsv`.
- **Human eye checks:** done for all four letters (see above). A further sheet could settle `p[r]etendre` (f309.L10, 9 or 3), where the original's cipher has `183`.
