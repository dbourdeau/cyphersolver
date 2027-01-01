# Don John of Austria to Alonso de Curiel, Namur, 30 June 1578 (BNE MSS/7549 ff. 99r-102r)

Status: read. 1,178 of 1,247 cipher words (94.5%).
Key state: recovered; two signs have no value.

Madrid, Biblioteca Nacional de España, MSS/7549, ff. 99r-102r
([viewer, images 105 to 109](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=105)).
Contributed by Carlos Ortega (coforfe), with Claude, in issue #5985.
The same volume has two ciphers of Bernardino de Mendoza with Curiel: [mendoza1578](../mendoza1578/NOTES.md) (signs) and [mendoza1579](../mendoza1579/NOTES.md) (numbers). The three share the page `docs/curiel1578.html`.

[Signs](transcription.txt) · [words](words.txt) · [key](key.tsv) · [script and count](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What it says

Curiel was at Calais with the king's money. Gravelines had come back to the king with its governor, La Motte. Don John writes:

- He will not divide his army before 12,000 Italians and the German regiments arrive. But Gravelines must be made safe.
- Four companies were ready to go there. He sends cavalry and infantry of two captains.
- He sends sailors of Amsterdam and wants to have some force at sea.
- He is grateful to "Mos de Gordayn" and has a chain given to his lieutenant.
- La Motte must look after himself: "tratan de ofenderle por diversas vías".
- A secret plan to take a place by surprise goes ahead under La Motte. Gonzalo Gómez and a couple of soldiers in disguise are to look at the ways in. The name of the place is not in the letter.

## The cipher

The drawing gives the consonant. A mark above, below or beside it gives the vowel: a hat is *a*, a tilde below is *e*, an angle on the left is *i*, a 7 on the right is *o*, a small stroke is *u*. Other marks add *r*, *l* or *n*, or double the consonant. A large triangle is *gente*, a value from the sense (five places).

## How it was read

By the contributor's record:

1. Ff. 99r-99v were copied and a table was found by a search with a model of Spanish made from *Don Quixote*. The same table came from four starts.
2. The table was closed. Then the two passages of f. 101r, 674 letters, were copied and read with it.

**The contributor's programs were not run here.** The review made its own control on f. 101r: -1.971 per letter with the table, -3.294 for the best of 500 shuffled tables, and between -2.270 and -1.678 for 100 passages of *Don Quixote*. The statistical validation of this repository (`docs/_validate.py`) passes too.

## Print

CODOIN 51, pp. 178-180, prints the clear text of this letter and marks where the cipher stands. In passage 8 the cipher joins it in mid-sentence: "haciendo grande instancia que | se cumpla vuestras letras … y para mayor | satisfacion vuestra". No text of the cipher passages was found in print. Kervyn de Lettenhove, *Relations politiques*, was not opened.

The hunt of 22 December 2026 had listed this letter and the one of 24 May 1578 as leads from CODOIN 51 (`research/hunt_2026-12-22/print/README.md`).

## Other keys compared

Not the same: gandia1575, zuniga1575, philip1574, and the 1577 cipher of Don John and Escovedo on S. Tomokiyo's page. Cp.30 was compared by its description only.

## Names

Inferred, not checked in another source: Aníbal de Altaemps, Jakob Hannibal von Hohenems; Polviller, Nikolaus von Pollweiler; Gordayn, Gourdan, governor of Calais. **Frandspergh**: the contributor proposes Georg von Frundsberg; not checked, so it is left open.

## Counting

`decode.py` compares signs, key and words: no difference in 116 lines, 3,019 signs. Syllables in the binding, slips of the secretary and signs without a value make a word a hole. The five words "gente" are counted; without them 1,173 (94.1%).

"y [no] lo que se les ordena" (passage 1): the sense asks for *no*, but nothing stands there in the cipher. The reading and the translation follow the cipher.

## Transcription doubts

The signs were not compared with the scans in the review: the library's site refused the request. No person has checked signs or reading. The copyist knew the table when copying f. 101r, and the second look was made with the reading in view.

- line ends in the binding, ff. 99v and 101v - read: completed from the sense, in brackets; checked: image (by the contributor, not in the review), decode; covered, open
- the large triangle turned over after "mil" (f. 99r) - read: not read; checked: image (by the contributor, not in the review), decode; seen once, open
- the mark for a place, twice - read: not read; checked: image (by the contributor, not in the review), decode; open

## Remaining gaps

- syllables in the binding - blocker: needs-physical-access
- the sign after "mil" and the mark for a place - blocker: open-codes

## Escalation

- [x] siblings: Don John to Curiel, 24 May 1578, images 87-90 of the same volume, has the same key (CODOIN 51, pp. 168-171: seven paragraphs in cipher). The contributor read its first lines: "que don Alonso de Sotomayor truyo…, lo que paresce a Mos de la Mota que se deve hazer por aquella parte". **Not transcribed yet: the best next step.** La Motte had the same cipher (CODOIN 51, p. 170).
- [x] clear-pages: no decipherment found in the volume by the contributor
- [x] known-keys: compared, none is the same
- [x] print: CODOIN 51 read for this letter
- [x] key-rebuild: done from the signs
- [x] retry: the contributor looked at the signs twice

## Credits and licence

Signs, key, reading, translation: Carlos Ortega (coforfe), with Claude; texts CC BY 4.0, code MIT; https://github.com/coforfe/carta-curiel-1578. Count, control and `decode.py`: AI agent for the maintainers.
