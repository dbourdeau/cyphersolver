# Kristianstadsbladet, 1887 to 1893: four printed greetings with the signatures written backwards

Status: read (1 Jan 2027). 13 of 13 cipher words (100.0%) in 4 greetings are exactly what the key gives; 73 cipher signs. Key state: the rule was recovered from the text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5853](https://github.com/dbourdeau/cyphersolver/issues/5853), CC BY 4.0.

## The greetings

Kristianstadsbladet (Kristianstad), among the advertisements. Kungliga biblioteket (National Library of Sweden), Svenska tidningar. The wish stands in clear; only the signature is hidden. Four different senders; no link between them is shown.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 17 February 1887, p. 2 (`1887-02-17`) | 17 Feb 1887 | 5 | 5 | 0 | read | A |
| 13 November 1891, p. 3 (`1891-11-13`) | 13 Nov 1891 | 4 | 4 | 0 | read | A |
| 1 November 1893, p. 3 (`1893-11-01`) | 1 Nov 1893 | 2 | 2 | 0 | read | A |
| 17 November 1893, p. 3 (`1893-11-17`) | 17 Nov 1893 | 2 | 2 | 0 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

The letters run backwards. In 1887 and 1891 the whole line does, so the last word comes first. In 1893 each name does by itself. It is the simplest way of hiding a name, a joke among neighbours more than a secret.

## How the rule was found

The contributor's account (issue #5853, quoted):

> From the letters alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a search of the machine text of Swedish newspapers of 1871 to 1906 (Språkbanken's Kubhist corpus) for words that are Swedish words only when read backwards. The machine text of this paper is poor, so there may be more such greetings in it.
> 2. **Is it the only text?** There are 104 simple ways of writing: 26 shifts and 26 backward alphabets, each with the words forwards or backwards. Words backwards gives 12 words out of 13 in a list of the 30,000 commonest Swedish words and names; the best of the others gives 1.
> 3. **Control.** 200 times 13 Swedish words drawn by their frequency, each set put by lot into one of the 104 ways. Taking the way that gives the most dictionary words named the right one in all 200.
> 4. **Two copies.** Both from the page pictures, the second by a helper of the same model who saw only the cut-out pictures, without key or text. They agree in every sign of the four signatures.
>
> It is the simplest way of hiding a name, a joke among neighbours more than a secret. **Printed before?** I know of no solution in print, and a web search found none.

## Other keys

`bezirksbote1902`, `alreves1908` and `nieuws1893` also write backwards; other papers and people, no link.

## Transcription doubts

- none: the two copies of the contributor agree in every sign of the four signatures.

## Verification

- Each signature turned round by script gives the contributor's text, no letter changed.
- Not checked: the four pages (not opened), the contributor's control. No person who knows Swedish has reviewed the reading.
- `python decode.py --check`: 13 of 13 words, no unmarked difference. `docs/_replay.py kristianstad1887 --check` reproduces.

## Remaining gaps

- none: every cipher word is what the key gives.

## Escalation

- [x] siblings: the contributor searched Swedish newspapers of 1871 to 1906; the machine text of this paper is poor, so there may be more.
- [n/a] clear-pages: nothing but the notice itself.
- [x] known-keys: the same trick stands in three other folders (see above); no link.
- [x] print: no solution found in print or on the web (contributor).
- [n/a] key-rebuild: a rule, complete.
- [n/a] retry: nothing is open.
