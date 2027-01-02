# Falces to Villagarcía, Prague, Linz and Vienna, 1680–81

Status: read since 30 December 2026 (995 of 1,006 cipher words with the office inserts; 943 by the key alone)

**Recount, 30 December 2026.** By Daniel Bourdeau's rule in #4889 a word that a clear copy of the same message gives
counts as read. With the office inserts the three letters stand at 448 of 452, 242 of 246 and 305 of 308 words, 995 of
1,006 in all (98.9%). By the key alone the count is 943 (93.7%): 942 by the table below and *avisos* by the original key
sheet. See [dudout/count-3012](dudout/count-3012/README.md). The states were set before this count; the maintainers then set all three letters to read (30 December 2026).

**Update, 25 December 2026.** fauxnatty's April table, extended, reads three letters in part: 942 of 1,006 cipher words
(93.6%), counting only words the table gives in full. A frozen test on a page of the third letter, of 10 August 1681,
passed at 0.8832. The office had already deciphered all three letters, so their content was **already known**. What is
added is the table, the test, a second copy of the inserts and an image check of doubtful signs. See
[A third letter and an extended table](#a-third-letter-and-an-extended-table) and
[Second copy and image check](#second-copy-and-image-check). The sections from *The documents* to
*The nine unassigned signs* describe the first table of 14 December and are left as fauxnatty wrote them.

**A partial table for two mixed-cipher dispatches.** In the 10 August letter,
`ec ca eh 139` gives `el duque de mantua`. The corresponding Spanish insert has
*al Duque de Mantua*. The full line shows both the match and the errors.

```text
614R02   eh 4 ug 32 el ob 25 ec ca    eh 139    18 80  ad eg os 45
         de ? su vi ?  to a  el duque de mantua y  que la se no ra
```

The preceding `25` gives *a*. The output therefore has *a el* where the scribe wrote
*al*. The proposed `139` comes from just one April example, at 571L03.7. Compare
[April, scan 571][april] and [August, scan 614][august]. No correction has been
made to the two unknown groups at the start of this line.

The Biblioteca Nacional de España preserves Spanish office decipherments alongside the cipher
passages in [MSS/7942, volume 5 of Villagarcía’s correspondence][bne]. These inserts supply
the comparison text. The proposed assignments come from matching the groups to the inserts.
No historical key sheet was recovered then; one was compared on 29 December 2026 (below).

## The documents

The Marqués de Falces wrote to the Marqués de Villagarcía. The 27 April letter from
Prague discusses Mantua and communications with Count della Torre. The 10 August
letter from Linz (Lintz in the document) reports a conversation with Empress Leonor
and includes an encrypted postscript. These summaries come from the inserts.

| Date | Cipher folios | Period insert | Scans with cipher | Scans with insert | Files |
|---|---|---|---|---|---|
| 1680-04-27 | 555v, 558r–v, 559r | 556r–557v | 571L, 573R, 574L, 574R | 571R, 572L–R, 573L | [Cipher](texts/1680-04-27/cipher.txt) · [Output](texts/1680-04-27/mechanical.txt) · [Insert](texts/1680-04-27/period.txt) |
| 1680-08-10 | 599r–v, 602r | 600r–601r | 614R, 615L, 617R | 615R, 616L–R | [Cipher](texts/1680-08-10/cipher.txt) · [Output](texts/1680-08-10/mechanical.txt) · [Insert](texts/1680-08-10/period.txt) |

[BNE Digital][card], scans 531–707. Subtract 530 for the page in this section.
L and R give the left and right sides of a scan. For instance, 614R02 means the second
cipher line on the right side of scan 614. Count slots from 1, including cancellations.
The letter and its insert need not break lines at the same words. The heading, clear
opening and closing formulas lie outside the passages compared here.

## Reconstruction

The April cipher and insert were transcribed separately. Matching recurring groups to
repeated Spanish words and syllables suggested the [table](key.tsv). Rows 40–44 give
*ma, me, mi, mo, mu* and 45–49 give *ra, re, ri, ro, ru*. The second row also appears in
[Tomokiyo's Spanish example][chart], where 40–44 give the *pa* series. One matching
row cannot identify a shared key.

Of 146 inventory rows, 129 proposals have April examples and eight extend a pattern
without an April occurrence. Nine signs remain unresolved. The addresses in the last
column let a reader check each proposal against its April occurrences. A repetition
counts an appearance of the sign. It does not establish that every use has the same value.

## Reproduce the comparison

Run `python3 targets/falces1680/compare.py` from the repository root with Python 3.12.
The [script](compare.py) checks the April addresses and both outputs, then calculates the
following scores. These are agreements between character strings. The percentages say
nothing about the fraction of coherent sentences.

| Cipher | Assigned / active | Unknown | Cancelled | Edits / longer length | Agreement | Stricter spelling |
|---|---:|---:|---:|---:|---:|---:|
| 27 April, used to build the table | 949 / 964 | 15 | 7 | 222 / 1899 | 88.31% | 87.63% |
| 10 August, separate comparison | 454 / 536 | 82 | 4 | 242 / 1098 | 77.96% | 77.15% |

Use the first alternative and remove a trailing question mark for lookup. A sign
assigned *que* emits *qu* before an output starting with *i*. Cancellations emit
nothing. Keep one `?` per unknown sign. Ignore case, accents and nonletters in the
reference. Keep these question marks on the prediction side. Merge v into u and
j and y into i. Agreement is one minus the full Levenshtein distance divided by the
longer length. The stricter score preserves these spelling distinctions and drops
bracketed expansions in the reference. Neither score allows free ends.

For a comparison, shuffle the proposed outputs within four classes, grouping signs
by numeric versus other and values by one versus several letters. With seed 16800427,
none of 999 shuffles matched the August agreement. The highest scored 29.36%.
This evaluates the table under this particular shuffle rule.

The same reader selected the August case and transcribed its decipherment.
A separate reader transcribed the cipher. A local record preserves hashes, but no
public freeze preceded the measurement. Treat the result as retrospective.
The two dates cannot establish the reach of the system beyond this correspondence.

## Transcription doubts

[Every marked, cancelled or unassigned position](doubts.tsv) is indexed by date, line
and slot. In the cipher, brackets mark apparent cancellations, a slash gives alternatives
and a question mark records doubt. The output uses `×` for cancellations and `?` for
unknowns. Each output file has one item per input slot. Short strings such as `eh`
label shapes in the handwriting. They do not quote plaintext letters.

- April has 41 questioned positions. The edges at 571L01, 04 and 05 run into the gutter.
  The short 571L06 could be a catchword. Both occurrences of `304` at the 573R23–24
  boundary remain in place. A small raised curl may distinguish several `os` forms.
- August has 25 questioned positions, including one apparent cancellation. The table
  leaves 82 active groups unknown. The insert sometimes abbreviates or paraphrases the
  message. A mismatch can arise from either transcription or from the proposed key.
- `[ao?]` (573R02.13) - read: *sa*, active; checked: image, decode, insert; not struck, `pa sa`, insert *passa* (choices.tsv, 25 Dec 2026).
- `zt` (0782R08.4) - read: struck; checked: image, decode, insert; 31 with a bar through it, insert *conferencias* (choices.tsv).
- `eb?` (574L18.6) - read: left open; checked: image, decode, insert; the image does not settle it.
- `ahf?` (573R01.19) - read: no value; checked: image, decode; looks like two signs, *da* and a cut *s*.
- The image review used enlargements. Attributions of cancellations and divisions of
  compound signs remain provisional. No independent human sign check is claimed.

## An original key sheet compared, 29 December 2026

An original key sheet (AGR Brussels, SEG 2560; private images) was transcribed twice by AI agents and compared with the
two tables here (`original_key_agr2560/`, PR #5008, Brice Dudout): 116 of 132 shared signs of `key.tsv` have the same
value, 127 without differences of spelling. Two of its disagreements are settled by the letters, against the sheet as
read: `5` = t (in-s-t-ru-ci-on, en-t-ra-da, con-t-ra-di-ci) and `s` = n (co-n que, pe-n-do) fit in 1680, F and A do not.
The sign was probably given the wrong name on one side. The other proposals are not checked; no table is changed.

## Remaining gaps

- Line ends, 45 of the 64 holes, many lost in the binding, above all on ff. 558v, 757v and 760v (16 of them on 757v and 760v, 15 on 558v) - blocker: illegible. The last sign or two is lost in the gutter. The insert has the words.
- Signs without a value: `304` (twice), `390`, `ahf`, `o` (four times), and the opening `M` of 1681 - blocker: workable. `ahf` looks like two signs, *da* and a cut *s*.
- Single signs that still disagree, such as `15` or `17` in *j[u]ycio* and *[una]*, and the sign transcribed `eb` before *l* at 574L18 - blocker: workable. The images do not settle them.
- Signs in words that already read - blocker: workable. Only signs that broke a word were checked on the images, so an independent reading of every cipher sign is still missing.

## The nine unassigned signs in the April table

The last nine rows of [key.tsv](key.tsv) account for all 15 April gaps and nine of
the 82 August gaps. Only `1` and `a` recur in August. Addresses give the scan, side,
line and slot, counting cancellations. The labels use the first transcription choice.
[doubts.tsv](doubts.tsv) preserves the question marks. Compare [the August cipher][august]
with [its insert][insert].

| Sign | 27 April | 10 August |
|---|---|---|
| `1` | `574L02.19`, `574L14.15` | `615L04.6`, `615L08.14`, `615L10.13`, `615L12.8`, `615L21.1` |
| `2` | `571L01.18`, `571L05.19` | None |
| `304` | `573R23.18`, `573R24.1` | None |
| `9` | `574L23.5` | None |
| `a` | `574L10.16` | `615L17.18`, `615L19.17`, `617R02.16`, `617R03.5` |
| `ahf` | `573R01.19` | None |
| `f` | `573R22.20` | None |
| `o` | `574L03.19`, `574L09.16` | None |
| `z` | `573R14.7`, `573R23.9`, `574L16.4` | None |

## Escalation

- [x] siblings - The 10 August 1681 letter reads with the extended table. Other letters in MSS/7942 between August 1680 and August 1681 are untried.
- [x] clear-pages - The Spanish office inserts cover 27 April (ff. 556r–557v) and 10 August (ff. 600r–601r), including the August postscript.
- [ ] known-keys - The Carpio and Balbases comparisons are limited. Other candidate tables still need checking.
- [ ] print - The studies below give context. Continue the search for printed editions of these two dispatches.
- [x] key-rebuild - The April table is kept unchanged in key.tsv; the extended one is key_extended.tsv.
- [ ] retry - Recheck unresolved and doubtful groups against the scans after any extension, retaining the original outputs.

## Planned check on a third letter

**Done in another form on 24 December 2026**, see [the frozen test](#a-third-letter-and-an-extended-table). fauxnatty's plan is kept below; its outside check of the pairing and its separate readers were not carried out.

I plan to test the unchanged April table on one more MSS/7942 dispatch with a
separate insert. The volume was screened previously. I will document prior
exposure and timestamp the design and table before any new inspection. Someone
outside the reading teams will check the pairing. The readers will work separately
without the table. I will timestamp the locked inputs before applying it.
The April–August comparison remains retrospective. No third letter has been
scored for this test. No reading of Leopold's letter is claimed.

## A third letter and an extended table

The third letter is Falces, Vienna, 10 August 1681, ff. 757v, 760r–v, with its insert on ff. 758r–759v. fauxnatty
transcribed both for [borgomanero1681](../borgomanero1681/NOTES.md), where it serves as a negative control for the
Vienna table and is said to be in this older system. It had not been decoded. The two files are copied here unchanged.
The test and the first form of the table rest on fauxnatty's transcriptions alone; the images were consulted afterwards.

**One label per shape.** The three transcriptions name some shapes differently. `10` (April), `l` (August 1680) and
`lo` (1681, whose legend says the 0 is a small raised o) are taken as one sign, *n*. In 1681 `ij` is taken as `iy`,
`xo` as `x`, and a barred `t` before digits as `1`. Six second alternatives (`ad|al` and the like) are used where the
first gives no word; they are in [choices.tsv](choices.tsv), with the signs changed after the image check below.

**The frozen test.** Page 760r (361 groups) was held out. The extended table was built from April 1680, August 1680 and
f. 757v only. Protocol, both tables, page and reference were hashed and stamped (RFC 3161, 24 December 2026, 22:45 UTC)
before the one measurement, in [verification](verification/PROTOCOL.md).

| Table | Letters matched | Best of 200 shuffled tables | Bar 0.85 and +0.30 |
|---|---:|---:|---|
| April plus signs from the training pages (v1) | **0.8832** | 0.2570 | passed |
| April alone, unchanged (v2) | 0.7776 | 0.2878 | not passed |

The second row is the check on a third letter that fauxnatty had planned. The April table falls short of the bar,
mostly because the 1681 letter uses signs April does not have (`f/` *s*, `20` *e*, `77` *que*), but it stands far above
the shuffled tables. The test was frozen, not blind: cipher and insert were public, and the operator had both open.

**The table.** [key_extended.tsv](key_extended.tsv) has a value for 185 of the 190 signs in the three letters. Its
`source` column separates the April table, the signs added before the test and those added or changed after it. No
passage has tested the last group. `9` changes from *s* to *l*, `70` from *ll* to *lla* and `zi` from *tra* to *trat*. A
new row appears, `al el ol` for *ar er or*, beside `ac ec` for *al el*. 32 valued signs occur once in the three
letters, so their value rests on that one place in the insert.

**The readings.** `python3 targets/falces1680/extended.py` applies the table, checks that each reading keeps to the
output and counts the words. Every letter the table does not give is in square brackets, and a word with a bracket is a
hole, even where the insert has the word.

| Letter | Groups with a value | Words read | Files |
|---|---:|---:|---|
| 27 April 1680 | 960 / 965 | 425 / 452 (94.0%) | [Output](texts/1680-04-27/extended.txt) · [Reading](texts/1680-04-27/reading.txt) · [English](texts/1680-04-27/translation.txt) |
| 10 August 1680 | 535 / 536 | 236 / 246 (95.9%) | [Output](texts/1680-08-10/extended.txt) · [Reading](texts/1680-08-10/reading.txt) · [English](texts/1680-08-10/translation.txt) |
| 10 August 1681 | 753 / 756 | 281 / 308 (91.2%) | [Output](texts/1681-08-10/extended.txt) · [Reading](texts/1681-08-10/reading.txt) · [English](texts/1681-08-10/translation.txt) |

The table was built from the inserts, so for April and for the training pages these shares describe fit, not proof.

## Second copy and image check

On 25 December 2026 the three inserts were copied a second time from the BNE images, [second_copy.txt](second_copy.txt),
and the copy was hashed (SHA-256 `15b3e8e8a008…`) before the repository was opened. It is not fully blind: the request
for it had quoted four of the disputed readings (*leña*, *Albania*, *dieç meses*, *su corriente*). Both copies were made
with language models. Apart from abbreviations the letters agree at 0.98, 0.97 and 0.96 in the three letters.
Disagreements that touch the reading were then settled on the image, in
[insert_check.tsv](insert_check.tsv). The first copies, `period.txt`, are left as they were, with their errors.

**The 13 differences.** At 12 of the 13 places where cipher and copy had differed, the clerk wrote what the cipher says
and the first copy was at fault: *leña a este incendio*, *asintiendo*, *destreza*, *Florino*, *dividirlas*, *Albania*,
*diez meses*, *nuestra Corte*, *avisos*, *su corriente*, *con noticias*, *dificultara[n]*. One stays: 0783L01, cipher
*apetecibles*, insert probably *apetecidas*. The image check shows two more: 574L02, cipher *he conferido*, insert
*ha*; and 573R16, cipher *mucho*, insert probably *muy*.

**A corrected sense.** At 0780L25 both cipher (*la nu-ve*) and insert have *nuve*, a cloud, where the first copy had
*naue*, a ship. The Messinese "raised a cloud" in France; the earlier translation, with a ship, was wrong.

**The signs.** Signs that broke a word were looked at on the scans. 54 are changed, each with its reason, in
[choices.tsv](choices.tsv); fauxnatty's `cipher.txt` files are untouched. Most are pairs that differ by one stroke: `y`
has an open top and `g` a closed bowl, `es` (*ne*) is `e` with a final stroke, and a long *s* makes `al el ol`. This
removes the August cases where one label seemed to cover two values. Two cancellations change: 573R02.13 is active and
0782R08.4 is struck.

| Count, same rules | April 1680 | August 1680 | August 1681 | All |
|---|---:|---:|---:|---:|
| Before | 408 / 452 | 214 / 246 | 268 / 308 | 890 / 1,006 (88.5%) |
| Inserts settled | 410 | 215 | 270 | 895 (89.0%) |
| Signs settled as well | 425 | 236 | 281 | 942 (93.6%) |

These sign corrections were made knowing the word the insert calls for. They check the transcription; they are not a
new test of the table. The frozen score stays as measured, on the page as first transcribed.

## Prior work and credit

CypherSolver's [earlier search of the Villagarcía volumes][sweep] and work on
[Carpio][carpio] and [Balbases][balbases] provide context for this reconstruction.
Juan Carlos Rodríguez Pérez discusses inserted decipherments in Villagarcía’s earlier
Genoa correspondence in [his study of the Italian embassies][study], pp. 544–545.
The present contribution proposes specific readings for MSS/7942. Historical priority is open.

The extension of 24 December 2026 and the second copy and image check of 25 December were prepared by Claude agents
(Claude Opus 5.6) for Brice Dudout, from fauxnatty's transcriptions of all three letters, the 1681 one made with
Anthropic Claude.

fauxnatty used OpenAI Codex and Python for transcription, analysis and replay.
Images from the Biblioteca Nacional de España ([CC BY 4.0][cc]), consulted and not included. Only transcriptions,
tables, notes and code are supplied here.

[bne]: https://datos.bne.es/edicion/a5095911.html
[card]: https://bnedigital.bne.es/bd/card?id=3c89c154-734d-4ec8-829f-93bfe37858cf
[cc]: https://creativecommons.org/licenses/by/4.0/
[sweep]: https://github.com/dbourdeau/cyphersolver/blob/b4168df879d21052c49a268f63ad77b06cf1598d/research/chrome_pass_2026-11/make_candidates.py#L128-L134
[carpio]: https://cyphersolver.com/carpio1677.html
[balbases]: https://cyphersolver.com/balbases1677.html
[study]: https://www.academia.edu/97519339/Las_embajadas_italianas_del_Marques_de_Villagarc%C3%ADa_correspondencia_y_noticias_durante_el_periodo_Genov%C3%A9s_1672_1677_
[april]: https://bnedigital.bne.es/bd/es/viewer?id=717afa20-2420-4ff5-a20c-9f01321a29de&page=41
[august]: https://bnedigital.bne.es/bd/es/viewer?id=717afa20-2420-4ff5-a20c-9f01321a29de&page=84
[insert]: https://bnedigital.bne.es/bd/es/viewer?id=717afa20-2420-4ff5-a20c-9f01321a29de&page=85
[chart]: https://cryptiana.web.fc2.com/code/spanish4.png
