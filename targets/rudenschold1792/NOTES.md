# Notes — Magdalena Rudenschöld to G. M. Armfelt, 21 December 1792 (N:o 97)

Status: read in part, open avenues (29 Dec 2026: 417 of 473 cipher words sure, 88.2%; 50 probable, 6 codes open). Until 29 Dec 2026 the count was 427 of 473 (90.3%); an independent copy of the whole cipher (issue #4910) took back 11 of our corrections, see "An independent copy". The first count, 467 of 473, took every word with a value as read; the review of PR #3959 counts as probable the words that need a value set after the measurement from this same letter, and the words where the reading departs from the key (*compte*, *lui dire*, *priai*).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Source and archival discovery

- **Target document:** Kansallisarkisto (National Archives of Finland), *Gustaf Mauritz Armfeltin arkisto*, `1430075620` (*Brevväxling 1792b*), pp. 347–349 (`p347`, `p348L`, `p348R`, `p349`; 4 manuscript pages, 85 lines, 927 cipher groups). Headed `le 21 Decembre N° 97.`
- **Historical context:** Written in Stockholm nine months after the assassination of Gustav III (March 1792), during the regency of Duke Karl and Gustaf Adolf Reuterholm. Magdalena Rudenschöld reports to Gustaf Mauritz Armfelt (exiled as envoy to Naples) on espionage, burning/burying compromising letters, talks with Nils Filip Gyldenstolpe (governor to young Gustav IV Adolf), a proposal transmitted via Russian envoy Otto Magnus von Stackelberg and Johan Fredrik Aminoff to influence Duke Karl, remove Chancellor Lars von Engeström in favour of Christoffer Bogislaus Zibet, and restore the 1720 constitution (`139 117 138 130` = `1000 + 7 + 100 + 20`), plus Ehrensvärd's break with Reuterholm and Aminoff's plan for a revolution and a summer mission to Empress Catherine II in St. Petersburg.
- **Contemporary training material (sibling letters in the same collection, never touching `N:o 97`):**
  - `T1`: Kansallisarkisto `1430075620`, pp. 7–8L (Armfelt's own Sept 1792 encipherment draft `N:o 16`, with cipher numbers written directly above the French plaintext).
  - `T2`: Kansallisarkisto `1430061546`, pp. 244, 245, 248 (J. A. Ehrenström to Armfelt, 20 July 1792, `N:o 17–18`, contemporary interlinear glosses).
  - `T3`: Kansallisarkisto `1430075620`, pp. 321 (Apostille 27 Nov 1792) and 359 (`N:o 101`, Rudenschöld to Armfelt, contemporary glosses).
  - `T4`: Kansallisarkisto `1430086498`, pp. 265, 280L/R, 284, 292 (Rudenschöld to Armfelt, Jan–Feb 1793, contemporary interlinear glosses).

## Cipher system

One-part alphabetical French nomenclator and syllabary (3-digit codes `100–899`, 4-digit codes `9001–9299`, dot-separated in the manuscript):

- `111–139`: numerals (`111–119 = 1–9`, `120–129 = 10–19`, `130–137 = 20–90`, `138 = 100`, `139 = 1000`, `199 = 000`).
- `150–157`: punctuation (`150 = .`, `153 = '`, `154 = .`).
- `219–260`: single and doubled letters alphabetically (`a–z`, with `223/224 = c/cc`, `227/228 = e/é`, `229/230 = f/ff`, `238/239 = l/ll`, `240/241 = m/mm`, `242/243 = n/nn`, `248/249 = r/rr`, `250/251 = s/ss`, `252/253 = t/tt`).
- `261–659`: alphabetical French syllabary (`ab..uz`, `ba..bu`, `ca..cu`, `cha..chu`, `cla..clu`, `cra..cru`, ..., `va..vu`, `zi`; `i/j` merged).
- `664–724`: common French word endings (`664 = ance`, `665 = ant`, `670 = ence`, `671 = ent`, `673 = eux`, `681 = ment`, `683 = nce`, `684 = nt`, `685 = nte`, `686 = oient`, `689 = oit`, `713 = sion`, `714 = rd`, `719 = sse`, `720 = ssion`, `721 = st`, `724 = tion`).
- `731–885`: alphabetical common French words `A–I/J` (`731 = accorder` through `885 = il`).
- `9011–9152`: alphabetical common French words `L–V` (`9011 = lettre` through `9152 = vu`).
- `9161–9186`: titles, courts, and sovereigns (`Comte, cour, Duc, Roy, Impératrice, Suède`).
- `9187–9273`: Swedish political figures alphabetically (`9187 = Ehrenström`, `9210 = Gyldenstolpe`, `9215 = Lagerbring`, `9224 = Reuterholm`, `9226 = Rosen`, `9227 = Ruuth`, `9231 = Stackelberg`, `9233 = Toll`), places (`9248 = Hambourg`, `9258 = Pétersbourg`, `9259 = Poméranie`, `9262 = Russie`, `9264 = Stockholm`, `9265 = Stralsund`), and a short supplement (`9269 = Stackelberg`, `9270 = Nordin`, `9273 = Gentil-homme`).

## Held-out test and blindness disclosure

- **Scope of blindness:** During the initial archive sweep of `1430075620`, pages `p347` and `p349` were triaged at page level solely to confirm that `N:o 97` was a multi-page bare cipher letter; `p348` (both sides) remained unopened until transcription. Two independent AI-session blind transcribers (Pass A and Pass B, neither given any key or training letter) transcribed all 4 pages from cropped horizontal strips (`transcription/holdout_passA.txt`, `transcription/holdout_passB.txt`), agreeing on 85/85 lines, 927/927 groups, 94.71% exact and 99.14% compatible (`transcription/holdout_consensus.txt`).
- **Training-only key:** `verification/key_v1.tsv` (309 codes) was built solely from `T1–T4` before any decoding of `N:o 97`. One 2-word contemporary pencil gloss on `p347.19` (`meme temps` above `9026 9132`) was not used in building `key_v1.tsv` (both codes were independently attested in `T1` and `T4`).
- **Pre-registered freeze & single measurement (`RESULT_v1.json`):** Frozen in commit `4afacff0fec` (`MANIFEST_v1.sha256` SHA-256 `ecdf944ff01e00936ce28a672d6de4ae20a51da712902e5d7d94e9e61b796d0d`) and registered on Issue `#1023` (`https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-8070353919`) before `tools/holdout/measure.py` ran once.
- **Outcome (`NOT VALIDATED` against pre-set 0.45 bar):** `coverage = 0.9127` (91.27% of 928 groups covered by `key_v1.tsv`), `lex` score `0.4011` vs controls `best = 0.0969`, `mean = 0.0541`, `sd = 0.0145`, `0/200` controls at or above (`p = 0.005`, `z = +23.86`, margin `+0.3042` over best control). The run is recorded honestly as `NOT VALIDATED` because `0.4011 < 0.45`: with `min_groups = 2`, single-group nomenclator words (`9011–9273`, `737–885`) contribute letters to the denominator but cannot score alone. No parameters or files were adjusted after measurement.

## An independent copy (29 Dec 2026, issue #4910)

Team CIARA (a Claude model; no person took part) copied the whole cipher from the Astia images before opening our copies: 928 groups in 85 lines. Recounted here with our own script, leaving out the two groups that were known beforehand: 864 of 926 agree with the adjudicated copy as it then stood (93.3%), 3 are compatible, 58 differ, 1 is only in theirs. Against the blind consensus: 860, 21, 44 and 1. After a second look they give 31 of the differences as their own misreadings.

At 13 of our corrections they still see another number. Our corrections were made after the first decoding, by a reader who knew the sense. The images were not opened for this decision (the Astia viewer sent our request to a page that asks for further steps), so it rests on the copies:

- **Taken back, 11 places.** No copy made without the key has our number. The transcription now has the number seen without the key; the word stays in the reading as probable, because the sense asks for it (a slip of the writer is possible, as with 713 below).

| Line | Group | Was | Now | Word | Copies made without the key |
|---|---|---|---|---|---|
| p347.02 | 10 | 252 (t) | 271 (al) | écrit | three earlier copies 271 or 27[1/7], fourth copy 227 |
| p347.07 | 15 | 451 (ir) | 454 (iv) | saisir | 454 in all four |
| p347.13 | 16 | 9019 (les) | 9219 (no value) | les | three copies 9[2/8]19, fourth 9219 |
| p347.19 | 11 | 647 (vo) | 649 (no value) | dévoilerois | 649 in three; the fourth typed 619 and corrected it to 649 on a second look |
| p348L.03 | 3 | 9088 (qui) | 9038 (moyen) | qui | 9038 in all four |
| p348L.13 | 16 | 242 (n) | 250 (s) | son | 250 in all four |
| p348L.14 | 13 | 541 (re) | 540 (ra) | rendre | three copies 340 or [5/3]40, fourth 540, with the flag of a 5 on the first figure |
| p348R.06 | 4 | 541 (re) | 544 (no value) | remplace | three copies [544/514], fourth 544 |
| p348R.07 | 10 | 260 (z) | 268 (no value) | nez | 268 or 26[6/8] in all four |
| p348R.09 | 9 | 371 (eu) | 248 (r) | eu | 248 in all four |
| p348R.20 | 7 | 724 (tion) | 718 (no value) | agitation | 718 in all four |

- **Kept, 2 places.** p348L.14 group 16, 9018 *le* (copies 90[1/7]8; theirs 9078) and p348L.20 group 5, 541 *re* (copies 54[7/1]; theirs 547). Our number is one of the two that our own blind readers allowed, and the sense decides.
- **Kept, but doubtful.** 9139 (p347.08), 458 (p349.03 and p349.04) and 882 (p349.06): all four copies have 9159, 453, 453 and 382, but on the second look they could not settle the figure; 3 and 8 are hard to tell apart in this hand. If these four are wrong too, *un* and *j'ai* and *parler* also become probable (*brouillé* already is).
- **Missing from the list below:** p348L.14, last group, 256 in the consensus and 254 *u* in the adjudicated copy (*gouvernement*). Pass A has 25[6/4]; theirs is 25?. Kept.
- They also see 237 for 231 (p348L.08), 357 for 351 (p348L.14) and 242 for 248 (p348L.19), against all our copies. Kept, not checked on the image.
- No value of the key changes. With the 11 numbers restored, 916 of 927 groups take a value (98.81%); 9219, 649, 544, 268 and 718 have none.

**Was the letter read at the time?** Not settled. They cite the Svenskt biografiskt lexikon: Armfelt's correspondence of the winter of 1792-93 reached Stockholm in March 1794 and was used at the trial. We did not find a decipherment of N:o 97, and the records of the trial were not searched, so this folder no longer claims a first break.

## Transcription doubts

The entries for the 11 places listed above record the correction as it was made in December; they no longer describe the transcription.

All transcription passes (Pass A, Pass B) and post-measurement visual adjudications against high-resolution strip images were performed by AI sessions (no human eye-check of individual digits yet). Every difference between the frozen blind consensus (`transcription/holdout_consensus.txt`) and the adjudicated transcription (`transcription/adjudicated_no97.txt`) is listed below:

- 252 (p347.02, token 10) - read: 252 (t); checked: image, decode, transcription; blind consensus had 271 (al), high-res strip p347_s1 shows 252 completing `358 542 252` = `ec-ri-t` (`écrit`).
- 243 (p347.03, token 8) - read: 243 (nn); checked: image, decode, transcription; blind consensus had 213, strip p347_s1 shows 243 in `541 548 639 548 243 228` (`resoupçonné`).
- 468 (p347.03, token 15) - read: 468 (ne); checked: image, decode, transcription; blind consensus had 463 (me), strip p347_s1 shows 468 in `414 254 645 248 468 681` (`gouvernement`).
- 684 (p347.04, token 15) - read: 684 (nt); checked: image, decode, transcription; blind consensus had `[624/684]`, strip p347_s1 confirms 684 in `se rencontrent`.
- 344 (p347.05, token 3) - read: 344 (di); checked: image, decode, transcription; blind consensus had `34[1/4]`, strip p347_s1 confirms 344 in `344 554 620 248` (`discuter`).
- 484 (p347.06, token 20) - read: 484 (or); checked: image, decode, transcription; blind consensus had `[464/484]`, strip p347_s1 confirms 484 in `d'un 455 484` (`d'un jour`).
- 451 (p347.07, token 15) - read: 451 (ir); checked: image, decode, transcription; blind consensus had 454 (iv), strip p347_s1 shows 451 in `545 452 451` (`saisir`).
- 854 (p347.08, token 2) - read: 854 (faire); checked: image, decode, transcription; blind consensus had `[254/854]`, strip p347_s1 confirms 854 (`je fais donc garder`).
- 9139 (p347.08, token 13) - read: 9139 (un); checked: image, decode, transcription; blind consensus had 9159, strip p347_s1 shows 9139 (`par un autre`).
- 548 (p347.09, token 18) - read: 548 (so); checked: image, decode, transcription; blind consensus had 546 (se), strip p347_s1 shows 548 in `548 684` (`sont`).
- 684 (p347.10, token 10) - read: 684 (nt); checked: image, decode, transcription; blind consensus had `[624/684]`, strip p347_s2 confirms 684 (`ne pouvant`).
- 683 (p347.11, token 2) - read: 683 (nce); checked: image, decode, transcription; blind consensus had 633 (uf), strip p347_s2 shows 683 in `530 545 683` (`présence`).
- 9019 (p347.13, token 17) - read: 9019 (les); checked: image, decode, transcription; blind consensus had `9[2/8]19`, strip p347_s2 shows 9019 (`les intrigues`).
- 343, 647 (p347.19, tokens 10-11) - read: 343 647 (de vo); checked: image, decode, transcription; blind consensus had `34[5/8] 649`, strip p347_s3 shows `343 647 446 458 543 452` (`dévoilerois`).
- 446, 248 (p348L.01, tokens 3, 9) - read: 446 (il), 248 (r); checked: image, decode, transcription; blind consensus had 146 and 278, strip p348L_s1 shows `446 820 546 411 248 343 248` (`il doit se garder`).
- 643 (p348L.02, token 5) - read: 643 (ux); checked: image, decode, transcription; blind consensus had `[646/645]`, strip p348L_s1 shows `319 643` (`ceux`).
- 9234 (p348L.02, token 15) - read: 9234 (open); checked: image, decode, transcription; blind consensus had `923[1/4]`, strip p348L_s1 favours final `4` (`9234`), left open.
- 248, 9088, 458 (p348L.03, tokens 2, 3, 7) - read: 248 (r), 9088 (qui), 458 (le); checked: image, decode, transcription; blind consensus had `[248/242] 9038 ... 758`, strip p348L_s1 shows `468 248 9088 458 318 449 458` (`Mörner qui le cajole`).
- 227 (p348L.06, token 6) - read: 227 (e); checked: image, decode, transcription; blind consensus had `22[1/7]`, strip p348L_s1 confirms 227 (`adore`).
- 513 (p348L.07, token 13) - read: 513 (pa); checked: image, decode, transcription; blind consensus had `[5?3/503/543/583]` due to an ink spot over the middle digit, strip p348L_s1 and context confirm `513 248 621` (`parti`).
- 242 (p348L.13, token 18) - read: 242 (n); checked: image, decode, transcription; blind consensus had 250, strip p348L_s2 shows `548 242` (`son`).
- 541, 9018, 414 (p348L.14, tokens 13, 16, 17) - read: 541 (re), 9018 (le), 414 (go); checked: image, decode, transcription; blind consensus had `340 ... 90[1/7]8 444`, strip p348L_s2 shows `541 242 351 9018 414 254` (`rendre le gouvernement`).
- 743 (p348L.16, token 4) - read: 743 (avec); checked: image, decode, transcription; blind consensus had 443, strip p348L_s3 shows `743 9020` (`avec lui`).
- 365 (p348L.17, token 13) - read: 365 (en); checked: image, decode, transcription; blind consensus had 325, strip p348L_s3 shows `365 531 368` (`en prier`).
- 854 (p348L.18, token 10) - read: 854 (faire); checked: image, decode, transcription; blind consensus had `[354/854]`, strip p348L_s3 confirms 854 (`à faire votre fortune`).
- 540 (p348L.19, token 15) - read: 540 (ra); checked: image, decode, transcription; blind consensus had 542, strip p348L_s3 shows `513 540 453 541` (`paroître`).
- 541 (p348L.20, token 5) - read: 541 (re); checked: image, decode, transcription; blind consensus had `[547/541]`, strip p348L_s3 confirms 541 (`intéresser`).
- 470 (p348R.01, token 3) - read: 470 (no); checked: image, decode, transcription; blind consensus had `[1/7]70`, strip p348R_s1 confirms `483 445 470 242` (`opinion`, identical spelling to training page `p0280R`).
- 258 (p348R.03, token 11) - read: 258 (x); checked: image, decode, transcription; blind consensus had 256, strip p348R_s1 confirms `342 242 412 640 371 258` (`dangereux`).
- 541 (p348R.06, token 7) - read: 541 (re); checked: image, decode, transcription; blind consensus had `[544/514]`, strip p348R_s1 confirms `541 240 524 251 227` (`remplace`).
- 248, 260 (p348R.07, tokens 5, 12) - read: 248 (r), 260 (z); checked: image, decode, transcription; blind consensus had 278 and 268, strip p348R_s1 shows `621 541 248` (`tirer`) and `468 260` (`nez`), followed by clear `ard` (`vieillard`).
- 371 (p348R.09, token 12) - read: 371 (eu); checked: image, decode, transcription; blind consensus had 248 at the tight right margin, strip p348R_s2 supports `219 647 453 371 9140` (`avoit eu une`).
- 848 (p348R.19, token 15) - read: 848 (eut); checked: image, decode, transcription; blind consensus had 648, strip p348R_s3 shows a slightly open top loop compatible with 848 (`eût` between `847=et` and `851=facheux`) in `une révolution eût lieu`; retained as 848 with note.
- 724 (p348R.20, token 9) - read: 724 (tion); checked: image, decode, transcription; blind consensus had 718, strip p348R_s3 shows `219 413 619 724` (`agitation`).
- 458 (p349.03, token 12) - read: 458 (le); checked: image, decode, transcription; blind consensus had 453, strip p349_s1 shows `316 254 446 458 260` (`brouillez`).
- 458, 248 (p349.04, tokens 13-14) - read: 458 248 (le r); checked: image, decode, transcription; blind consensus had `453 24[3/8]`, strip p349_s1 shows `513 248 458 248` (`parler`).
- 882 (p349.06, token 1) - read: 882 (j'ai); checked: image, decode, transcription; blind consensus had 382, strip p349_s1 shows initial 8 matching `885` on the same line (`j'ai dit qu'il`).
- 248 (p349.08, token 7) - read: 248 (r); checked: image, decode, transcription; blind consensus had `[248/246]`, strip p349_s1 confirms `513 248 458 227` (`parlée`).
- 713 (p349.09, token 3) - read: 713; checked: image, decode, transcription; image clearly shows `321 240 713 227` where context demands `compte` (`je t'en rendrois compte`), whereas `713` was glossed `sion` in `co-mi-sion` on `p0265`; likely a scribe slip or dual-use ending code (`pt`/`sion`), left unedited in `decryption_no97.txt`.
- 689 (p349.10, token 4) - read: 689 (oit); checked: image, decode, transcription; blind consensus had `6[3/8]9`, strip p349_s2 confirms `confieroit`.
- 343 (p349.12, token 13) - read: 343 (de); checked: image, decode, transcription; blind consensus had `34[3/8]`, strip p349_s2 confirms `de te de-mander`; clear text word `copirois` also confirmed on strip p349_s2.
- blot (p349.14, between tokens 6 and 7) - read: empty / punctuation spot; checked: image, decode, transcription; strip p349_s2 shows a spot (we wrote "a tiny round rust/ink spot"; the independent copy of issue #4910 sees a large grey blot about one group wide and cannot tell if a group lies under it) between `370 228` (`eté`) and `219 9258` (`à Pétersbourg`) with no missing word (`un voyage cet été à Pétersbourg`).
- 343 (p349.15, token 1) - read: 343 (de); checked: image, decode, transcription; blind consensus had `[348/343]`, strip p349_s2 confirms `343 9133` (`de tout`).

## Remaining gaps

- 50 probable words, marked `[?word]` in `reading_no97.md`. Ten of them (*écrit, saisir, les, dévoilerois, qui, son, remplace, nez, eu, agitation*) fit the sense but not the number as copied without the key; a new look at the page images by somebody who does not know the reading would settle them. The other 40: the 39 values of `key_full.tsv` marked `post_no97` - blocker: workable; look for these codes in glossed letters of the 1792-1793 Armfelt volumes that were not opened.

Six single-occurrence code groups in `N:o 97` (6 of 927 code groups = 0.65%) remain without a confirmed table value:

- `9022` (p347.13: `je dit au Roy le meme soir de la [9022] demander`) - blocker: open-codes; falls between `9021=mais` and `9023=mal`, most likely a scribal slip for `9020=lui` (`de la lui demander`).
- `9160` (p347.14: `auprès de la cour ou plutot [9160] [9242]`) - blocker: open-codes; sits immediately before the title band `9161=Comte, 9162=cour, 9163=Duc`.
- `9242` (p347.14: `auprès de la cour ou plutot [9160] [9242]`) - blocker: open-codes; falls between `9233=Toll` and `9248=Hambourg`, likely a court/place name in `A–G` or a late proper-name entry.
- `9234` (p348L.02: `car il y a [9234]dye et Mörner qui le cajole`) - blocker: open-codes; sits immediately after `9233=Toll` in the Swedish proper-name band, naming a courtier alongside Carl Mörner around Gustav IV Adolf.
- `157` (p349.07: `des [157] que je lui aurois parlé`) - blocker: open-codes; sits in the `150–159` punctuation/particle band (`150=.`, `153='`, `154=.`), functioning as `lors` or a null/punctuation marker in `dès [lors] que`.
- `175` (p349.10: `a la fin de [175] un plan de revolution`) - blocker: open-codes; sits in the `160–189` calendar/date band, naming a month or time unit (context on 21 Dec 1792 points to December or January).

## Escalation

- [x] siblings — searched Kansallisarkisto Armfelt volumes `1430061546` (1792a), `1430075620` (1792b), `1430086498` (1793), `1430094165` (1794); harvested 309 training codes from 12 glossed/draft pages (`T1–T4`).
- [x] clear-pages — checked surrounding clear letters in `1430075620` and `1430086498` for historical context, names (Gyldenstolpe, Stackelberg, Lagerbring, Reuterholm, Ruuth, Aminoff, Zibet, Ehrensvärd, Engeström, Mörner), and orthographic habits (`asteur`, `travaillez`).
- [x] known-keys — catalogues and folders: verified `catalogue.json`, `research/leads.json`, and `targets/` on `origin/main`; no prior entry exists for this cipher or letter (`armfelt1791` and `armfelt1791b` are distinct 1790/1791 systems).
- [x] print — searched Tegnér (1883), Schinkel-Bergman, and online Swedish historical literature for any published reading of Rudenschöld's 21 Dec 1792 `N:o 97`; none found.
- [ ] physical-archive — remaining 6 open codes may appear glossed in uninspected pages of the 1792–1793 Armfelt volumes or in the 1794 treason trial dossiers (*Armfeltska högmålet*, Riksarkivet Stockholm), which have not all been checked.
