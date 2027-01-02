# Three telegrams between Madrid and Manila, 1883, in the code book of ultramar1895

Status: **read in part**, 75 of 136 cipher words (55.1%); 69 of 136 (50.7%) from the image alone. Most of the other words have a proposed value, which is marked and not counted.

National Archives of the Philippines, telegrams of the Governor General with the Ministry of Ultramar, 1883, on FamilySearch film 007921436, item 1. The pages were read in the FamilySearch viewer, which needs a free account. No image is included.

| Telegram | Images | Clear text of the time | Words read | Stem fixed, ending from the sentence | Inferred | Open |
|---|---|---|---|---|---|---|
| Madrid to Manila, no. 237, 12 February 1883 | 25 | none found | 18 of 26 (69.2%) | 3 | 5 | 0 |
| Manila to Madrid, 1 February 1883 | 82-84 | none of this telegram | 31 of 63 (49.2%) | 8 | 20, and the surname | 2, and *puedo* |
| Madrid to Manila, no. 298 (197 on arrival), 14 July 1883 | 111-112 | written over 18 of the words | 26 of 47 (55.3%) | 3 | 17, six of them with the printed decree | 1 |

[Transcription](transcription.txt) · [key](key.tsv) · [every word with its basis](words.tsv) · [key output](decryption.txt) · [reading](reading.md) · [English](translation.md) · [texts that fix the code](sources_text.txt)

## What they say

**12 February.** Fixed: something about public order; V.E. is authorised to hand over the command; the Marqués de Campo makes a claim that concerns V.E. and the steamers of the official line, a just one, to be taken into account. Inferred: that it is the *government* that authorises, that the command goes to the *second* in command, that the claim is about the *passage*. The answer of 16 February and Madrid's reply of the 17th, both with clear texts in the file, are about the same things.

**1 February.** Fixed, with the words in clear: eight days ago the Governor General gave an order that concerns an officer, to carry out V.E.'s orders. He has received a report about an estate (*hacienda*, Galende's value), in which a man called Enrique and two Spaniards occur. He is sending an officer out urgently, makes a request about "el mando que tiene" (the command that he has), and speaks of the safety of some place. Inferred, from the alphabet and the sentence: that he had *called* the officer in; that the officer is to be *kept* in his command; that the estate was *attacked*, by *igorrotes*; its name *Santa Isabela* and its owner, the *Compañía Tabacalera*; the *death* of Enrique and the two *settlers*; the *burning* of the houses; the officer's name *Villabrille* and his return to *Spain*. The surname Rocabruna comes from outside the code.

**What the Aparri report says.** On 31 January the governor of Cagayan reported from Aparri, in clear, that "infieles calingas" had come that morning to the estate Santa Ysabel near Ylagan and burnt the house of the tobacco assayer Enrique Rocabruna, a Cuban, who was found dead with a lance in him (image 84; text in [sources_text.txt](sources_text.txt)). In the margin: pass this to Commander Villabrille, who is to come for orders. It names no settlers and no company. It explains what the telegram is about; we do not use it as proof of any code value.

**14 July.** Read from the words written over the groups: the first eleven classes of the draft, the cuadrilleros and those who pay three or more pesos of cédula tax are exempt; a provincial tax of a peso and a half a year is created. Of the first half, without such words, only single words are fixed (*personal*, *individuos*, *obligatoria*). Inferred: personal service *reduced* to *fifteen* days, *not redeemable* in *money*, for *males* from *eighteen* to *sixty*. The two decrees of 12 July 1883 (*Gaceta de Madrid*, 13 July 1883, p. 69) say the same.

## The code

Juan Carlos Galende Díaz was the first to print entries of this book: 24 of them, with the numbers of 1893-98 (*Revista Complutense de Historia de América* 26, 2000, p. 66 n. 49). Brice Dudout worked out 32 groups from two telegrams of 1895 in the [parent folder](../NOTES.md). In 1883 it was the same book with other numbers: those of 1895 are the numbers of 1883 plus 480 from 8200 to 9519, and plus 2400 after that, with 0000-0999 left out in 1883.

