# Prior art: Mazzini to Sara Nathan 1870 cipher groups, Edizione Nazionale vol. LXXXIX (catalogue 11039, 11040, 11043-11049)

AI work (Claude and the Gemini agent). Searches run 2026-12-17.

## Verdict
No published decipherment found of the cipher groups in these letters, and no published identification of Byron's
Childe Harold III.1 as their key. The system itself is known (Mazzini describes it; see
targets/mazzini1859_lugano, where the edition names the Inferno as a key for 1859).

## Searches
| source | query | date | result |
|---|---|---|---|
| The edition (vol. LXXXIX) | footnotes to each cipher passage | 2026-12-17 | numbers printed, no decipherment |
| Cyphersolver issues and PRs | Mazzini | 2026-12-17 | only mazzini1859_lugano (vol. 65, Inferno key); none on vol. LXXXIX |
| Cyphersolver code | "Childe Harold" | 2026-12-17 | 0 (apart from our related targets) |
| Cyphersolver catalogue | 11035-11067 | 2026-12-17 | open, unreserved; status "No editorial expansion identified" |
| Web (Gemini) | "VMMMMCCXLIV" Mazzini; "Sara Nathan" "Childe Harold" Mazzini cifra | 2026-12-17 | 0 decipherments |
| Web (Claude) | Sinagra "I cifrari di Giuseppe Mazzini" Bergamo | 2026-12-17 | pamphlet not found online |

## Sinagra's pamphlet (seen at the write-up, 17 Dec 2026)
Filippo Sinagra, "I cifrari di Giuseppe Mazzini" (Fondazione Bergamo nella Storia), is online as a 14-page PDF
(https://societasmazzini.wordpress.com/wp-content/uploads/2015/02/cifrari-di-mazzini.pdf, linked from catalogue entry
11037). PDF p. 7 gives "Riproduzione di messaggio cifrato e di bozza di schema (chiave) in lingua inglese", with lines
numbered I to IX; PDF p. 8 (printed sideways) is that key sheet. Lines I-VII of the sheet, read on the PDF image, are
Byron's Childe Harold III stanza 1 with every letter numbered: I "Is thy face like thy mother's my fair child" (1-34),
II "Ada sole daughter of my house and heart" (1-32), III "When last I saw thy young blue eyes they smiled" (1-38),
IV "And then we parted not as now we part" (1-29), then "The waters heave around me and on high" (1-31, marked VI and
written above V), V "But with a hope Awaking with a start" as one line (1-29), VII "The winds lift up their voices I"
(the rest of the sheet is cut off). Sinagra does not name Byron, the correspondent or the date, and applies the sheet to
no letter. Its numbering is nine lines; the groups of the nine Nathan letters need Byron's ten printed lines
(VIII.11.5.20.3 = five; with the sheet's numbering line VIII is "Whither I know not ..." and gives ohhi). So the key text
was in print, as an unattributed sheet with another line numbering, before this work; the readings of these letters
were not. The cipher sample on PDF p. 6 runs to line XIII and is not this key.

Sinagra (PDF p. 3) also prints, as "lo schema impiegato da Mazzini per la corrispondenza con la Nathan e con Rosalino
Pilo", seven lines of Petrarch's Trionfo della morte. Tested at the write-up on the open groups of 11039 (diusae, prps):
nothing; line I has 27 letters, and 11039 g04 asks for letter 34 of line I.

Whether the key identification drew on Sinagra's sheet is not recorded: the Gemini agent knew of the pamphlet (above,
first version of this file) and reported the sheet without naming Byron.

Letters added on 25 Dec 2026 (issue #3618): the edition prints the numbers bare (page images seen); warrofua found no earlier reading in the issues and pull requests of this project. DECODE and Tomokiyo were not checked.
