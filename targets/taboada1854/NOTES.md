# Taboada to Rojo, folio 152

Status: in progress. 123 of 196 positions read cold (62.8%, measured by verify_positions.py), below the 80% open-avenues tier, with workable gaps still open. This is a reconstruction of a single photographed face, with two separately made transcriptions. The status of García Soriano’s 1954 reading of the exact face is unresolved.

Archivo Histórico de Tucumán, Colección Anselmo Rojo, vol. II, f. 152. The photograph shows a manuscript **152** and stamp **000153**. Facundo Nanni identifies Manuel Taboada as sender, Anselmo Rojo as recipient, and dates the letter 18 July 1854. The date in the profile follows his caption. The body has *hoi lunes*. In July 1854, Saturday was the 15th, Monday the 17th and Tuesday the 18th. The uncertain first group before *quince* may read *Julio*. The captioned date, the weekday phrase and the opening require separate treatment pending the rest of the letter. [Photograph and caption](https://portalderevistas.unsa.edu.ar/index.php/Andes/article/download/4606/5044#page=11)

## Reading and tests

[Spanish](reading.txt) · [English](translation.md) · [Reviewed sign table](key.tsv) · [Sources](sources.tsv)

The first reader’s 11-value mapping came from *para el general*, *encargos* and *carta* on rows 3 and 4. Its remaining rows gave 10 distinct matches in 51 windows. A second run excluded every occurrence of the five exact source groups used for the cribs and kept 47 windows. It recovered seven distinct words in the fixed regional vocabulary, against four at best in 9,999 shuffled assignments. The vocabulary consists of normalized strings of four or more letters occurring at least three times in OCR of Gregorio F. Rodríguez’s 1921 regional prose. The trial checks a partial key on other groups from the same page. The two local freezes and the written plan document the order of work. [Test plan](frozen/first/TEST_PLAN.md) · [Original run](evidence/V1_SCORE.txt) · [All crib tokens excluded](evidence/V1_OUTSIDE_CRIB.txt)

The two image readings were made by separate Sol high sessions on 12 December 2026 under Andrew Beling’s direction. The second reader saved the 21 rows and its own 17-value map before opening the first reader’s work. The two inventories differ on short and joined strokes. The strict edition uses only the original cold map for all 196 positions. The reviewed 20-value table and the first reader’s tests remain available as records of earlier work. [Frozen evidence](frozen/README.md) · [Cold key](frozen/cold/INDEPENDENT_KEY.tsv) · [Reviewed first-pass output](evidence/V2_REPLAY.txt)

The strict reading has **123 exact frozen-key matches out of 196 word positions (62.8%)**. All 34 original editorial holes remain marked and a further 39 mismatches are now bracketed. The Spanish wording, punctuation, spacing and 21 line breaks follow the earlier contextual reading, with only brackets added. The English omits the conjectured values at those 73 positions and gives each gap its replay number. Case and accents are folded in the comparison. Letter differences such as b/v or i/y remain visible. The word boundaries are editorial and their within-line changes on seven rows and five line joins are checked against the frozen glyph stream. [Full positional replay](positional.tsv) · [Earlier Spanish reading](evidence/editorial-es.txt) · [Earlier English reading](evidence/editorial-en.md)

The spans on rows 3 and 11 read *para el general* and *al general* exactly. The cold output gives `albarado` twice, so both proposed instances of *Alvarado* are bracketed. *Hoi lunes*, *me dice*, *los masorqueros que*, *sean incluso el senador*, and *escribir a Buenos Aires* replay exactly. Both proposed instances of *todo* are bracketed because the frozen output is `modo`. The contextual suggestions below remain available for comparison on the image.

## Transcription doubts

Each item lists the check and its outcome. The source stays with the publisher. The full difference table records the other ambiguous strokes and separates the freeze from contextual readings. [First and second pass collation](evidence/COLLATION.tsv) · [Post-freeze differences](evidence/POST_COLLATION.tsv)

- Opening and names (row 1) - read: [Julio] quince and Carol i demas [llegaron]. Checked: image, decode, both transcriptions. The initial and the doubled consonant in lleg- remain open. Nanni mentions Hilario Carol in the same network.
- Repeated phrase and name (rows 3–4 and 11–12) - read: para el general [Alvarado]. Checked: image, decode, both transcriptions. The frozen cold output is albarado. A v-like graph has been proposed in Alvarado and van. Row 4’s [Pa] and the start of row 5 remain open.
- Hoi, todo and me (rows 1, 6–7 and 20) - read: hoi [mismo]. [Todo] lo que [usted] me dice. Checked: image, decode, both transcriptions. The signs for hoi and todo recur elsewhere. The opening of me resembles the m in mui. The earlier run’s muy [?]usto, digo, te is preserved in the evidence. The fourth sign of [mismo] remains unclear.
- Masorqueros and Varcena (rows 7–9) - read: masorqueros and [Varcena]. Checked: image, decode, both transcriptions. A José Frías letter attests masorqueros in 1862. Nanni’s citation of Taboada’s letter to José Bárcena supports a possible modern name. Graca, the name in row 8, is unresolved. [Spelling parallel](https://sedici.unlp.edu.ar/bitstream/handle/10915/147137/Tomo_II.%20Tomo%20II.pdf?isAllowed=y&sequence=1#page=170) · [Nanni p. 99 n. 12](https://portalderevistas.unsa.edu.ar/index.php/Andes/article/download/4606/5044#page=12)
- Córdoba and the supply terms (rows 9–13) - read: [traer] las [cámaras] a Córdoba and [polvora] de [cañón] … [piezas] … [fortines]. Checked: image, decode, both glyph inventories. The combined reading follows the cold reader’s contextual candidates for the noun and supply terms. The proposed compound and overwritten glyphs remain open.
- Urquiza (row 14) - read: [Urqui—a]. Checked: image, decode, both transcriptions, Nanni’s print. Four leading signs give urqu. Preserve the joined stroke and horizontal break as unresolved. Nanni’s published example suggests the identification Urquiza.
- Lower proper names (rows 15–17) - read: [Fragueiro], [Usandivaras], [Craves]. Checked: image, decode, cold transcription. The first stroke of the first name, the overwrite in the second and the consonants in the last are open. Fragueiro and Usandivaras are attested in the period. [Historical Senate roster](https://archivos.juridicas.unam.mx/www/bjv/libros/9/4486/6.pdf#page=26)
- Raised ink and short strokes (rows 18–21) - read: [describir] and [adquiciciones], with the verb after Aquí open. Checked: image, decode, both transcriptions, lower-line replay. A raised group may be a correction. Short inner strokes in the acquisitions word need a clearer source. The English translates the probable sense.

## Earlier readings and failed transfers

Nanni p. 93 n. 4 names Manuel García Soriano as the prior recoverer of five alphanumeric keys. The 1954 article is *Las cartas cifradas del archivo del General Rojo*, *Humanitas*, año II, no. 4, pp. 257–290. The 1954 text was not accessible among the consulted sources. A catalogue record lists the issue, and no source inspected fixes this particular face’s key number or earlier plaintext. [Nanni p. 93](https://portalderevistas.unsa.edu.ar/index.php/Andes/article/download/4606/5044#page=6) · [Bibliography with pagination](https://www.argentina.gob.ar/sites/default/files/archivosprivadostomoii4.pdf#page=174) · [Library holding](https://centrodeestudiosmontaneses.com/wp-content/uploads/DOC_CEM/ARCHIVO/HEMEROTECA-CEM-CULTURA_deposito_20150520.pdf#page=124)

Nanni prints `79I743C` as *Urquiza* on pp. 105 and 107. The frozen 20-value table gives literal `ur[?]uys[?]`, `urquys[?]` with lower-case i and c, and `uriuys[?]` when I is read as the digit 1. The lower-case i test agrees through `urqu`, and the remaining values disagree or stay open. The folio for the printed group is unidentified. Three nearby letters have useful references, vol. II ff. 126–127 (30 June 1854), vol. II f. 198 (24 July 1854), and vol. IV f. 48 (7 March 1856). Reverse-enciphered predictions for the latter two are saved. Their actual cipher signs remain unavailable, and Key D is unverified for f. 152. [Nanni pp. 105–107](https://portalderevistas.unsa.edu.ar/index.php/Andes/article/download/4606/5044#page=18) · [Failed and untested comparisons](evidence/PRINTED_COMPARISON.tsv)

## Remaining gaps

- Several short signs, joins and names on the visible face - blocker: workable. The 39 new cold mismatches and 34 editorial holes are marked in Spanish and English.
- Unphotographed context, possible adjacent leaves and sibling ciphertext - blocker: needs-physical-access. The public article supplies one face. The caption date and internal weekday remain unresolved.
- García Soriano’s exact-leaf coverage and the key’s identification - blocker: workable. Compare the 1954 article and a dated sibling ciphertext before assigning a historical priority or key letter.

## Escalation

- [n/a] siblings — No sibling ciphertext is available online: the visible source is one printed figure. The sibling shelfmarks and dates are recorded for a scan comparison.
- [x] clear-pages — Checked the article and photographed face for attached clear text or a matching edition.
- [n/a] known-keys — The five historical tables are cited in print, but García Soriano’s 1954 tables (*Humanitas* 4, pp. 257-290) were not obtained, so no known key could be tried. Tested the group Nanni actually prints.
- [x] print — Checked Nanni, the national archive’s bibliography, the *Humanitas* holdings and the printed Paz comparison.
- [x] key-rebuild — Two local maps and reviewed lower windows are preserved. The result remains partial.
- [x] retry — Rechecked recurrent disputed sequences and retained the unresolved readings.

## Replay

Run `python3 -IB replay.py` and `python3 -IB verify_positions.py` from this folder. The first reproduces the strict edition, checks the coordinator’s alignment and reruns the earlier context trials. The second independently consumes each frozen cipher baseline against the positional table and verifies every Spanish bracket and numbered English gap. The upstream adapter likewise covers all 196 positions.

## Review of the 39 disputed words

A further [image collation](evidence/GLYPH_LEDGER.tsv) records 40 disputed signs in 39 words. It supports the edited letters in 22 words. The other 17 include seven instances where the sign does not reliably distinguish b from v. Two signs conflict with the proposed reading, one in *hecho* and one in *cuantas*. All 39 remain bracketed so the 123-word count can be checked directly against the unchanged key.
