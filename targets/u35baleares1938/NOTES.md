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

- second letter of FT 1140 group 3 (i or s) - read: i (*giyj*); checked: image, decode, transcription; it is typed over another letter, and our first copy had *gsyj*. With *i* the key gives *Ausschiff-*.
- first letter of FT 1132 group 26 (e, typed over another letter) - read: e (*epyh*); checked: image, decode, transcription; with *e* the key gives the *s* of *bis*.
- first letter of FT 1132 group 19 (o or c) - read: o (*oomo*); checked: image, decode, transcription; the key confirms it (*Vier*).

The groups were read from the frames twice by AI agents for the catalogue and again by the finder. The frames were not opened in the review of the issue. For the write-up (28 December 2026) an AI agent opened frames 39 to 45 at reduced size and compared every group of both messages with the transcription: no difference. No person has checked the reading.

## Prior work

None found: one web search, the catalogue, and the issues of this project. The file itself has no decipherment. A letter of the naval command of 15 March 1938 on the same roll (frame 39) speaks of these two messages and agrees with their content.

## What the file says about the messages (frames 39 to 45, opened 28 December 2026)

- Naval command (O.K.M.) to the commander off Spain, 15 March 1938 (frames 39-40): the *Baleares* was sunk "on 6.3. towards 0400". The news reached the O.K.M. only at 2100, later than the air ministry, the news agency D.N.B. and the foreign press. Point 5: the messages were enciphered by the officer responsible "mit falscher Steckerverbindung", with wrong plug connections, and U 35 had to be asked with FT 1605 to check them. FT 1910 is the answer (point 6).
- The list of key errors enclosed with that letter (frame 41, read 28 December 2026) names U 35 twice, for 2 and 4 March. Eight messages of 1 March had been enciphered with the outer setting of 28 February and the ground setting of 1 March. The two messages of 6 March are not in the list, so it does not say what was wrong with their plugs.
- The commander's answer, Palermo, 7 April 1938 (frames 42-43): the delay came from a copying error when the key papers were passed between U 35 and "Partner", and from bad weather, which forced U 35 to anchor in the roads.
- The log (frames 44-45, times in MGZ): U 35 called at 1511; FT 1132 was understood at 1515 and FT 1140 at 1518. Kiel asked for a repeat, and had understood it at 1539.
- **What this means for the key.** The six plugs found here are those that U 35 used. If the letter is right, they are not the ones laid down for that day. The letter does not say what was wrong. It may also be why FT 1910 does not open with this key. The finder tested this guess, with a negative result (next point).
- **FT 1910 tested by the finder** (issue #4533, 29 December 2026, CC BY 4.0; with Antigravity (Gemini); not repeated in the review). FT 1910 sv (frame 47, 1920 MGZ) is U 35's answer to FT 1605; frame 48 has Kiel's relay and no repeats of single groups. The text is 72 to 76 letters, by how the overtyped group 16 and the missing closing indicator group are taken. Kiel had switched its home wave off at 1800 MGZ, so the traffic went on the squadron wave. Tests, scored with German 5-grams; FT 1140 as a check comes out at QYB with ring Y:
  - U 35's six plugs, every start and every right ring: noise, also on FT 0916 (52 letters, a repeat on frame 45).
  - all 899 plugboards one plug away from those six (64 subsets, 91 with one plug added, 168 with one rewired, 30 with two swapped, 546 with one replaced), every start, middle ring A, E or C: noise.
  - a free plugboard (hill climbing) on wheels III, II, I at every start, and on all 60 orders of wheels I to V; a crib STECKERVERBINDUNG on the 60 orders: noise.
  - On 72 to 76 letters a free plugboard fits random text to 5-gram scores of 52 to 62, better than the true FT 1140 (46.8), so a blind search of this length cannot tell the key. The finder's view: FT 1910 is on another wheel order (if the inner setting changed at noon on 6 March) or too short to be found without a crib.
- The text gives 0640 before the grid square, the letter "towards 0400"; the file does not explain the difference.

## Remaining gaps

- *haben*, *Offiziere* (FT 1132); *Ausschiffung*, *und*, the third *Palma*, the second *6.3.* (FT 1140) - blocker: no-key-material; one or two letters of the log are wrong in each, and no second copy of the messages is known
- grid square HV 2328 was not placed on a map - blocker: no-key-material; the naval grid of 1938 for these waters is not held

## Escalation

- [x] siblings: FT 1910 of the same evening (frame 47) does not open with this key, by the finder: neither with U 35's plugs nor with any plugboard one plug away, nor with a free plugboard on the 60 orders of wheels I to V (29 December 2026); the wheel order changed at noon, or the text is too short for a blind search
- [x] clear-pages: none on frames 44 to 48; the letters on frames 39 to 43 speak about the messages
- [x] known-keys: the key list "Dora" on roll 3480 does not read them (catalogue 12042, 22 December 2026)
- [x] print: no decipherment found in one web search
- [x] key-rebuild: whole key recovered from FT 1132
- [x] retry: every letter that does not fit was compared with the look of the letters in the log by the finder
