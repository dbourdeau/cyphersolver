# DECODE R5442 — completion package: notes

This package answers the four points of Brice Dudout's review of GitHub issue
#5599 (dbourdeau/cyphersolver). It changes neither the key nor the reading; it
completes the recording of what was filed (GitHub #5599; Zenodo record 25826992).
Solution by Cloude (Claude, Anthropic); independent check by Muse (Meta AI);
reported by Mikael Hammarlind.

## Contents

| File | What it is |
|---|---|
| `transcription.txt` | The transcription as filed — a verbatim copy of the packet's `1_avskrift_last.txt` (SHA-256 `cf9b9a122a59a61dd0366f841083f7dca1bf4ecfc931f6b8bee3796d420c42f8`, the hash in the filed package index). |
| `key.tsv` | The key: the 47 letter-sign types with occurrence counts, key values, and the sheet values under both pairings (the packet's own, and the independent check's), plus the name and word signs with their values and verification status. |
| `decryption_unedited.txt` | The unedited decryption as filed — a verbatim copy of the packet's `4b_oredigerad_dekryptering_v1.txt` (SHA-256 `dd3649738b96e64cc9fed35ab02f52a34753bc5ba075ee23096d733f17c8a550`). Key head values only; `·` = null, `<non>` = the word sign 9. |
| `reading.txt` | The reading as filed, extracted verbatim from the filed solution's "Text" section. |
| `reading_marked.txt` | The same reading with the 21 marked letters bracketed (point 2 below). |
| `translation_en.txt` | An English translation of the reading, replacing the Swedish summary (point 3 below). |
| `recount_r5442.py`, `recount_output.txt` | The script that produced every count in these notes, and its output. It aligns the transcription against the packet's position table (565/565 labels match, in order) before counting anything. |
| `reply_5599_v2.md` | A revised reply draft for #5599. Not posted. |

## Image references

- **The letter:** DECODE record R5442 — Archivio di Stato di Milano, Carteggio
  Visconteo-Sforzesco, cart. 1597, no. 142 (pencil 135).
  Record page: https://de-crypt.org/decrypt-web/RecordsView/5442?showdetail=
  Image file (DECODE login required):
  https://de-crypt.org/decrypt-custom/filesrv/?file=IMG_R5442_I30472_P.pdf
- **The key sheet:** Cremona, Biblioteca Statale, ms. Albertoni 97 (the Milanese
  chancery's key register), DECODE record R2853, image **P107, left side** — the
  cipher of Stefano de Forlivio, apostolic protonotary, May 1459.
  Record page: https://de-crypt.org/decrypt-web/RecordsView/2853?showdetail=
  Image file (DECODE login required, URL as given in the packet's own readme):
  https://de-crypt.org/decrypt-custom/filesrv/?file=IMG_R2853_I19331_P107.png

## Point 4 settled first: the key figure is 42, not 43

Pairing the key's 47 sign types against the sheet image (P107 left), the
independent check gives **42 in agreement, 3 deviating, 2 unpaired**:

- Deviating: **OR** (key e, sheet f), **i^z** (key i, sheet o), **o^m** (key l,
  sheet **b**).
- Unpaired: **OVO** (key f) and **X2** (key b) — no secure counterpart on the
  sheet.

The packet's own key table (and the filed solution text) say 43/2/2. The whole
difference is `o^m`: the packet pairs the ring-with-macron sign with l, but on
the sheet image that sign stands in the **b** column (above the two straight
strokes and the 2-form), and the l column's third sign is a barred b-form. The
sign occurs once in the letter (L02:8, in "cardinal") and the context forces l —
but the sheet pairing is b. The filed figure of 43 is therefore superseded by
42; the filed solution text still carries 43 and has not been altered.

Consequence for the position count: the sheet's own key, applied unchanged to
the frozen transcription, gives the reading's letter at **520 of 543** letter
positions (95.8%), not the 521 (95.9%) printed in the filed solution. The one
position is L02:8.

## Point 2: the marked reading and the recount

`reading_marked.txt` brackets **21 letters**:

- the 12 places where **m** stands for `a^m`/`a_` (key and sheet: l) — the l/m
  forms cannot be distinguished in this hand (verification report §7: the same
  ā glyph is read m at L15:3 and l at L15:5, in the same word "millia");
- the 3 places where **e** stands for the sign `4` (key and sheet: d) —
  "sedec[e]", "cont[e]", "l[e]gato";
- the 2 places where **b** stands for `//` (key and sheet: f) — "[B]ertagna",
  "su[b]diti" (the sheet has a separate sign of two straight strokes = b; the
  transcription does not distinguish the forms, so these two readings rest on
  the straighter strokes in the letter, not on the key);
- the 1 place where **i** stands for `Y` (key and sheet: g) — "f[i]orentini";
- the 3 sheet-deviation places, where the reading follows the key against the
  sheet: "cardina[l]" (`o^m`, sheet b), "G[e]noa" (`OR`, sheet f), "favor[i]"
  (`i^z`, sheet o — the bracket is the filed reading's own and marks the same
  place).

Every marked place was verified against the packet's position table before
marking; the script output lists each with its line, position, sign and word.

The filed reading's own editorial completions (letters supplied for damaged or
unwritten letters: mand⟨a⟩to, esse⟨re⟩, mill⟨i⟩a ×2, impac⟨i⟩arà, xx⟨.⟩iij)
are re-bracketed ⟨ ⟩ in `reading_marked.txt` so that [ ] keeps a single meaning
there; the letters themselves are unchanged, and `reading.txt` keeps the filed
form untouched.

**Recount** (script-generated; `recount_r5442.py`). Word groups are segmented
from the transcription: a group is a maximal run of cipher signs on one line,
bounded by cleartext islands, struck blocks, gaps of 2+ spaces, the fold
marker, or the line end. Rows kept separate:

| Row | Count |
|---|---:|
| Word groups in total | 124 |
| Letter groups (groups with at least one letter sign) | 103 |
| — fully unmarked | **82 (79.6%)** |
| — containing a marked letter | 21 |
| — unread (a letter position without a reading) | 0 |
| Non-letter groups (name/word signs or nulls only) | 21 |

So, counting only unmarked words, the read share is **82 of 103 letter groups
(79.6%)**. Supplementary rows, same segmentation: if only the 18 key deviations
are marked (not the 3 sheet-deviation places), fully unmarked = 85/103 (82.5%);
letter groups in which every letter is the sheet's own value = 81/103 (78.6%)
under the packet's sheet pairing, 80/103 (77.7%) under the independent pairing
(the "cardinal" group drops).

Comparison, stated plainly: the independent verification's own segmentation
gave 122 groups, 101 letter groups, 79 fully sheet-given (78.2%). The packet's
printed absolute figures (120 word groups, 94 fully given) do not reproduce
under either segmentation; the proportion (~78%) does. Word counts in this
letter are segmentation-dependent, and both segmentations are on record here.

## Point 3: translation

`translation_en.txt` translates the reading as it stands, marked places carried
over as brackets (the 21 places are listed at the end of that file with the
Italian words). The gap in the first paragraph, the two "(?)" doubts and the
unfinished day in the closing line are carried over, not completed. It replaces
the Swedish summary that stood under that heading in the filed solution.

## Printed-edition search

Searched 2027-01-01 (web search; the queries are listed at the end of this
section). The filed solution had already reported that vols. I, II, V and VII
of the *Dispacci sforzeschi da Napoli* were searched in seven searches with no
hit, and named vols. III–IV and the French Sforza letters as not searched.

What the sources establish:

- **The series and its spans.** *Dispacci sforzeschi da Napoli* (Fonti per la
  storia di Napoli aragonese, Carlone, ed. F. Senatore / F. Storti): I =
  1444 – 2 July 1458 (1997); II = 4 July 1458 – 30 December 1459 (2004);
  IV = 1 January – 26 December 1461 (1999); V = 1 January 1462 – 3 December
  1463 (2009); VII = 16 July 1465 – 22 December 1466; VIII/1 = inventory of
  the Milan–Naples correspondence, 1451–1459 (2022). Six volumes were planned
  (series presentation, 2018). Vol. III is to cover **1460**: a letter of
  10 February 1460 in Senatore's online regesti of BNF *Italien* 1588 is still
  marked "Da pubblicare in *Dispacci sforzeschi*, III", and no catalogue
  listing for a published vol. III was found; vol. VI (1464–1465) is listed as
  in preparation in 2026. On these sources vol. III is **unpublished** — the
  letter cannot have been printed in it, and nothing in it can be checked.
- **The series' corpus.** The series publishes letters of Neapolitan interest
  from the Milan–Naples correspondence — the material inventoried in VIII/1 is
  ASMi, Sforzesco, Potenze Estere Napoli, buste 195–201, supplemented by the
  BNF *Italien* 1588 miscellany. R5442 is preserved in **cart. 1597**
  (Cancelleria segreta — key registers and cipher letters), not in those
  correspondence buste, and no source found places cart. 1597 material in the
  series. If the letter was written in 1459, vol. II is the only published
  volume whose span covers it, and vol. II is among the volumes already
  searched with no hit. Vol. IV (1461) could hold it only if the letter were
  dated 1461, which nothing in the letter supports.
- **The French Sforza letters.** Kendall & Ilardi, *Dispatches with Related
  Documents of Milanese Ambassadors in France and Burgundy, 1450–1483*:
  vol. I = 1450–1460 (Ohio University Press, 1970); vol. II = 1460–1461 (1971);
  vol. III = France, 11 March – 29 June 1466 (Northern Illinois University
  Press, 1981). The volumes print dispatches of Milanese ambassadors in France
  and Burgundy, the bulk from the Archivio di Stato di Milano. The writer of
  R5442 is a papal protonotary, not a Milanese ambassador in France. The
  project page for this letter records that Kendall & Ilardi's vol. II was
  searched and vol. I was not; no document-level index of vols. I–II is
  available online, and no entry naming this letter or Stefano de Forlivio was
  found.
- **The writer.** A targeted search ("Stefano Nardini" / de Forlivio, 1459,
  Avignon) found no edition of this letter. The *Dizionario Biografico degli
  Italiani* entry for Stefano Nardini sends him to Germany as Pius II's nuncio
  in 1459 and does not mention Avignon at this time; that bears on the
  filed solution's inference about the writer (already marked there as
  inference, not as a fact of the letter), and changes nothing in the key or
  the reading.

What this does **not** establish: that the letter is unprinted. Vol. III is
unpublished, so it can neither confirm nor exclude anything; the printed
volumes' full texts are not all online (vol. II's texts entered the Mezzogiorno
Medievale corpus in December 2026, and that corpus was not queried document by
document here); Kendall & Ilardi vol. I remains unsearched. The narrow,
supported statement is: **no printed edition of this letter was found in the
sources searched**, and the two volumes the review named are now accounted
for — III (1460) as unpublished, IV (1461) as outside the letter's supported
dating and outside the corpus this letter belongs to.

