# u35baleares1938: U 35 to Admiral Scheer on the sinking of the cruiser Baleares, 6 March 1938

Status: read in part (FT 1132 read, 20 of 22 words with the floor for short texts; FT 1140, 10 of 14 words). The letters that the key does not give are slips in the log.
Key recovered from ciphertext-only by Bryce Adams (issue #4533, 27 December 2026), CC BY 4.0. Catalogue 12042.

[Transcription](transcription.txt) · [key](key.tsv) · [key for the script](key.json) · [output of the key](decryption.txt) · [German](reading.md) · [English](translation.md) · [slips](slips.tsv) · [words](words.tsv) · [script](decode.py)

## The messages

US National Archives, RG 242, microfilm T1022, roll 3414, [frames 44](https://catalog.archives.gov/id/338986211?objectPage=44) and [45](https://catalog.archives.gov/id/338986211?objectPage=45): a typed extract from the radio log of the *Admiral Scheer*, the ship of the commander of the German forces off Spain (B.d.Sp.). U 35 passed on a report signed "Strauch" in two parts. The heavy cruiser *Baleares* of the Spanish Nationalists had been sunk in the night of 5 to 6 March 1938 off Cape Palos.

| Message | Letters | Straight from the key | Slips | Words | Straight from the key |
|---|---|---|---|---|---|
| FT 1132 | 148 | 145 | 3 | 22 | 20 (90.9%) |
| FT 1140 | 96 | 89 | 7 | 14 | 10 (71.4%) |
| Together | 244 | 234 | 10 | 36 | 30 (83.3%) |

`python decode.py --check` gives these numbers. A group of figures counts as one word. EB at the end of FT 1132 fills the group.

## The key

Enigma with three wheels, reflector B, wheels III, II, I from left to right, rings A A Y, six plugs: BP CV EY KU NR QS. FT 1132 starts at VSZ, FT 1140 at QYB. How the start follows from the indicator groups (aiid rjdg; rnzy exmh) is not known here: the bigram tables of the navy for 1938 are not held.

In the text X is a stop, J a quotation mark, and Y ... Y holds figures, written with the top row of the keyboard (Q = 1 ... P = 0).

How it was found, by the finder: all 60 orders of wheels I to V with reflector B, every start position, first ranked by the index of coincidence without plugs; then the rings, and hill climbing on the plugs with German bigrams, trigrams and 5-grams. FT 1132 gave the key in about 20 seconds for all orders. The program itself (written in the language Blood) is not public. FT 1140 was found with the same key by a sweep of the start positions.

## Test

- We wrote our own simulator (`decode.py`). It gives the finder's text for both messages. One line of the issue had HWVE for HVWE by a slip of the pen, which the finder confirmed; so "0640 HV 2328" is repeated exactly.
- With the wheels, rings and plugs fixed, FT 1132 was run at all 17,576 start positions: VSZ is first by the index of coincidence (0.0612, the next 0.0487). FT 1140 is short: QYB is only second (0.0529, the first 0.0531), but it is the one that gives German.
- The wheels and plugs come from FT 1132 alone. FT 1140 is the test: the same key gives 10 of its 14 words whole.

## The ten slips

Ten letters of the log do not fit (`slips.tsv`). At five places the log has *y* where *g* fits, at two *g* for *q*, and once each *b* for *t*, *h* for *s* and *p* for *w*. The typist wrote *rjdy* for *rjdg* on frame 45 by the finder's report, the same slip. Each mended letter changes one letter of the text, as it must in an Enigma. The six words they touch count as holes. Two of the slips touch only a quotation mark.

## Transcription doubts

- FT 1140 group 3: *giyj* or *gsyj*. The second letter is typed over another; our first copy had *gsyj*. With *i* the key gives *Ausschiff-*.
- FT 1132 group 26: *epyh*, the *e* typed over another letter; with *e* the key gives the *s* of *bis*.
- FT 1132 group 19: *oomo* or *como*; the key confirms *oomo* (*Vier*).

The groups were read from the frames twice by AI agents for the catalogue and again by the finder. The frames were not opened again in the review. No person has checked the reading.

## Prior work

None found: one web search, the catalogue, and the issues of this project. The file itself has no decipherment. A letter of the naval command of 15 March 1938 on the same roll (frame 39) speaks of these two messages and agrees with their content.

## Remaining gaps

- *haben*, *Offiziere* (FT 1132); *Ausschiffung*, *und*, the third *Palma*, the second *6.3.* (FT 1140) - blocker: no-key-material; one or two letters of the log are wrong in each, and no second copy of the messages is known
- grid square HV 2328 was not placed on a map - blocker: no-key-material; the naval grid of 1938 for these waters is not held

## Escalation

- [x] siblings: FT 1910 of the same evening (frame 47) does not open with this key, by the finder: the key changed at noon, or the wave had another key
- [x] clear-pages: none on frames 44 to 48; the letters on frames 39 to 43 speak about the messages
- [x] known-keys: the key list "Dora" on roll 3480 does not read them (catalogue 12042, 22 December 2026)
- [x] print: no decipherment found in one web search
- [x] key-rebuild: whole key recovered from FT 1132
- [x] retry: every letter that does not fit was compared with the look of the letters in the log by the finder
