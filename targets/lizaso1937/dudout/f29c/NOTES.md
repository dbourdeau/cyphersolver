# AHE 0001/027940: is f. 28 the clear text of f. 29? A blind cross-reading

**Status: the test fixed beforehand was not met. f. 29 stays "decoded, not counted as read".** By the key alone, 16 of its 21 words are read (0.762), and that is also the score of the test. All work here was done by Claude models; no person has checked the copy, the reading or the judgements.

f. 29 is a coded telegram reported by the Basque delegation in Bayonne on 2 February 1937, received the day before. f. 28 is a clear telegram of 1 February marked "(CLAVE)". Our two earlier passes (#5693 and #5699) decoded f. 29 with the published key of [lizaso1937](../../NOTES.md) and set it beside f. 28, but the second reader already knew f. 28. This pass has f. 29 read by an agent that had not seen f. 28 or our earlier reading. If the two were shown to be one message, words given by f. 28 could count under the rule of issue #4889.

## How it was done

The protocol ([AVENANT.md](AVENANT.md), in French), instructions and scripts were hashed before any image of f. 29 was opened. The hashes were kept on our machine and not posted beforehand.

1. **Copy.** Two blind copies (Claude Opus, Claude Sonnet), then an arbiter (Opus). The 22 five-figure groups agree in both copies, and so do the five strings of letters. The figures also match the list of our first pass, 22 of 22, compared without order because that list is sorted by number.
2. **Reading.** A new agent (Opus) got the arbitrated groups, the image of f. 29 and this target's folder as published. It wrote 21 words for 27 groups: 17 words and 4 holes. For each word it said whether the key alone gives it.
3. **Judges.** Two (Opus and Sonnet) got two shuffled word lists without order: the 17 words, and the 16 words of f. 28 mixed with 10 decoys from the key. They marked every pair that is the same word, an inflected form, or the same family with the same sense; synonyms were refused. Both answered at the first request.
4. **Score.** A script restored the order and took the longest one-to-one pairing that keeps the order of both texts, divided by the 21 words, holes included. Controls: 200 shuffles of the words of f. 29. Pass mark: 0.85, and 0.30 above the best control, for both judges.

## Result

| | score | best of 200 controls | decoys paired | |
|---|---|---|---|---|
| Judge 1 (Opus) | 16 of 21 (0.762) | 0.429 | 0 | not met |
| Judge 2 (Sonnet) | 16 of 21 (0.762) | 0.429 | 0 | not met |

| count | words | code groups |
|---|---|---|
| **strict: key alone, before any contact with f. 28** | **16 of 21 (0.762)** | 21 of 27 |
| rule of #4889: paired with f. 28 | none counted, since the test was not met (16 of 21 were paired) | - |

Both counts are 16, but not of the same words: one paired word was not strict, and one strict word was not paired. Even with the test met, 16 of 21 would be below the 95% bar.

[pairs.tsv](pairs.tsv) gives the pairing by place, without any word; `python3 recount.py` recomputes the scores from it.

## What it shows

- **Fact.** The second part of the pass mark is met (0.762 against 0.429 + 0.30); the first (0.85) is not.
- **Fact.** Each of the 16 words of f. 28 finds a partner in f. 29, in the same order, for both judges.
- **Fact.** The five places without a partner are the strings DGEB, CEBE and PGPE; the hole 76415 with its person mark; and *nos*, a separate group in f. 29 that has no word of its own left in f. 28.
- **Fact: a fault in our protocol.** Holes and letter strings stay in the denominator, and f. 28 has only 16 words. No answer of the judges could have scored above 16 of 21. This was visible once the sheets were made, after the reading was frozen; the rule was not changed.
- **Exploratory, chosen after the result, counted for nothing.** Without the three letter strings, taken as address or signature marks, the score is 16 of 18 (0.889), with a best control of 0.500. That is still below 95%.
- **Hypothesis.** The two sheets carry the same message. The order of the words supports it, but the test as fixed does not establish it.
- f. 28 does not fill the hole 76415: no word of it is left over at that place.

## Limits

- **Not fully blind.** A sentence in clear about the Spanish consul stands on the sheet of f. 29. The copyists, the arbiter and the reader saw it. The reader says it chose no value from it.
- The agent that ran the test knew from its brief that an earlier pass had found most words to follow f. 28, but not which words. It did not open f. 28. After the measure it opened the notes of the first pass.
- The agents were told to open nothing outside their folders and listed what they opened. This was an instruction, not a technical barrier.
- **The strict count is generous.** For three words (*Proporción*, *Nombradía*, *Facción*) the key gives a neighbouring headword, and the reader followed the usage of the published readings. Without them it is 13 of 21.
- The ten and five letters that give AVIADORES and RUSOS were read with the older Z alphabet, rebuilt from the published groups. The alphabet of February 1937 gives nothing on them.
- The judges saw words without context, and both are Claude models, so their agreement is not independent evidence of the kind two people would give.
- The images are screen captures of 755 by 390 pixels; the foot of the sheet is hidden. An overstruck sign after the fifth-last group is not read.

## Hashes (SHA-256)

| file | hash |
|---|---|
| AVENANT.md | `9feec6ee6cd3031f699043ef773dc683813d6b7e3d1a7f62355ba294e6708eff` |
| measure script | `a0152506813e50645ce9b741478c367ac2941fb261c3984c549a571ec6f5c104` |
| arbitrated groups | `d77346c307cdf85df95a932380b3e03e935765f058137afc247dcb6cac4410b9` |
| blind reading | `935cf74fb9e9e9b191434bb989ec2be61787f1f71943871c7ef92ced5d2a23b0` |
| judge 1, answers | `42ea2600d5f0bb4106bbb483cd05a7d6c52b1d320790525b1a3b9072b92a920f` |
| judge 2, answers | `e7509c5d9ce365588718c3de3b3ee482535da7a116ef62edd62a06411ec405b0` |

`recount.py` was written after the result; it gives the same scores as the hashed script.

## Texts and images

The archive allows its images for private use only. No image, full transcription, full decoded text or text of f. 28 is included.
