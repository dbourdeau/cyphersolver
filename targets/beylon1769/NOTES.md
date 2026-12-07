# Five number-cipher letters to J.-F. Beylon, 1769-71 (Uppsala UB, Gustavianska samlingen F 525, nos. 38-42)

Status: read in part (`profile.json`; target class). By the owner's ruling of 6 Dec 2026 (above 95% by words is read), nos. 38 (0.954), 40 (0.965) and 42 (0.963) are read; nos. 39 (0.942) and 41 (0.934) are read in part, so the target stays read in part (every document must clear the bar). Lead 3997
(no catalogue number yet). Contributed by Harumi-Matsuba (issue #1342; vetting in PR #1333) with Claude and Codex; the
transcriptions, key tables and readings come from the contributor's public repository
`https://github.com/Harumi-Matsuba/beylon1769-public` (code MIT, data and documents CC BY 4.0), copied here as filed.
No person has checked the transcriptions or the key tables against the images; agreement between AI readers is the
only check.

## The documents

Uppsala universitetsbibliotek, Gustavianska samlingen F 525, "Brev till Jean Francois Beylon" (Alvin
`alvin-record:270080`, images 167-186; the finder's 18 Nov 2026 transcription is the origin of lead 3997). Five letters
numbered 38-42, in plain numbers separated by points. The cover of the bundle reads "36-42 Lettres du Duc de
Choiseul", but the readings show that nos. 38-41 are not Choiseul's:

| no. | writer | date | content |
|---|---|---|---|
| 38 | abbe du Prat (inferred) | 15 July [1769] | sends a letter from the ambassador Breteuil; the cipher left with Beylon for corresponding with him; Breteuil will speak to Choiseul about Sweden in Paris in November; horses for the Queen; how to use the cipher ("nul marq. la fin" ends the text); publishing the gift of a faience service |
| 39 | signed le baron de Breteuil | 15 July [1769] | thanks for the promise of news of the Diet; Beylon must not meddle in M. de Modene's business and must not take the orders of the Queen or the Crown Prince on what he writes |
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

## Per-letter class (6 Dec 2026, owner's ruling)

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
La Vrilliere in no. 41.

## Transcription doubts

The contributor's checks on the image are his (AI readings); the unchecked ones are not listed here but under Remaining gaps.

- `368` (key image 24, no. 38 "interce[368]te") - read: unread `[368 g?]`; checked: image, decode; a flourished C or G on the table image, the context wants p.
- `378` (key image 24, "quittant") - read: unread; checked: image, decode; neither the table value p nor the second reading r fits the context.
- `1167` (key image 24, nos. 38 and 41 "M.") - read: `{1167 M.}` guess; checked: image, decode; the table gives "est,es", the writer seems to use it for M. (1166 is m).
- `488` (key image 18, no. 42 "au p[lus] tot") - read: `{488 lus}` guess; checked: image, decode; the table gives "Louis", the context wants "plus".
- `770` (key image 18, no. 42 "autori[770]") - read: unread; checked: image, decode; not legible in the table, 809 is "o".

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

## Remaining gaps

- Nos. 38-41, 96 unread groups (31, 18, 8 and 39) whose table value does not fit the text, plus the first 8 groups of no. 41 (1040 ce, 73 Flandre, 88 Hollande, 143 M. le Cte de Modene, 97 ex, 1014 Venise, 37 satisfa, 886 difficil), with no separating mark, so it is unclear whether they are a clear preamble or nulls - blocker: no-key-material; the table was read from the image by AI readers (agreement 86.4% and 91.4% on the numbers used), 1047 (opening of nos. 38-40) is blank in the table and 769 (a year) is "m".
- Key table image 24, values on which both independent readings differ and the image was not checked (9, 683, 761, 1104), 368, 378 and 1167, and the values where one reading differs (`src/compare_key.py` in the contributor's repository) - blocker: needs-physical-access; the Alvin images are behind a bot check that scripts do not pass, so a person with a browser has to check the table against them.
- Letter transcriptions, the differences between the two blind transcriptions of nos. 39-41 not checked on the image, and no. 42 line 12 group 6 - blocker: needs-physical-access (the same bot check on the Alvin images).
- No. 42, three unread groups, 841 ("Decembre", the last number of the table), 770 and 812 - blocker: no-key-material.
- DECODE records R5156-R5168 (F 474) not seen, and the foreign ministry files (Correspondance politique, Suede, 1768-71) with possible clear copies or code books - blocker: needs-physical-access.

## Escalation

- [x] siblings - F 474 searched in the same collection, eight tables looked at, images 24 and 18 fit (above); F 525 has no table on any of its 600 images; F 527 was not checked by the contributor.
- [x] clear-pages - no clear text on any page of nos. 38-42 except the writers' own corrections.
- [x] known-keys - no Choiseul-Beylon key in this repository, on DECODE (searched `Beylon`, `Gustavianska`) or in Lasry's list; the F 474 tables were found by the contributor.
- [x] print - Geffroy, Gustave III et la cour de France (1867) searched: Beylon at I, 135-136 and 335, no printed text of these letters.
- [x] key-rebuild - not applicable: the key was found whole in F 474 and matched, and the remaining unread groups are table values that the text does not fix; no annealing was run on the letters (the 18 Nov 2026 key-less attack failed its control).
- [x] retry - the F 474 key read all five letters at 93.4% or more by words; the open pieces are the table values listed above.

## Files

- `key_f474_image24.tsv`, `key_f474_image18.tsv`: the two key tables as read by the contributor from F 474.
- `transcription_no38.txt` ... `transcription_no42.txt`: the letters group by group, one letter line per line.
- `decrypt_no38.txt` ... `decrypt_no42.txt`: each line followed by the table value of every group (the unedited
  output of the key, endings not chosen).
- `reading_no38.md` ... `reading_no42.md`, `translation_no38.md` ... `translation_no42.md`: the readings with their
  holes, and the English translations with the same holes.

## Tools and limits

Transcription of the images, of the key tables, the lookup, the readings, the controls and the English translation:
Claude (Anthropic) under the contributor's direction, with independent blind transcriptions of the letters and blind
readings of the key tables by Codex (OpenAI) and by Claude Sonnet, as described in the contributor's `METHOD.en.md`.
The images were rendered at 3,000 px from Alvin's IIPImage server and captured in parts. Maintainer review (5 Dec
2026) checked only what is listed under "Measured here".
