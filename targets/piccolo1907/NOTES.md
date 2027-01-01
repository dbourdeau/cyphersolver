# Il Piccolo (Trieste), 15 March 1907: "San Pasquale!", a notice by Coccò with every word written backwards

Status: read (1 Jan 2027). 5 of 5 cipher words (100.0%) in 1 notice are exactly what the key gives; 35 cipher signs. Key state: the rule was recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5857](https://github.com/dbourdeau/cyphersolver/issues/5857), CC BY 4.0.

## The notice

Il Piccolo (Trieste), 15 March 1907, p. 6, rubric "Diversi", notice 3727. Copy in the Internet Archive, item [Piccolo_1907-03-15](https://archive.org/details/Piccolo_1907-03-15). Who the two were is not known.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 15 March 1907, p. 6, notice 3727 (`1907-03-15`) | 15 March 1907 | 5 | 5 | 0 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

Every word is written backwards. The accent of *Coccò* has gone along to the front of *òccoc*. The heading is in clear.

## How the rule was found

The contributor's account (issue #5857, quoted):

> From the letters alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a search of the machine text of Il Piccolo in the Internet Archive for notices whose words are dictionary words only when read backwards.
> 2. **Is it the only text?** There are 104 simple ways of writing: 26 shifts and 26 backward alphabets, each with the words forwards or backwards. Words backwards gives 3 words out of 5 in a list of the 30,000 commonest Italian words (contegno and coccò are not in it); the best of the others gives 1. "Spiegazioni" and "contegno" are long words, so chance is no danger here.
> 3. **Control.** 200 passages of 5 words and about as many letters, taken from the machine text of La Tribuna (Rome), each put by lot into one of the 104 ways. Taking the way that gives the most dictionary words named the right one in all 200.
> 4. **Two copies.** Both from the page picture, the second by a helper of the same model who saw only the cut-out picture, without key or text. They agree in all 46 letters, the two clear words included.
>
> **Printed before?** I know of no solution in print, and a web search found none. Who they were I don't know, and I have not tried to find out.

## Other keys

`piccolo1909` (same paper, other people) writes numbers for letters: another cipher.

## Transcription doubts

- none: the two copies of the contributor and the scan agree in every letter.

## Verification

- The review compared the copy with the scan: no difference.
- Not checked: other issues of the paper, the contributor's control. No person who knows Italian has reviewed the reading.
- `python decode.py --check`: 5 of 5 words, no unmarked difference. `docs/_replay.py piccolo1907 --check` reproduces.

## Remaining gaps

- none: every cipher word is what the key gives.

## Escalation

- [x] siblings: the contributor searched the machine text of the paper in the Internet Archive.
- [n/a] clear-pages: a notice, read as it stands.
- [n/a] known-keys: a rule anybody can see.
- [x] print: no solution found in print or on the web (contributor).
- [n/a] key-rebuild: a rule, complete.
- [n/a] retry: nothing is open.
