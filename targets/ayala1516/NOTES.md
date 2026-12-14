# Diego López de Ayala (Brussels) to Cardinal Cisneros, 30 August 1516

Status: found already solved: printed 1875 (found after an independent reading, 21 Sept 2026)

- AGS Estado leg. 496 fol. 22, DECODE R9954 (8 images, "Non-decrypted"). Catalogue entry from the DECODE refill, scored by rule.
- Images (git-ignored, `img/`): DECODE P1 = AGS 0001, a clear page in Spanish. The cipher runs over AGS 0002–0006
  (DECODE P8, P2, P3, P6, P4). AGS 0007 is blank and 0008 is the address leaf, endorsed with the date 1516 and "Cardenal de España".
- There is no interlinear, marginal or separate decipherment in the record.

## Prior art

- Tomokiyo, cryptiana `spanish2C` (cached as `targets/vasto1527/prior/spanish2C_now.htm`) says: "From the endorsement, it seems
  this was deciphered in the nineteenth century. The cipher is the same as for R10024." Tomokiyo rebuilt the key from
  R10024 (Ayala to the "Cardenal Gobernador", Brussels, 12 July, AGS Estado 12/233, deciphered in the nineteenth
  century), but printed no reading of R9954. The key figure is saved as `img/tomokiyo_key.png` and transcribed in `KEY.md`.
- No printed decipherment of this letter has been found. The Real Academia de Toledo volume *Documentos inéditos de la
  época del Cardenal Cisneros (1516–1517)* prints (no. 36, AGS CSR leg. 394) a different, clear letter of Ayala to
  Cisneros of the same day, recommending Pero Ruiz de Alarcón; the cipher letter is not in it. Gayangos & de la Fuente
  1867 prints Cisneros's letters *to* Ayala, not Ayala's replies.

## Reading

Tomokiyo's key reads the letter unchanged. The first line of AGS 0002 gives "cerca delos oficios que estan vacos en estos reynos".

The reading is in `plain_0002_0003.txt` and `plain_0004_0006.txt`, line by line with [?] marking doubtful letters.

## Outcome: read in part (about nine tenths)

A second pass at 2x with contrast read AGS 0003 lines 18–26 (the page has 26 lines, not 31) and most of the weak lines
of 0002, 0004 and 0006. What is open is listed at the end.

Transcriptions: `plain_0002_0003.txt` and `plain_0004_0006.txt`, done by two image passes per page (first pass,
then "== REVISED ==" re-reads at 2x with contrast). The sign groups are kept beside the readings.

### Key corrections to Tomokiyo's table
- Φ (circle with vertical stroke) = **m**, confirmed on every page (comendador, mucho, amistad, malamente). The hook sign is **j** (carvajal, aconseja, junto consejo).
- The I-shaped sign is a variant of **s** (sobre, se las). A horizontal looped sign (∝) is also **s** (esto se mirara).
- X· = que, and also q inside words (aqui, requerile). 卄 and H both serve for f/h. H· = Xebres (Chièvres): "v. s. dize mal de H·".
- Abbreviations: n[uest]ro señor, su a[lteza], v. s. (vuestra señoría).

