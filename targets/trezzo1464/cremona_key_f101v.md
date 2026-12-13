# A period key sheet for this system: Cremona, Biblioteca Statale, ms. Albertoni 97, f. 101v (DECODE R9981), 26 Aug 1460

Added 12 Dec 2026 by Andrew Beling (ajbeling), with AI agents (Claude Opus 5.5). Three AI readings of the key, two of them
blind, on DECODE's small image of the page (about 880 px wide); no person has checked them, and no decoding of f. 392 was
done with the sheet.

**Seen on the image.** Albertoni 97 is the Milanese ducal chancery's register of cipher keys, 1444-1466, with a contemporary
index of correspondents. f. 101v (new foliation; DECODE record 9981, also page 115 of the whole-volume PDF, record 2853) is
headed "Zifra novissima cum Antonio de Trezo, sibi missa ex castro Neapolim die xxvi augusti 1460": the newest key for Antonio
da Trezzo, sent to him from the Neapolitan camp. It gives a homophonic alphabet (letters mostly as o-compounds), double letters,
a word row (qua que qui che perche quando como la S.V., la Ex.tia sua, la S.ria sua, non), nulls, a nomenclator (papa, imperator,
Rex Francie, Rex Ferdinandus, Rex Aragonum, duca Johanne, Re Renato, principe di Taranto, principe di Salerno, principe di
Rossano, Villamarino, Sigismundus, conte d'Urbino, Alex. Sforza, conte Jacomo ...) and a syllable table ab-ux written with
digits, 4-forms and delta-forms.

**Compared with the key rebuilt here from the 16 July 1464 letter and its translation** (`key_full_v1.json`, value with the
highest weight). All 24 values compared agree; four differ only in how much is written (ec/c, qua/qu, perche/per, la S.V./lasv) and eu/ev is the same syllable. The Cremona column is the first reading of a small image; "la Ex.tia sua" against `sua` and "perche" against `per` are agreements only in part:

| Cremona f. 101v (as read) | value on the sheet | label in `key_full_v1.json` | rebuilt value |
|---|---|---|---|
| 2 | ac | `2` | ac |
| 7 | af | `7` | af |
| 8 | al | `8` | al |
| 1 | am | `1` | am |
| 4 with o | ar | `4o` | ar |
| 4 with l | at | `4l` | at |
| 9 (q-shape) with small a above | eb | `q^a` | eb |
| 4 with small a above | ec | `4^a` | c |
| 4 with ll | ep | `4ll` | ep |
| 4 with pi | er | `4π` | er |
| 4 with e | es | `4e` | es |
| 4 with a | et | `4a` | et |
| 4 with d (delta) | eu | `4δ` | ev |
| x with delta | ic | `xδ` | ic |
| delta with pi | in | `δπ` | in |
| t | che | `t` | che |
| E | como | `E` | como |
| L | qua | `L` | qu |
| L with u | perche | `Lu` | per |
| L with small a above | la Ex.tia sua | `L^a` | sua |
| L with small u above (dot before) | la S.V. | `L^u` | lasv |
| o | a | `o` | a |
| o-t-o | o | `oto` | o |
| dash with o | c | `-o` | c |

**Wider comparison (cold check, 12 Dec 2026).** A blind second reading of the sheet by another AI reader, checked on the image,
compared with every sign of `key_full_v1.json` whose label can be matched to a cell of the sheet (top value; weight in brackets):
59 agree, 15 are compatible within the image's resolution or the label's range, 3 differ, and the letter labels that lump
several shapes (`p` 51, `o-` 85, `o~`, `o^u`) are not comparable. The differences:

| label in `key_full_v1.json` | rebuilt value | on the sheet |
|---|---|---|
| `ar` | en (43) | `ar` is ug (row u: af ub, ab uc/ud, ar ug, al ul, ad um); en is a 4-form |
| `δ` | id (8) | the plain delta is ib; id carries a small mark |
| `4^` | us (1) | us is a lambda-form |

Agreeing beyond the table above: 4 b (ab), q ed, qa et, q^u el, δff ir, δt ig, δo it, δr il, δp ip, δto ob, δa oc, δe od,
δ^a og, δ^u on, δu/δll os, δcs ou, acs ub, ^ un, a u, ap v, π ur, hr ll, op a, ot d, o7 e, ol g, oπ g, oδ m, o^s o, o^t l,
to i, p7 s, p^c s, pz t, fπ principe. Two word labels are uncertain on the sheet: the word over `Lu` reads "perche" to two
readers and "patre" or "parte" to two others, and the last word of the row, over the h-like `L` with a hook (the key's
`h'` = non), reads "non" or "noy".

**Inferred.** f. 101v is the key Trezzo used in 1464, or its direct predecessor: the rebuilt key's values (which came from the
period translation alone) recur on a key sheet written four years earlier. It is evidence for the key from outside the texts
it was built from (README Conventions, condition 3). The 1440s key "cum Antonio de Trezo" on f. 10 (DECODE R9706) is a
different system.

**Open.**
- Settle f. 101v on a better image (the page is small on DECODE), including the three cells above; then decode f. 392 with the full sheet,
  including the signs that the 16 July letter does not contain, under a test written down first.
- Two blind transcriptions of f. 392 were made on 12 Dec 2026 for that purpose and are not yet settled; they are not part of
  this addition.
