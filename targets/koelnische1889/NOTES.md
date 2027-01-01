# Kölnische Zeitung, 13 March 1889: "Kux", two ciphers in one notice

Status: read (31 Dec 2026). 5 of 6 cipher words (83.3%) in 1 notice are exactly what the key gives; 45 cipher signs. The floor for short texts is used (fewer than 40 cipher words, at most 2 holes; README Conventions). Key state: recovered from the cipher text alone.

Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6: [issue #5749](https://github.com/dbourdeau/cyphersolver/issues/5749), CC BY 4.0.

## The notices

Kölnische Zeitung (Cologne); ULB Bonn, zeitpunkt.nrw.

| Date | Page | Cipher words | Exactly as the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 13 March 1889 | 8 | 6 | 5 | 1 | read (floor) | A |

The grade is that of the PR review (an AI agent, not a person).

## How the cipher works

Letters: each is replaced by the one before it in the alphabet. Numbers: 1 to 13 run through every second letter from a, 14 to 25 through the letters left over. The full table is in `key.tsv`.

## What was happening

The writer warns somebody against the tricks of "Itzig", asks for silence and promises to call under the word "Mode". "Itzig" is a name, a short form of Isaac, and in the 19th century also a jibe at Jews; who is meant is not known. The contributor found a notice in clear of 22 March 1889 under the heading "Mode." which says that a letter has gone off.

The contributor's account (issue #5749, quoted):

> 13 March 1889. German, mostly in clear. "Kux" (a mining share) is the word the two use as the heading of their notices; it stands over clear ones as well. The writer warns the other of somebody's tricks, asks for silence, and promises to call "under Mode". Nine days later a clear notice under the heading "Mode." says that a letter has gone off today to be called for at the post office.

Outside support:

- The numbers are only 20 signs. What supports the reading is the word "Mode" and the notice in clear of 22 March 1889 with that heading (contributor).

## How the key was found

The contributor's account (issue #5749, quoted; the review did not repeat these runs):

> From the cipher text alone. No decipherment was seen before, and none is known to me.
>
> 1. **Found** by reading, by eye, a machine-made list of rows of small numbers in private notices in the paper's machine text. The three groups of letters fell at once to a shift by one.
> 2. **Key search for the numbers.** I scored all 10,822 regular number alphabets I could think of (in order from any start, backwards, in steps, odd and even halves, neighbours exchanged, alphabets of 23 to 26 letters) with a German model of five letters on the numbers alone. This key is first at -0.89 a letter: "itzig zutaeuschen mode". The second (-1.14) is the same alphabet with one letter fewer and gives "itzig zutaeuschem lnde"; the first different text has -1.44.
> 3. **Control.** 40 passages of 20 letters from the same paper of 1889, each put into a random one of the 10,822 alphabets: the true text is first 37 times.
> 4. **Outside proof.** The number text names the word "Mode" under which the next call will come, and on 22 March the call comes under that word. The sentence also fits the clear words around it without a gap: "Der ... wird Dich vielleicht durch ... in nächsten Tagen ... versuchen".
> 5. **Two copies.** Both were made from the page pictures, not from the machine text; the second by helpers of the same model who saw only cut-out pictures in mixed order, without key or text. They agree on 183 of 184 signs (99.5%); the others were settled on enlarged pictures.
> 6. **The rest of the paper.** Tried on the machine text of the paper from 1888 to 1890; nothing further in this key.
>
> **Printed before?** I found no key and no clear text in the paper, no report about it in the paper's own machine text of those years, nothing on Klaus Schmeh's blog, nothing in the Werchota.ai collection of solved love notices (its one Cologne item is "H. D. 4.", 1887), and nothing by web search. Who they were I don't know, and I have not tried to find out.

## Transcription doubts

- none: the two copies of the contributor agree, and every misprinted or lost sign is a marked hole.

## Verification

- The review opened the scan of 13 March 1889: it agrees. The clear notice of 22 March was not opened.
- `python decode.py --check`: 5 of 6 words, no unmarked difference. `docs/_replay.py koelnische1889 --check` reproduces.
- `docs/_validate.py koelnische1889`: too short for the letter test.
- Not checked: No second full copy was made from the scans by the review (only the scans named above). The contributor's solver runs and controls were not repeated: no scripts are attached to the issue. The search of the paper's machine text was not repeated. No person who knows the language has reviewed the reading.
- Earlier readings: The contributor found no reading in this repository, on Klaus Schmeh's blog or by web search (31 December 2026). The review searched the repository and the web briefly and found none.
- Images: each transcription file names its image address.

## Remaining gaps

- verbl[ue]ffe[n]: 1 word - blocker: needs-physical-access; the last letter is printed as "in" for "m".

## Escalation

- [x] siblings: the contributor searched the paper for more notices in the same key; none beyond those listed here.
- [x] clear-pages: the clear words of the notices were used; no clear copy was found by the contributor.
- [x] known-keys: compared with every `key.tsv` in `targets/`; none is the same.
- [x] print: the contributor found no solution in the paper or on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: every open word was tried again with the whole key; those left are slips, cut words or losses in the print.
