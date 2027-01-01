# El Liberal (Madrid), 12, 13 and 15 December 1910: Gabriel to María, in figures and letters with a dummy sign before every word

Status: read in part (1 Jan 2027). 129 of 171 cipher words (75.4%) in 3 notices are exactly what the key gives; 1051 cipher signs. Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5850](https://github.com/dbourdeau/cyphersolver/issues/5850), CC BY 4.0.

## The notices

El Liberal (Madrid), small advertisements on p. 4. Biblioteca Nacional de España, Hemeroteca Digital, ISSN 2174-6648. Gabriel writes to a woman whom he calls María. Her name stands in cipher at the head of each notice.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 12 December 1910, p. 4 (`1910-12-12`) | 12 Dec 1910 | 12 | 9 | 3 | read | B |
| 13 December 1910, p. 4 (`1910-12-13`) | 13 Dec 1910 | 33 | 19 | 14 | read in part | B |
| 15 December 1910, p. 4 (`1910-12-15`) | 15 Dec 1910 | 126 | 101 | 25 | read | B |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

The first sign of every word is a dummy, a figure from 1 to 8. After it one sign stands for one letter: 6, 7, 8, 9, g are a, e, i, o, u, and the consonants follow in their order as h to z and then A to E. A sign like a per cent sign repeats the letter before it. A capital S stands for the small s (n) three times on 15 December. The table is in `key.tsv`. C for x rests on the plan alone: *próximo* is misprinted each time.

## What is in them

In the notice of the 13th Gabriel says that he will print the key on the 15th. On the 15th he does not. He repeats the notice of the 13th "corrected", because the printer had spoiled it. The two printings mend each other in sense, but both are in cipher, so neither counts as a clear copy and the holes stay.

"The two in yesterday's Liberal" can be checked: on 12 December the paper has two notices by Gabriel, the short one here and one in another key (`elliberal1910currita`).

## How the key was found

The contributor's account (issue #5850, quoted):

> From the signs alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the paper's machine text (Hugging Face, PleIAs/Spanish-PD-Newspapers, 19,841 issues of El Liberal) for words in which figures and letters alternate. In the 300 issues from September 1910 to June 1911 this key turns up only on these three days.
> 2. **Is it the only text?** A solver that knows nothing of the key (any sign may be any letter; it scores Spanish words and letter sequences) gives, with the first sign of each word left out, this same table; the only sign it has otherwise is ñ, which comes twice (it takes g for j). With the first sign left in, with the last left out instead, or with the words turned round, the best it can do is far worse: -3.06, -3.43 and -3.41 a letter against -2.16.
> 3. **Held back.** Given the notice of the 15th alone, the solver's table, used unchanged, turns 9 of the 12 words of 12 December and 20 of the 33 of 13 December into the right words, letter for letter; the others are the misprinted ones.
> 4. **Control.** 51 passages of 171 words from the same paper of December 1910, each put into a fresh random key of the same kind, with a dummy before each word and one sign in nineteen set wrong, as in the notices. The solver read all 51 (at least 92% of all letters right, the wrong signs included), and in all 51 it was the layout with the first sign left out that scored best.
> 5. **Two copies.** Both from the page pictures, the second by a helper of the same model who saw only cut-out pictures in mixed order, without key or text. They agree in 1,067 of 1,083 signs (98.5%). Where they differ and the print doesn't decide, the word is a hole (three words: 4gs8j9 on the 13th, 5j9rvy7sk8zA7 and the second 2v7sz6r87sA9 on the 15th).
>
> **Printed before?** The paper gave no key and no answer in the months I searched. There is nothing on Klaus Schmeh's blog and nothing by web search.

## Other keys

Not the key of `elliberal1908`, `elliberal1909`, `elliberal1910fb` or `elliberal1913`. Gabriel's second key has its own folder, `elliberal1910currita`: another cipher.

## Transcription doubts

- 4gs8j9 (13 December), 5j9rvy7sk8zA7 and the second 2v7sz6r87sA9 (15 December) - read: unico, comprendiste, pensamiento, kept as holes; checked: image, decode, transcription; the two copies of the contributor differ and the print does not decide.
- S (15 December, three times) - read: n, as the small s; checked: image (contributor), decode; without these three words the notice has 98 of 126 (77.8%), the same state.

## Verification

- His table gives his printed output for all 171 words.
- State of 13 December: the contributor had left it out by the older 60% rule; by the rule of 1 January 2027 it counts as read in part.
- Not checked: the page pictures (the library's viewer was not opened), the contributor's solver and control runs, other issues of the paper. No person who knows Spanish has reviewed the reading.
- `python decode.py --check`: 129 of 171 words, no unmarked difference. `docs/_replay.py elliberal1910maria --check` reproduces.

## Remaining gaps

- 14 words of 13 December and 27 misprinted words of the other two - blocker: illegible; misprints of the paper: a wrong, missing or damaged sign; no other copy is known
- 4ao (15 December) - blocker: too-short; the date of the next notice; a and o have no value in the key

## Escalation

- [x] siblings: the contributor searched 300 issues from September 1910 to June 1911; the key turns up only on these three days.
- [n/a] clear-pages: a newspaper notice; no clear copy.
- [x] known-keys: not the key of the other El Liberal folders.
- [x] print: no key or answer printed in the months searched (contributor).
- [x] key-rebuild: every sign that occurs more than once has a value.
- [x] retry: every misprinted word was tried again with the whole key and with the second printing.
