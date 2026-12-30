# sartine1775: Sartine to consul de La Vallée at Algiers, 26 June 1775 (catalogue 7111)

Status: in progress. The [30 December supplement](supplement_2026-12-30/README.md) gives 1,761 of 1,828 cipher words (96.3%),
67 holes: 16 values fixed by different words, or by three places, in two letters of the code (Joshua Farrow, issues #5517 and
#5523). It is over the 95% bar; the class stays read in part until the maintainers decide, because many counted words keep a
short or odd form of the code. Some figures should be looked at again (list in the supplement).

**27 December.** The [27 December supplement](supplement_2026-12-27/README.md) gives 1,740 of 1,830 cipher words (95.1%),
90 holes: three groups (355 *vaisseaux*, 8 *vant*, 626 *faut*) taken from a decipherment of the time on Vallière's letters
of January 1765 in the same code (Archives nationales, AE/B/I/132) close five holes. It is over the 95% bar by two words. The class stays
read in part: the margin is too small for a text in which many counted words keep a short or odd form of the code.

**24 December.** Read in part. The [24 December supplement](supplement_2026-12-24/README.md) gives 1,735 of
1,830 cipher words (94.8%), 95 holes, combining a consistent period-decipherment key
(`313 = able`, `261 = gre`, `337 = a`, `431_// = mal`, `118 = verit`, `556_/ = sembl`, `665 = ger`, `305 = e` from
1762 `139r.15-16` *représentée* with `447 = present`, `372 = pouvoir` / `372_// = pouvo`), the 1756 marginal
decipherment `22PO/A/3` f. 132r (`349 = os`, *d'Ossun*; `450 = reponse`), high-confidence AI single-sign image
checks (no human palaeographer; 11/11 controls right at high confidence) on `532 = dont` and six June places, and
internally reviewed June readings checked directly on archive scans (including `54 = laisse`, `188 = paix`,
`591 = ns`, `138 = premier`, `152_/ = desir`, `228 = ayant`, and remaining occurrences of `613`, `579_/`, `631`,
`315`, `166_/`, `434`, *convenues*, *devroit*), while joining four split half-word fragments and marking
`f.147r.2:11` (`des (?)`) doubtful. `menuisier`, `exactement`, `de[304]t`, `avisons cu (?)`, and `442 = jo`
remain open. Andrew Beling's [20 December supplement](beling_2026-12-20/README.md) (PR #2907) gives 1,689 of
1,842 cipher words, 153 holes. Its script checks the updated reading and key. The original replay,
collation and all frozen test files remain with the earlier edition. The 1762 decipherment supports
a change to 170. Two disputed digits have now been read independently. All earlier figures below
describe the versions on their stated dates.

**Earlier edition, 12 December.** Read in part: 1,693 of 1,845 cipher words read (91.8%) in `reading_fr_diplomatic.md` (12 Dec 2026), with 152 holes under the strict count (`scripts/count_words.py`); 96.6% of the 3,078 groups have a value with `key/key_v3.tsv`, which adds the values of Choiseul's 1762 cipher and its period decipherment (22PO/A/5; transcribed by Craig Vander Galien, PR #1889; see "Choiseul's 1762 cipher and key v3"). Before it: 1,683 of 1,858 (90.6%) in `reading_fr_v2.md` with `key/key_v2.tsv` (95.4% of groups). The key as merged passed a pre-registered, time-stamped held-out test on the 1758 letters of the same consulate, narrowly against a pass mark set by judgment and well clear of every control (22PO/A/4, catalogue 7109, 7110; `verification/heldout_1758/`). Not written up: the read bar is not met; for the "read in part, open avenues" tier the known-keys step is still open, and the reading review and the write-up are the maintainers'. Earlier counts: review count of 9 Dec 2026, 1,694 of 1,871 (90.5%, an upper bound); the same reading with the probable-value words as holes, 1,676 of 1,871 (89.6%).

Archives diplomatiques (Nantes), Consulat de France à Alger, 22PO/A/6, ff. 136r-148r, cipher ff. 138r-147v. Image links
by folio: `sources.md`. Work of 9 Dec 2026 by AI agents of ours (Claude Opus 5.5): one agent built the reading; a second
agent, which built none of it, re-checked it and made the corrections recorded below. That earlier pass had no human check.

## Result
- **The pre-registered held-out test missed.** A training key built only from paragraphs 1-7 of the 14 August 1775
  pair (below) was frozen, the manifest stamped by an RFC 3161 service (DigiCert, 9 Dec 2026 09:48:23 GMT), and scored
  once: on the 24 Oct 1774 pair S = 0.657 against a bar of 0.70 (best of 1,000 shuffled-value keys 0.299); on 14 Aug
  paragraph 8 S = 0.677 (best control 0.396; this paragraph had been seen in one trial alignment before the plan, as the
  plan says). Both fall short of the bar and both are far above every control. Most of the shortfall is groups the
  training key had never seen (coverage 0.735 and 0.792); the cold check also found boundary errors in the key (see
  "How the key was built"). The miss does not rule the key out, and it is not a pass. `verification/`.
- **Method: read with a key rebuilt from two period decipherments of the same code** in the same volume: 24 Oct 1774
  (cipher ff. 99v-100r, 226 groups; decipherment on the loose sheet f. 103r) and 14 Aug 1775 (cipher ff. 153r-157v,
  1,187 groups; decipherment ff. 158r-159v, which is the full decipherment, paragraph by paragraph). No decipherment of
  the 26 June letter was found.
- The 26 June cipher is **3,078 groups** in two runs (f. 138r lines 1-5, then f. 138r line 6 to f. 147v). Groups with a
  value: 2,624 (85.3%) from the training key alone; **2,734 (88.8%) with values witnessed by the two decipherments**;
  2,894 (94.0%) adding 35 inferred values graded sure; 2,913 (94.6%) adding 7 graded probable. 165 groups (107
  distinct) are unread. In words of the word-divided reading: 1,858 words, 167 with an unread group or a shortened
  value (holes), 1,691 read (91.0%); 21 words carry a doubt mark.
- The text is continuous French (`reading_fr.md`, English paraphrase `reading_en.md`): Madrid has told the French
  ambassador (the marquis d'[Os]sun) nothing; the Carthagena armament (four hundred transports and forty warships;
  twenty thousand infantry, two thousand cavalry, four thousand mules; landing troops under O'Reilly); Spain's quarrel
  with Morocco (Melilla, Peñón de Vélez, Grimaldi's letter); two armed tartanes put at La Vallée's orders, one to carry
  news, one to take his wife and daughter home if need be; strict orders to keep clear of the Spaniards.
- `docs/_validate.py`: pass (2,913 read tokens; z 12.1 against random keys; above every shuffled refit).

## The 1758 letters and the held-out test of the key (10 Dec 2026)
- **The merged key passed a pre-registered held-out test on the 1758 letters: narrowly against the pass mark, well
  clear of the controls.** Material: every cipher group in
  22PO/A/4 (Archives diplomatiques, Nantes): Moras to Pérou, Versailles, 15 May 1758, ff. 75r-78v, four runs of 702
  groups (catalogue 7109), and Massiac to Pérou, Versailles, 12 June 1758, f. 91r, 35 groups (catalogue 7110). Both
  are the received duplicates ("Duplicata"). No period decipherment of either was found: all 196 images of the volume
  were paged, Pascal Even's inventory lists both as "partiellement chiffré" without a transcription (it notes one for
  Choiseul's 1762 fragment), and Plantet vol. 2 prints only the related letters to the Dey (pp. 238-242).
- Transcription: two readers, without the key and without any decode: the lead agent (A) and a blind helper (H) that
  saw only the images; 612 of 737 groups agree exactly with no doubt mark (0.830); the differences were settled on the
  image without the key (`scripts/settle_1758.py`, with the reason for each). 622 groups firm, 115 doubtful, nearly all
  on f. 75r (faded, and the scan is almost two-tone there) and the faint lines of f. 75v-76r.
- Test (`verification/heldout_1758/`): a share-of-letters measure that credits only French words of 5+ letters spanning
  two code values, against 1,000 value-shuffled keys and 1,000 order shuffles, bar 0.20 and above both maxima; plan,
  key, transcription, scripts and word list hashed and the manifest stamped by DigiCert (RFC 3161, 10 Dec 2026 04:33:42
  GMT) before any decode; run once. **S = 0.216** (621 scored groups, coverage 0.916); best value-shuffled key 0.138,
  best order shuffle 0.117: passed, narrowly against the bar and widely against the controls. Without the 31 groups
  seen before the plan (the catalogue's sample lines and the review's f. 75v line): S = 0.224.
- The 0.20 mark was set on the 1775 letters the key was built from (in-sample S 0.34-0.45, control maxima 0.10-0.15),
  before any 1758 decode, but by judgment, not by a stated rule: a mark at the midpoint between in-sample S and the
  control maxima (about 0.23) would have been missed. The comparison with the controls carries the weight.
- After the fact (independent check, 10 Dec 2026; not pre-registered; `scripts/control_other_codes.py`,
  `verification/heldout_1758/CONTROLS_after_test.txt`): the keys of five other French codes of 1737-1778 in this
  repository score 0.000-0.078 on the 1758 groups, and this key scores 0.000-0.062 on four of those codes' texts, while
  those codes' own keys score 0.10-0.41 on their own texts. Taking the 43 doubtful groups whose digits are complete
  at their first reading raises S slightly (0.224), so leaving them out did not help the score.
- Read as French after the test, with `key/key_v2.tsv` (`reading_1758.md`, line by line with English). The quoted
  words "mérite", "cacher" and "remplir" rest on values added after the test (232, 293, 307), "serai" and "bruit" on
  probable ones (530, 190); "Algériens" is "alger" in the code, "Espagne" is "espagnol", "impression" goes against
  387 = peu (below), and "cacher" also needs 131 where the image gives 191. Moras tells Pérou to aim at preserving the peace
  rather than a rupture or reprisals; to pay the value of the [galiot?] in an arrangement with the shipowner; to yield
  the 9,400 livres of the Jew Busciara's claim only at the last extremity and only if a refusal might have
  consequences; not to give way to the greed of the Algerines; to handle proposals so that he cannot be held to them;
  "il est très essentiel que vous ne perdiez pas de vue ce que je vous en [ai] marqué ci-devant; et je ne dois pas vous
  [ca]cher que, indépendamment des considérations politiques, il seroit [97] de remplir les prétentions du Dey si vous
  ne parvenez à les réduire." Massiac: "Je serai bien aise de [565] l'impression que peut avoir faite à Alger le bruit
  de l'armement ordonné par la cour d'Espagne." Faded f. 75r lines 2-7 do not read.
- Out-of-sample checks of earlier inferred values (all after the test): 532 = afinque (probable) reads "afin que vous ne
  pourrez" and is regraded sure; 11 g, 39 oit, 85 so, 107 va, 253 refus, 318 o, 322 point (three times), 405 M., 641
  dema fit; 591 = ons gives "précédons" where "précédens" is wanted (stays probable); 387 = peu (sure, three 1775
  contexts) gives "l'[peu]pression" in Massiac's line, which wants "im": a conflict, recorded, not resolved.
- **After the test**, 16 values were added from the 1758 contexts with every 1775 occurrence checked
  (`key/values_after_1758.tsv`, `key/key_v2.tsv`; the merged `key/key.tsv` is unchanged): sure 308 consider, 385 tres,
  416 vu, 293 cher (so "chercher" twice, not "songer"), 20 maniere, 424 ner, 202 f, 307 m, 627 lu; probable
  232 mer (no 1774-1775 occurrence; regraded from sure by the independent check), 134 proposition, 599 trop, 28 les,
  615 p, 190 bru, 530 ai. 424, 202 and 307 each have one 1775 occurrence besides the 1758 one. They fill 23 tokens of the 26 June letter (2,913 to 2,936
  groups with a value, 95.4%). None is witnessed by a period decipherment.
- The 26 June reading after the test (`reading_fr_v2.md`; substitutions listed in `scripts/fill_reading.py`): every
  word resting on a value graded probable is marked `(p)` and counted as a hole (the 9 probable groups 170, 213, 317,
  359, 591, 631, 134, 599, 28; 14 words). Strict count: 1,683 of 1,858 words (90.6%). The English
  maintainer-requested translation, sentence by sentence: `reading_en_lines.md`.

## Choiseul's 1762 cipher and key v3 (12 Dec 2026)
- **Craig Vander Galien** (issue #1877, PR #1889, 11 Dec 2026, with AI tools under his direction) transcribed the cipher
  of 22PO/A/5 ff. 139r-140v (672 groups; docket on f. 138v "Lettre du ministre du 4 octobre 1762", received in March
  1763; signed Choiseul, then secretary of state for the Marine) and its period decipherment on the facing ff. 141r-141v,
  showed that it is this code, and gave 387 = im (not peu) and about twenty values new to the key. He also tested
  `key/key_v2.tsv` on the pair after reading it (not pre-registered): 476 of 503 checkable places agree, 27 differ
  (`evidence/choiseul1762/`, his `check_1762.py`). Pascal Even's inventory (1988) had listed the pair; we had listed it
  as not opened. His files are unchanged here.
- **Image check (ours, 12 Dec 2026; AI agent, Claude Opus 5.5, with one blind helper of the same model).** The helper
  transcribed the whole cipher and the decipherment from the images without seeing his files
  (`evidence/choiseul1762/second_reading/cipher_1762_H.tsv`, `decipherment_1762_H.tsv`): 664 of 672 groups agree firm.
  Settled on the image (`second_reading/settlement.tsv`): 139r.13 group 4 is 108, not 103 (de-l-le, "d'elle"); 139v.10
  group 11 is 275, not 276 (re-du-it with 275 = du of the key, so the proposed new value 276 = du is withdrawn); 140r.09
  group 8 stays doubtful (463 or 468); the decipherment reads "d'une avanje" (avanie, an extortion), not "d'un orage",
  at 141r.22, and "leurs" (the decipherer's slip; "sans" is an emendation) at 141r.03, where the cipher has 536 = peut
  (139r.05 group 6, a 6 written over a struck 7): "Elle méritoit peut-être plus de réflexions". The lead agent saw on the image the
  1762 lines 139r.13, 139v.10-12, 140r.05-06 and 140r.09 (79 groups), the decipherment lines 141r.15-17 and 141r.20-22,
  and all six places of 387: 1758 f. 91r.3, 1762 139v.12 and 140r.06, 1775 f. 140r.2, f. 140v.2, f. 144r.15. Everything
  he relies on holds. His test rerun unchanged on the settled text (`second_reading/rerun_settled.py`): 485 of 509 agree,
  24 differ.
- **Key v3** (`key/values_after_1762.tsv`, `key/key_v3.tsv` = key_v2 with these rows; key_v2 is unchanged), every value
  checked on all its occurrences in 1758, 1774, 1775 and 1762:
  - changed (5): 387 peu -> im (1762 impunément, imaginera; fits l'impression 1758 and impénétrable, imprudent, imprévus
    1775); 530 ai -> ois (1762 "J'étois"; so 1758 f. 91r.2 reads "Je serois bien aise", not "serai"); 125 veng -> vent
    (1762 invention, doivent; 1775 éventer, éventés, doivent twice, peuvent; the 1774 "venger" and three ven-only places,
    parvenus, venoit, parvenez, stay as recorded); 567 su -> u (1762 avanture, éprouvé, aveu, and présume spelled pre-u-me
    as at 140r.04 with 425 = u; 1775 soupçonner, n'aurions, plausible; 1758 qu'au point and "je veux" (u for v); su only
    in the 14 Aug "insultes"; 1758 f. 75v.7 "le cas pré-[567]-me" reads the same way if its doubtful 16x is 165 = pre);
    237 uvas -> as (1762 assoupir; fits the 14 Aug "trouv(e)-as-siez" and the 26 June f. 147r.14 "apport[2x7]siez", see
    Transcription doubts). The last four are ours,
    from his files; 387 = im is his.
  - added (29): witnessed by the 1762 decipherment 119 crainte, 159 assez, 160 voir, 319 aussi, 358 nu, 403 ble, 482 of,
    496 ici, 497 impossible, 500 gi, 521 bli, 522 moy, 642 fu, 655 ainsi, 672 secret, 37 particuliere, 345 pen, 373 ha,
    543 conven (his), 47 lettre, 58 chan, 100 manque, 157 gro, 375 permis, 406 asseur, 650 trouble, 667 cre (his, 1762
    only), 368 jen (ours, 1762 only); 91 = sa graded probable, ours, from context (hasardeux 1775, hasard 1758).
  - regraded: 232 mer and 599 trop from probable to sure (witnessed in 1762); 308, 424 and 627 confirmed.
  - not adopted: 276 (the group is 275); 305 (ntée) and 572, whose 1762 values do not fit their 1775 places; 264 = ci
    holds only inside officier (482 551 264 122, the same four groups in 1762 and 1775), 264 = fro stays (1774
    "refroidis").
- **Counts before and after** (`scripts/run_1762.sh`; words resting on a probable value count as holes):
  - 26 June 1775: groups with a value 2,936 -> 2,972 of 3,078 (95.4% -> 96.6%); words 1,683 of 1,858 (90.6%) ->
    1,708 of 1,854 (92.1%) in `reading_fr_v3.md` (Craig Vander Galien's count with his edits, 1,706 of 1,856, differs
    only at four words: plausible and éventés read whole, hasardeux one word (probable) for three, trop sure). Still under the 95% bar: 54 more sure words are
    needed.
  - 1758 (`reading_1758_v3.md`, counted by `scripts/count_words_1758.py`, the faded f. 75r lines 3-7 as 49 holes): 357
    of 528 (67.6%) -> 365 of 526 (69.4%); without the faded lines 357 of 479 (74.5%) -> 365 of 477 (76.5%). New words:
    "hasard" (p), "convenir", "pense", "je veux bien encore vous autoriser", "assez pressé", "qu'au point", "Je serois";
    "mérite", "trop" and "l'impression" no longer rest on a probable or conflicting value.
  - The English (`reading_en_lines_v3.md`) changes only in the sentences whose French changed.
- **The 1758 held-out test is unchanged.** It was run once on 10 Dec 2026 with the merged key (`key/key.tsv`), frozen
  and stamped before any decode; it stands as recorded (S = 0.216 against 0.20). Every value of key_v2 and key_v3 came
  after it, so neither the v3 values nor the improved 1758 decode are evidence for it; the 1758 letters are now
  in-sample for key_v3 (387, 530, 543, 345, 159, 119 and 91 were checked against them).
- What stays open from the pair: see "Remaining gaps" (the groups whose places disagree with their value).
- Caveat on the count: `reading_fr_v3.md` modernises or supplies 309 words against the key output without a mark (276 modernised or supplied, 33 omitted; Andrew Beling's comment of 12 Dec 2026), so the 92.1% is an upper bound for that edition. The diplomatic reading below supersedes that count.

## Diplomatic reading of 26 June 1775

The [French text](reading_fr_diplomatic.md) keeps the spellings and contractions of the code, with genuinely
supplied letters in brackets. The [reading notes](june1775_reading_notes.md) explain the less transparent forms.
The [English translation](reading_en_diplomatic.md) incorporates the changes of sense and the newly exposed gaps.
The earlier v3 reading counted 1,708 of 1,854 as read. The diplomatic count includes 152 holes for unread groups,
supplied text, doubtful readings or probable values. Word divisions and the treatment of supplied articles account
for the change in the total.

Here “read” means equal to the key output, with the sense of forms such as *baaze*, *rucendanst*
and *convenves* still unconfirmed. The 9 December review covered the original French reading.
The grade B review of 12 December covered the earlier v3 files. This edition awaits a fresh review.

`python3 -B scripts/collate_june1775.py --check` reproduces the [309-entry collation](june1775_collation.tsv) against
Andrew Beling’s v3 key and checks that the new edition has no silent differences or unmarked additions. From the
repository root, `python3 -B docs/_replay.py sartine1775 --check` runs the shared replay. The earlier reading,
1762 witnesses and the five documented shortenings in the June transcription underpin the comparison. Craig
Vander Galien directed this collation, carried out with Codex. See [prior readings and searches](PRIOR_ART.md).

Run the strict count with `python3 scripts/count_words.py reading_fr_diplomatic.md validation_v3.tsv --holes "$H"`,
where `H` is the comma-separated list of `inferred-probable` groups in `key/key_v3.tsv`. The same command with
`reading_fr_v3.md` gives the earlier count. Verify file hashes with `shasum -a 256 -c SHA256SUMS.txt`.
The full statistical test on `validation_v3.tsv` passed and is recorded as a solution step. The profile’s
`outcome.validation` continues to describe the original `validation.tsv` that the repository verdict checks.

### Changes to the English translation

The 15 changed lines include two introductory lines and a note on *jouteray*. Line numbers
refer to the source files, counting blank lines.

| [Earlier line](reading_en_lines_v3.md) | [Revised line](reading_en_diplomatic.md) | Earlier wording | Revised wording or addition |
|---:|---:|---|---|
| 3 | 3 | A literal translation of reading_fr_v3.md | The English translation accompanies reading_fr_diplomatic.md |
| — | 11 | — | Added a note on changes of sense and gaps |
| 21 | 22 | princip[…] | princip[al] |
| 57 | 58 | You will even add (?) | [I shall even add] (?) |
| 62 | 63 | — | Added a note on the first-person ending of jouteray |
| 69 | 70 | to punish | to [punish] |
| 71 | 72 | the letter | the [letter] |
| 110 | 111 | back to France | back to France (?) |
| 112 | 113 | if need be | if need be (?) |
| 123 | 124 | according to | [according to] |
| 124 | 125 | exactly (831 = ex?) | [831]actly |
| 135 | 136 | will not be able to take any mistrust of it | cannot become suspicious of it |
| 157 | 158 | [450]dre | terdre (?) |
| 163 | 164 | that France | that France (?) |
| 171 | 172 | might practise | might [carry out] |

## How the key was built
1. Each cipher was transcribed twice blind and settled on the image: 1774 222/226 agree; 14 Aug 1165/1187 (0.981);
   26 June 1519/1531 and 1534/1547 (0.992), 12 settlements. The two period decipherments were transcribed twice blind
   (f. 103r 125/145 words, 14 Aug 718/748 words; most differences are word division) and settled on the image.
2. The 14 Aug cipher was aligned with its decipherment paragraph by paragraph (`scripts/align2.py`, NULLP=0.001), the
   majority value per group taken and 85 boundary errors corrected by hand (`verification/frozen/code/build_key.py`,
   list OVR): the training key, frozen before the test. After the test the same alignment was run on all paragraphs and
   the 1774 pair (`key/key_pairs_v1_builder.tsv`; this file was finished by hand and has no script of its own).
3. Cold check (second agent): 237 groups chosen by rule (1774 f. 100r; 14 Aug f. 155r lines 2-11) were aligned by hand
   to the period French without the builder's key; 212 of 234 agreed with it (0.906). Every disagreement was settled
   on all occurrences in the three letters. A boundary review of the whole pairs key against both decipherments
   (`scripts/refit.py`, log `verification/checks/refit_log.txt`) found more. **34 values were corrected**
   (`key/corrections_after_check.tsv`, with the evidence for each): for example 13 = ront, not nt (auront, seront,
   dureront); 415 = bien, not bie; 455 = lo, not oi (éloigné, l'opinion); 234 = ces, not es (puissances, ces
   bâtiments); 287 = ru, not pru (rupture, paru); 649 = an, not cuit (préséance, méfiance, connoissance; "cuit" copied
   the period decipherer's own misreading "cecuit"). Changes the review proposed that did not survive the target's
   occurrences were rejected (`verification/checks/README.md`: 128, 168, 193, 311, 400, 450, 485, 651).
4. 42 values were inferred from context in the 26 June letter alone (`key/inferred_values_graded.tsv`), each tested
   on all its occurrences: 35 sure, 7 probable (170, 213, 317, 359, 532, 591, 631), none dropped. 591 = ons fits
   pouvons and devons but gives "traonsport" once. One of them, 39 = oit, is also witnessed once in the 14 Aug pair.
   The builder's notes counted 46; the file holds 42.

`key/key.tsv` has one row per group with its source: `aug1775-p1-7` (training pairs), `pairs-after-freeze`,
`checker-correction` (with the evidence) or `inferred-sure` / `inferred-probable`.

## Marks under groups
Small figures (and strokes) are written under some groups; the scripts ignore them. In several clear cases a figure
shortens the value: 115 = articles, but 115 with 4 under it gives arti- (artillerie three times, artificieux); 240 =
négociation, with 5 under it négoci- (négociants); 468 = import- (importance, importantes), with 3 under it imp-
(imprudences, 1774); 645 = employ- (employer, employés), with 2 under it em- (empressé, 1774); 167 = attention, with 4
under it atten- (attendre, four times). Other marked groups do not fit a simple "keep N letters" rule (659 contre with
4, 641 dema with 3). `validation.tsv` marks the three shortened readings in the 26 June letter ([arti], [negoci],
[atten]); the reading writes them {…}. Several of the builder's boundary errors came from aligning these shortened
forms.

## Names and figures, as written in cipher
- Numbers are spelled out: qua·[479]·cen·t (quatre cents), qua·ra·n·te, vi·n·[11]·t mi·l·le, d·eux mi·l·le,
  qua·[479] mi·l·le. 479 = tre and 11 = g are inferred (sure); quarante and deux mille rest on witnessed values only.
- O'Reilly: par [405] [318]·re·il·l·y; 405 = M. and 318 = o are inferred (sure), "reilly" is witnessed.
- Castejón: m de ca·[361]·te·[442]·n. Both blind readers and the settled text read 361 (le); the checker reads the
  middle figure as 4 (341 = s), which gives Ca·s·te·?·n. 442 is unread. The name is not established by the cipher.
- Ossun: m le marquis d·[349]·su·n; 349 is unread.
- Grimaldi, Maroc, Melille, Madrid, Carthagène, Marseille are spelled with witnessed or sure values.
- The figures agree in kind with the standard accounts of the expedition, which give about 20,000 to 22,000 men and
  "more than 300" ships (Plantet 1889, vol. 2, p. 322 n. 1), with Castejón commanding the fleet and O'Reilly the army;
  Sartine's 400 transports and 2,000 cavalry are his own figures from Carthagena before the fleet sailed.

## Prior readers and credits
- The decipherers at the Algiers consulate in 1774-75 (probably consul de La Vallée or his chancellor) wrote out the
  1774 and 14 Aug ciphers; the key rests on their work. Their f. 103r text has slips the key does not follow ("le
  Concur frazer" for le sieur Frazer; "present cec..t" for préséance; "sils feront" for s'ils songeront).
- Pascal Even, *Inventaire analytique des archives du consulat de France à Alger* (1988), lists the three letters as
  partly ciphered and abstracts the 26 June one as "Armements espagnols contre Alger et collusion supposée entre la
  France et l'Espagne".
- Daniel Bourdeau's catalogue entry 7111 (vetted 8 Dec 2026) found the letter, gave its folios, and pointed to the
  14 August clear text as crib material.
- Choiseul's letter of 4 Oct 1762 (22PO/A/5): the period decipherment on ff. 141r-141v (another hand, at the consulate)
  is the witness for the 1762 values; Craig Vander Galien transcribed the pair and drew the values from it (PR #1889,
  11 Dec 2026); our second reading and key_v3 follow (12 Dec 2026).
- Plantet, *Correspondance des deys d'Alger* vol. 2 (1889), prints the Dey's letter of the same day and cites La
  Vallée's own letter of 26 June 1775, but not Sartine's dispatch. No edition or study printing this dispatch was found
  (web searches; Touili's inventory of AE B I 115-145 not seen).
- The 1758 letters: consul Pérou presumably deciphered them on receipt, but no decipherment survives in 22PO/A/4.
  Even (1988) lists both as partly ciphered, with subject abstracts; he names the writer of 12 June "Massias": the
  signature on f. 91r gives Massiac (Claude-Louis d'Espinchal, marquis de Massiac, secretary of state for the Marine
  from the end of May 1758, after Moras; Plantet vol. 2 pp. 241-242 prints his letter to the Dey of 5 June 1758
  announcing it). The ministry's own outgoing-letter registers (Archives nationales, fonds Marine) were not searched;
  a register copy of either dispatch, if one was kept, would be in clear. Daniel Bourdeau's catalogue
  entries 7109 and 7110 (vetted 8 Dec 2026, with Codex) found them and quoted their first lines; issue #1619 (ours,
  9 Dec 2026) decoded those lines with this key and proposed the common code. Plantet vol. 2 pp. 238-242 prints the
  Dey's letter of 30 Nov 1757 and Moras's reply to the Dey of 15 May 1758 (the enclosure f. 79r), not the cipher
  instructions to Pérou.

## Transcription doubts

**20 December, current reading.** Andrew Beling with AI agents (GPT-6). Two readers independently
transcribed the two disputed lines from enlargements before comparison. On f. 143r.9, group 8
is **341**, matching the 4 in group 3. The proposed value of 442 is still uncertain, so the name
remains open. On f. 147r.14, group 5 is **237**, with the 3 of 143 on that line. This supplies
*as* in *apportassies*. At f. 146r.12, 361 gives the second *le*. The first is supplied.
See the [two lines and the comparison with 1762](beling_2026-12-20/README.md) and
[the 76 proposals](beling_2026-12-20/blind.tsv). A separate AI reader checked the 3,078
lookups and the revised count. The 1762 clerk's text supports 170. The readings of 183
and 442 are inferences and their words still count as holes.

Andrew Beling checked both enlarged line samples on 20 December and confirmed **341** and
**237**. This is a spot check of the figures only. The disputed value of 442 remains provisional.
For replication, see Nantes 22PO/A/6, image 144, right page f. 143r line 9, group 8 and
image 148, right page f. 147r line 14, group 5. The supplement already uses these digits.

**Earlier transcriptions through 12 December.** The 341 and 237 decisions above replace the
earlier choices of 361 and 2x7 at those two positions only.

- 26 June f. 143r.9 group 8: 361 (both blind readers, settled) or 341 (checker); decides "Caleté…n" or "Casté…n".
- 1774 f. 100r.1 group 1 (xx8, probably 638 = je) and f. 100r.13 group 3 (10x): unreadable digits.
- f. 103r line 2 last word (le / lt) and line 3 under the stamp; line 14 "cec[..]t" under a smudge.
- 26 June tokens with an undecided digit: 831 (probably 331 = ex, "exactement"), 4x8, 2x7, xxx. 2x7 (f. 147r.14 group 5;
  the blind readers had 237 and 297): seen again on the image on 12 Dec 2026 by a checking agent of ours, the middle digit
  has this hand's flat-topped 3 and no descender, so 237; with 237 = as the word reads "n'y apport-as-siez"
  (apportassiez). Left undecided in the settled transcription, so the counts here do not include it (one word more).
- 115 doubtful groups of 737 (1758, 22PO/A/4; marked ? in `transcriptions/1758_cipher_settled.txt`, listed in `transcriptions/1758_cipher_H_doubts.tsv`) - read: as settled, x for an unread digit; checked: image, decode, transcription; settled on the enlarged image against the second transcriber before the test, the decode read only after the test and changing none of them; most are on f. 75r lines 2-7 and f. 75v lines 8-12 (faded ink, nearly two-tone scan).
- 191 (1758 f. 78v.2, group 10) - read: 191; checked: image, decode, transcription; both readers and the image give 191, but 131 (= ca) would give "vous cacher que", which the sentence wants; this clerk's 3 and 9 differ mainly by the top loop. Open.
- 615 (1758 f. 75v.1, group 5) - read: 615; checked: image, decode, transcription; the first digit has the plain stem of this hand's 6 (as 196 on the same line), the second reader read 515; the decode "rupture" with 615 = p (probable) fits.

- 1762 139r.02 group 1 (22PO/A/5) - read: ?66; checked: image, decode, transcription; the first digit lies under the archive stamp; 666 (= ser, "suposer") fits the period text; not used.
- 1762 139r.05 group 6 - read: 536?; checked: image, decode, transcription; both readers: the third digit struck and a 6 written above; 536 (peut) gives "peut-être", which the sentence wants; the period decipherer wrote "leurs" (not "sans", as first transcribed); not used.
- 1762 140r.09 group 8 - read: 463?; checked: image, decode, transcription; the last digit is blotted (468 is possible, but 468 = import- does not fit "contribution"); not used.

## Remaining gaps

- After the 30 December supplement 41 groups have no value (47 places). Blocker: open-codes. The README of 27 December
  lists proposals that are still not counted (80, 677, 437, 288); for 437 the June image of f. 141v line 1 (361 or 341) would decide.
- All 101 occurrences of the 72 groups without values appear with locators in
  [contexts.tsv](beling_2026-12-20/contexts.tsv). Editorial supply, uncertain forms and probable
  values remain marked in [the French](beling_2026-12-20/reading_fr_diplomatic.md). Blocker: open-codes.
  Need a duplicate, a table or another clerk gloss. See the supplement for 183, 188, 349, 355 and 442.
- Marks under groups and conflicts in 125, 507, 509, 264, 385, 345, 567 and 591. Blocker: no-key-material.
  The positional checks in the supplement rule out a single truncation rule. Further changes need
  the instructions or another aligned letter.
- Prediction test after the 1758 and 1762 additions. Blocker: needs-physical-access. No unused
  pair remains. The dated candidates in Nantes 22PO/A/7 need a cipher and a corresponding gloss.
  The plan in the supplement is unrun. Replaying known material cannot answer this question.
- The faded lines of 1758 f. 75r lines 2–7 and f. 75v. Blocker: needs-physical-access.
  The nearly binary image cannot resolve the digits. A different exposure or the original is needed.

## Escalation
- [x] siblings: 22PO/A/4 (catalogue 7109, 7110, 1758) transcribed twice and decoded (10 Dec 2026); the merged key
  passed a pre-registered held-out test on them; 16 values added after it. 22PO/A/5 ff. 139r-141v (Choiseul, 4 Oct
  1762, cipher with its period decipherment): transcribed by Craig Vander Galien (PR #1889) and a second time blind by
  us; used for key_v3 (12 Dec 2026)
- [x] siblings (30 Dec 2026): values compared across June 1775, May and June 1758 and Vallière's letter of 1767 (`supplement_2026-12-30/`)
- [x] siblings (27 Dec 2026): Vallière to Praslin, 11 and 25 January 1765, AN AE/B/I/132 ff. 36r, 36v, 42r, 45v, 46r, with the
  decipherment of the time over the groups (`supplement_2026-12-27/witness_1765.txt`)
- [x] siblings (round-18 review, 20 Dec 2026): catalogue 540 (issue #2819, Vallière to Praslin, Algiers 1767) is in the same
  consulate code. Brice Dudout's key for it, built without key_v3, keeps 170 = mon from 7 of 7 places (démontrer, montré,
  mon zèle), independent support for the 1762 clerk's value used at f. 144r; he reports 243 of 286 shared codes agreeing
  with key_v3, and conflicts at 227 (his eux), 458 (gl against epond), 508, 536 and 665 (= ger: his ge and key_v3's er
  are halves). 458 and 665 are not yet compared against this edition.
- [x] clear-pages: the 14 Aug 1775 ff. 158r-159v and the loose f. 103r are the period decipherments and are used
- [x] known-keys: checked on 14 Dec 2026 against every other French Marine-era key of this repository (bouille1778, champigny1744, grassebouille1779 incl. code M, kerlerec1759, neufville1779, montcalm1757w, montcalm1758b, montcalm1758i; group in column 1 against value in column 2, 416 groups of `key/key_v3.tsv`, a quick script not kept in the folder): 1 to 416 groups shared depending on the key file, 0 values agree in nearly every file (1 of 172 for champigny1744, 1 of 190 for the code B table of montcalm1758b, by chance); these are other codes, not the one of the Algiers consulate. A web search (Nantes inventory, Archives nationales AE/B/I/136, issues #1619 and #1877) found no key in print or on DECODE for the Algiers series.
- [x] print: Plantet, Even's inventory, web searches; nothing prints this dispatch (Touili's inventory not seen)
- [x] key-rebuild: 42 values inferred from context, 34 corrected by the boundary review
- [x] retry: the 26 June letter re-read with the values from the 1758 letters (`reading_fr_v2.md`)

- [x] retry: 20 December. All 76 disputed or inferred entries rechecked, paired examples reconsidered and strict word count repeated.

## Untried material in the same fonds
- 22PO/A/7 (1776-78: 26 Feb 1776, 29 Apr 1776, 3 Feb 1777 partly ciphered, per Even) has no images online.

## Files
- `transcriptions/`: every transcription (A, B, C, D, E, F = the builder's readers; H = the checker's blind helper;
  K = the checker's own 361-group sample) and the settled texts.
- `key/key.tsv` (the key with sources), `key/corrections_after_check.tsv`, `key/inferred_values_graded.tsv`,
  `key/key_pairs_v1_builder.tsv` (the pairs key before the check).
- `decryption/decode_by_line.txt` (all sources) and `decryption/decode_witnessed_by_line.txt` (witnessed values only).
- `reading_fr.md`, `reading_en.md` (9 Dec 2026); `reading_fr_v2.md` and `validation_v2.tsv` (10 Dec 2026, after the
  1758 test, probable-value words marked), `reading_en_lines.md` (sentence-by-sentence English of the v2 reading).
- 1758: `transcriptions/1758_cipher_A.txt`, `_H.txt`, `_H_doubts.tsv`, `_settled.txt`; `key/key_v2.tsv`,
  `key/values_after_1758.tsv`; `decryption/decode_1758_by_line.txt`, `decryption/decode_by_line_v2.txt` (26 June
  with key_v2); `reading_1758.md`; `verification/heldout_1758/` (plan, freeze, stamp, result).
- `scripts/run_1758.sh` rebuilds and checks every 1758 file, the test result, key_v2, the v2 decodes and reading, and
  prints the strict word counts.
- `verification/`: the test plan, the frozen files under their manifest paths (`frozen/`), the RFC 3161 query and
  reply, the test inputs and results; `verification/checks/`: the cold check's sample plan, hand alignment and
  comparison, and the boundary-review log. The order of plan and key rests on local file times (plan 09:05:56 GMT, key
  09:48:01 GMT); the freeze and its time are fixed by the RFC 3161 stamp.
- Key v3 (12 Dec 2026): `key/values_after_1762.tsv` (each change with its 1762 place and every other occurrence),
  `key/key_v3.tsv` (`scripts/build_key_v3.py`); `decryption/decode_by_line_v3.txt`, `decryption/decode_1758_by_line_v3.txt`;
  `reading_fr_v3.md` and `validation_v3.tsv`, `reading_en_lines_v3.md`, `reading_1758_v3.md` (substitutions in
  `scripts/fill_reading_v3.py`, `scripts/fill_reading_en_v3.py`, `scripts/fill_reading_1758_v3.py`); the 1758 counter
  `scripts/count_words_1758.py`; `evidence/choiseul1762/` (Craig Vander Galien's files) and its `second_reading/`.
  `scripts/run_1762.sh` rebuilds and checks all of them and prints the counts before and after.
- `scripts/run_all.sh` rebuilds the training key, the test results, the key and the decodes and compares them with the
  committed files (`--refit` also reruns the boundary review, about an hour).

## Review (maintainer, round 31, 9 Dec 2026)
- Integrated from PR #1614 (Andrew Beling, ajbeling, with AI agents); the corrections of issue #1619 are filed as
  proposals in `research/catalogue_corrections_2026-12-07_ajbeling/catalogue_corrections.json` (7111, 7109, 7110).
- Recounted from `transcriptions/1775-06-26_cipher_settled.txt` and `key/key.tsv`: 3,078 groups; 2,734 witnessed
  (88.8%), 160 inferred-sure tokens, 19 inferred-probable, 165 unread: the stated 94.6% reproduces exactly.
- Words: the 1,691 of 1,858 above did not count the 21 doubt-marked words as holes. Counted with them (and with the
  restored letters in [ ] and { }) the review's tally of `reading_fr.md` is 1,694 read of 1,871 total cipher words
  (90.5%); the words that rest on the 7 inferred-probable values (19 tokens) are not marked in the reading and still
  count as read, so the figure is an upper bound. Either way it is under the 95% bar: read in part.
- The RFC 3161 reply `verification/frozen/MANIFEST_digicert.tsr` verifies against the system roots (OpenSSL,
  "Verification: OK"); its imprint is the SHA-256 of `MANIFEST.txt` (666e1f28...), and every file listed in the manifest
  matches. The test is not in `tools/holdout/` form (`check.py` finds no result to check). The order of plan and freeze
  rests on local file times, as stated.
- Outcome method kept: key recovered based on adjacent plaintext (period decipherments of two letters in the same code,
  in the same volume). The archive's viewer was not reachable from the review environment, so no image was seen.
- Status set to in progress (see the head of this file).

## Review (maintainer, round 33, 10 Dec 2026)
- Integrated from PR #1684 (Andrew Beling, with AI agents). `sh scripts/run_1758.sh` reruns clean: the freeze
  manifest matches, the DigiCert stamp reads 10 Dec 2026 04:33:42 GMT, the settled 1758 transcription, the held-out
  result (S = 0.216 against 0.20), `key/key_v2.tsv`, both decodes, `reading_fr_v2.md` and the after-the-fact controls
  are reproduced, and the strict count of `reading_fr_v2.md` is 1,683 of 1,858 (90.6%). The test was made after
  27 Nov 2026 outside `tools/holdout/` (`check.py` finds no result); its order rests on the RFC 3161 stamp. The pass is
  narrow against a mark set by judgment, as the contributor says; the comparison with the controls carries it.
- Status stays in progress: the known-keys step is open (the after-the-fact control with five other French codes of
  the repository is a control, not a search for this code's own key), two gaps are marked not-attempted, and four lines
  of `## Transcription doubts` are not in the checked form. The 1758 letters are documents of this target (one code, one
  folder); catalogue 7109 and 7110 stay in the catalogue while it is in progress, and their corrections (extent of
  7109's runs; 7110's writer is Massiac, signed on f. 91r) are filed as proposals in
  `research/catalogue_corrections_2026-12-07_ajbeling/catalogue_corrections.json`. Leaves not opened at review.