### Content (summary)
- **AGS 0002.** Offices in Castile are being sold at court to vile men. Grants already made from Flanders: a regimiento of Toledo to the Marqués de Villena (was Baeza's), one of Plasencia to Rodrigo Niño, one to a nephew of Carvajal, and grants to Vasco de Acuña. Ayala urges that no letter or cédula from here override Cisneros.
- **AGS 0003.** Grants at court go by importunity. Charles is glad of the peace in Castile, with the Condestable and the Duke of the Infantado at one with Cisneros. Queen Germaine is dealing with the French and over a marriage. The Arévalo negotiation. A man writing "mil mentiras", and why Cisneros was given such authority. The power over the Orders of Calatrava, Santiago and Alcántara was sent so that he might remedy them.
- **AGS 0004.** The Comendador mayor of Calatrava protested against Cisneros's power. "Málaga nos a puesto en mucha confusión": a commission with 200 signatures. Don García de Padilla. Disobedience to be punished. A marriage with the Duke of Alba. "V. s. dize mal de Xebres" is reported at court.
- **AGS 0005.** Peace between the King and (probably) France is concluded and to be proclaimed. The king held council on Saturday and resolved to leave for Zeeland and embark. He will be at Antwerp on 15 September. Secretary Barroso arrived six days earlier. Ayala gave his credence and required that the departure be stopped.
- **AGS 0006.** A request for a cédula letting Cisneros appoint presidents, and on the corregidor of Toledo. Ayala has named Don Alonso Téllez and a Don Pedro. He gave Cisneros's credence to the king alone. "El y el chanciller son una persona" (Chièvres and Chancellor Sauvage). A close urging friendship "entre v. s. y el que la desea… servicio a dios y al rey". There is no signature in cipher.

Open: 0004 l.7–8, 23, 25–26 (single words); 0005 l.18 end; 0006 l.8 surname, l.17/19 openings; 0002 l.5 and 12 single words.

## Third pass (21 Sept 2026): read

Every doubtful word was cropped at 4x and settled against its sign string (grades H/C/I in `third_0002_0003.txt`,
`third_0004_0006.txt`). The combined text is `reading.txt`. Seven words are left at I: 0002 l.12 "rabese", 0002 l.15 the
dotted A-sign code word, 0003 l.5 "venavente", 0003 l.19 empeñado/engañado, 0004 l.13 "en cuanta", 0005 l.18 the
form of "yo", and 0006 l.17 the dotted 6· person sign. A few short gaps "..." remain on 0004–0006. More key notes:
hook = j or x (dixo), the dotted ŧ-over-ô = Francia, a curled t variant (Toledo), X· = q inside words (querria, requerile).
R10024 (the 12 July sibling) carries a Simancas decipherment dated 5 July 1867. The endorsement on R9954 suggests a
similar 1867 copy, which may be on PARES. PARES returned 503 on 21 Sept, so this was still to check. Closed 3 Dec 2026
(Brice Dudout's report on issue #1215, note 3; not opened here): R10024 is on PARES, AGS Estado LEG,12,233 (description
13003786, 8 images; images 1-3 the letter, 4 the address leaf, 5-6 the Simancas copy "Copia descifrada de carta original
(toda en cifra) de Diego Lopez al Cardenal Gobernador"), and is printed in Gayangos and de la Fuente 1875 as Carta LIII,
pp. 229-232 ("Bruselas á 12 de Julio", dated 1517 by the editors; Dudout dates it 1516 from the text). He checked lines
1-10 of image 1 against the copy and Tomokiyo's table reads them unchanged. This is his report, not checked here. It adds
nothing to the reading of R9954, and the R9954 copy on PARES question stays as written below (no item record found).

## Found in print (21 Sept 2026, after the reading)

The endorsement on the address leaf (AGS 0008, written upside down) reads: "En cifra … pero claro: Título de conde de la
Gomera a Guillén Peraza" and "Copiado lo descifrado para D. … García. Simancas 14 de Ag[osto] de 1849", with a second
"Copiado lo descifrado p[ar]a los Sres. …". PARES has no item record for Estado 496/22 (the pares.cultura.gob.es host gave
503/502 errors; pares.mcu.es works). The Simancas copy was printed in **Gayangos & de la Fuente, *Cartas de los secretarios
del cardenal D. Fr. Francisco Jiménez de Cisneros durante su regencia* (Madrid 1875)**, archive.org `cartasdelossecre00jime`.
The edition splits the letter into two numbers. **Carta XLIX** (pp. 213–219, "Bruselas á 30 de Agosto de 1516", cited as
Estado 496 fol. 318, "descifrada en parte por … Nemesio Ruiz de Alday") holds the clear opening and the cipher on offices,
Málaga and Arévalo. **Carta LIV** (pp. 238–241, cited as Estado 496 fol. 22 and misdated 1517) holds "la paz se concluyo…"
to the end. The printed passages are in `lit/printed_XLIX.txt` and `lit/printed_LIV.txt`.

The print settles the seven open words: rabese = **sábese**; the code sign after "gente del" = **emperador**; venavente =
**Benavente** ("condestable, infantadgo, Benavente"); **engañado**; "diziendo en **quanta perdición** están"; yo ✓; and the
dotted 6· = Xebres ("**Mos de Xebrés oyó** la creencia"). It also corrects our readings in these places: "el de **lanuça**" (we had
nu[n]ca), "solo por **tocar** a v. s." (we had otra carta), "después de **oyda**" (we had de mi yda), "**con fe** que me dio" and
"**con juramento** lo comunicásemos". Apart from these and some spelling normalisation by the editors, our reading agrees with the print.

For the paper: the reading was made without the edition (no contamination). The edition was found afterwards and used only for verification.

## 3 Dec 2026, a sign question from R10024 (Brice Dudout, issue #1215; his report, images not seen here)

In R10024 (Ayala to Cisneros, Brussels, 12 July), **m** is the hooked loop-and-stem sign (forman, muy, menester, casamiento); the circle crossed by a vertical stroke occurs there only as the second r of "rr" (Darrada, correo), and the A-shaped sign is d in "Darrada" (Tomokiyo has "cl?"). This bears on the correction "Φ = m" above: the sign read as m in R9954 may be the hooked sign, or Φ may be an r/m homophone. He suggests looking at R9954 "comendador, mucho". Not examined here: the key corrections above stand as written, and this is recorded as an open question, not a change. He also notes that Adrian's own letters of 1520-21 (`adrian1520`, `adrian1521`) use a dotted trigraph code, a different system, and that none of his open files uses this key.
