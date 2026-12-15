# Falces to Villagarcía, Prague and Linz, 1680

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
No historical key sheet was recovered. The output still has gaps, so every document is
classified as **decoded, not read**.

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
- The image review used enlargements. Attributions of cancellations and divisions of
  compound signs remain provisional. No independent human sign check is claimed.

## Remaining gaps

- April, 15 unassigned groups - blocker: workable. Compare the nine unassigned signs in key.tsv with the April insert. Both copies of `304` at the line break still count.
- August, 82 unassigned groups - blocker: workable. Nine positions repeat unresolved April signs. The other 73 use signs outside the table. Compare `4` at 614R02.2 and `el` at 614R02.5 against the August insert.
- Sign divisions and cancellations - blocker: workable. Check the April gutter, the possible catchword at 571L06 and the disputed slots in [doubts.tsv](doubts.tsv) against the images.
- Proposed value of `139` - blocker: workable. A human reader should compare 571L03.7 with 614R02.11 on the scans. The single April example supports *Mantua* provisionally.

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

- [ ] siblings - The adjacent inserts are identified. Check other letters in MSS/7942 and related DECODE records for matching assignments.
- [x] clear-pages - The Spanish office inserts cover 27 April (ff. 556r–557v) and 10 August (ff. 600r–601r), including the August postscript.
- [ ] known-keys - The Carpio and Balbases comparisons are limited. Other candidate tables still need checking.
- [ ] print - The studies below give context. Continue the search for printed editions of these two dispatches.
- [ ] key-rebuild - Preserve the April table for the third-letter test. Record any later proposals separately.
- [ ] retry - Recheck unresolved and doubtful groups against the scans after any extension, retaining the original outputs.

## Planned check on a third letter

I plan to test the unchanged April table on one more MSS/7942 dispatch with a
separate insert. The volume was screened previously. I will document prior
exposure and timestamp the design and table before any new inspection. Someone
outside the reading teams will check the pairing. The readers will work separately
without the table. I will timestamp the locked inputs before applying it.
The April–August comparison remains retrospective. No third letter has been
scored for this test. No reading of Leopold's letter is claimed.

## Prior work and credit

CypherSolver's [earlier search of the Villagarcía volumes][sweep] and work on
[Carpio][carpio] and [Balbases][balbases] provide context for this reconstruction.
Juan Carlos Rodríguez Pérez discusses inserted decipherments in Villagarcía’s earlier
Genoa correspondence in [his study of the Italian embassies][study], pp. 544–545.
The present contribution proposes specific readings for MSS/7942. Historical priority is open.

fauxnatty used OpenAI Codex and Python for transcription, analysis and replay.
Images from the Biblioteca Nacional de España ([CC BY 4.0][cc]). Only transcriptions,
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
