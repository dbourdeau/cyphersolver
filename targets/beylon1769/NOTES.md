# Five number-cipher letters to J.-F. Beylon, 1769-71 (Uppsala UB, Gustavianska samlingen F 525, nos. 38-42)

Status: read: 2042 of 2105 words (97.0%), counted with every guess as a hole (23 Dec 2026). All five letters are over 95%: nos. 38 (0.975), 39 (0.980), 40 (0.991), 41 (0.951, 646 of 679 words, the lowest) and 42 (0.975). Classed read from 7 Dec 2026; on 23 Dec 2026 read in part for some hours on a strict count of no. 41 (0.945), and read again the same day after Daniel Bourdeau looked at four places of no. 41 on enlarged crops (section "Strict count and the class of no. 41"). Updated 23 Dec 2026 (issue #3096, G. Fagerlind): four key values from image 22, one transcription error, ten one-digit slips seen on the images. The key tables and the letter figures are checked by AI readers only, apart from nine places read by B. Dudout and four by Daniel Bourdeau. Lead 3997
(no catalogue number yet). Contributed by Harumi-Matsuba (issue #1342; vetting in PR #1333) with Claude and Codex; the
transcriptions, key tables and readings come from the contributor's public repository
`https://github.com/Harumi-Matsuba/beylon1769-public` (code MIT, data and documents CC BY 4.0), copied here as filed.
No person has checked the transcriptions (apart from those thirteen readings of single places) or the key tables against the images; for the rest,
agreement between AI readers is the only check.

## The documents

Uppsala universitetsbibliotek, Gustavianska samlingen F 525, "Brev till Jean Francois Beylon" (Alvin
`alvin-record:270080`, images 167-186; the finder's 18 Nov 2026 transcription is the origin of lead 3997). Five letters
numbered 38-42, in plain numbers separated by points. The cover of the bundle reads "36-42 Lettres du Duc de
Choiseul", but the readings show that nos. 38-41 are not Choiseul's:

| no. | writer | date | content |
|---|---|---|---|
| 38 | abbe du Prat (inferred) | 15 July [1769] | sends a letter from the ambassador Breteuil; the cipher left with Beylon for corresponding with him; Breteuil will speak to Choiseul about Sweden in Paris in November; horses for the Queen; how to use the cipher ("nul marq. la fin" ends the text); publishing the gift of a faience service |
| 39 | signed le baron de Breteuil | 15 July [1769] | thanks for the promise of news of the Diet; Breteuil must not himself meddle in M. de Modene's business; Beylon is asked not to take the orders of the Queen or the Crown Prince on what he writes |
| 40 | signed l'abbe du Prat, The Hague | 9 June 1769 | Breteuil wants regular news of the Diet, in clear and in cipher; Modene only repeats the gazettes |
| 41 | abbe du Prat (inferred) | spring 1771 (inferred) | Breteuil left him the cipher on leaving The Hague; La Vrilliere ad interim at foreign affairs; Breteuil in the King's favour after Choiseul's fall; "unforeseen events" in Sweden; the new minister d'Usson; the secretary Barthelemy |
| 42 | unsigned | before Dec 1770 (inferred) | "Vous aves [..] agrement du Duc de Choiseul pour venir ici quand vous voudres. Votre voyage vous sera paye ... Pretextes la necessite des bains pour la guerison de votre bras." |

Writers, years and dates marked "inferred" are inferred from the content by the contributor; so is the identification
of Barthelemy as Francois Barthelemy, secretary at the French embassy in Stockholm 1768-71, and of the repeated
"Ne pouvant" in no. 41 as a catchword at a page break.

## The key

No key is in F 525 (all 600 images were looked through as thumbnails). Two tables in the same collection fit, in F 474
"Gron portfolj med chiffre-klaver" (Alvin `alvin-record:164482`, 38 images, 1767-1770):

- image 24, a number to plaintext nomenclator 1-1200 (heading read "A Dechiffrer. 1770"): the key of nos. 38-41
  (`key_f474_image24.tsv`). Words, syllables, letters, names and phrases, with alternative endings after commas.
- image 18, a plaintext to number table 210-841 (heading read "Chiffre a Chiffrer. Entre S.E. et Moy 1767"), inverted:
  the key of no. 42 (`key_f474_image18.tsv`). Single letters are 783-819, everything above 841 is null; l'Abbe Duprat
  = 214, Baron de Breteuil = 239, Beylon = 251. The table's own note records two disorders (235-261-276 and 332-341-348).

Tables 3, 11, 16, 17, 20 and 26 of F 474 were tried and do not fit. The keys are an external key matched to the letters
(Lasry's category "read after matching with key from external sources"): no key was rebuilt from the ciphertext.

## Measured here (5 Dec 2026, maintainer review)

- Group counts of the committed transcriptions (struck-out `[x ...]` groups left out) are 1,071, 475, 332, 915 and
  201, as the contributor states; `docs/_check_profile.py --measure` counts 1,073, 481, 332, 915 and 201 tokens with
  the struck-out groups and the page-overlap markers in.
- Every group of nos. 38-41 has a value in the image-24 table, except 1047 (blank in the table, opening of 38-40)
  and 1414 and 1214 (above the table's 1200, in the nulls of no. 41). Every group of no. 42 has a value in the image-18
  table. Not repeated: the contributor's shuffle controls (1,000 shuffles of the table values per letter, none reached
  the real score) and the independent comparison of the transcriptions and tables, which need their scripts and the
  images.
- Read share by words, counted with `research/reading_audit/v10_relabel.py` on the reading files, with the guessed
  groups `{...}` counted as holes as the contributor does: no. 38 0.954 (743 words, 36 holes), no. 39 0.942, no. 40
  0.965, no. 41 0.934, no. 42 0.963 (79 words, 3 holes). The contributor's own figures are shares of groups: 96.5%,
  95.6%, 97.3%, 93.8%, 98.0%.

## Per-letter class (6 Dec 2026, owner's ruling; superseded the next day, see "Corrections of 7 Dec 2026")

This section is the state on 6 Dec, on the shares measured on 5 Dec. After the corrections of 7 Dec all five letters were above 95% by the count then used and the target was classed read; since 23 Dec 2026 no. 41 is read in part (status line).

The owner ruled on 6 Dec 2026 that a result above 95% is read. By words, nos. 38 (0.954), 40 (0.965) and 42 (0.963) clear
the bar and are classed read; nos. 39 (0.942) and 41 (0.934) do not, and stay read in part. The target stays read in
part: a target is complete only when every document is covered (README Conventions, extent).

The earlier reason for holding nos. 38 and 40 back (5 Dec) is recorded and not hidden: the table they are read with
(image 24) was itself read from the image by AI readers, and two independent readings of the 596 numbers used in
nos. 38-41 agree with the contributor's table on 86.4% (Codex) and 91.4% (Claude Sonnet) only. The sense of the
letters is the evidence that the table is right where it is used; the table-reading disagreement and the guesses
(below) stay open in Remaining gaps. The read share counts guessed groups `{...}` as holes, as the contributor does.

## Guessed values

A value taken from context where the table gives something else is written `{number value}` and not counted as read.
A control that shuffles only those guessed values (11/1000 shuffles at least as high as the real text on the whole-text
score, 7/1000 around the guesses) cannot rule out chance, so they stay suggestions: 878 and 818 as "in" (in-dividus,
in-utile, in-fini, mo-in-s), 1167 as "M.", 488 as "lus" (au p-lus tot, no. 42), 704 as "peu", and the spelling of
La Vrilliere in no. 41 (since 23 Dec 2026 only the first of its two places).

Since 23 Dec 2026: 818 is *in* and 1167 is also *m* in the alphabetical key (image 22), so those places are table values
and no longer guesses; 488 in no. 42 is now a one-digit slip (485 *lu*, below). 878 as *in* (three places in no. 38, one
in no. 39) and 704 as *peu* stay guesses: 878 for 818 is one digit, but those places have not been looked at on the images.
New guesses, written `{number value}` and not counted as read because the group is a whole word or the correction is more
than one digit: no. 38 and 39 `{410 La Haye}` (419; both letters open "1047 410 89 1121 1100", La Haye le quinze juillet,
and no. 40 writes 419 La Haye in the same place), no. 38 `pro{107 po}se` (1007, a 0 left out), no. 39 `{346 vingt}` (348),
`{410 Je}` (412), `{695 votre}` (697), no. 41 `{1006 Il}` (1016), `{350 croire}` (250),
`{134 vous}` (1034), `{196 donne}nt` (1096), `{1026 second}` (1028), `{26 là}` (28), no. 42
`{841 la} grément` (481 with its digits transposed; it explains the missing a of *l'agrément*). 525 for *honneur* (twice) and 945 for *parce qu'* in no. 41
were on this list too, until they were read 825 and 985 the same day (section "Strict count and the class of no. 41").

## Transcription doubts

The contributor's checks on the image are his (AI readings); the unchecked ones are not listed here but under Remaining gaps.

- `368` (key image 24, no. 38 "interce[368]te") - read: p (since 7 Dec; was unread `[368 g?]`); checked: image, decode; a flourished C or G on the table image, the context wants p, and A. Beling's reading of the alphabetical key (image 22) gives p; still AI readers only.
- `378` (key image 24, "quittant") - read: t (since 23 Dec 2026; key table changed); was unread; checked: image, decode; neither the table value p nor the second reading r fits the context. On 22 Dec 2026 an AI agent read 378 under t in the alphabetical key (image 22: 116, 852, 378), as G. Fagerlind proposed (issue #3096); *quittant* fits.
- `1167` (key image 24, nos. 38 and 41 "M.") - read: `{1167 M.}` guess; checked: image, decode; the table gives "est,es", the writer seems to use it for M. (1166 is m). Image 22 has 1167 twice, under m (70, 295, 769, 1167) and under "est, es" (AI reading, 22 Dec 2026), so *M.* has support in the key. Since 23 Dec 2026 the key table gives `1167 est,es,m` and *M.* is read as a table value.
- `488` (key image 18, no. 42 "au p[lus] tot") - read: `{+lu}` (since 23 Dec 2026, a one-digit slip for 485 lu); was a guess; checked: image, decode; the table gives "Louis", the context wants "plus".
- `770` (key image 18, no. 42 "autori[770]") - read: zé (since 23 Dec 2026, with 809 a one-digit slip for 803 i); was unread; checked: image, decode; the key file marks 770 "zé?".
- `985` (no. 41 page 3 line 8 group 5, running number 223) - read: 985 *parceque* (since 23 Dec 2026; was filed 945 *idée*); checked: image, decode; Daniel Bourdeau on an enlarged crop, A. Beling and B. Dudout's transcription the same on 7 Dec; crop `slips/no41_985_parceque.jpg`.
- `287` (no. 41 page 5 line 10 group 2, running number 393) - read: 287 *li* (since 23 Dec 2026; was filed 267 *re*); checked: image, decode; Daniel Bourdeau on an enlarged crop, B. Dudout by eye and A. Beling the same on 7 Dec; crop `slips/no41_287_vrilliere.jpg`.
- `825` (no. 41 page 7 line 8 group 6 and page 9 line 4 group 5, running numbers 545 and 674) - read: 825 *honneur* (since 23 Dec 2026; was filed 525 *es*); checked: image, decode; Daniel Bourdeau on enlarged crops, A. Beling and B. Dudout's transcription the same on 7 Dec; crops `slips/no41_825_honneur_p7.jpg` and `slips/no41_825_honneur_p9.jpg`.
- `874` (no. 41 page 10 line 6 group 7, running number 773, *capacité*) - read: 874 as filed, one digit from 878 *ca*; checked: image, decode; compared on 23 Dec 2026 by Claude on the crop `slips/no41_874_capacite.jpg` with the 4 of 14 and the 8 of 818, 287 and 1028, the last figure has the form of the 8; B. Dudout's transcription also has 878 (by eye B. Dudout was asked only about the first figure). Not changed, because no new person's look was made; the word counts as read either way.

## A third, independent transcription compared (issue #1342, Brice Dudout, 7 Dec 2026)

Brice Dudout (`bdudout`, with AI agents) posted on issue #1342 (comment of 7 Dec 2026) a group-by-group comparison of his
own transcription of nos. 38-42, made on 18 Nov 2026 for the key-less attempt (lead 3997), against the contributor's files
in this folder. His transcription was made independently of the contributor's and three weeks before it: two blind passes
by two AI sub-agents, the 27 A/B differences decided on the full-resolution TIFF downloads from Alvin. No person checked
it either. It is not in this repository (it is the `dudout_leads_2026-11-25b` material the contributor mentions), so only
his side of the comparison is taken from his comment. Sequence alignment, struck-out groups removed; his figures:

| No. | Contributor's groups | His | Same | Agreement |
|---|---|---|---|---|
| 38 | 1071 | 1070 | 1056 | 98.6% |
| 39 | 475 | 475 | 468 | 98.5% |
| 40 | 332 | 332 | 324 | 97.6% |
| 41 | 915 | 910 | 900 | 98.4% |
| 42 | 201 | 201 | 201 | 100% |

Checked here (7 Dec 2026): the contributor's group counts in the table (struck-out groups removed) are those of
`transcription_no38.txt` to `transcription_no42.txt`; his 39 listed positions for the contributor's side of nos. 38-41
(15, 7, 6 and 11 positions) hold exactly the groups his table gives. The 40 differences themselves, and his side of each,
were not re-derived. Readings: no. 42 is confirmed group for group by a third reading. Of the 40 places that differ in
nos. 38-41, almost all are one digit (most often 3/7, 5/7, 4/8, 5/8, 4/6); a few have a digit or a group more or less. One
is a run of five groups in no. 41, `910 1143 1007 638 604` (image 183 line 1), which he had left out as a repeat of the end
of image 182; the file here has it twice (`transcription_no41.txt`, lines 109 and 111). He decoded each difference with the
image-24 table and says the contributor's group fits the context better in some places and his in others, so the list is
not a correction: it shows where a person checking the images should look first. He did not transcribe the F 474 key
tables, and the keys, readings and translations are the contributor's.

What this changes: no group, count, reading or share here (this comparison is of transcriptions, not of the key tables).
It adds a third, independent reading agreeing at 97.6%-100%, against the 93.6%-98.0% the contributor's two readers reached
with each other before the image settled their differences (page, "The limit"), and it narrows the "differences not checked on the image" gap to
a list of 40 positions for a person with a browser (blocker unchanged: needs-physical-access). The transcription doubts
lines above are not changed. His 40-row table is kept in issue #1342, not copied here.

## Corrections of 7 Dec 2026 (issue #1342: A. Beling, B. Dudout, Harumi-Matsuba)

After the dated sections above, the contributor's repository moved to commit `626946d` (7 Dec 2026), which this folder now
holds as filed (key image 24, the five transcriptions, decrypts, readings and translations; key image 18 and no. 42 unchanged).

- **A. Beling** (`ajbeling`, with AI agents) read the alphabetical key of F 474 (image 22) against the numerical key (image 24):
  683 is *tost* (not *tou*; supports "plus tôt fait que le bien", no. 39), 368 is *p* (supports *intercepté*, no. 38, and
  *suppose*, no. 41), 557 is *tru* (*d'autrui*, no. 38); 261 *sui,s*, 291 *ha*, 301 *v*, 364 *l*, 642 *ient,s*, 758 *v*,
  813 *Turc,s,quie*, 1016 *il,s*; 9, 761 and 1104 agree with image 22. He also compared the 40 places where B. Dudout's
  transcription differs and gave a reading for each (all in the issue).
- **Harumi-Matsuba** re-cut the disputed key entries and letter groups from the full-size images and had Claude and Codex
  read the cut-outs separately; a value was changed only where both agreed with each other and with the proposal.
  Result: 11 key values changed (those above; 368 and 1016 as in Beling's reading), 15 of the 40 letter places changed
  (38: 111, 224, 336, 547, 804, 946; 39: 102, 116, 305, 336, 352; 40: 260, 284, 330 as 615 with the last digit 5 doubtful; 41: 543),
  25 left unchanged and listed in the contributor's `OPEN.en.md` (ten where the two readers did not agree, notably the looped 8 of
  no. 41: Codex reads it as 4 in seven places, Claude and Beling as 8).
- **B. Dudout** read nine doubtful positions as a person, on the full-resolution TIFFs, one framed digit per question, shapes only,
  three hidden controls all right: 38/450 = 87, 38/654 = 481, 38/1016 = 814, 39/191 = 1189, 40/278 = 346, 40/330 = 615, 41/81 = 283,
  41/773 = 878; 40/2 stays open (scraped digit, low confidence). Where his reading differs from the filed file: 38/654 (filed 487),
  38/1016 (filed 804, Beling 8?4), 41/81 (filed 263), 41/773 (filed 874). **These four are recorded here and not applied**: the
  filed files are the contributor's and a one-person reading of one digit changes a table lookup, so the choice is left to the
  contributor and the maintainer. Effect if applied: each is one group of 2,994 and cannot move a share across 0.95 except no. 41
  (0.954), which has no margin to spare.
- The page-turn repetition `910 1143 1007 638 604` in no. 41 (images 182 and 183) is in the original twice; the transcription
  keeps it twice and the reading counts it once (Beling).
- The contributor's key-shuffle control is still 0/1000 per letter after the corrections; the group shares he states are now
  97.1, 97.5, 97.9 and 93.9% for nos. 38-41. By words, counted here with `research/reading_audit/v10_relabel.py`: 0.968, 0.975,
  0.977, 0.954 and 0.976 (759, 348, 252, 702 and 120 words). His note: the two independent readings of the image-24 table
  agreed with his at 86.4% and 91.4% **before** any correction, which are not independent after it.
- Not re-derived here: the image checks, the shuffle control, and the contributor's repository state (fetched file by file from the
  commit). All checks of the images, the contributor's, A. Beling's and B. Dudout's apart from the nine places, were made with AI.

(Counts superseded on 23 Dec 2026: no. 41 has 0.951 on the strict count, see "Strict count and the class of no. 41".)

**What this changes:** the class. No. 39 (0.942 to 0.975) and no. 41 (0.934 to 0.954) now clear the owner's bar by words, so by the
ruling of 6 Dec that every document must clear it, the target is read. No. 41 stands 0.004 over the bar; if B. Dudout's four
differing groups were taken, or the seven looped-8 groups of no. 41 read as 4 (Codex), it could fall under again. The maintainer
may prefer to keep it read in part until a person has checked the key table against the images (the issue stays open for that).
Page `docs/beylon1769.html` and the results record owe a re-read and update.

## Second look at the alphabetical key (22 Dec 2026, issue #3096)

Gustav Fagerlind proposed corrections from the alphabetical key, F 474 image 22. An AI agent read the full-size TIFF for the maintainers:

- 1047 is "Chiffre marqt la table" (the group that names the table in use). It is blank on image 24. It explains the opening of nos. 38-40.
- 818 is "in, s", so *in-utile*, *in-fini*, *mo-in-s* are table values, not guesses. The image-24 entry was read as "m,s".
- 378 is t, and 1167 is also m (see Transcription doubts).

Fagerlind also lists groups one digit away from the group the sense wants, for example 213 for 913 and 1160 for 1180 (*peu-vent*).
The wanted values agree with the filed tables. One place was looked for on the letter images, *re-jo-in-dre* in no. 41 (image 178):
213 is written 213, so it is the writer's slip, but the next group is **818**, not the filed 418. It is a transcription error, and 818 is *in*.
The key table, transcription, readings and counts were changed on 23 Dec 2026 (next section).

## One-digit slips seen on the images (23 Dec 2026, issue #3096)

G. Fagerlind with Claude (Opus 5.5) downloaded the full-size TIFFs of F 525 images 167-186 and F 474 images 18, 22 and
24 from Alvin (`/alvin/attachment/document/alvin-record:270080/ATTACHMENT-0167.tif` ...; the file URLs are not behind
the bot check) and read the places below on them. Changes in this folder:

- `key_f474_image24.tsv`: 378 t (was p), 818 in,s (was m,s), 1047 chiffre marq. la table (was blank), 1167 est,es,m
  (was est,es), all from image 22 (378 under t with 116 and 852; "in, s 818"; "Chiffre marqt la table 1047" in the
  right-hand column; 1167 under m with 70, 295 and 769).
- `transcription_no41.txt`: page 1 line 7 group 1, 418 -> 818 (the first figure is the writer's looped 8; the 4 of
  1044 on the same line is a different form). Decrypts regenerated from the transcriptions and the key.
- Readings, translations and the counts in the readings updated; `profile.json` read shares re-measured.

Slips counted as read under the README rule (one digit, inside a word whose other groups are read from the key, the
corrected groups spell the word, the slip seen on the image). Marked `{+x}` in the readings; the crop of each place is in
`slips/`:

| no. | place (image) | written | wanted | word | what the image shows | crop |
|---|---|---|---|---|---|---|
| 38 | page 2 line 3 (168 left) | 987 74 | 981 dis + e | *dise* | 987, the last figure with the top stroke of the writer's 7; 1 cannot be ruled out | `slips/no38_987_74_dise.jpg` |
| 38 | page 3 line 17 (168 right) | 874 743 | 814 pri + x | *prix* | 874; the middle figure has the bar of a 7 | `slips/no38_874_743_prix.jpg` |
| 38 | page 5 line 2 (169 right) | 804 240 | 814 pri + e | *prie* | the middle figure is a small open loop, read 0; 1 cannot be ruled out, and B. Dudout read 814 by eye (38/1016, issue #1342) | `slips/no38_804_240_prie.jpg` |
| 39 | page 1 line 1 (172) | 796 614 | ab + 644 be | *abbé* | 614, one single stroke between 6 and 4 | `slips/no39_796_614_abbe.jpg` |
| 40 | page 2 line 1 (176 left) | 463 173 | 433 che + r | *cher* | 463, the middle figure is the writer's 6 | `slips/no40_463_173_cher.jpg` |
| 40 | page 2 line 8 (176 left) | 1160 | 1180 peu (+ vent) | *peuvent* | 1160, a clear 6 | `slips/no40_1160_peuvent.jpg` |
| 41 | page 1 lines 6-7 (178) | 213 818 | 913 jo + 818 in | *rejoindre* | 213 at the end of line 6, 818 at the start of line 7 | `slips/no41_213_818_rejoindre.jpg` |
| 41 | page 10 line 6 (183 left) | 874 | 878 ca | *capacité* | 874 as filed and as read by G. Fagerlind, the first figure rewritten as 8; B. Dudout's transcription and A. Beling have 878 (41/773, issue #1342; by eye B. Dudout was asked only about the first figure), which would be a transcription error and no slip | `slips/no41_874_capacite.jpg` |
| 42 | page 1 line 7 (185) | 809 770 | 803 i + 770 zé | *autorizé* | 809, a clear 9 | `slips/no42_809_770_autorize.jpg` |
| 42 | page 2 line 4 (186 left) | 810 488 714 814 | 810 p + 485 lu + to + t | *plutôt* | 488, two clear 8s | `slips/no42_810_488_plutot.jpg` |

Also read now as table values: no. 38 *dres-sés* (245 sés), no. 39 *intéres-sans* (900 494, the period spelling
*intéressans*) and *sensibilité* (79 sensible,s,ité), no. 41 *véritablement* (355 verité,able,mt).

Shares by words (`research/reading_audit/v10_relabel.py`, which does not count `{number value}` guesses as holes):
no. 38 0.982 (was 0.968), no. 39 0.994 (0.975), no. 40 0.992 (0.977), no. 41 0.973 (0.954), no. 42 0.990 (0.976).
Counting every guessed word as a hole as well: 0.974, 0.977, 0.992, 0.941 and 0.980 (before: 0.960, 0.966, 0.973, 0.931,
0.967). Groups read, the contributor's count kept in the readings: 98.2%, 98.5%, 99.4%, 95.0%, 99.0%.

## Strict count and the class of no. 41 (23 Dec 2026)

The README bar takes a guess `{number value}` as a hole; `v10_relabel.py` does not. Counted again with every `[...]` and `{number value}` as a hole:

| no. | words read | share |
|---|---|---|
| 38 | 752 of 771 | 0.975 |
| 39 | 337 of 344 | 0.980 |
| 40 | 228 of 230 | 0.991 |
| 41 | 646 of 679 (641 of 678 before the four places below) | 0.951 (0.945) |
| 42 | 79 of 81 | 0.975 |
| all | 2042 of 2105 (2037 of 2104) | 0.970 (0.968) |

Rules: words split at spaces and apostrophes; `{+x}` slips read; the nulls after the end mark, the notes
and the "(chiffre marq. la table)" and "(nul)" marks left out; a group in brackets is one hole, whatever its value.

No. 41: `{507 ae}quis` (*acquis*) and `{163 bo 758 v 50 des: boudez}` are read, because the table values spell them. Without the first
eight groups, if they are nulls (not known), the letter would be 646 of 671 = 0.963 (before the four places: 641 of 670 = 0.957).

**Decision of 23 Dec 2026 (Daniel Bourdeau): no. 41 is read.** It was taken in three steps. The review of PR #3325 had counted 690 of
724 = 0.953, with `v10_relabel.py` and the guesses as holes, and on that figure no. 41 was first kept as read. That script takes a few names in
unread groups as words ("Hollande" in the opening) and counts the nulls at the end. The count above, made at the write-up and confirmed
by a second recount, gives 0.945, under the bar, and the decision was changed to read in part.

Third step, the same day: Daniel Bourdeau looked at enlarged crops of four places of no. 41, cut from the full-size Alvin TIFFs (images 179, 180,
181 and 182, right pages) and set next to clear figures 4, 5, 6 and 8 by the same writer, and read an 8 at all four:

| running number | place | filed | read | value |
|---|---|---|---|---|
| 223 | page 3 line 8 group 5 (179) | 945 idée | 985 | *parceque* |
| 393 | page 5 line 10 group 2 (180) | 267 re | 287 | *li*, in the second *Vrilliere* (287 263 74) |
| 545 | page 7 line 8 group 6 (181) | 525 es | 825 | *honneur* |
| 674 | page 9 line 4 group 5 (182) | 525 es | 825 | *honneur* |

This was not a blind reading: Claude chose the crops and had said beforehand that it saw an 8. B. Dudout and A. Beling had the same four
groups on 7 Dec (issue #1342; Dudout read 393 by eye, the other three stand in his transcription made with AI agents; Beling worked with AI agents). The four groups are changed
in the transcription, and the words are table values now. Counted by the same script: 33 holes in 679 words, 646 read, 0.951 (one word more in all,
because *parce qu'* splits in two where the guess was one hole). So no. 41 just clears the bar (645 words would be 0.9499), and all five letters are read.
Groups, by the contributor's way of counting: (915 - 22 - 19) of 915 = 95.5% (was 95.0%).

Not done: the 878-as-*in* places and most other whole-word guesses were not looked at on the images; the image checks
above are by one person with an AI model (Claude), and the crops are given so that they can be checked.

## Remaining gaps

- No. 41: 22 unread groups, and guesses, 25 holes among the 671 words after the opening. First places to look at: the first 'Vrilliere' (page 3 line 1), where 987 is one digit from 287 li and 975 one digit from 675 ri, and 1026 as second (page 3 line 8), one digit from 1028 - blocker: workable; an AI look on 23 Dec 2026 (image 179) sees 975 and 987 in the first Vrilliere as filed, and 1028, not 1026; no person has checked these, and nothing was changed; the full-size Alvin TIFFs of F 525 download without the bot check.
- Nos. 38 and 39: 878 as in (three places in no. 38, one in no. 39), one digit from 818 in; and the other whole-word guesses of these letters (410, 346 and others) - blocker: workable; not looked at on the images; same files.
- Nos. 38-40 and 42: 14, 2 and 2 unread groups in nos. 38, 39 and 40; in no. 42, 812 unread and 841 a guess (481 la with its digits transposed) - blocker: workable; the group on the page and its table entry have not both been checked on the images.
- Key table image 24: read by AI readers only; 11 values corrected on 7 Dec 2026 and 4 on 23 Dec 2026 from image 22; 9, 761 and 1104 agree with image 22 only per A. Beling - blocker: workable; a person can check the table on the full-size TIFFs of F 474, images 22 and 24.
- Letter transcriptions: 20 of the 40 places where the contributor's and B. Dudout's transcriptions differ left unchanged (25 until five in no. 41 were changed on 23 Dec 2026: 60, 223, 393, 545, 674); four of B. Dudout's person readings not applied (38/654, 38/1016, 41/81, 41/773); 40/2 open; no. 42 line 12 group 6 (783 or 785) - blocker: workable; to be settled on the full-size TIFFs.
- DECODE records R5156-R5168 (F 474) not seen, and F 527 not checked for a further table - blocker: workable; records and volume to be opened.
- No. 41, the first eight groups (1040, 73, 88, 143, 97, 1014, 37, 886): nulls or a preamble, with no mark to separate them - blocker: no-key-material; the table gives values that make no sentence, and nothing in the key says that a letter may open with nulls.
- Correspondance politique, Suede, 1768-71 (foreign ministry, Paris): possible clear copies or code books, not seen - blocker: needs-physical-access; not found online.

## Open avenues

The full-size TIFF files of F 525 (images 167-186) and F 474 (images 18, 22, 24) download from Alvin without the bot check.

1. The first *Vrilliere* of no. 41 (page 3 line 1, image 179): the page has 975 and 987 where the word needs 675 (*ri*) and 287 (*li*), as seen by Claude on
   23 Dec 2026. Are they the writer's slips? And 1026 (page 3 line 8): Claude sees 1028 (*second*), the last figure like the 8 of 1018. A person should look at both.
2. The 878 places in nos. 38 and 39: 878 or 818 (*in*)?
3. The other unread groups and guesses of no. 41 on the images (images 178-184), 874 or 878 in *capacité* (image 183) among them, then those of nos. 38-40 and 42.
4. A person checks the table of image 24 against images 22 and 24, and settles the 20 differing letter places still unchanged.
5. DECODE R5156-R5168 and F 527.

## Escalation

- [x] siblings - F 474 searched in the same collection, eight tables looked at, images 24 and 18 fit (above); F 525 has no table on any of its 600 images; F 527 was not checked by the contributor.
- [x] clear-pages - no clear text on any page of nos. 38-42 except the writers' own corrections.
- [x] known-keys - no Choiseul-Beylon key in this repository, on DECODE (searched `Beylon`, `Gustavianska`) or in Lasry's list; the F 474 tables were found by the contributor.
- [x] print - Geffroy, Gustave III et la cour de France (1867) searched: Beylon at I, 135-136 and 335, no printed text of these letters.
- [x] key-rebuild - not applicable: the key was found whole in F 474 and matched, and the remaining unread groups are table values that the text does not fix; no annealing was run on the letters (the 18 Nov 2026 key-less attack failed its control).
- [ ] retry - the F 474 key gives all five letters at 95.1% or more by words; four places of no. 41 were settled on the images on 23 Dec 2026, the other unread groups and guesses have not been tried again on the images (Open avenues, above).

## Files

- `key_f474_image24.tsv`, `key_f474_image18.tsv`: the two key tables as read by the contributor from F 474.
- `transcription_no38.txt` ... `transcription_no42.txt`: the letters group by group, one letter line per line.
- `decrypt_no38.txt` ... `decrypt_no42.txt`: each line followed by the table value of every group (the unedited
  output of the key, endings not chosen).
- `reading_no38.md` ... `reading_no42.md`, `translation_no38.md` ... `translation_no42.md`: the readings with their
  holes, and the English translations with the same holes.
- `slips/`: crops of the letter images (Alvin 270080, Uppsala University Library; the manuscript is out of copyright, use of the images follows the terms on Alvin) at each one-digit slip
  counted as read, and at the four places of no. 41 that Daniel Bourdeau checked (`no41_985_...`, `no41_287_...`, `no41_825_..._p7`, `..._p9`), 23 Dec 2026.

## Tools and limits

Transcription of the images, of the key tables, the lookup, the readings, the controls and the English translation:
Claude (Anthropic) under the contributor's direction, with independent blind transcriptions of the letters and blind
readings of the key tables by Codex (OpenAI) and by Claude Sonnet, as described in the contributor's `METHOD.en.md`.
The images were rendered at 3,000 px from Alvin's IIPImage server and captured in parts. Maintainer review (5 Dec
2026) checked only what is listed under "Measured here".
