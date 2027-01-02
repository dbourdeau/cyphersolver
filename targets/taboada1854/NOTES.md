# Taboada to Rojo, folio 152

Status: read. **171 of 196 word positions (0.872) with the key of 1 January 2027; 123 (0.627) before.** This is the one photographed face of the letter. Whether García Soriano read it in 1954 is not known. Independent AI check; no person has compared the reading with the photograph.

## Second key and two new blind copies (1 January 2027)

Andrew Beling with AI agents. The earlier strict count, kept in `evidence/strict_2026-12-12/`, used the cold reader's key of 17 values, in which several shapes shared one label.

- **What the image shows at three times its size.** The "5" of both earlier copies is two signs: one with a separate flag (m: *me, mui, mas, masorqueros*) and one without (t: *carta, cierto, entra*). Three more shapes had no value of their own: a slanted oval with a tick is ll (*llegaron, ellos, caballos*), a closed loop like a 6 is ñ (*cañón, año*), a plain tall stroke is f (*fortines, Fragueiro*). The tail with a wide flourish is h, the simple one r. All other values are those of the frozen keys; b and v are one sign.
- **Order of work.** The key and the counting rule were written and hashed first (`second_key/FREEZE.md`, local hashes only). Then two copyists, each alone, copied the 21 rows by shape from strips of the photograph, with examples of the known shapes and no value, language or reading. Each set the same three new shapes apart under labels of its own.
- **Count.**

| | Words of 196 | Share |
|---|---|---|
| Key of 12 December | 123 | 0.627 |
| New key, without the three new values ll, ñ and f | 163 | 0.832 |
| **New key, both copies** | **171** | **0.872** |
| The same, words with no sign that a copyist marked as doubtful | 154 | 0.786 |
| With 11 words that have b where Spanish writes v (*Albarado, ban, barios, polbora, bolberé*) | 182 | 0.929 |

  The frozen rule counted the 11 words with b for v as read, which gives 182; they stay outside the count here, as they did on 12 December; the v is in brackets in the reading.
- **Independent AI check.** A third copyist, with no example shapes and no knowledge of the key, set the same new signs apart. Of the 59 words that the new key adds (48 counted, 11 with b for v) its copy supports 58 and allows one (*carta*) ([copy](second_key/copy_3_check.txt), with labels of its own). In that copy alone 155 words have no doubtful sign.
- **Control.** With the values of the new and split signs shuffled among themselves, 104 words on average of 200 trials and 161 at best (trials that exchange only the rare signs), against 182. These figures include the words with b for v.
- **Limit.** The word list is the earlier contextual edition, so the count shows that the signs spell those words, not that a reader without them would have found each one. The three new values were set by someone who had read that edition; each is fixed by two words or more.
- **Words called probable.** The [sign ledger of 12 December](evidence/GLYPH_LEDGER.tsv) marks one sign as probable in three words that are now counted (*indicada, todos, respecto*), as settled only by context in two (*despues, ella*) and as ambiguous in one (*carta*, row 5). The ledger is kept as it was written. The three copyists of 1 January give the same sign in the first five without a doubt mark. *Carta* in row 5 stays doubtful: see below. Without it 170 words remain (0.867), without all six 165 (0.842).
- **Wordings changed, declared before the copies:** *ella* for *esa* (row 6), *Graña* for *Graca* (row 8), *Chaves* for *Craves* (row 17). These names were not looked up.
- **Open (14):** Julio (the signs give *gulio*), quince (*qunce*), hecho (the third sign is h or b), the first word of row 5 (*mare*), conceptos, cuantas and caballos (one copy only), entrado (a stroke before the dash), herramientas (*heramientas*), describir (*descrir*, with a correction between the lines), Pa—, piezas (overwritten), Urqui—a, and the word after *Aquí* (*ruaen*).

`python3 replay.py` decodes both copies, rewrites `positional.tsv` and prints the counts and the control. The sections below describe the state of 12 December.


