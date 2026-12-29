# Philip III about Carlos Roca, April 1610: two letters in the cipher of anover1610 (BNE Mss/775, ff. 294r-v and 298r-v)

Status: in progress. Letter 2 read, with its clear copy of the time; letter 1 read in part (123 of 147 words, 83.7%).
Key state: the key of [anover1610](../NOTES.md) (Alberto Garvía García, Damien Bauchau, Brice Dudout) with 27 rows for these letters.

Madrid, Biblioteca Nacional de España, Mss/775, papers of the Count of Fuentes, vol. 2
([viewer, images 297-302](https://bnedigital.bne.es/bd/es/viewer?id=7724863e-fb85-4429-b04b-6184d1052a87&page=297)).

| | leaf | what | cipher groups | words sure |
|---|---|---|---|---|
| Letter 1 | f. 294r-v | undated, unsigned: how to answer the man sent by Carlos Roca; three phrases in clear | 325 | 123 of 147 (0.837) |
| Letter 2 | f. 298r-v | Philip III to Carlos Roca, Valladolid, 10 April 1610, with a note of Andrés de Prada | 512 | 211 of 232 (0.909) from the signs; 228 with the clear copy |
| Copy | f. 296r-v | letter 2 and the note in clear, in a hand of the time | - | - |

Files: [letter 1](transcription_letter1.txt), [letter 2](transcription_letter2.txt), [clear copy](period_copy_letter2.txt), [added values](key_additions.tsv),
[script](decode.py), key output [1](decryption_letter1.txt) and [2](decryption_letter2.txt), division into words [1](words_letter1.txt) and [2](words_letter2.txt),
[reading](reading.md), [English](translation.md).

## What they say

A man has come to court for Carlos Roca. The king orders that Roca go to the Count (of Fuentes, governor of Milan) and tell him everything. Roca has asked for
three things. The king will protect him and those who come with him, he will not hand them over, whatever the King of France asks, and the
Inquisition does not inquire into what happened outside the king's lands. A reward will follow the service. Prada's note says that the signed original stays in Spain,
for fear that it is seized while Roca is in Italy. Who Carlos Roca was is not known to us.

## How it was read

Carlos Ortega (issue #4479) first rebuilt a table from Mss/8695 f. 40, whose clear text is bound beside it, and tested it on letter 1 and then
on letter 2, each time with the prediction saved before (contributor's record). The clear copy on f. 296 was found after that: the contributor’s table gave 0.673 of its letters,
the best of 200 shuffled tables 0.253. Then he found that this is the cipher of `anover1610`, published before, and said so in the issue.

At the review the key of `anover1610` was used instead of his table, as it stands in `../key.tsv`. Without any change it gives 0.783 of the letters of the
clear copy in order; the best of 200 shuffled keys gives 0.384 (`decode.py --test`; not a sealed test, the text was known). So the identification is certain.

Values added here (`key_additions.tsv`):

- **From the clear copy of letter 2:** `17` d, `230` Su Magestad, `36` x (all three were noted as wrong in `../key.tsv` on 23 Dec 2026), `85` agora, `255` vuestra, `del` conde,
  `bu` como, `60` po, `mi` i, `d` mo, `S:` qui, `3` s, `par` razon, `xil` gi, `cax` Emperador and others.
- **From letter 1 only:** the g with a long tail (`G`) is *s*, not *que*: "avisos", "tres cosas", "demas", "dichos reynos". `i` is *cho* ("el dicho Carles").
- **Doubtful, counted as holes:** `gli` ningun, `gelt?` manda, `l` mu, `136?` Italia.
- `gol` = ministro and `xul` = gu, already in `../key.tsv`, give "ministro tan principal" and "ninguno", "asegurar".

`../key.tsv` is not changed here.

## What was checked

- **Version 2 of the signs (28 December 2026, issue #4479).** The contributor went back to the images. In letter 2 a whole line had been left out after r06; it is now r06b, "esto al que decis que vuestros predecesore-", as in the clear copy. The review compared this line with the contributor's crop (`docs/img/carta2_renglon_r06b.jpg` in the repository of the contributor): the 17 signs agree. In letter 1, r10 `11` is `15` ("se haga"), r02 `51` is `55?` ("[n]ombre"), and v01 is `G.? 30 bu 35 33 11?`, still without sense. `pa` and `con` read as before. These places of letter 1 were not compared with the image by the review.
- The contributor also tested `17` = d and `85` = agora: both raise the match of the table with the clear copy. `G` = s, `gol` = ministro and `i` = cho occur only in letter 1 and cannot be tested. `xul` = gu lowers the match a little in letter 2; it fits "ninguno" in letter 1.
- The scripts give the committed output again. Apart from line r06b the signs were not compared with the scan. No person has checked signs or text.
- `C_` and `220_` in letter 2 r07 are underlined, which cancels a sign in this cipher; `pan` (*Rey*) is not (seen by the contributor, and by the review on the crop). So the line reads
  "al Rey [mi señor, cancelled] Emperador mi señor". The last group is cut by the edge: `C 22` and part of a third figure, taken as `C 220` = *mi señor*, as in the copy.
- The contributor's third letter (Mss/8695, image 16 = f. 13, 21 Feb 1610) is already in `../contributor_dudout_bne8695` with its clear leaf; it is not filed again.

## Prior work

The printed inventory of the library (vol. II, Mss/775, item XLIII nos. 2 and 4) lists the two cipher letters, "para enviar a Milán"; they stood in this
project's list of 22 Dec 2026 as not yet seen (`research/hunt_2026-12-22/inventories/held.json`). The contributor found no earlier reading. A web search on 27 Dec 2026 for Carlos Roca with Fuentes and Prada found nothing. The library's catalogue text, DECODE and the
printed correspondence of Fuentes were not checked.

## Remaining gaps

- Letter 1: 24 words, with `pa`, `con`, `08?`, `T?`, `50~?` and the six signs of v01 - blocker: workable; a copy of the signs by a second reader
- Letter 1: signs copied `51`, `15`, `xal`, `40` where the word needs another value (vinieren, podran, seguros) - blocker: workable; the same
- Letter 2: `1?`, and the line ends of f. 298v in the inner margin - blocker: illegible

## Escalation

- [x] siblings: the letters of `../contributor_dudout_bne8695` are in the same key; other leaves of Mss/775 not searched for cipher
- [x] clear-pages: f. 296r-v is the clear copy of letter 2; none found for letter 1
- [x] known-keys: `../key.tsv` fits; `fuentes1605` and `vivas1610` do not (looked at by the contributor)
- [ ] print: the correspondence of the Count of Fuentes not checked
- [x] key-rebuild: values added from the clear copy
- [ ] retry: a copy of letter 1 by a second reader (three places looked at again by the contributor, 28 December 2026)

## Provenance and licence

Signs, clear copy, first table, first reading: Carlos Ortega (coforfe) with Claude Code, issue #4479 and https://github.com/coforfe/cartas-milan-1610, texts CC BY 4.0, code MIT.
Key: Alberto Garvía García (CC BY 4.0), Damien Bauchau, Brice Dudout. Added values, count and translation: AI agent for the maintainers.
