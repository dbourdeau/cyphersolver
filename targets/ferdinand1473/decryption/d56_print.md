# Dueñas, 12 November 1470 (BNE MSS/20211/56)

Ferdinand tells his father that he consults the archbishop of Toledo, and explains the difficulties of a proposed move to Huete. He mentions his own illness and his infant daughter. Paz y Meliá printed this passage as document 35. The project's transcription allows a partial check of the words beneath that account. In C13 the signs give *de lo que* and *servicio* (“of what” and “service”) using values derived elsewhere in the letter. C02 and C08 both give *manda* (“commands”). [Edition, p. 111](https://upload.wikimedia.org/wikipedia/commons/6/65/El_cronista_Alonso_de_Palencia_-_bdh0000175615.pdf#page=229) · [Bautista's edition-to-shelfmark concordance, p. 184](https://ifc.dpz.es/recursos/publicaciones/38/91/06bautista.pdf#page=36)

The edition marks the start of cipher immediately before the father's instruction in the first paragraph after *mia*. A second footnote marked *Idem* precedes *Avisolo*, later on the same printed page. There is no explicit endpoint at either the paragraph beginning *Quanto* or the line before *Avisolo*. The project transcription covers fifteen lines on the manuscript recto. Only particular groups in those lines have been matched to the edition.

## Values and evidence

María José Bertomeu published the numerical values of several signs of this exact letter. Ten distinct numeral labels present in the project transcript have an explicit value in her description on pp. 210–211. Those alone decode 100 of the 373 transcribed positions. Tomokiyo's §2.1 also identifies this letter and reconstructs its cipher from the manuscript decipherment (fig. 1). The table used here takes Bertomeu's printed numbers as a starting point and derives additional readings from Paz y Meliá's text. A comparison with the shapes in Tomokiyo's figure remains open. [Bertomeu, “Las cifras españolas en el siglo XV,” pp. 210–211](https://es.scribd.com/document/1049899710/Plaza-y-Valdes-Congreso-2-Cultura-de-Inteligencia-INTERIOR) · [Publisher's edition](https://www.plazayvaldes.es/libro/cultura-de-inteligencia/) · [Tomokiyo, §2.1 and fig. 1](https://www.academia.edu/37751652/Spanish_Ciphers_before_Accession_of_King_Ferdinand_1470_1479)

For example, the consecutive C05 groups decode as *vuestra senyoria* (“Your Lordship”). Bertomeu gives the values of the numerical signs. Matching the rest of the two words supplies values for the letter and syllable signs in this occurrence. Several can then be tested against other words. The [trial key](../key_1470_trial.tsv) records where each value came from. A second reader independently aligned the recurring title, the command, the two occurrences of *otro* and the later vocative before comparing results.

| Where | What the trial key produces | How to check it |
|---|---|---|
| C02 and C08 | `@ 9 pi` → *ma·n·da* | The group occurs in the opening instruction and again when Ferdinand says he will do as ordered. The printed *manda* fits both. |
| C03 | `17 r. 16 / q r. Y A` → *s·e·r / ci·e·r·ta* | The printed *ser cierta* (“be certain”) checks the numerical *s* and *r* and the *e* and *r* from the title. The final *ta* is inferred here. |
| C05 and C08 | `A: H i: b` → *non·se·fa·[b]* and `A: H i: L` → *non·se·fa·ra* | The edition gives a present and a future form. The trial leaves the ending of the present form open. |
| C07 and C10 | `11 3 16 12` and `11 3 16 13` → *o·t·r·o* | Three numerical values come from Bertomeu. The inferred *t* gives the same word (“other”) at both printed positions despite the different final sign. |
| C08 and C13 | `z R: 92` → *de·lo·que* | The consecutive signs recur. In the edition the phrase first introduces what his father commands and later what concerns his father's service. |
| C11 | `91 92` → *por·que* | The value for `91` from C01/C02 combines with `92` from C08 at the position of the printed conjunction. |
| C12 | `H 9 = 13 Y 7 ::` → *se·n·y·o·r·i·a* | The C05 group uses a single *ri* sign where C12 has separate signs for *r* and *i*. |
| C13 | `H 16 22 7 q 12` → *se·r·v·i·ci·o* | All six values come from other groups or Bertomeu. The edition has *seruicio*. |
| C15 | `17 B 9 = 12 16` → *s·{c/e}·n·y·o·r* | Choosing *e* gives the printed vocative *Senyor*. This locates the last line near the mention of the infanta. The final word of C15 is uncertain. |

Apply the 33 trial values to the existing transcription from the target directory:

```sh
python3 dec1470.py --published-only
python3 dec1470.py | diff - decryption/d56_decode_trial.txt
```

The [complete mechanical output](d56_decode_trial.txt) preserves a space per token, written slash separators and all holes. It emits a proposed value at 288 of 373 positions, including 16 instances of ambiguous `B`. This counts sign coverage. It would overstate how many words can be read. For example, C06 gives *conseio* (“counsel”) only by choosing *c* and then *e* for two occurrences of `B` in one word. C04 gives *otrt* where *otro* is expected. In C07 and C12 the title begins *uv* in the mechanical output where the edition has *vu*. A new transcription from the original would help distinguish genuine alternative spellings from misidentified signs. Neither the proposed destination *Huete* nor the name of the archbishop can be recovered from these values alone.
