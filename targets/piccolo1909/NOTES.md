# Il Piccolo (Trieste), 23 May 1909: "Ora e sempre", an address in nine numbers

Status: read (31 Dec 2026). 8 of 9 cipher words (88.9%) in 1 notice are exactly what the key gives; 55 cipher signs. The floor for short texts is used (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5777](https://github.com/dbourdeau/cyphersolver/issues/5777), CC BY 4.0.

## The notices

Il Piccolo (Trieste); Internet Archive.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 23 May 1909 | 8 | 9 | 8 | 1 | read (floor) | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

One number for one letter, 1 to 24, in an order with no visible plan. The numbers of a word stand together without a mark, each word in brackets. The full table is in `key.tsv`.

## What was happening

Under the heading "Ora e sempre" (now and always) somebody gives an address for a meeting: Massimo d'Azeglio no. 24, first floor, middle door. Around it stand clear notices of the same pair (25 April, 21, 28 and 30 May), found by the contributor and not opened by the review.

The contributor's account (issue #5777, quoted):

> 23 May 1909. Italian. The heading "Ora e sempre" (now and always) is the couple's sign; it was the motto of Mazzini's Giovine Italia, as the paper itself told a reader on 2 August 1909. Two days before, the writer had found a place to meet: "Ho trovato! Magari per un attimo. Abbi coraggio, pensa a me." The coded notice gives the address. Five days later the writer asks: "Ripetimi esattamente in lettere ciò ch'io scrissi in cifre, onde evitare malintesi", repeat to me exactly in letters what I wrote in cipher, to avoid misunderstandings.

Outside support:

- An advertisement in the same paper of 15 June 1909, p. 6, offers a room at "Massimo d'Azeglio 24, primo, sinistra": the same street, number and floor.

## How the key was found

The contributor's account (issue #5777, quoted; the review did not repeat these runs):

> From the cipher text alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by a machine search of the paper's machine text (Internet Archive) for lines of figures among the private notices of 1908 to 1915.
> 2. **First by hand.** Seven of the nine words end in 15, so 15 is o; 6.1.20.20.9.6.15 and 19.14.9.6.15 then give "massimo" and "primo", and "numero", "piano", "porta" and "mezzo" follow without a new choice. "d'Azeglio" uses 24 (z) from "mezzo".
> 3. **Then by a program that knew none of this.** It takes every way of cutting the rows into numbers up to 26 (the key as found uses none above 24), which gives 2, 6, 20, 1,344, 16, 8, 24, 1 and 8 ways for the nine words, tries every word of a list of 150,000 Italian words that fits, and looks for the best joint choice under one table, two words at most left open. Its best answer is "massimo ? numero ? piano primo porta di mezzo" (score -89.8). The nearest others change one short word ("porca" for "porta", "ci" for "di"). The best answer that shares no word with it scores -117.4 and is nonsense ("massime ? ? ? piace prime perda ti molle"). The two open words are "d'Azeglio", a name the list lacks, and the misprinted "ventiquattro".
> 4. **Control.** 60 passages of nine words and 50 to 70 letters from the same paper of 1908, each put into a random table and written without dots: in 50 the program gets at least seven of the nine words right, in 40 all nine. The other ten were stopped by a time limit of four seconds and gave nothing.
> 5. **The writer confirms it was a cipher** in the notice of 28 May.
> 6. **The address existed.** After the reading was finished I looked for it in the paper's own small advertisements of 1909. On 15 June, p. 6, a room-mate is wanted: "Compagno di stanza cercasi. Massimo d'Azeglio 24, primo, sinistra" (first floor, left door). The machine text has the house on three more days, 12 May ("Massimo d'Azeglio 24, I."), 25 July and 1 August. So street, number and first floor are right, and a landing with a left door may well have had a middle one.
> 7. **Two copies.** The first was made from the page picture. The second was made by a helper of the same model who saw only the cut-out picture, without key or text. The two agree in all nine groups and all 90 figures. The helper marked four figures as possible look-alikes, each time judging the printed reading the surer one: the seventh of (71241032915), 3 or 8; the seventh of (191514211), 2 or 8; the fourth and the sixth of (610242415), 2 or 3 and 2 or 8.
>
> **Printed before?** I found no answer in letters and no report in the paper's machine text of 1 April to 31 August 1909 (153 issues), nothing on Klaus Schmeh's blog, nothing in the Werchota.ai collection of solved love notices, and nothing by two web searches. Who they were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Remarks on signs and counting

- The rows of figures can be cut in more than one way; the cut is made by the sense.

## Verification

- The review opened the scan of 23 May 1909: all 90 figures agree. It also opened the advertisement of 15 June 1909.
- `python decode.py --check`: 8 of 9 words, no unmarked difference. `docs/_replay.py piccolo1909 --check` reproduces.
- `docs/_validate.py piccolo1909`: too short for the letter test.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- ventiq[u]attro: 1 word - blocker: needs-physical-access; 10 (e) is printed where 18 (u) belongs.

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
