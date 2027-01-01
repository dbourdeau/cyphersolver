# To President Francisco Carbajal, 2 August 1914: an offer of Pancho Villa

Status: in progress. 32 of 40 code words are sure (80.0%); the other 8 have a probable value that is not counted. Next step: the four sister telegrams, and the dictionary behind the code.
Key state: 28 sure values, 7 probable, and one marker (*cerodos*) that is not a code word.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

CEHM-Carso, Fondo CMXV, CMXV.35.3464.1, [image](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/35/3464/1/CMXV.35.3464.1.0001.jpg), typed on a Western Union form. One of the telegrams of catalogue 1462.

[Transcription](transcription.txt) · [code words](key.tsv) · [distances](distances.tsv) · [sister telegrams](siblings.txt) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md) · [decode.py](decode.py)

## What it says

Consul Hernández passes on an offer of General Villa to the President. Sure: Villa does not recognise Carranza in the presidency; the President is to hand over the power and gets the supreme command of the army for this; if someone is not accepted, General Felipe Ángeles will be named in his place; Villa undertakes to respect the lives of soldiers and civilians. Probable: Villa offers to support the President (*usted*) if he calls elections and hands the power to the man elected. The sender is not named, and the copy stops in the middle.

## The code

Important words are replaced by other words. The rest is in clear. Two alphabetical lists stand side by side, so the code word begins as the plain word or a little earlier: *ganar* general, *mentales* militares, *cespedes* civiles. The plural and the feminine are put on the code word: *ganars* generales, *escandalara* escrita.

*cerodos* is "cero dos", zero two, a mark that stands after a code word; it is not a code word (Seth McIntyre, issue #5496). The sister telegrams write it as two words, and they also have *cero cuatro*, *cero seis* and *cero ocho* (seen on the scans). What it means is not known. So the count is now over 40 code words, not 46.

## The distance rule (issue #5496, 30 December 2026)

Seth McIntyre found that the plain word stands a nearly constant number of places after the code word in a Spanish word list. We tested this with the same open list ([olea/lemarios](https://github.com/olea/lemarios), public domain, 87,397 different words; *ch* and *ll* sorted as letters, as in old dictionaries).

- The 19 headwords of the sure values of 19 December stand 261 to 860 places after their code words, half of them more than 636.
- The distance changes slowly along the alphabet. If one pair is hidden and its distance is taken from its two neighbours, the error is 36 places in the middle, 286 at most.
- **Test on values fixed before the rule.** Eight values were posted as doubtful on 19 December: *no, reconoce, Carranza, presidencia, presidente, ejército, el, armas*. Their distances, foretold from the 19 sure pairs alone, are wrong by 4 to 61 places. Eight random later words with the right first letter: 0.3 of 8 fall as near on average, and never more than 5 of 8 in 200,000 trials. So these eight are now sure.
- *civil* for *cerodos*, *un* for *turin*, *ese* for *duquesnes* and *expresa* for *escandalara* do not fit and are withdrawn.
- **Proposals, not counted.** *elecciones* (21 places off), *escrita* (46), *sostener* (27), *convoque* (15) and *electo* (20) fit the rule and the sentence, but they were chosen with the rule in view. *usted* (154 off) and *Chihuahua* (373 off) fit less well.

The numbers are in [distances.tsv](distances.tsv). The dictionary itself is not known. By the contributor, 15 of the code words are headwords of Calleja's *Diccionario manual enciclopédico ilustrado*, but the distances in pages vary there; we did not open it.

## The four sister telegrams

Found by Seth McIntyre: three of 19-21 July 1914 (CMXV.35.3436.1, image 4) and one of 30 July 1914 (CMXV.35.3454.1, image 3), typed copies of the Villa secret service. [siblings.txt](siblings.txt) has our copy from the scans. They are not read. In the fourth, *palpitar* parque and *butifarras* cajas agree with the rule (46 places off each): "considero actualmente imposible introduccion [cajas] [parque]". *consignado* contra is 222 off and *vers* villistas 279 off. The copies have many slips.

## Evidence

- The pairs of 19 December in the order of their code words: the plain words are then in alphabetical order, with no break. This holds the list together, but it does not prove a single doubtful word: another word between the same neighbours would fit too.
- The clear words around the sure values give correct sentences (*se compromete respetar la vida de militares y civiles*).
- By the contributor, a report in the same fondo (CMXV.35.3468.1) speaks of a coded draft to the capital that was stopped and copied, and an intercept of 31 July 1914 (CMXV.37.3703.1) names Consul Hernández. We did not open these two.

## Transcription

We compared the typed text with the image, line by line: no difference from the contributor's copy. The slips *paraque*, *contenderque* and *delos* are on the form. *Expresa* and *usted* after Villa's name are in clear.

## Prior work

The contributor found none and did not search printed books.

## Remaining gaps

- turin (twice), duquesnes, escandalara, custodia, sobreverterse, contender, durable - blocker: workable; probable values, to be proved by the dictionary or by the sister telegrams
- the use of *cerodos* and the other marks - blocker: workable
- the plain original - blocker: workable; by the report it was attached; not found by the contributor in items 35.3435-35.3478 and 37.3686-37.3712 (catalogue records) and in four reports read in full

## Escalation

- [ ] siblings: four telegrams found (issue #5496), copied, not read
- [x] clear-pages: legajo 35 searched by the contributor for the plain original, not found
- [x] known-keys: not the number grid of [villa1914](../villa1914/NOTES.md); no other word list known
- [ ] print: Narváez, Historia Mexicana 75:2 (2025), does not cover this code, by the contributor; his book of 2019 and the lives of Villa not seen
- [ ] key-rebuild: the distance rule places each open word within about 50 places; the dictionary is not found
- [x] retry: cerodos is a mark, not *civil* or *ciudadano*

## Provenance

Seth McIntyre with Claude Fable 5.2, issue #2813, 19 December 2026: identification, transcription, key and reading; issue #5496, 30 December 2026: the distance rule, the mark *cero dos*, the new values and the four sister telegrams (CC BY 4.0). The notes, the English, `decode.py`, the test of the rule and the copy of the sister telegrams are by the maintainers' AI agent. No person has checked the text. The scan belongs to CEHM-Carso and is linked, not copied.
