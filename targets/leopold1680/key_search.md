# Which key could Leopold have used on 14 April 1680?

The Spanish general cipher Cg.52 cannot account for the numbers on the page under its published rules. A partial imperial key also gives two unlikely stretches of Spanish. Three keys in a Vienna collection associated with Leopold match the numerical format in the catalogue transcription. Their assignments have yet to be checked against the letter. All 250 groups remain unread.

## Two tests on the existing transcription

**The Spanish general cipher.** Devos's Cg.52, dated 1675–89, has two tables, one starting at 200 and one at 100. Superscript letters distinguish the tables and can change a word's grammatical form. Of 250 numerical groups in RES/261/58, 162 fall below both tables, including 160 whose digits the transcriber read without a question mark. A different contemporary general cipher, Cg.51, gives 154 for the king of France. Although 154 occurs at L3:11, there is no confirmation from its neighbours. The certain 202 and four occurrences of 224 exceed the *reported syllable and nomenclature ranges* of Cg.51. The source gives no complete numeral inventory for its alphabet. [Tomokiyo's account of Devos's Cg.51 and Cg.52](https://cryptiana.web.fc2.com/code/spanish4.htm)

**The 1664 Grana key.** The right half of Tomokiyo's comparison figure, after Leopold Auer, p. 162, prints numerical equivalents for nine letters and four five-syllable series. The left half is a different, sixteenth-century Spanish key. Taking only the printed Grana assignments yields values for 65 of 250 groups (17 distinct numbers, all certain). The recurrent pair 62 39 gives *le co* six times. The table below gives every uninterrupted run of three or more covered groups, joining words across boundaries in the comparison texts. [Comparison figure](https://cryptiana.web.fc2.com/code/habsburg1.png) · [Tomokiyo's explanation](https://cryptiana.web.fc2.com/code/habsburg.htm#3i)

| First group | Cipher groups | Literal Grana output | Ten 1677–78 Balbases letter margins | Cervantes, *Don Quijote* |
|---|---|---|---:|---:|
| L2:4 | 36 62 39 | CA LE CO | 0 | 1 |
| L13:5 | 13 14 36 | F G CA | 0 | 0 |
| L17:6 | 16 13 36 66 | I F CA MA | 0 | 0 |

Even *caleco* is possible across Spanish word boundaries, in Cervantes's “muñeca le cortaban”. *Leco* alone occurs 222 times in Cervantes. The other two runs count against straightforward reuse of these assignments for ordinary Spanish prose. Abbreviations, names, a function for the manuscript strokes, a different language or rearranged assignments remain possible. The published figure shows only part of the 1664 key. Tomokiyo distinguishes the 1668 Grana/Pötting key. The editors of the Pötting letters, Pribram and Landwehr, report lost private and proper-name keys and three chancery ciphers that they had to reconstruct. Their account does not identify the key of this 1680 letter. [Editors' preface, VI–VII](https://archive.org/details/privatbriefekai01pribgoog/page/n13/mode/2up)

Run `python targets/leopold1680/check_candidates.py` from the repository root. The comparison texts are the contemporary margin sections of Balbases R985–991 and R993–995, 10,362 letters after removing bracketed editorial material. Letters do not join across documents. To repeat the larger comparison, add `--quijote /path/to/pg2000.txt`. The script strips the Gutenberg header and licence and folds accents, punctuation, whitespace and case. The file used had SHA-256 `8a3738c61aa507f2319fad526a886c2de74c17c7ba1d64726c53d3591fa62321`, 1,651,320 normalized letters. An independent reader reproduced the runs and corpus counts. [Balbases transcripts](../balbases1677/read/) · [Gutenberg edition](https://www.gutenberg.org/cache/epub/2000/pg2000.txt)

## Three specific key sheets in Vienna

Benedek Láng identifies a separate fascicle of Leopold I's ciphers in HHStA, Staatskanzlei Interiora, Chiffrenschlüssel, Kt. 16, fasc. 23, ff. 1–29. DECODE records R1665–R1688 describe sheets in fasc. 23 iii. Comparing the public metadata on all 24 records, three have all three characteristics: record-level “Symbol Sets: Numerical”, key-level “symbol set: Digits” and variable code length. These are search criteria: a mixed-symbol key could also produce an all-numerical passage. The records do not name Charles II. [Láng, HistoCrypt 2020, p. 90](https://ep.liu.se/ecp/171/012/ecp2020_171_012.pdf#page=4) · [Austrian State Archives, Kt. 16](https://www.archivinformationssystem.at/detail.aspx?ID=1521664)

| Folio | Record | What the public key metadata describes |
|---|---|---|
| 10 | [R1673](https://de-crypt.org/decrypt-web/RecordsView/1673) | Numerals for syllables and a nomenclature with persons, places and words. |
| 28 | [R1687](https://de-crypt.org/decrypt-web/RecordsView/1687) | Homophonic substitution with syllables and nulls, variable-length digits. |
| 29 | [R1688](https://de-crypt.org/decrypt-web/RecordsView/1688) | Another such sheet. The record lists a transcription, making it a direct comparison to try. |

R1668 and R1672 also have digits in both catalogue fields, but their code length is marked fixed. R1667 and R1686 have variable length and key-level digits, but their record-level symbol field includes graphic signs. The full scans and R1688's transcription require a DECODE login. These records were screened by metadata, with no individual value assigned from them. To test a sheet, copy its treatment of the common groups 39, 50, 62 and 123, and of 224, before consulting the proposed subject matter. Apply its own instructions to the full transcription. Check a continuous passage and all six instances of 62 39.

## Where to look for a deciphered copy

* Madrid. Silvia Mitchell identifies a copy of **Charles II to Leopold, 30 July 1677** in AHN, Estado, leg. 2799 (p. 250 n. 11). She also cites the Council of State deliberations of **3 and 13 April 1679**, AHN, Estado, leg. 2796, for an occasion when the Spanish ambassador in Vienna received ciphered copies of the royal correspondence (p. 261 n. 44). Both monarchs sent copies to Queen Mariana during that exchange. Mitchell names Estado 2661 and 2729 as bundles containing family originals (p. 251 n. 13). These are documented routes by which a second witness could survive. The 8 February letter acknowledged by Leopold and a clear copy of the 14 April reply have yet to be identified. [Mitchell, *Cartas domésticas, cartas familiares*](https://www.silviamitchell.com/other-publications)
* Vienna. A letter from **Charles II to Leopold, 23 December 1680**, is catalogued as French, ff. 8–9, HausA Familienkorrespondenz A 11-2-9. The item record says no reproduction is held. Two other files cover the relevant months in both directions between the emperor and the marqués de Grana. Spanien Diplomatische Korrespondenz 62-1 holds Leopold's originals, 7 January–17 December 1680, and 61-4 the envoy's drafts, 10 January–30 December. They could identify an enclosure or a courier independently of a proposed plaintext. The file descriptions do not identify either February's royal letter or April's reply. [Charles II's December letter](https://www.archivinformationssystem.at/detail.aspx?ID=2567526) · [Leopold to Grana](https://www.archivinformationssystem.at/detail.aspx?ID=2494239) · [Grana to Leopold](https://www.archivinformationssystem.at/detail.aspx?ID=2494234)

## The published instructions for the neighboring Vienna sheet R1686

Láng and colleagues reproduce a fragment of **R1686**, fasc. 23 iii,
f. 27, and transcribe its instructions. A line above a number marks
a reversed syllable, with 300 and 295 given as examples. A line
below makes the marked occurrence a null, with 30 and 242 given
as examples. This makes R1686 a priority for examining the
annotations, even though its overall record describes a mix of
graphic and numerical signs. The examples show how one number
could have different functions in different occurrences.
[Published instructions and figure 5, pp. 422–423](https://uu.diva-portal.org/smash/get/diva2%3A1997149/FULLTEXT01.pdf#page=8)
· [R1686 catalogue record](https://de-crypt.org/decrypt-web/RecordsView/1686)

In the Prague transcription **30** occurs eight times, while
**242**, **295**, and **300** are absent. Three occurrences of 30
are visible in the opening crop, at 2.8, 3.7 and 6.5. The ink
passes through the digits in those examples. The published R1686
rule specifies placement above or below, so treating every group
crossed by the Prague stroke as a null would go beyond that rule.
The instructions add a concrete comparison for the manuscript
marks. The article supplies no tested mapping for **62 39** or
**224**, and the full R1686 key is still untested.
[Prague opening crop](../../docs/leopold1680_lines.jpg)

## Direct tests of two keys from nearby diplomatic correspondence

The reconstructed **Balbases–Fuenmayor** key from 1677–78 was
already a source of comparison prose. Applying its assignments
directly to the 245 certain Prague groups gives 96 nonempty
assignments, 27 blank entries, and 122 groups absent from the key.
The two longest continuous runs found in the key are eight and
seven groups, counting blanks. At L2:9 the eight produce
`na nu go de ga ni por ga`. At L4:2 the seven give
`· · ra g vo quando ·`, where the dots preserve blank key
entries. The key gives **62** as *ni* and has no entry for
**39**, so it leaves the repeated pair unresolved.
[Balbases reconstruction](../balbases1677/NOTES.md)

A recovered key for **Wesselényi's Latin draft to Leopold**
provides a check from another correspondent. Its reversed
alphabet occupies 1–24, covering only 22 certain groups in
the Prague letter. The vowel alternatives recovered from the
draft, 25, 26, 28 and 29, are all absent from the Prague
transcription. The draft has ambiguous higher groups 60 and
64, so this comparison addresses reuse of the known table
and does not bound an unknown nomenclature. Neither direct
application produced a proposed plaintext. The five
uncertain Prague groups are excluded from the counts and
break the Balbases runs. Reproduce with
`python targets/leopold1680/check_candidates.py`.
[Wesselényi case and key](https://cyphersolver.com/wesselenyi1664.html)

## French reports around the February letter

The French diplomatic archive lists Pierre de Villars's 1680
supplementary correspondence under **37CP/65**. A published
citation also places a letter by Villars dated 25 January 1680
in **CP Espagne 64, f. 244**. On the other end of the exchange,
**11CP/49** covers French political correspondence with Austria
from January through November 1680. These locators give
independent reporting from both courts to check for notices of
the exchange. They do not identify Charles II's letter of
8 February or Leopold's reply in either collection.
[Villars supplement, 37CP/65](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/9hq5sn7c1pvm)
· [Citation to CP Espagne 64, f. 244](https://www.academia.edu/26117781/Les_n%C3%A9gociants_fran%C3%A7ais_de_Cadix_un_groupe_de_pression_en_voie_de_structuration_1659_1718_)
· [Austria correspondence, 11CP/49](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/sc1qjdgk628t)

The Madrid *Gazeta* of 13 February reports the royal wedding
celebrations, including a bullfight on Wednesday, **7 February**.
A separately catalogued contemporary pamphlet gives the same
date. The printed letter of the Marquise de Villars headed
9 February describes a bullfight with six participants and
places it the preceding day. The date mismatch makes the
printed private letter a poor basis for placing the event on
8 February. The celebrations provide context for the exchange.
The exact subject of Charles's dispatch remains unknown, so
no specific cipher group is assigned from these accounts.
[Gazeta, Madrid report](https://www.boe.es/gazeta/dias/1680/02/13/pdfs/GOM-1680-7.pdf#page=11)
· [Contemporary pamphlet catalogue](https://www.uco.es/phebo/es/registro/descripci%C3%B3n-de-los-toros-que-se-corrieron-en-la-plaza-de-madrid-7-de-febrero-de-1680-en-apl)
· [Villars, printed letters](https://www.gutenberg.org/cache/epub/29476/pg29476-images.html)

## Grana's journey and the timing of the Madrid press

A Prague report dated **26 January 1680** appeared in Madrid's
*Gazeta* on **12 March**, 46 days after its dateline. It says
Grana had returned from his Silesian commission and was expected
to leave for Madrid soon. The interval measures the date of the
report to its publication and gives no delivery date for a
royal courier. The BOE's historical series ends on 2 April,
before Leopold wrote on 14 April. A later bibliographical account
transcribes the 8 April suspension note in the BNE's copy. The
absence of coverage of the reply in this run is therefore
uninformative.
[Prague report, ending on PDF p. 4](https://www.boe.es/gazeta/dias/1680/03/12/pdfs/GOM-1680-11.pdf#page=4)
· [BOE publication dates](https://www.boe.es/diario_gazeta/denominaciones.php)
· [Account of the suspension](https://www.boe.es/gazeta/dias/1902/07/08/pdfs/GMD-1902-189.pdf#page=11)

The Marquise de Villars reports in her **26 May** letter that
Grana and his wife had arrived. The Gutenberg edition places
this notice in letter XIV, under 26 May, after the separate
1 May letter. The literature dates the arrival to May and
cites a **24 May 1680** letter from the duke of Medinaceli
to Leopold about the embassy, at **HHStA, Spanien Varia
36-3-12**, and **Carlo Ridolfi to Cosimo III, 23 May 1680**,
at **ASF, Mediceo del Principato, filza 5065**. These are
specific witnesses to the embassy's reception and possible
places to check for mention of earlier dispatches. Grana's
movement between the courts supplies a possible route for
an April dispatch. None of the reports identifies this
cipher folio as a document he carried.
[Villars, letters XIII–XIV](https://www.gutenberg.org/cache/epub/29476/pg29476-images.html)
· [Medinaceli and Ridolfi locators, nn. 31–32](https://www.rivistamodo.it/wp-content/uploads/2023/10/rivista-MoDo-2023.pdf#page=165)

## Locating the Tuscan and Genoese reports in their series

The Florence inventory confirms that **Mediceo del Principato,
filza 5065** covers **11 November 1677 to 23 December 1681**.
It describes this correspondence to Cosimo under the papers
kept by secretary Apollonio Bassetti, with draft replies. The
archival description and citations to Ridolfi letters to both
Cosimo and secretary Juan Amoni show that the search should
include both addressees. The Florence digitization project
lists color scans for selected other series and dates. I did
not locate images of Ridolfi's May report in that portal.
[Florence inventory, PDF p. 104](https://archiviodistatofirenze.cultura.gov.it/asfi/fileadmin/risorse/allegati_inventari_on_line/s17_inventario.pdf#page=104)
· [Digitization coverage](https://archiviodistatofirenze.cultura.gov.it/archividigitali/complesso-archivistico/?id=15)

A separate Genoese witness covers the whole interval. Vitale's
inventory gives Gian Benedetto Pichenotti's Madrid dispatches
from **3 January to 19 December 1680** at **Archivio di Stato di
Genova, Lettere Ministri Spagna, 50-2459**. Sánchez García de la
Cruz cites the **23 February 1680** dispatch in that volume.
For the French side, Lobato locates a Villars dispatch from
Madrid dated **4 April 1680** in **CP Espagne 64, ff. 331v–333**.
These references narrow the search to contemporary reporting
on both sides of the cipher's date. They do not identify a
copy of the royal letter or establish its carrier.
[Vitale, printed p. 181, Pichenotti entry](https://archiviodistatogenova.cultura.gov.it/fileadmin/risorse/pdf/diplomatici_e_consoli.pdf#page=194)
· [Pichenotti citation, n. 43](https://revistas.usal.es/dos/index.php/1576-7914/es/article/download/31401/29292/117327#page=17)
· [Villars citation, Lobato, n. 19](https://dokumen.pub/teatro-y-poder-en-la-epoca-de-carlos-ii-fiestas-en-torno-a-reyes-y-virreyes-9783964560223.html)

## Other letters from Leopold to Charles II

Three dated letters give comparisons with the same sender and
recipient. The one closest to the Prague letter has a published
excerpt in Latin. The two later locators still need manuscript
collation for their original language, opening and handwriting.

| Date and place | Locator | Subject and evidence |
| --- | --- | --- |
| 8 April 1679, Vienna | ÖStA, FHKA, SUS RA 287.16, f. 1010r | Leopold acknowledges congratulations on the birth of his son and praises the Spanish envoy José de Cardona. The thesis prints a Latin excerpt and cites the leaf in note 23. |
| 31 May 1683, Laxenburg | AGS, Estado, leg. 3925 | Leopold asks Charles to facilitate the collection of ecclesiastical revenues in the Italian dominions. The study provides the date and summarizes the request, without transcribing the opening. |
| 25 July 1686, Vienna | AHN, Sección Nobleza, Osuna, 3, no. 39, as cited by González Cuerva | Leopold writes about the death of the duke of Béjar. PARES separately indexes a letter on that subject from Leopold to Charles II. |

[1679 excerpt and note 23](https://webges.uv.es/public/uvEntreuWeb/tesis/tesis-1957247-BBA6CSG8JU3S76OC.pdf#page=600)
· [1683 locator, note 34](https://www.rivistamodo.it/wp-content/uploads/2023/10/rivista-MoDo-2023.pdf#page=138)
· [1686 locator, note 68](https://www.academia.edu/12166743/La_%C3%BAltima_cruzada_Espa%C3%B1a_en_el_guerra_de_la_Liga_Santa_1683_1699_)
· [PARES Béjar record](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3921325)

A superficially close Spanish opening occurs in Fabro
Bremundán's 1687 print of Leopold's letter to the **marqués de
Valero**. It acknowledges receipt of a letter, and Fabro
explicitly identifies the Spanish as a translation from Latin.
That print cannot establish Leopold's own Spanish usage.
The 1679 excerpt and the translated 1686 opening supply no
attested continuation of *holgado de veer en ella*, so the
first cipher groups remain unassigned.
[Fabro Bremundán, part III, printed pp. 140–141](https://upload.wikimedia.org/wikipedia/commons/4/4f/Floro_historico_de_la_guerra_sagrada_contra_turcos._Tercera_parte%2C_que_contiene_los_sucesos_del_a%C3%B1o_MDCLXXXVI_%28IA_A1112078%29.pdf)

## Carpio's 1677 key assigns different values to crossed numbers

A closely dated Spanish diplomatic cipher supplies a specific
parallel for the alternating appearance of **36** in Prague.
The Carpio–Fuenmayor reconstruction distinguishes plain **36**
(*na*) from crossed **36** (*es*), and plain **39** (*no*)
from crossed **39** (*us*). Other pairs include **30** (*z*
or *al*), **44** (*po* or *un*), and **50** (*ru* or *que*).
This is a documented case where a cipher can use the same
numeral in two tables distinguished by a crossing stroke.
It gives a reason to preserve both ink treatments of **36**
in the Prague transcription. It supplies no identification
of the Prague stroke's purpose.
[Carpio key and stroke convention](../carpio1677/NOTES.md#the-key)

Allowing either of Carpio's states at every position, even
where a stroke is clearly visible, gives an upper bound of
**102 of 245** certain Prague groups, covering **25 distinct
numbers**. The other 143 groups cannot be assigned by the
published Carpio table in either state. The table has no
entries for **62**, **108**, or **224**, so it supplies no
complete reading for either the recurring pair or the
opening two groups. The coverage test uses the reconstructed
table in the project and leaves open any unpublished entries.
Run `python targets/leopold1680/check_candidates.py`.

## Five additional numerical tables

I applied the numerical entries of five period keys in their
published form, leaving leading zeros intact as distinct
codes and treating the five uncertain Prague groups as breaks.
The first three tables are Spanish diplomatic comparators.
The Dörffler and Charles XI tables provide German and Latin
comparators with substantial overlap in the numeric ranges.

| Key | Prague groups with an entry out of 245 certain | Longest continuous run | Literal values of 62 39 |
| --- | ---: | ---: | --- |
| Monterrey, 1674 | 189 | 18 groups | *g yo* |
| Ronquillo, 1675 | 121 | 7 groups | *li un* |
| Constable of Castile, 1675 | 112 | 5 groups | unassigned, *du* |
| Dörffler, 1682 | 237 | 32 groups | *w z* |
| Charles XI, 1677 | 110 | 8 groups | *ch ct* |

The high Dörffler coverage is particularly useful as a
comparison. It assigns **224** to *will*, and **59 129 104**
to *s so lo*, but the longest covered run at L7:1 gives
no continuous reading. The longest Monterrey run begins
with *ai cinquenta m de b la g yo* and gives *cinquenta*
three times in eighteen groups. Those readings offer
no coherent passage. Coverage here counts key entries
including blanks or nulls. The comparison assesses direct
reuse of the recorded tables. It leaves open another
key with the same broad distribution of numbers.

Run `python targets/leopold1680/check_candidates.py` to see
the literal output and the positions of the longest runs.
[Monterrey](../monterrey1674/NOTES.md)
· [Ronquillo](../ronquillo1675/NOTES.md)
· [Constable](../condestable1675/NOTES.md)
· [Dörffler](../dorffler1682/NOTES.md)
· [Charles XI](../charles1677/NOTES.md)

### Literal context at all six occurrences of 62 39

The candidate script now prints up to two adjacent groups on
either side of each occurrence on the same line, with unassigned
numbers in brackets. The first occurrence, at L2:5, is the only one
in the published opening crop. Monterrey gives *b la g yo hazer un*
there and *artilleria b g yo do cinquenta* at L18:5. Ronquillo
gives *mi en li un [145] sa* and *[104] mi li un cu l* at those
two sites. These yield isolated recognizable fragments without a
continuous reading. For the Grana excerpt the opening gives
*[52] ca le co [145] [30]*, and each of the other five contexts
has at most one assigned neighboring group. The partial Grana
table thus offers little evidence on how to divide *le co* into
words. No value for the pair is accepted.

### Conditioning the Carpio comparison on the published strokes

The published crops have 73 positions where both the number
and stroke state are certain, including three on the clipped
line 19. The Carpio key has entries for 34 of those positions
if either state is allowed, and for 25 if the marked state
is required. Of the new line 19 positions, the crossed **39**
gives *us* and neither **103** nor **104** has an entry. Thus even if every unseen or
uncertain stroke is set favorably, the published table covers
at most **93 of 245** certain numbers. At L2:4–6, the script
prints *na [62x] us*. The crossed **36** at L5:13 instead
gives *es*. These are literal assignments from Carpio's table,
with no coherent reading of the Prague passage. The coverage
calculation assumes that Prague's visible crosses are interpreted
like Carpio's, and leaves the purpose of the Prague strokes open.
[Stroke transcription](strokes.txt)

### Numerical key entries at the visible gaps

The replay lists five uncrossed positions containing four
distinct numerals. Only **36** also appears crossed in the
published crops. All five numerical tables in the comparison
assign a value to **36**, which they apply regardless of stroke
state. Only Dörffler assigns values to all the uncrossed groups.
It gives *will w will dass e* if those five locations are listed
in order. They are separated by crossed groups and cannot be
treated as continuous plaintext. The other table that assigns
**224**, Charles XI's, gives *lu* and lacks an entry for the
uncrossed **154**. The three Spanish tables in this comparison
lack entries for both **224** and **154**. These checks provide
no reading for the uncrossed numbers and leave the stroke's
function open.

### Additional BNE catalogue entries under Carlos II

The BNE authority record **XX836090** lists the 1680 cipher
letter and three other manuscript entries attributed to
Leopold. One is dated 1680 and two are dated 1679. The indexed
titles are truncated and do not identify a date within the
year, a shelfmark, or a decipherment for these three entries.
In particular, the additional 1680 entry could describe a
different witness or a related catalogue record. An item-level
description is needed before treating it as a separate letter.

The authority listing was available in the search index. Direct
requests to the authority page and to the BNE Digital item card
returned HTTP 403 in this session. The middle of the cipher
folio still needs a source image.
[BNE authority listing for Carlos II](https://datos.bne.es/persona/XX836090.html)
· [BNE Digital item card for the cipher](https://bnedigital.bne.es/bd/es/card?id=29736cc9-91f0-4f84-b38e-93bb5f93f932)

### BNE cross-reference for RES/261/58, 14 December 2026

The [original vetting][leopold-vet] already noted `18632` on the page. The
[BNE record for RES/261/58][leopold-res] gives the fuller shelfmark `Mss/18632/45`
in field 980, subfield d. In the other direction, the [one-leaf record for
MSS/18632/45][leopold-mss] refers to `Res/261/58` in field 500 and gives Prague,
14 April 1680 in field 546.

The second record's title (field 245) describes a request for Spain's ambassador in
Venice, the Marqués de Villagarcía, to share information about Italian affairs with
the emperor's ambassador. This is a lead about the subject. The leaf itself remains
unexamined, so its relation to the cipher and the wording of the message remain open.

[leopold-vet]: ../../research/vetting_2026-11-04/vet_group2.json#L212
[leopold-res]: https://catalogo.bne.es/primaws/rest/pub/sourceRecord?docId=alma991002369859708606&recordOwner=34BNE_INST&vid=34BNE_INST:CATALOGO
[leopold-mss]: https://catalogo.bne.es/primaws/rest/pub/sourceRecord?docId=alma991035995779708606&recordOwner=34BNE_INST&vid=34BNE_INST:CATALOGO

### A printed report based on an October 1683 letter

The University of Seville holds **A 111/101(14)**, a four-page
news pamphlet printed by Juan Francisco de Blas in 1683. The
title says it draws on what the emperor wrote to the Spanish
king and dates the news reaching Madrid to 23 October, then
Seville to 30 October. The first paragraph begins with the
Polish army pursuing Ottoman troops after the siege of
Vienna. The following paragraphs report captured artillery
and prisoners. This is a third-person account. Its opening
provides no royal salutation or text to align with the 1680
cipher. The Madrid arrival date and military subject could
help identify the original dispatch in the royal correspondence.
[Seville catalogue and shelfmark](https://expobus.us.es/s/codices-miniados/item/8595)
· [Digitized Seville copy](https://archive.org/details/A11110114)

### Madrid's earlier news and the 1683 Simancas file

The 23 October date in the Seville report refers to the
arrival of the correspondence it summarizes. It is a poor
date to use for Madrid's first news of the relief of Vienna.
Ollero Lobato cites a contemporary print for the news reaching
court on **2 October 1683**, and Rodríguez Hernández cites
Madrid news sheets of **7 and 21 October** in his account of
the response to the victory.

González Cuerva cites two specific entries in **AGS, Estado
3925** for the same campaign. Item **92** is Starhemberg to
the duke of Lorraine, Vienna, 27 August. Item **118** is the
imperial ambassador Mansfeld to Charles II, Madrid,
18 September. Alongside the May letter from Leopold in
the same file, these entries establish that the file holds
both royal and diplomatic correspondence relevant to the
campaign. The citations give a file to examine for the
later dispatch or its enclosure. Neither cited item is
the October dispatch itself.
[Ollero Lobato, printed p. 235 and n. 2](https://revistas.usc.gal/index.php/quintana/article/download/1681/3147#page=1)
· [Rodríguez Hernández, Madrid news sheets](https://gredos.usal.es/bitstream/10366/121667/1/El_precio_de_la_fidelidad_dinastica_cola.pdf#page=31)
· [González Cuerva, *La última cruzada*](https://www.academia.edu/12166743/La_%C3%BAltima_cruzada_Espa%C3%B1a_en_el_guerra_de_la_Liga_Santa_1683_1699_)

## Two Madrid developments after the acknowledged letter

The clear opening of Leopold's letter acknowledges
Charles's letter of **8 February**. Two major Madrid
developments cited in accounts of 1680 postdate that
letter. The vellón pragmática was published in Madrid
on **10 February**, as recorded by the royal clerk
Luis Vázquez de Vargas. Charles's written appointment
of the duke of Medinaceli as first minister is dated
**21 February**. Modesto Lafuente dates publication
of the decree to **22 February**, the day also given
for the appointment in Legrelle's narrative. The
signed communication is cited as Archivo Ducal de
Medinaceli, Archivo Histórico, leg. 45, r. 21.
[Banco de España study, sections 3.1 and 3.4](https://www.bde.es/f/webbde/SES/Secciones/Publicaciones/PublicacionesSeriadas/EstudiosHistoriaEconomica/Fic/roja52.pdf#page=45)
· [Lafuente, *Ministerio del Duque de Medinaceli*](https://filosofia.org/his/laf/p305c08.htm)
· [Study citing the Medinaceli communication, n. 34](https://www.academia.edu/44287675/La_influencia_francesa_en_el_entorno_de_Mar%C3%ADa_Luisa_de_Orle%C3%A1ns_1679_1689_los_cocineros_de_la_reina)

The two dates rule out an announcement of either completed
act in the 8 February letter. Plans could have been
mentioned beforehand, and Leopold could have heard of
both developments separately before writing on 14 April.
The dates give a limit on proposed cribs for the opening,
with no grounds to assign any of the cipher numerals.

## The Polish envoy's business on 8 February 1680

A consultation of the Spanish Council of State dated
**8 February 1680** survives in **AGS, Estado, legajo
3937**. The council was considering the Polish envoy
Koryciński's requests for ecclesiastical revenues in
Italy and for the inheritance claimed by the Polish
crown, including the duchy of Bari. The papal nuncio
had already raised the revenue question in January.
This is business demonstrably before Charles II on
the date Leopold names. The citation identifies the
council consultation, and no link to the acknowledged
royal letter has been established. The Polish–imperial
military alliance reported by Borgomanero on 22 April
1683 is three years later.
[Council consultation, printed p. 128, nn. 15–17](https://www.rivistamodo.it/wp-content/uploads/2023/10/rivista-MoDo-2023.pdf#page=130)
· [Bari claim, printed p. 130, nn. 21–22](https://www.rivistamodo.it/wp-content/uploads/2023/10/rivista-MoDo-2023.pdf#page=132)
· [Borgomanero dispatch, printed p. 131, n. 23](https://www.rivistamodo.it/wp-content/uploads/2023/10/rivista-MoDo-2023.pdf#page=133)

Another event before 8 February was María Luisa de
Orléans's ceremonial entry into Madrid on 13 January
1680. It gives a second subject to test after the
clear *holgado de veer en ella*. These phrases are
constructed controls and do not quote Charles's letter.
[Patrimonio Nacional, biography of the queen](https://www.galeriadelascoleccionesreales.es/monarca/maria-luisa-de-orleans/dc8f56d9-492e-96da-163b-bdcfa52b2439)

A fixed letter per cipher group, with homophones
allowed, gives these minimum conflicts starting
at the first cipher group. All of the tested
positions precede the first doubtful numeral.

| Proposed opening | Minimum conflicting positions |
| --- | ---: |
| *la entrada de la reina en Madrid* | 3 |
| *la feliz entrada de la reina* | 3 |
| *la buena salud de la reina* | 4 |
| *lo que toca al rey de Polonia* | 4 |
| *lo que me dice del rey de Polonia* | 6 |
| *lo que toca a las décimas eclesiásticas* | 7 |
| *lo que toca al ducado de Bari* | 4 |
| *la pretensión del rey de Polonia* | 5 |

The direct alignments fail under the model tested.
The topics remain possible, and the check does not
cover syllables, nomenclator entries or silent groups.

Replay from this directory.

~~~python
from collections import Counter, defaultdict
from pathlib import Path
from unicodedata import normalize

groups = [g for line in Path("transcription.txt").read_text().splitlines()
          if line[:1].isdigit() for g in line.partition(":")[2].split()]
for phrase in (
    "la entrada de la reina en Madrid", "la feliz entrada de la reina",
    "la buena salud de la reina", "lo que toca al rey de Polonia",
    "lo que me dice del rey de Polonia", "lo que toca a las décimas eclesiásticas",
    "lo que toca al ducado de Bari", "la pretensión del rey de Polonia",
):
    letters = [c for c in normalize("NFD", phrase.lower()) if "a" <= c <= "z"]
    values = defaultdict(Counter)
    for group, letter in zip(groups[:len(letters)], letters, strict=True):
        values[group][letter] += 1
    print(phrase, sum(c.total() - max(c.values()) for c in values.values()))
~~~

### Searching the same phrases across the whole folio

Join lines in manuscript order and try each of the
eight phrases at every possible starting group.
The five doubtful groups are unconstrained at their
fixed positions. For each phrase compare the best
fit with 99 shuffled versions of the same ciphertext,
which preserve all group frequencies and the positions
of the doubtful groups.

| Phrase | Best conflicts | Tied starts | Shuffles with equal or better fit |
| --- | ---: | ---: | ---: |
| *la entrada de la reina en Madrid* | 0 | 2 | 61 |
| *la feliz entrada de la reina* | 0 | 10 | 91 |
| *la buena salud de la reina* | 0 | 14 | 96 |
| *lo que toca al rey de Polonia* | 0 | 9 | 85 |
| *lo que me dice del rey de Polonia* | 0 | 3 | 48 |
| *lo que toca a las décimas eclesiásticas* | 1 | 1 | 34 |
| *lo que toca al ducado de Bari* | 0 | 8 | 87 |
| *la pretensión del rey de Polonia* | 0 | 2 | 43 |

All seven zero-conflict phrases fit at line 12,
group 9. The 27-group window there has 26 certain
groups and every one is different. Any phrase of
that length or shorter can fit there under a
one-letter-per-group model with homophones. The
33-letter phrase about church revenues has a
single best start at line 3, group 1. Even its
one-conflict fit is common under shuffling. These
fits provide no grounds to prefer a phrase or
assign a cipher value.

Replay from the target directory.

~~~python
from collections import Counter
from random import Random
from unicodedata import normalize

from check_candidates import read_groups

PHRASES = (
    "la entrada de la reina en Madrid",
    "la feliz entrada de la reina",
    "la buena salud de la reina",
    "lo que toca al rey de Polonia",
    "lo que me dice del rey de Polonia",
    "lo que toca a las décimas eclesiásticas",
    "lo que toca al ducado de Bari",
    "la pretensión del rey de Polonia",
)


def best_alignments(groups, phrase):
    size = len(phrase)
    scores = []
    for start in range(len(groups) - size + 1):
        values = {}
        for group, letter in zip(groups[start:start + size], phrase, strict=True):
            if group is not None:
                values.setdefault(group, Counter())[letter] += 1
        scores.append(sum(c.total() - max(c.values()) for c in values.values()))
    best = min(scores)
    return best, [start for start, score in enumerate(scores) if score == best]


rows = read_groups()
groups = [None if doubtful else group for _, _, group, doubtful in rows]
plain = ["".join(c for c in normalize("NFD", phrase.lower()) if "a" <= c <= "z")
         for phrase in PHRASES]
observed = [best_alignments(groups, phrase) for phrase in plain]
random = Random(1599)
certain = [group for group in groups if group is not None]
equal_or_better = Counter()
for _ in range(99):
    random.shuffle(certain)
    shuffled = iter(certain)
    sample = [None if group is None else next(shuffled) for group in groups]
    for i, phrase in enumerate(plain):
        best, _ = best_alignments(sample, phrase)
        equal_or_better[i] += best <= observed[i][0]
for i, (score, starts) in enumerate(observed):
    print(PHRASES[i], score, len(starts), [rows[start][:2] for start in starts],
          equal_or_better[i])
~~~

## The Spanish ambassador's papers in Milan and Simancas

Carlos Manuel de Este, marqués de Borgomanero, was appointed
ordinary ambassador at the imperial court by Charles II.
Cremonini cites a copy of the **5 August 1679** appointment
in the **Archivio Storico Civico di Milano, Fondo Belgioioso,
cartella 2**. The same cartella preserves correspondence
from his embassy, including his **23 January 1683** letter
to Charles II. Milan's archive survey independently lists
Charles II's papers under cartelle **2 and 82**, and
Queen Mariana's under **1, 2 and 70**. Cartella 2 is
therefore a specific lead for the Spanish side of the
exchange. The survey lists both originals and copies in
the fund, without identifying a letter of 8 February or
14 April 1680.
[Cremonini, pp. 199–200, nn. 66 and 69](https://docecalles.com/wp-content/uploads/2020/06/baja-web-visperas-sucesion.pdf#page=200)
· [Milan archive survey, PDF p. 51](https://www.comune.milano.it/documents/7103577/7170127/Libri%26Documenti_10%2C%2B1%2B%281984%29.pdf/34f20dd6-d882-a93d-59ce-18d9897c6fa6?t=1782315249391#page=51)

In Simancas the guide lists **Estado, Negociación de
Alemania, legajos 3948–3954** for drafts of dispatches
covering 1654–1699. This puts 1680 in a different
run from the pre-1679 draft series (2449–2491).
The Council of State consultations, decrees and notes
are in **3918–3942** for 1620–1699. Rodríguez Hernández
locates a Council consultation of **14 November 1680**
in **legajo 3921**. This confirms material from the
right year in that run. The November consultation
concerns recruitment and gives neither the subject
of the cipher nor a dated record of its arrival.
[Simancas research guide, PDF p. 74](https://www.cultura.gob.es/va/dam/jcr%3A2794ac18-dfaf-4a7c-99a6-3a7e897b3e5c/guia-del-investigador.pdf#page=74)
· [Rodríguez Hernández, n. 93](https://gredos.usal.es/bitstream/10366/121667/1/El_precio_de_la_fidelidad_dinastica_cola.pdf#page=26)

## Papal diplomatic papers from Prague and Madrid

The Archivio di Stato di Lucca inventories two short
reports close to the cipher's exchange in **Archivio
Buonvisi, parte II, ms. 49**. No. **5** is dated
**Madrid, 28 February 1680**, and no. **6** is dated
**Prague, 6 April 1680**. Both are listed among copied
letter extracts. The guide gives their places and
dates, with no addressees or contents. The Prague
extract precedes Leopold's cipher by eight days. The
Madrid extract follows the letter he acknowledges by
twenty days.
[Lucca inventory, ms. 49 heading](https://archiviodistatoinlucca.cultura.gov.it/fileadmin/risorse/allegati/biblioteca/Archivi_gentilizi_V/04-Archivio_Buonvisi.pdf#page=111)
· [Items 5 and 6, PDF p. 112](https://archiviodistatoinlucca.cultura.gov.it/fileadmin/risorse/allegati/biblioteca/Archivi_gentilizi_V/04-Archivio_Buonvisi.pdf#page=112)

The same volume's no. **10**, a reply from Prague
dated **11 April 1680**, is an important control for
catalogue searches. It concerns **Charles II of
England** and a memorial presented by Bevill Skelton.
The place, month, sender and royal name are close to
the cipher's description, while the king and the
acknowledged document differ.
[Lucca inventory, ms. 49, no. 10](https://archiviodistatoinlucca.cultura.gov.it/fileadmin/risorse/allegati/biblioteca/Archivi_gentilizi_V/04-Archivio_Buonvisi.pdf#page=112)

The nuncio's own 1680 drafts are in **ms. 16**,
including many reports to Cardinal Alderano Cibo.
On the Madrid side, Savo Mellini's reports are in
the Vatican's **Segreteria di Stato, Spagna**. Onori
cites the nuncio's letter of 21 November 1680 in
**vol. 155**. That citation establishes a parallel
series for Madrid in the same year, and gives no
confirmation about the February letter. No wording
from either Lucca extract is available in the inventory.
[Buonvisi's drafts, PDF p. 68](https://archiviodistatoinlucca.cultura.gov.it/fileadmin/risorse/allegati/biblioteca/Archivi_gentilizi_V/04-Archivio_Buonvisi.pdf#page=68)
· [Mellini citation, PDF p. 74](https://iris.uniroma1.it/retrieve/e383532c-6e4b-15e8-e053-a505fe0a3de9/Tesi_dottorato_Onori.pdf#page=74)

## Checking the catalogue year against court correspondence

The cipher ends *Praga 14 de Abril* without a year.
Eleonora Magdalena's dated letters to Philipp Wilhelm
place her in Vienna on **13 and 20 April 1679**,
in Prague on **6 and 27 April 1680**, and in Stein
an der Donau on **10 April 1681** and Vienna on
**17 April 1681**. In the Prague letter of 27 April
she reports what the emperor allowed during an
audience, giving evidence for his presence around
the same period. The Buonvisi inventory independently
places Leopold's answer to the English memorial in
Prague on **11 April 1680**.

These datelines support the BNE year within the
three-year comparison. They are corroboration of the
court's location. They give no direct date for the
cipher manuscript beyond the day and month on the
leaf and no identification of the February letter.
[13 April 1679](https://kaiserin-eleonora.oeaw.ac.at/kasten_blau_45_8_0196.html)
· [20 April 1679](https://kaiserin-eleonora.oeaw.ac.at/kasten_blau_45_8_0199.html)
· [6 April 1680](https://kaiserin-eleonora.oeaw.ac.at/kasten_blau_45_8_0299.html)
· [27 April 1680](https://kaiserin-eleonora.oeaw.ac.at/kasten_blau_45_8_0302.html)
· [10 April 1681](https://kaiserin-eleonora.oeaw.ac.at/kasten_blau_45_8_0401.html)
· [17 April 1681](https://kaiserin-eleonora.oeaw.ac.at/kasten_blau_45_8_0405.html)
· [Lucca inventory, ms. 49, no. 10](https://archiviodistatoinlucca.cultura.gov.it/fileadmin/risorse/allegati/biblioteca/Archivi_gentilizi_V/04-Archivio_Buonvisi.pdf#page=112)

The 27 April letter also records a Prague rumor that
Eleonora's brother would govern the Spanish Netherlands,
subject to conditions. The writer herself makes that
report conditional. It shows what was being discussed
at the court later that month, without tying the topic
to the Spanish cipher. The edition documents a separate
family cipher used by Eleonora and her brother from
1695. That published alphabet provides no assignments
for Leopold's 1680 groups.
[27 April letter, lines 25–30](https://kaiserin-eleonora.oeaw.ac.at/kasten_blau_45_8_0302.html)
· [Edition's cipher description](https://kaiserin-eleonora.oeaw.ac.at/chiffre.html)

## Testing the Prague rumor about the government of Flanders

Eleonora's 27 April letter identifies her brother in the
edition as **Johann Wilhelm of Pfalz-Neuburg**. She presents
his prospective government of the Netherlands as a rumor
with conditions attached. Sánchez García de la Cruz instead
documents the eventual choice of **Alessandro Farnese** as
Villahermosa's successor, with a Madrid dispatch of
**4 June 1680** in **ASF, Mediceo del Principato 4982**
reporting his appointment. A royal order from December
addresses Farnese as governor-general of the *Payses Baxos*.
These sources give two names and a contemporary spelling
for testing different phrasings. The rumor and the
announcement both postdate Leopold's letter, and neither
describes what the cipher says.
[Eleonora, lines 25–30](https://kaiserin-eleonora.oeaw.ac.at/kasten_blau_45_8_0302.html)
· [Appointment, p. 22 n. 11](https://revistas.usal.es/dos/index.php/1576-7914/es/article/download/31401/29292/117327#page=8)
· [Royal order catalogue, PDF p. 68](https://www.cultura.gob.es/dam/jcr%3A1ee7a662-62f6-4653-b9a7-439572b2ab2e/06.%20boletin%20impresos%20antiguos%20digitalizados%20febrero-marzo%202019.pdf#page=68)

The proposed phrases below are constructed Spanish tests.
Use the earlier whole-folio comparison, with five
uncertain groups as fixed wildcards and 99 shuffles of
the remaining groups. The first column of scores fixes the
start immediately after the clear opening.

| Trial phrase | Opening conflicts | Best anywhere | Tied starts | Shuffles equal or better |
| --- | ---: | ---: | ---: | ---: |
| *el gobierno de Flandes* | 3 | 0 | 26 | 99 |
| *el gobierno de los Payses Baxos* | 6 | 0 | 3 | 47 |
| *lo que toca al gobierno de los estados de Flandes* | 7 | 3 | 3 | 36 |
| *la elección del príncipe de Neoburgo para el gobierno de Flandes* | 10 | 6 | 1 | 5 |
| *el nombramiento del príncipe de Parma por gobernador de Flandes* | 13 | 7 | 1 | 20 |
| *el nombramiento del príncipe de Parma por governador de los Payses Baxos* | 16 | 10 | 1 | 19 |

The strongest longer trial, the Neoburgo phrase, starts
at line 2 group 11 and still has six incompatible
letter assignments. In 999 whole-folio shuffles it
is matched or beaten 55 times. A separate run with
999 independent within-line shuffles, preserving each
line's numeral inventory, also gives 55. This phrase
was selected from several exploratory trials, and the
shuffle counts are for that phrase alone. There is no
basis for entering its proposed letter values in a key.

## Published rules for numerical nulls

Láng et al. reproduce instructions for three numerical keys.
DECODE 423 (1660–1695) specifies 151–175, numbers in
300–703 ending in 4 or 9, and numbers in 725–1,253
ending in 0 or 6. DECODE 425 (1660–1685) specifies
numbers in 11–1,392 ending in 9 or 0, except 119 and
120. The later DECODE 443 (1703–1711) supplies ten
explicit examples across its instructions and worked
decipherment. Only those ten are tested here.
[Instructions for 423 and 425](https://uu.diva-portal.org/smash/get/diva2%3A1997149/FULLTEXT01.pdf#page=5)
· [Instructions and example for 443](https://uu.diva-portal.org/smash/get/diva2%3A1997149/FULLTEXT01.pdf#page=14)

Each rule is applied to the 245 certain groups. Physical
line breaks and the five doubtful readings still break
adjacency. Repeat columns give the largest count of
any sequence of the indicated length.

| Rule | Groups dropped | Distinct values dropped | Pair | Triple | Four |
| --- | ---: | ---: | ---: | ---: | ---: |
| None | 0 | 0 | 6 | 2 | 1 |
| 423 | 3 | 2 | 6 | 2 | 1 |
| 425 | 58 | 12 | 2 | 1 | 1 |
| 443 explicit examples | 17 | 5 | 2 | 2 | 1 |

Rule 423 drops two occurrences of 153 and one of 154.
The sixfold pair 62 39 survives intact. Rules 425 and
443 each remove a different member of the pair (39
and 62, respectively). All three leave 52 in place at
the line 18 occurrence of `59 129 104 52 62 39`.
These comparisons assign no null values to Leopold's letter.

To reproduce from this directory:

```python
from collections import Counter
from itertools import groupby

from check_candidates import read_groups

rules = {
    "none": lambda n: False,
    "423": lambda n: (151 <= n <= 175
                      or (300 <= n <= 703 and n % 10 in (4, 9))
                      or (725 <= n <= 1253 and n % 10 in (0, 6))),
    "425": lambda n: (11 <= n <= 1392 and n % 10 in (9, 0)
                      and n not in (119, 120)),
    "443": {1, 3, 61, 62, 63, 81, 84, 109, 110, 112}.__contains__,
}
for label, is_null in rules.items():
    dropped = Counter()
    repeats = {length: Counter() for length in (2, 3, 4)}
    for _, line in groupby(read_groups(), key=lambda group: group[0]):
        kept = []
        for _, _, number, doubtful in line:
            if doubtful:
                kept.append(None)
            elif is_null(number):
                dropped[number] += 1
            else:
                kept.append(number)
        for length, counts in repeats.items():
            for start in range(len(kept) - length + 1):
                window = tuple(kept[start:start + length])
                if None not in window:
                    counts[window] += 1
    print(label, sum(dropped.values()), len(dropped),
          *(max(counts.values(), default=0) for counts in repeats.values()))
```

The first line of the R443 worked example also supplies eleven
distinct plaintext assignments. In Leopold's certain groups,
only three of those values occur: 37 (*n*) once, 43 (*t*) seven
times and 57 (*i*) three times. All eleven positions are isolated,
even after the ten explicit R443 null values are removed.
Unknown values, doubtful readings and line breaks end a run.
[First line of the worked example](https://uu.diva-portal.org/smash/get/diva2%3A1997149/FULLTEXT01.pdf#page=15)

Append this to the preceding script to replay the comparison:

```python
example = {
    6: "Rákóczi", 29: "e", 46: "x", 18: "Hungaria", 33: "i", 37: "n",
    19: "Transylvania", 25: "a", 26: "b", 57: "i", 43: "t",
}
covered = Counter()
run_lengths = Counter()
for _, line in groupby(read_groups(), key=lambda group: group[0]):
    kept = (number if not doubtful else None for _, _, number, doubtful in line
            if doubtful or not rules["443"](number))
    for mapped, block in groupby(kept, key=example.__contains__):
        if mapped:
            run = list(block)
            covered.update(run)
            run_lengths[len(run)] += 1
print(sorted(covered.items()), sorted(run_lengths.items()))
```

## A March 1680 control in Simancas legajo 3921

Legajo **3921** contains earlier 1680 material as well
as the November consultation mentioned above. Rodríguez
Hernández cites a Madrid Council of State consultation
of **29 February** and the marqués de Cerralbo's
**8 March** letter to Charles II in the same note.
They concern arrears on Spanish subsidies to Denmark.
That note also cites an undated letter from the Danish
ambassador in **HHStA, Staatenabteilungen, Spanien,
Varia, Karton 36c, f. 7**. This gives a concrete example
of the Spanish and Austrian holdings documenting the
same diplomatic business. The citation places material
of this kind in 3921 on both sides of April, but none
of these entries identifies the cipher or the royal
letter Leopold acknowledges.
[Rodríguez Hernández, printed p. 117, n. 157](https://www.rivistamodo.it/wp-content/uploads/2025/10/3-Rodriguez.pdf#page=55)

Citations to correspondence in later files also
helps characterize the series. Legajo **3924** contains
Borgomanero's Vienna dispatches of 16 January, 11 February
and 8 April 1683 alongside dated Council consultations.
Bravo Martín cites Borgomanero's 22 April 1683 report
from Vienna in **3925**. These examples support looking
for an ambassador's report and accompanying papers in
3921 as well as the separate draft series. They give
no date or item number for such a report in 1680.
[Rodríguez Hernández, n. 95](https://gredos.usal.es/bitstream/10366/121667/1/El_precio_de_la_fidelidad_dinastica_cola.pdf#page=26)
· [Bravo Martín, n. 23](https://www.rivistamodo.it/wp-content/uploads/2025/10/4-Bravo-Martin.pdf#page=21)

## The partly enciphered papers in Spanien Varia

The Austrian archive plan dates *Spanien Varia* carton
**35** to 1679–1680 and cartons **36** and **37** to
1680–1681. Three files in those cartons already appear
in Cyphersolver's open catalogue no. 512, a group of
partly enciphered letters to Grana and Mansfeld:
**35-4**, **36-3-11**, and **37-2**. The project links
37-2 specifically to Grana (AIS **4191300**). The
file references provide targets for checking numeral
forms or finding a letter that names an enclosure.
The broad carton dates leave the individual letter
dates and any relationship to Leopold's cipher open.
[OeStA archive plan](https://www.archivinformationsystem.at/archivplansuche.aspx?ID=4089845)
· [Cyphersolver no. 512](https://dbourdeau.github.io/cyphersolver/solve/512.html)
· [AIS record for 37-2](https://www.archivinformationsystem.at/detail.aspx?ID=4191300)

The no. 512 brief also points to **Frankreich Varia
7-45 (1680)** for a notice that ciphered correspondence
with Grana in Spain and Mansfeld in Paris travelled
outside the ordinary post. The notice gives a route to investigate. The route of
the royal reply remains unidentified. The item-level records
and manuscript images were unavailable for collation
in this check.

### Two ways to narrow the embassy papers

The partly enciphered item **Spanien Varia 36-3-11**
is filed immediately before **36-3-12**, the published
locator for Medinaceli's letter to Leopold of **24 May
1680** about the embassy. This makes 36-3-11 a specific
item to inspect together with the known May letter.
The consecutive shelfmarks give no date for 36-3-11.
The Austrian catalogue did not return its item-level
description in this check.
[Cyphersolver no. 512, cipher shelfmark](https://cyphersolver.com/solve/512.html)
· [Medinaceli locator, n. 31](https://www.rivistamodo.it/wp-content/uploads/2023/10/rivista-MoDo-2023.pdf#page=165)

Johann Friedrich von Seilern was assigned to Grana as
legation secretary in **February 1680** and arrived in
Madrid in **May**. His assignment spans the period of
the royal exchange. The Austrian archive plan lists
an inventory of documents from his estate, **no. 1841**,
dated **31 January 1715**. It gives a second name and a
specific inventory for tracing embassy records. The
online title does not identify any Madrid dispatches
in the estate and neither source places the cipher
in Seilern's hands.
[Seilern's appointment and arrival, PDF p. 16](https://regionalia.blb-karlsruhe.de/files/25949/BLB_Ladenburger_Jahrbuch_2015.pdf#page=16)
· [OeStA archive plan, estate inventory](https://www.archivinformationsystem.at/archivplansuche.aspx?ID=2753991)

Kreutz cites material relating to Johann Friedrich in
the **Seilern family archive from Lešná**, held at the
Moravian Provincial Archives in Brno. The cited item,
**no. 13**, is the grant of Friedburg, from his later
career. The Brno guide also lists **G 151**, the
Seilern family archive of the Lukov branch, covering
1562–1944. The Lešná citation and Lukov collection
are leads for locating early family papers. The
published descriptions do not give a concordance
for the Lešná number or identify a Madrid letter
from 1680 in G 151.
[Kreutz, Lešná citation](https://regionalia.blb-karlsruhe.de/frontdoor/deliver/index/docId/26000/file/BLB_Kreutz_Johann_Friedrich_Adam_von_Seilern.pdf#page=17)
· [Brno guide, G 151](https://dev.portafontium.cz/cbguide/mza/725?language=cs)

For Seilern's appointment, Kreutz cites Gustav Turba's
1923 biography, **pp. 42 and 168**, and the Austrian
*Reichsadelsakten Seilern*. The biography has a digital
edition, but those pages could not be inspected in
this check. The 1901 historical commission report
lists Seilern correspondence in Tachau with
Windisch-Graetz (1685–1695) and in Ottenstein with
Leopold Josef Lamberg (1690–1693). Both runs postdate
the Prague cipher. The search still lacks a dated
Seilern witness from the Madrid mission.
[Kreutz, appointment and n. 32](https://regionalia.blb-karlsruhe.de/files/25949/BLB_Ladenburger_Jahrbuch_2015.pdf#page=16)
· [Turba, digital edition](https://doi.org/10.57962/regionalia-26120)
· [Historical commission report, PDF p. 20](https://www.hlk.steiermark.at/cms/dokumente/12687906_147004545/c01f0e8c/HLK-Bericht_07_1901.pdf#page=20)

The Austrian archive plan resolves the general
*Reichsadelsakten Seilern* citation to three entries
for this man. The earliest is **AVA, Adelsarchiv,
Reichsadelsakten 390.6**, dated **28 October 1684**.
It records his admission to knightly nobility as
*Edler Herr von Seilern*. Kreutz explains that the
grant changed the surname from **Seiler**. Search
pre-1684 records, including signatures and printed
indexes, under that earlier form as well as the
later catalogue heading. Entries 390.7 and 390.8
concern subsequent elevations. The catalogue does
not identify the 1680 appointment or any Madrid
dispatch in these files. The Google Books record
provides a second locator for Turba's biography,
but the cited pages still could not be retrieved.
[Reichsadelsakten, entries 390.6–390.8](https://archivinformationssystem.at/archivplansuche.aspx?ID=2722062)
· [Kreutz on the name change](https://regionalia.blb-karlsruhe.de/files/25949/BLB_Ladenburger_Jahrbuch_2015.pdf#page=16)
· [Turba, Google Books catalogue](https://books.google.com/books?id=yInRAAAAMAAJ)

### Leopold correspondence in Brussels

The Belgian State Archives' *Collection des Manuscrits Divers*
lists **I 677, no. 1152** (catalogue identifier **F711172575**),
one folder of originals and copies of letters from Leopold I
dated **9 September 1664 to 14 December 1689**. The catalogue
lists French and Latin and gives no individual dates or
addressees. The item has no digital images attached in Agatha.
The folder is a dated lead for Leopold's correspondence, with
the presence of a copy or related dispatch still unverified.
[Belgian State Archives, I 677, no. 1152](https://agatha.arch.be/nl/data/ead/BE-A0510_000766_803289/#I7668032891152)

An 1865 report on the Brussels *Archives espagnoles* lists two
volumes of correspondence between Charles II and the Duke of
Villa-Hermosa covering **1675–1680**. These could supply a
Madrid-side witness if the February exchange touched the
Spanish Netherlands. The same report lists four volumes for
Grana and Charles II covering **1682–1684**, during Grana's
governorship. Keep that later series distinct from the Vienna
papers of his Madrid embassy. The report supplies neither
individual letter dates nor present-day call numbers.
[Belgian Chamber report, PDF p. 132](https://www.dekamer.be/digidoc/DPS/K2232/K22321667/K22321667.pdf#page=132)

### Leopold's correspondence with Cardinal Pio

The Jean Orcibal collection at the Humathèque Condorcet,
**EPHE SA 5ORC 1–6**, preserves photocopies of Leopold's
exchange with Cardinal Carlo Pio from Austrian originals.
The inventory lists incoming and outgoing runs separately in
chronological order and describes Leopold's letters as Latin.
This gives a potential independent witness for events at his
court in 1680. The public collection description gives no
individual date linking the exchange to the Prague dispatch.
[Humathèque Condorcet, Orcibal finding aid](https://archives.humatheque-condorcet.fr/archive/fonds/FRCC_613008/view:17874?RECH_cote=ephe)

### Published folio references for Grana's Madrid embassy

Hyden-Hanscho cites Leopold-to-Grana material at
**HHStA, Spanien, Diplomatische Korrespondenz 62/1,
ff. 9r–21r**. This narrows the full 1680 file above to
a first folio range to inspect. The citation gives no
date for the individual folios. The next subdivision,
**62/2, f. 181**, has a dated citation for Leopold to
Grana, **2 October 1681**, in the discussion of intervention
in Italy. It can serve as a later same-sender and
same-recipient comparator if the manuscript becomes
available. The published references supply no reading
of the April 1680 cipher.
[Hyden-Hanscho, Vienna folio references](https://www.academia.edu/44610655/State_Services_Fortuitous_Marriages_and_Conspiracies_Trans_territorial_Family_Strategies_between_Madrid_Brussels_and_Vienna_in_the_Seventeenth_and_Eighteenth_Centuries)
· [1683 and All That, n. 51](https://services.phaidra.univie.ac.at/api/object/o%3A2156876/download#page=11)

Grana also undertook a mission to Madrid in **1668**.
Pötting's diary places his arrival on **27 February 1668**
and their discussion of his instructions on **1 March**.
Use dates and shelfmarks when matching references to
Grana's instructions across the two missions.
[Oliván Santaliestra, pp. 110–111 and nn. 79–83](https://theatrum.upce.cz/index.php/theatrum/article/download/2027/1794/3821#page=18)