- **Values from 1883.** Six telegrams of January and February have clear texts in the same file ([sources_text.txt](sources_text.txt)), and so do several of August. They give nearly all the fixed values in [key.tsv](key.tsv).
- **Galende.** Two of his entries fall in these telegrams: *hacienda* and *enero*. Without his *hacienda* the telegram of 1 February has 30 words.
- **Order.** 191 of 199 fixed values stand in one alphabetical run. Of the 40 values inferred from alphabet and sentence, 38 stand between their proper neighbours; the same words dealt at random 2,000 times never do better than 6 ([control.py](control.py)). The words were chosen with the alphabet in view, so this shows that they fit, not that they were predicted. The order narrows the choice; the sentence makes it. Numerals, points and the ending 1155 have their own place and are left out.
- **How well such guesses do.** In December four telegrams of August 1883 in the same book were read in this way before their clear copies were opened: of about 73 inferred numbers one was wrong (*éxito* for *espíritu*) and three were near misses. That was news of a mutiny, which is easier to guess.
- **Endings.** The book often has one number for a word in all its forms. Where the clear texts show only another form (*jefes* for *jefe*), the stem is fixed and the ending comes from the sentence: 14 words, marked `°` and not counted ([words.tsv](words.tsv)). One of them is *deberá*: 1155 is known only from *entregaré*, and *debe* would fit as well. *Puedo* is not counted either: the key gives *pueda* and *do*.
- ***Seguridad*** is counted from the telegram of 10 August, no. 177. There the cipher has *es* 4874 *que*, and the clear copy *hai seguridad que*.

## How the reading of 1 February came about

The code book was built first, from the pairs above. The telegram was then read by alphabet and sentence, and the reading was written down before we searched for the event. It was not fully blind: our own notes on the film already had one line on the Aparri report (an attack by Calingas in Isabela, a house burnt), and we had that line before us when we wrote the reading. Its full text, with Santa Ysabel, Rocabruna and the order to Villabrille, was read only afterwards. The name Villabrille had been half read on the cover of the file (image 81). The surname does not come from the code. Its first source is a local history, where we met it as "Rocabruno": a [web page on the history of Isabela](https://anghistorya.blogspot.com/2018/08/political-historical-of-province-of.html) that names no source of its own. The Aparri report, read later, has "Rocabruna".

We also listed 36 inferred values to test them on other telegrams ([stamped_values.tsv](stamped_values.tsv)). Result: 0 confirmed, 0 contradicted, 32 untested because they stand nowhere else, and 4 that agree with clear texts which we already had. *Hago* is counted because the draft of 16 February gives *tengo*.

For July, the first lines were read before we looked up the decree, but we knew that the reform of 1883 had cut the service from forty days to fifteen. *Distinción*, *nacionalidad*, *padrón*, *polistas*, *déficit* and *presupuesto* came afterwards, with its text. *Cuadrilleros*, guessed from the decree, turned out to be written over the groups.

## Remaining gaps

- **8911** (1 February), after *Santa Isabela*: a word between *bas-* and *Blanco*. If 8202 before it is the preposition *a*, then perhaps *a beneficio de la Compañía*. Not settled.
- **8476** (1 February): "con urgencia para ... a dicho jefe", between *alguno* and *an-*; *allá* would fit.
- **1271** (14 July): Galende has *enero* for this number. "Impuesto cubrirá enero déficit presupuesto" is not clear to us; *enjugar*, the word of the preamble, would stand in the same place.
- **42 inferred words, 14 endings, *puedo* and the surname**: each needs the code book, or another telegram with a clear text that has the same number.
- **A word across the fold** of the July telegram, above 5875 and 2594, in the hand of the other glosses: one reader has "[?]bracion", another "Hacien-". Not read; a better image would settle it.

Galende cites the book and its telegrams in the Archivo General Militar, Madrid (Ultramar 5321.10 and others). We found no images of them online. The copy of the telegram of 1 February that Madrid received, with its decipherment, was not found.

## Checks

- A second AI reader copied all three telegrams, and the clear texts, without the key, the reading or our copy. Differences and doubtful figures: [readers.tsv](readers.tsv).
- `docs/_replay.py` gives the reading from the key, with every difference marked.
- Searched for an earlier reading: this repository with its issues and pull requests, lists of Zenodo records, the web. Galende (2000), searched in its machine-read text, has neither this telegram nor the Aparri report.
- Independent AI check; no person has compared the readings with the scans.
