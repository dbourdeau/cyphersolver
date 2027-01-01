# El Liberal (Madrid), 12 and 17 December 1910: Gabriel to Currita, in the figures of the word PORTUGALES

Status: read in part (1 Jan 2027). 47 of 65 cipher words (72.3%) in 2 notices are exactly what the key gives; 423 cipher signs. Key state: recovered from the cipher text alone; key word PORTUGALES.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5851](https://github.com/dbourdeau/cyphersolver/issues/5851), CC BY 4.0.

## The notices

El Liberal (Madrid), small advertisements. Biblioteca Nacional de España, Hemeroteca Digital, ISSN 2174-6648. Gabriel writes to Currita, the woman whom he calls María in his other key. Both notices name that key by its heading, 5r6y86, which is *María* in it. Those two places are not counted as cipher words here.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 12 December 1910, p. 4 (`1910-12-12`) | 12 Dec 1910 | 24 | 20 | 4 | read | A |
| 17 December 1910, p. 6 (`1910-12-17`) | 17 Dec 1910 | 41 | 27 | 14 | read in part | B |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

The first sign of every word is a dummy. Then 1 2 3 4 5 6 7 8 9 0 stand for P O R T U G A L E S, ½ for n and ¼ for m. All other letters stand for themselves. ")" is a 0 of which only the right half has printed; it is given the value of the 0 and occurs five times. The table is in `key.tsv`.

## What is in them

"I also write to you in this issue" can be checked: the same page of 12 December has Gabriel's short notice in the key María (`elliberal1910maria`).

*Contestación a mía* and *con tres antelación* are as the key gives them; the word *days* in the English is supplied.

## How the key was found

The contributor's account (issue #5851, quoted):

> From the signs alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the paper's machine text (Hugging Face, PleIAs/Spanish-PD-Newspapers, 19,841 issues of El Liberal) for words in which figures and letters alternate. In the 300 issues from September 1910 to June 1911 this key turns up only on these two days.
> 2. **Is it the only text?** A solver that takes the letters as they stand and may give each figure and fraction any letter finds this same table in full, all twelve values, with the first sign of each word left out. With the first sign left in, with the last left out instead, or with the words turned round, the best it can do is far worse: -3.63, -4.06 and -4.08 a letter against -2.34. That its ten values spell a word in the order of the figures was seen only afterwards.
> 3. **Held back.** Given the notice of the 17th alone, the solver's table, used unchanged, turns 20 of the 24 words of 12 December into the right words, letter for letter.
> 4. **Control.** 50 passages of 65 words from the same paper of December 1910, each put into a fresh random key of the same kind, with a dummy before each word and one sign in seventeen set wrong, as in the notices. The solver read all 50 (at least 91% of all letters right, the wrong signs included), and in all 50 it was the layout with the first sign left out that scored best.
> 5. **Two copies.** Both from the page pictures, the second by a helper of the same model who saw only cut-out pictures in mixed order, without key or text. They agree in 412 of 434 signs (94.9%); most of the differences are i against 1 and the broken 0. Where they differ and the print doesn't decide, the word is a hole (4132y9c47d7).
>
> **Printed before?** The paper gave no key and no answer in the months I searched. There is nothing on Klaus Schmeh's blog and nothing by web search.

## Other keys

Another cipher than `elliberal1910maria` (same writer, same week), so another folder. Not the key of `elliberal1908`, `elliberal1909`, `elliberal1910fb` or `elliberal1913`.

## Transcription doubts

- ")" (five times, 17 December) - read: a broken 0, s; checked: image, decode, transcription; it is always the same broken type. Without these five words 17 December has 22 of 41 (53.7%), the same state.
- i against 1 (6¼i7, 44i, 4id7, 2¼i) - read: i; checked: image, decode, transcription; the two look nearly alike in this type and the other letters of the word ask for i.
- ½ (cariño) - read: ñ as n; checked: image (contributor), decode; the key has no sign of its own for ñ.
- proyectada (4132y9c47d7, 17 December) - read: proyectada, kept as a hole; checked: image, decode, transcription; the two copies differ.

## Verification

- His table gives his printed output for all 65 words; the damaged sign in dd90i6½7¡4e has no value here.
- Not checked: the page pictures (the library's viewer was not opened), the contributor's solver and control runs. No person who knows Spanish has reviewed the reading.
- `python decode.py --check`: 47 of 65 words, no unmarked difference. `docs/_replay.py elliberal1910currita --check` reproduces.

## Remaining gaps

- 18 words with a misprint or a damaged sign - blocker: illegible; the printer set o for 0, another wrong sign, or the type is broken; no other copy is known

## Escalation

- [x] siblings: the contributor searched 300 issues from September 1910 to June 1911; the key turns up only on these two days.
- [n/a] clear-pages: a newspaper notice; no clear copy.
- [x] known-keys: not the key of the other El Liberal folders.
- [x] print: no key or answer printed in the months searched (contributor).
- [x] key-rebuild: the key is complete: all ten figures and both fractions.
- [x] retry: every misprinted word was tried again with the whole key.
