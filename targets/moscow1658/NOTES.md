# Danish despatch from Moscow, 26 February 1658 (lead 3946): the two letter alphabets

Status: key only. The letter was deciphered at the time, so it is classed *already solved*.

Contributed by Brice Dudout with Claude Opus 5.6, 22 December 2026. **No person has checked it.**

## Source

Rigsarkivet, Copenhagen, TKUA Almindelig del 3 nr. 112, "Chiffer" 1670-1709, [unit 260610](https://arkivalieronline.rigsarkivet.dk/da/billedviser?epid=15553654#260610,48691476), images 131-132 (ids 48691606-48691607). The images are Rigsarkivet's and are not reproduced.

The letter mixes Danish in clear, numbers of two to four figures, lowercase cipher words and a few words in drawn signs. Glosses of the time stand over most of the numbers. We listed them on 1 December (issue #1129, [glosses.tsv](glosses.tsv)) and left the lowercase words open, as one alphabet with collisions.

## What is new

The marks in the left margin, "d." or "cl. d." and "b." or "cl. b.", say which of two alphabets a line uses. With that, 36 of the 45 lowercase words transcribed decode with no letter changed (one of them, *louentklou*, is not an identified word); 7 more need one letter corrected or supplied, and 2 stay unread ([key.tsv](key.tsv), [words.tsv](words.tsv), `python3 targets/moscow1658/replay.py`).

The most useful result is the names of the Swedish envoys: *Gustaf Bielke*, *Philip Crusstern*, *Alexander von Essen*. *Philip*, *Crusstern*, *von* and *Essen* decode exactly. The other three each have one wrong letter: *gustak*, *mielke*, *alehander*. The embassy itself is known to historians (see Prior work), so this places the names in the letter; it is not a discovery about the embassy.

Other words: *fredelig*, *titul*, *herredage*, *ratificere*, *afhandlet*, *opbrudt*, *modtagen*, *vaaben*. Where the glosses can be compared they are not always literal: *unzubsosgq* decodes as *e?pedition* under a gloss read as *resolution*.

We cannot say that every other word lacks a gloss. We noted none, but the glosses have not been transcribed in full.

## Test

Both alphabets were set on image 131 and hashed ([work/PREREG.md](work/PREREG.md), in French). Seven lowercase words of image 132 were then transcribed and hashed before decoding.

| | mean log-probability per letter |
|---|---:|
| the two alphabets, as marked | -2.592 |
| best of 5,000 shuffles within each alphabet | -3.817 |
| the two alphabets swapped | -5.419 |

The preset condition was p <= 0.01; none of the 5,000 shuffles did as well. **The test is not blind:** the page had been seen whole. *Affaire* and *souverain* had been recognised there and were left out. The hashes stayed on this machine, so this is not a public freeze (issue #1023). work/mesure.py also needs a Danish word list that is not included (429 kB, SHA-256 5c295d991b3739ed0d7ccdd0ff75853d5537115ea6a7f441e85bfccfcf123c4d).

## Prior work

- **DECODE**, 22 December 2026: "Moscow 1658" returns one unrelated Vienna key; "Bielke" returns nothing.
- **Cryptiana**, 22 December 2026: unsolved.htm and GL.htm searched for "260610", "TKUA", "Bielke" and "1658"; no match.
- **HCPortal register**, 22 December 2026: 55 Rigsarkivet items. Only the first five titles were read one by one; a search for Bielke or a Moscow letter of 1658 found nothing.
- **leads.json**, 22 December 2026: lead 3946, partly read, from our issue #1129.
- **Not consulted:** Stellan Dahlgren, "Philip Crusius von Krusenstiern in the Swedish Embassy to Russia 1655-1658" (2005). Danish and Swedish document editions were not searched for this letter.

## Transcription doubts

- acquepo and cgkiofccg (alphabet d) - read: as written; they decode as *#tednil* and *torslutto*; checked: image, decode
- tlkoye, asureu, yrudyqbup and exaaqu (alphabet b) - read: as written; c/e and h/x are close in this hand, and b and m may share a sign; checked: image, decode
- peuonSuq (alphabet d) - read: *indlagde*; on 1 December the word was copied as *penonhuq* and its gloss as *instancer*, both doubtful; checked: image, decode
- uk (alphabet b) - read: *es*; decodes, sense unclear; checked: image, decode

## Remaining gaps

- *acquepo* and *cgkiofccg* - blocker: workable.
- About six words in two sets of drawn signs - blocker: too-short.
- Full transcription of the Danish text and of the glosses - blocker: not-attempted.

## Escalation

- [ ] siblings - not searched: TKUA Rusland may hold unglossed letters of 1657-58 in the same key
- [x] clear-pages - both images seen; the clear text is not transcribed
- [x] known-keys - n/a: the glosses give the key
- [x] print - see Prior work; Dahlgren 2005 not consulted
- [x] key-rebuild - both alphabets rebuilt
- [x] retry - the two unread words were tried in both alphabets

## Next

Look for unglossed letters of 1657-58 in TKUA Rusland and try key.tsv and glosses.tsv on them.

Prepared with Claude agents, for Brice Dudout.
