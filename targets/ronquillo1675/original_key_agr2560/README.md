# An original key sheet beside the reconstructed system A key

**Source:** AGR Brussels, Secrétairerie d'État et de Guerre n° 2560, original key sheet.

**In one line: probable common origin with the reconstructed system A key; the criterion we fixed in advance is not
met (110 of 138 shared signs, 79.7 %, for a bar of 80 %).**

We publish the values of the sheet and the sign-by-sign comparison. Nothing else in this target is changed.

| file | what |
|---|---|
| `original_key.tsv` | the sheet, 478 signs: value, certainty, agreement between the two readers, note |
| `comparison_with_reconstructed_keys.tsv` | sheet value, `key.tsv` value and contribution 4028 value for each sign, with a class for each key |

## Method

- **Two independent readings** of the sheet by AI agents (Claude), here reader A and reader B. The published table is
  reader B's.
- **Criterion hashed before the comparison:** at least 20 shared signs and at least 80 % of them with the same value.
  Reader B's comparison kept it unchanged. SHA-256 of the two criterion notes: `014f5337d0480d61…` (sheet against keys)
  and `80510cfd1773d4cd…` (second reading).
- **Transcription frozen** (SHA-256 `8a4a4b677ac31507…`) before reader B opened reader A's reading or the keys of this
  folder, and not edited since. `original_key.tsv` is that transcription with its notes put into English, so its own
  hash differs. The hashes are our own local records, with no outside time stamp.
- **Disagreements judged by sub-agents** from image crops alone, without being told either value.
- **Normalisation:** case, accents and punctuation ignored; u = v, i = j = y, ç = z. A crossed sign is a different sign
  from the plain one. Both sides must use the same notation for a sign to be shared.

## Agreement between the two readers

464 signs were read by both; 459 have the same value (**98.9 %**): 437 identical, 22 differing only in spelling or
abbreviation. The five others are `17/`, `64/`, `z`, `n/` and `q/`. Reader B alone recorded 14 signs. Still unsettled:
the end of `64/` (under a stain) and the letter forms of the two signs for *de* (`q^`, `w`).

## Rates against the reconstructed keys

| key | shared signs | same value | spelling variants | different value | bar (80 %) |
|---|---|---|---|---|---|
| contribution 4028 (Craig Vander Galien), layers A and B | 138 | 110 (**79.7 %**) | 11 | 17 | not met |
| `key.tsv` (system A, v5) | 100 | 74 (**74.0 %**) | 12 | 14 | not met |

**The criterion is not met, and we do not move it.** The number of shared signs is ample, but the strict rate is just
under the bar for one key and six points under it for the other. The strict count takes *be / ue*, *ce / ze* or
*hacer / hazer* as failures. Reader A's reading gives the same two rates.

We still think a **common origin is probable**. This is our judgement, not the outcome of the test. The sheet is one of
17 from the same bundle that we transcribed; the best of the 16 others has 3 of 86 shared signs in agreement with the
4028 key (3.5 %). The shared values also include whole runs of syllables and vocabulary words such as *Arlington*,
*Embaxada*, *Exercito* and *Holandeses*.

After the fact, indicative only: dropping one notation collision (`E_`) would give 110 of 137 (80.3 %); aligning the
notation of crossed signs and capitals gives 121 of 159 (76.1 %). Neither replaces the 79.7 %.

## What the sheet suggests for the 4028 key

None of this has been checked on the letters of 1675. These are places to look, not corrections.

- **Four sign names.** The key's own note says that the last digit of its signs 99 (su), 59 (mu), 79 (gu) and 129
  (principe) is a crossed 4 on the page. The sheet has 34 = su, 54 = mu, 74 = gu, 124 = Principe.
- **Possible confusions of shape.**

  | sign in the 4028 key | sign on the sheet with that value |
  |---|---|
  | 95 = o | 45 = O |
  | 97 = u, 74 = u | 47 = V |
  | 29 = x | 49 = X |
  | 5 = z | § = Z |
  | m = de | w = de |
  | xe = tambien | xi = tambien (xe = triple liga) |

- **Rules.** The sheet has two "duplices" (`≠`, `+`), in line with the rule that TT repeats the preceding sign, and a
  null written n + cross, in line with the null 24 ("written N+"). It lists 23 = o among its finals; compare rule 23.
- **Open points in `NOTES.md`.** The sheet has e = I, n = ho and crossed q = ru, the values that the mismatch table
  draws from context for three unvalued signs. It has both nur = Inglaterra and xun = sobre, as two signs. We noticed
  this after the comparison.
- **Unexplained:** 9 = r (sheet: C), 54 = ue (sheet: mu), 135 = plaza (sheet: Prouincia), mor = z (sheet: zo).

## The label on the neighbouring sheet

A neighbouring sheet carries this label (abbreviations expanded):

> « … para corresponderse con todos los Ministros de que se usó hasta 10 de febrero de 1672 que S. Magestad le concedió
> la general »

We do not decide whether it concerns this sheet. The only link is that the two were photographed next to each other, and
the date it gives, 10 February 1672, is earlier than the letters of 1675.

## Reading the tables

- `/` after a sign on the sheet means crossed (`m/`). The reconstructed keys write `m_`.
- In the comparison table the sheet's capitals carry `_` (`A_`), to keep them apart from small letters. `^` is a chevron,
  `q^` a tailed sign with an accent, `n+` an n joined to a cross.
- Classes: `agreement`, `spelling`, `disagreement`, `sheet only`, `key only`; `absent` when a sign is in neither the sheet
  nor that key. `Brandenburg / brandemburg` and `embia / enbia` count as disagreements, as the frozen rule had them.
- `sheet only` and `key only` depend on notation. Where the keys may hold the same sign under another name, the note says
  so; those pairs are not counted.
- The five treatment marks at the foot of the sheet (p, q, J, V, mel) are left out of the comparison. The row `68~` comes
  from a note of the 4028 key and is not counted either, so 67 signs, not 68, are counted as in that key only.

## Limits

- Both readers and the judges are AI agents of the same model family, so they can share errors. No person has checked the
  reading against the sheet.
- One photograph of one copy; the small signs are blurred. The images are private and are not supplied. The sheet can be
  consulted at the AGR under the reference above.
- The letters of 1675 were not re-read or re-decoded with these values. No count or status in this folder changes.
- The sheet does not say, as far as we can read, that Ronquillo used it.
