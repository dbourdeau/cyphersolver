# arziniega1579: Juan de Arziniega to Lope de Arziniega, 19 May 1579, private news with the vowels in figures

Status: read. 432 coded words: 387 exactly what the key gives, 24 more differing only as y for i, 20 marked, 1 unread (`docs/_replay.py`). Read share 0.952 (`research/reading_audit/v10_relabel.py`). `docs/_validate.py` pass.
Catalogue: 7262. The vowel table was first proposed by Vincent Johansson (OrjanLax345) in issue #3560, from the two lines then visible; this folder gives the whole letter.

## The letter

Fundación Museo de las Ferias (Medina del Campo), Archivo Simón Ruiz, ASR, CC, C 47-7: one sheet, written on both sides, with the address. The [museum guide](https://www.museoferias.net/wp-content/uploads/2023/08/ASR_ESP_Ed-Digital.pdf#page=28) shows only its upper edge, behind another letter. The Archive kindly sent images of the whole sheet on 21 December 2026; they are not published here.

Juan writes from Arziniega, in Álava, in the hills behind Bilbao. He writes to Lope de Arziniega; "nuestra madre" (our mother) in the letter suggests that they are brothers. The letter is kept among the papers of the merchant Simón Ruiz of Medina del Campo.

## What it says

- **r1**: he has sent a power of attorney and letters by Bilbao and Laredo (plain). In code: the yellow thread, the satins and the buckskin; Juan de Saracha writes that he has sent on the letters.
- **r2**: Lope is being offered matches. One is the daughter of Juan d'Espinosa; Juan knows the family and likes them well.
- **r3**: on Agustin de Arziniega, Lope is free and need not deal with the matter. They all met at Salinas with "the señor bachiller", who wanted to reopen it. Juan had told Pedro de Muntiano his objections; Agustin said he had heard of them, had nothing more to discuss, and went off complaining that Juan was the one who blocked it.
- **r4**: Agustin still did not want to leave the partnership. Juan agreed on condition that no more than 50U (50 thousand, no doubt maravedis) a year be taken out. He then heard from Muntiano of talk that a daughter would be married off if a chance came (whose daughter is not clear), and answered that he wanted no partnership with a man who would at once draw out his capital. Muntiano asked him to leave it until the deed is discussed in a month's time, when Agustin comes for the year's mind of Pero Ruiz de Muntiano.
- **v1**: Esteban de Uribe has been at Logroño to seek (then in plain) a pardon for a kinsman who killed a man.
- **v2**: many people came that day to the memorial service of Ysabel de Ffets (the name in plain); the rest, on her estate, on Andresa de Santa Coloma near her confinement, and on Pedro de Santa Coloma, who cannot pay, is plain.
- **v3**: their mother is well; Juan has given her the 4 ducats, and Lope is to have them paid at home with the 161 reales of the inquisitor.

The code covers what would hurt if a carrier read it: a marriage offer, a quarrel over a partnership, a pardon for a killing, sums of money. It would stop a glance, not a determined reader.

## The code

| a | e | i, y | o | u |
|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 |

Every consonant is written as itself, and words are divided. In his hand 1 is a bare stroke, 2 is like z, 3 like a z with a tail, 4 like q, 5 like a long s. He keeps ordinary abbreviations inside the code: dh4 (dicho), nr4 (nuestro), p4rq (porque). He changes between code and plain in mid-sentence, once in mid-word: "en" plain, "pezar" in code.

## How it was read

1. The coded lines were copied from the images and read with the five values; every line gives connected Spanish.
2. Every coded line was then copied again, sign by sign, from enlarged strips. That copy is `transcription.txt`. One reader (Anthropic Claude), not blind.
3. `replay.py` applies the key; its output is `decryption.txt`. `reading.md` adds punctuation, capitals and the plain passages.

The table was already on record in catalogue entry 7262 (Vincent Johansson, issue #3560) before the full images arrived. What is new here is the full transcription and reading, and the proof that the table holds for the whole letter.

## Transcription doubts

- r4 ?32s2 (recto) - read: [..]; the first sign is written over another: hiziese or quisiese; the contributor could not tell either; checked: image, decode.
- r3 1rz1 (recto) - read: Arz[inieg]a; short form with the last letter raised and a long stroke; the contributor sees "Ari, then a stroke"; checked: image, decode.
- r4 rr5?z (recto) - read: Rru[i]z; the fourth sign is covered by a stroke from the line above; checked: image, decode.
- v1 p2z?r (verso) - read: pez[a]r; the vowel is corrected and blotted; checked: image, decode.
- v1 m5nt4 (verso) - read: Munt[ian]o; short form with a line and a raised 4; the full name is written five times on the recto; checked: image, decode.
- r3 q51s32r4n, r4 q51s4, r4 1q51, r3 s1l1n1s - read: quisieron, quiso, aqui, Salinas; a single stroke (1) where 3 is expected; marked; checked: image, decode.
- r3 po4 (recto) - read: po[r]; he wrote a plain o and then the figure; checked: image, decode.
- r3 torn1r (recto) - read: tornar; plain o inside a coded word; checked: image, decode.
- r3 m2 d2j4 (recto) - read: me dejo, as written; me dijo (told me) is meant, and he writes d3j4 two lines later; checked: image, decode.
- r4 1 5n m2s (recto) - read: a un mes; the 1 has a hook; checked: image, decode.
- r4 50U (recto) - read: 50 thousand; the contributor confirms the 5; checked: image, decode.

Four words in the plain passages are also doubtful and marked (?) in `reading.md`: the first name of the Ffets heir, "obligacion", "Medina de Rio(seco)" and "Torib Bina".

## Human check

On 27 December 2026 William L. L. Williams V looked at six places on the images (not blind; known examples beside each). He confirmed 50U, 161, Ffets and the hooked 1 in "a un mes", saw "Ari, then a stroke" in the short form of Arziniega, and could not tell hiziese from quisiese.

## Remaining gaps

- r4 ?32s2 - blocker: illegible; the sense does not change.

## Escalation

- [x] siblings: the Archive was asked about other letters with this code; it says it may hold more, none seen yet.
- [x] clear-pages: the plain half of the letter read in full; it names the same people and carries on the coded sentences.
- [x] known-keys: the vowel table of issue #3560 is the key.
- [x] print: the museum guide shows part of the letter as an example of cipher writing and gives no reading.
- [x] key-rebuild: all five values used throughout, 432 words, with no second value.
- [x] retry: every doubtful word looked at again on enlarged strips after the key was fixed.

## Statistical validation

`docs/_validate.py` (27 Dec 2026), on `validation.tsv` (1,623 units, the key's own output; written by `mk_validation.py`), model es-golden-age: **pass**. Key -2.142 per letter; 200 random keys -5.698 (z = 6.0); shuffled refit best -3.492 (z = 47.0); the annealer from a random start reaches -2.123. Most units are consonants written as themselves, so the real evidence is the connected Spanish.