Queries run: `Senatore "Dispacci sforzeschi da Napoli" volume III indice
lettere 1459`; `"Dispacci sforzeschi da Napoli" Senatore volumes contents years
covered`; `"Dispacci sforzeschi da Napoli" III 1460 volume in preparazione
Storti`; `Ilardi "Dispatches" Milanese ambassadors France Burgundy volumes
years contents`; `"Stefano Nardini" Forlì protonotario 1459 Avignone lettera
Sforza Renato`; `"Dispacci sforzeschi" III 1460 Carlone pubblicato volume
terzo`; `dispaccisforzeschi.it OR mezzogiornomedievale "Forlivio" OR
"Avignone" 1459 dispacci`.

## What did not check out, and open points

1. The packet's sheet figure (43/2/2) does not survive the independent pairing:
   settled at **42/3/2** (the `o^m` place). The filed solution text still says
   43, and its "521 of 543 (95.9%)" becomes 520 of 543 (95.8%).
2. The packet's word figures (94 of 120) do not reproduce under the
   verification's segmentation or this package's; the proportions agree
   (~78–80% depending on what is counted), the absolute numbers do not.
3. Two name-sign values rest on the filed solution alone: `p-o` = Dux Mutine
   (Modena) — the independent check could not read that entry in the sheet's
   name list; and `p-` at L05:21 = Veneti — the sign is damaged by a hole and
   the value rests on the remnant of the superscript and the context. Neither
   affects the 47 letter types or the counts above.
4. The day in the sheet's date (xv or v May 1459) and the day in the letter's
   closing line remain unread, as in the filed solution.
5. That the key was fixed before the register sheet was opened rests on the
   chat order and the checksums; there is no independent timestamp. The packet
   states this itself.
