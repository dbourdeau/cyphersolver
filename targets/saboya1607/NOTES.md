# The Duke of Savoy to Philip III, Rivoli, 28 April 1607 (BNE Mss/1492, f. 299)

Status: in progress. F. 299r read in part: 127 whole words, 480 of 888 letters (54.1%). F. 299v decoded, not read.
Key state: recovered (29 signs, every sign with a value); the copy or our signs are faulty.

Catalogue 11984. Madrid, Biblioteca Nacional de España, Mss/1492, f. 299r-v ([scan](https://bnedigital.bne.es/bd/es/viewer?id=f2a609a2-4b06-4c18-8437-000108900d64&page=302), images 302-303). A chronicler's copy, not the original: 39 lines, 888 signs on f. 299r and 473 on f. 299v, with words in clear among them. The beginning and the end of the letter are in clear.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What it says, as far as it is read

The clear beginning speaks of the pope's dangerous illness (contributor's report). In cipher the duke seems to write of the choice of a pope. Serafino, Verona and Baronio are trusted by the party against that of *Jusepe*. Cardinal Aldobrandino is in bed with a continuous fever. Among those already put forward, creatures of Aldobrandino, it will be easy to have one chosen, and Aldobrandino would agree to Cardinal Gimnasio (Ginnasi, nuncio in Spain 1600-1605) more than to any other.

## Key

- One sign for each letter, with two or three signs for *a, e, l, n, o, r, s, u*; words run on; *h* seems to be left out.
- Words in clear stand among the signs: *Jusepe* (ten times, perhaps the king), *aumenta*, *a cuenta*, *azer*, *ples*, *quan*. Their meaning is not known.
- It is not the duke's cipher of 28 December 1606 to the Duke of Nemours, which S. Tomokiyo describes (cryptiana, savoy2.htm): that one has numbers for syllables and words.

## How it was found

Carlos Ortega (coforfe), with Claude Code, set f. 299v aside, solved f. 299r by annealing with letter statistics of *Don Quixote*, checked each sign on the photographs, and tried the table once on f. 299v. The three predictions were met.

## What was checked

- The review applied the key to all 39 lines: 1,361 signs, 29 shapes, the same output as the contributor's.
- The repository's Spanish model gives -2.57 per letter on f. 299r and -2.99 on f. 299v; the best of 500 shuffled tables gives -4.65 and -4.53. So the key is right, and the text it gives has many wrong letters, more on f. 299v.
- Count for f. 299r: 480 of its 888 letters stand in words that the key gives whole.
- **A second copy, made blind** (contributor, 28 December 2026): another AI session copied ff. 299r and 299v from the photographs without seeing the first copy or the key ([copy](https://github.com/coforfe/carta-saboya-1607/blob/main/resultados/transcripcion_v2_ciega.txt), CC BY 4.0). Counted again by the review: the two copies agree in 76% of the signs as named and in 91% once six names of signs are matched (the contributor chose the matches after seeing both copies), and in 93% of the letters that the key gives (92% on f. 299v).
- On f. 299v the blind copy gives better Spanish than the first: -2.59 per letter with the repository’s model, against -2.99; the best of 500 shuffled tables gives -4.37. By the contributor’s test 42.8% of its letters fall inside words of *Don Quixote*, against 32.3% for the first copy and at most 19.1% for 1,000 shuffled keys. So the text of f. 299v does not come from a copyist who knew the key. Places where only the blind copy gives words: *no seria que de grandis[...]* (v02), *y los de ytalia* (v05), *si no son de los alemanes* (v07).
- The blind copy is not merged with the first, and the count is unchanged. Neither copy was compared with the scan by the review. No person has checked the signs or the reading.

## Guesses not used in the reading

Made by the review from the key output: *serrurfe* (299r.13) for *seruirle*; *asegurue* (299r.12) for *asegure*; *siemere* (299r.12) for *siempre*; *noades* (299v.03) for *nouedades*. The contributor looked at the four places on the image, enlarged 3 to 7 times (27 December 2026, issue #4274, [figure](https://github.com/coforfe/carta-saboya-1607/blob/main/docs/img/conjeturas_4274.jpg)): the signs are as transcribed. So each guess needs a slip on the paper, by the encipherer or by the copyist. They stay outside the count.

## Prior work

None found by the contributor. Archives and printed editions were not checked. The original sent to the king was not looked for (Archivo General de Simancas is the place to try).

## Transcription doubts

- the hooked s = *p* and the 5 = *e* - read: two signs; checked: image, decode (by the contributor); first taken for one
- the blots at 299r.15, 299r.19, 299v.07 and 299v.10 - read: not read; checked: image, decode; open

## Remaining gaps

- f. 299r, about 100 words not understood or put right - blocker: workable (compare the similar small signs again on enlarged images)
- f. 299v, phrases only - blocker: workable (settle on the image the places where the two copies differ; the blind copy is the better one there)
- the words in clear, *Jusepe* and others - blocker: open-codes

## Escalation

- [ ] siblings: other letters of the duke in the volume not looked for
- [x] clear-pages: no clear copy reported
- [x] known-keys: the cipher of 1606 (Tomokiyo) is another system
- [ ] print: archives and printed editions not checked
- [x] key-rebuild: every sign has a value
- [ ] retry: a second copy blind to the first was made on 28 December 2026 by another AI session; still to do: one text from the two copies, with the image

## Provenance and licence

Transcription, key, reading and translation: Carlos Ortega (coforfe) with Claude Code, issue #4274, CC BY 4.0 (https://github.com/coforfe/carta-saboya-1607).