Archivo Histórico de Tucumán, Colección Anselmo Rojo, vol. II, f. 152. The photograph shows a manuscript **152** and stamp **000153**. Facundo Nanni identifies Manuel Taboada as sender, Anselmo Rojo as recipient, and dates the letter 18 July 1854. The date in the profile follows his caption. The body has *hoi lunes*. In July 1854, Saturday was the 15th, Monday the 17th and Tuesday the 18th. The uncertain first group before *quince* may read *Julio*. The captioned date, the weekday phrase and the opening require separate treatment pending the rest of the letter. [Photograph and caption](https://portalderevistas.unsa.edu.ar/index.php/Andes/article/download/4606/5044#page=11)

## Reading and tests

[Spanish](reading.txt) · [English](translation.md) · [Sign table of 1 January 2027](key.tsv) · [Sources](sources.tsv)

The first reader’s 11-value mapping came from *para el general*, *encargos* and *carta* on rows 3 and 4. Its remaining rows gave 10 distinct matches in 51 windows. A second run excluded every occurrence of the five exact source groups used for the cribs and kept 47 windows. It recovered seven distinct words in the fixed regional vocabulary, against four at best in 9,999 shuffled assignments. The vocabulary consists of normalized strings of four or more letters occurring at least three times in OCR of Gregorio F. Rodríguez’s 1921 regional prose. The trial checks a partial key on other groups from the same page. The two local freezes and the written plan document the order of work. [Test plan](frozen/first/TEST_PLAN.md) · [Original run](evidence/V1_SCORE.txt) · [All crib tokens excluded](evidence/V1_OUTSIDE_CRIB.txt)

The two image readings were made by separate Sol high sessions on 12 December 2026 under Andrew Beling’s direction. The second reader saved the 21 rows and its own 17-value map before opening the first reader’s work. The two inventories differ on short and joined strokes. The strict edition uses only the original cold map for all 196 positions. The reviewed 20-value table and the first reader’s tests remain available as records of earlier work. [Frozen evidence](frozen/README.md) · [Cold key](frozen/cold/INDEPENDENT_KEY.tsv) · [Reviewed first-pass output](evidence/V2_REPLAY.txt)

The strict reading has **123 exact frozen-key matches out of 196 word positions (62.8%)**. All 34 original editorial holes remain marked and a further 39 mismatches are now bracketed. The Spanish wording, punctuation, spacing and 21 line breaks follow the earlier contextual reading, with only brackets added. The English omits the conjectured values at those 73 positions and gives each gap its replay number. Case and accents are folded in the comparison. Letter differences such as b/v or i/y remain visible. The word boundaries are editorial and their within-line changes on seven rows and five line joins are checked against the frozen glyph stream. [Positional replay of 12 December](evidence/strict_2026-12-12/positional.tsv) · [Earlier Spanish reading](evidence/editorial-es.txt) · [Earlier English reading](evidence/editorial-en.md)

The spans on rows 3 and 11 read *para el general* and *al general* exactly. The cold output gives `albarado` twice, so both proposed instances of *Alvarado* are bracketed. *Hoi lunes*, *me dice*, *los masorqueros que*, *sean incluso el senador*, and *escribir a Buenos Aires* replay exactly. Both proposed instances of *todo* are bracketed because the frozen output is `modo`. The contextual suggestions below remain available for comparison on the image.

## Transcription doubts

Each item lists the check and its outcome. The source stays with the publisher. The full difference table records the other ambiguous strokes and separates the freeze from contextual readings. [First and second pass collation](evidence/COLLATION.tsv) · [Post-freeze differences](evidence/POST_COLLATION.tsv)

The first six items are the signs that the key of 1 January 2027 separates. They were compared three times that day: by the AI agent who wrote the key, on the photograph at three times its size and knowing the earlier reading; by two copyists with example shapes but no values; and by a third copyist with neither. On 2 January another look at seven to eight times the size, by an AI agent who knew the reading, covered the words named in these six items, except *mas, ellos, caballos, Graña, cañón* and *año*. The items after them date from 12 December and were brought up to date on 2 January.

- m against t, general rule - read: m with a separate flag at the upper right (*me, mui, mas, masorqueros, mismo*), t without it (*carta* in row 4, *cierto, todos, respecto, fortines*); checked: image, decode, transcription; all three copyists keep the two apart in these words.
- Fourth sign of *carta*, row 5 (word 40) - read: t; checked: image, decode, transcription; the sign is kinked like an m and has no flag like a t. One copyist has t, one t with m as second shape, the third m before t. Only t makes a word, and *carta* stands in row 4 with a clear t. It is counted, and it is the weakest of the 171.
- Second sign of *otros*, row 16 (word 149) - read: t; checked: image, decode, transcription; the 8 before it was written over something and has a stray flag. Two copyists have t, one t with m as second shape. Counted.
- Slanted oval with a tick - read: ll, in *llegaron, ellos, ella*; checked: image, decode, transcription; all three copyists give it a label of its own. In *caballos* the sign is heavy and the copyists differ, so that word is not counted.
- Closed loop like a 6 - read: ñ, in *Graña, cañón, año*; checked: image, decode, transcription; all three copyists set it apart from b, the tall stem with a cross stroke, in these three words.
- Plain tall stroke without cross stroke - read: f, in *fortines, Fragueiro*; checked: image, decode, transcription; all three copyists set it apart from b and h. It occurs only in these two words.
- Opening and names (row 1) - read: [Julio] [quince] and Carol i demas llegaron. Checked: image, decode, both transcriptions. The signs of 1 January give *gulio* and *qunce*. Nanni mentions Hilario Carol in the same network.
- Repeated phrase and name (rows 3–4 and 11–12) - read: para el general Al[v]arado. Checked: image, decode, both transcriptions. The frozen cold output is albarado. A v-like graph has been proposed in Alvarado and van. Row 4’s [Pa] and the start of row 5 remain open.
- Hoi, todo and me (rows 1, 6–7 and 20) - read: hoi mismo. Todo lo que usted me dice. Checked: image, decode, both transcriptions. The signs for hoi and todo recur elsewhere. The opening of me resembles the m in mui. The earlier run’s muy [?]usto, digo, te is preserved in the evidence. The fourth sign of mismo is the flagged m, in all three copies of 1 January.
- Masorqueros and Varcena (rows 7–9) - read: masorqueros and [Varcena]. Checked: image, decode, both transcriptions. A José Frías letter attests masorqueros in 1862. Nanni’s citation of Taboada’s letter to José Bárcena supports a possible modern name. The name in row 8, Graca in December, is Graña by the signs; the person was not looked up. [Spelling parallel](https://sedici.unlp.edu.ar/bitstream/handle/10915/147137/Tomo_II.%20Tomo%20II.pdf?isAllowed=y&sequence=1#page=170) · [Nanni p. 99 n. 12](https://portalderevistas.unsa.edu.ar/index.php/Andes/article/download/4606/5044#page=12)
- Córdoba and the supply terms (rows 9–13) - read: traer las cámaras a Córdoba and pol[v]ora de cañón … [piezas] … fortines. Checked: image, decode, both glyph inventories, the three copies of 1 January. In December these words followed the cold reader’s contextual candidates; the key of 1 January spells them, except piezas, which is overwritten and not counted.
- Urquiza (row 14) - read: [Urqui—a]. Checked: image, decode, both transcriptions, Nanni’s print. Four leading signs give urqu. Preserve the joined stroke and horizontal break as unresolved. Nanni’s published example suggests the identification Urquiza.
- Lower proper names (rows 15–17) - read: Fragueiro, Usandi[v]aras, Cha[v]es. Checked: image, decode, cold transcription, the three copies of 1 January. The signs give fragueiro, usandibaras and chabes; only the first is counted. The second has three heavy, retouched signs. Fragueiro and Usandivaras are attested in the period. [Historical Senate roster](https://archivos.juridicas.unam.mx/www/bjv/libros/9/4486/6.pdf#page=26)
- Raised ink and short strokes (rows 18–21) - read: [describir] and adquiciciones, with the word after Aquí open. Checked: image, decode, both transcriptions, lower-line replay, the three copies of 1 January. In describir a raised group may be a correction; it is not counted. All three copies give every sign of adquiciciones (the writer’s spelling of adquisiciones) without a doubt mark.

## Earlier readings and failed transfers

Nanni p. 93 n. 4 names Manuel García Soriano as the prior recoverer of five alphanumeric keys. The 1954 article is *Las cartas cifradas del archivo del General Rojo*, *Humanitas*, año II, no. 4, pp. 257–290. The 1954 text was not accessible among the consulted sources. A catalogue record lists the issue, and no source inspected fixes this particular face’s key number or earlier plaintext. [Nanni p. 93](https://portalderevistas.unsa.edu.ar/index.php/Andes/article/download/4606/5044#page=6) · [Bibliography with pagination](https://www.argentina.gob.ar/sites/default/files/archivosprivadostomoii4.pdf#page=174) · [Library holding](https://centrodeestudiosmontaneses.com/wp-content/uploads/DOC_CEM/ARCHIVO/HEMEROTECA-CEM-CULTURA_deposito_20150520.pdf#page=124)

Nanni prints `79I743C` as *Urquiza* on pp. 105 and 107. The frozen 20-value table gives literal `ur[?]uys[?]`, `urquys[?]` with lower-case i and c, and `uriuys[?]` when I is read as the digit 1. The lower-case i test agrees through `urqu`, and the remaining values disagree or stay open. The folio for the printed group is unidentified. Three nearby letters have useful references, vol. II ff. 126–127 (30 June 1854), vol. II f. 198 (24 July 1854), and vol. IV f. 48 (7 March 1856). Reverse-enciphered predictions for the latter two are saved. Their actual cipher signs remain unavailable, and Key D is unverified for f. 152. [Nanni pp. 105–107](https://portalderevistas.unsa.edu.ar/index.php/Andes/article/download/4606/5044#page=18) · [Failed and untested comparisons](evidence/PRINTED_COMPARISON.tsv)

## Remaining gaps

- Fourteen word positions, listed above - blocker: illegible; at the size of the printed photograph for six of them (hecho, conceptos, cuantas, caballos, piezas, entrado); the others are what the writer wrote or abbreviated.
- Unphotographed context, possible adjacent leaves and sibling ciphertext - blocker: needs-physical-access. The public article supplies one face. The caption date and internal weekday remain unresolved.
- García Soriano's exact-leaf coverage and the key's identification - blocker: needs-physical-access. The 1954 article (*Humanitas* 4, pp. 257-290) was not found online.

## Escalation

- [n/a] siblings — No sibling ciphertext is available online: the visible source is one printed figure. The sibling shelfmarks and dates are recorded for a scan comparison.
- [x] clear-pages — Checked the article and photographed face for attached clear text or a matching edition.
- [n/a] known-keys — The five historical tables are cited in print, but García Soriano’s 1954 tables (*Humanitas* 4, pp. 257-290) were not obtained, so no known key could be tried. Tested the group Nanni actually prints.
- [x] print — Checked Nanni, the national archive’s bibliography, the *Humanitas* holdings and the printed Paz comparison.
- [x] key-rebuild — Two local maps and reviewed lower windows are preserved. On 1 January 2027 the look-alike signs were separated and three values added (see above).
- [x] retry — Rechecked recurrent disputed sequences and retained the unresolved readings.

## Replay

`python3 docs/_replay.py taboada1854` compares the signs of the two new copies with the reading: 171 of 196 words exact, 11 with a marked v, 14 unread. The rest of this section describes the scripts of 12 December; they and the files they check are now in `evidence/strict_2026-12-12/`. The first reproduced the strict edition, checked the coordinator’s alignment and reran the earlier context trials. The second independently consumed each frozen cipher baseline against the positional table and verified every Spanish bracket and numbered English gap. 

## Review of the 39 disputed words

A further [image collation](evidence/GLYPH_LEDGER.tsv) records 40 disputed signs in 39 words. It supports the edited letters in 22 words. The other 17 include seven instances where the sign does not reliably distinguish b from v. Two signs conflict with the proposed reading, one in *hecho* and one in *cuantas*. All 39 remain bracketed so the 123-word count can be checked directly against the unchanged key.
