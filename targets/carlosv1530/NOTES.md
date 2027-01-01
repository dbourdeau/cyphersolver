# Charles V to the Constable of Castile, 21 April and 8 July 1530 (BNE Mss/991)

Status: read in part, open avenues. 1,234 of 1,315 words (93.8%): April 701 of 752 (93.2%), July 533 of 563 (94.7%). Most holes are one letter lost at a line end.
Key state: recovered.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 11983. Madrid, Biblioteca Nacional de España, Mss/991 ([scan](https://bnedigital.bne.es/bd/es/card?id=12f2e5ee-9cc8-4d07-9702-3653c649a3ce)). The April letter, also to Louis de Praet, is on ff. 457r-461r (images 435-439), the July letter on ff. 548r-549v (images 527-529). Clear Spanish and cipher change places, often in one line.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What they say

**21 April.** How the ransom for the sons of Francis I is to be received at Bayonne, kept in chests and taken over the water to Fuenterrabía, and who answers for it. If France asks for more time, the Constable may grant it, so that nobody can say that the Emperor failed. The princes should be moved nearer the border.

**8 July.** The exchange should be made on the sands on the side of Fuenterrabía, and not in the middle of the channel. But the business must not fail over this: the Constable and Praet may decide. The Emperor also thanks him for news of soldiers on the French border.

## Key

- One sign is one letter; the common letters have two or three signs. *ll* and *rr* have a sign of their own.
- Four common nulls, mostly at the start or end of a passage, and two rare ones.
- In July two signs stand for a whole name: the King of France and the Empress (from the sense).

## How it was found

Carlos Ortega (coforfe), with Claude Code, set the July letter aside and searched the April cipher by computer (simulated annealing, scored on Spanish). The key was frozen and applied to July: 0.61 of the output could be cut into Spanish words, against 0.16 with the signs shuffled (his record; not repeated here). Then three values were corrected (`D` y, `E` z, `mp` ll) and the rare signs added.

## What was checked

- The review applied one key to all 267 lines: 5,628 signs (3,312 and 2,316), the same output as the contributor's. Since the collation below the July file has 2,323 signs, 5,635 in all.
- The reading was compared with it letter by letter. Apart from the brackets it leaves out a few stray signs, named by the contributor (after *libertad*, in *sospecha de*, in *cosa de tanta*, before *me lo escrevistes*, before *concluido*), and makes the spelling more even (*prorrogar* for *porogar*).
- Words were counted from the reading: 85 of 1,315 were holes (the contributor has 86 of 1,316); 81 since the collation.
- The April signs were not compared with the scan. The July signs were, by AI agents (next section). A person checked eight cut signs of July by their shape; no person has checked the other signs or the reading.

## The July signs compared with the manuscript

On 30 December 2026 we copied the July cipher again from the page images: one copy by an agent that knew the key, one by an agent that had only a chart of sign shapes, without values. Both were frozen before the comparison. Files: [protocol](dudout/collation-3012/PROTOCOL.md), [differences](dudout/collation-3012/DIFFERENCES.md), [copy A](dudout/collation-3012/copy-A.txt), [copy B](dudout/collation-3012/copy-B.txt).

- Carlos Ortega's transcription holds. Among the signs that can be seen whole, one was wrong: in f. 548v.07 `Lt` is `L`, crossed by the tail of the sign above it. This gives *en el dicho día*, the one word gained. No word is lost.
- **Count: 533 of 563 (94.7%).** This is the count in the profile: 530 from whole signs, and three words completed by a cut sign that a person confirmed.
- **Eight signs cut by the margin** are now in the transcription. Seven would each complete a word: *[ll]egar* (548v.03), *e[l]* (548v.06), *d[e]* (548v.09), *darl[e]* (548v.28), *[p]arecido* (548v.30), *[m]uy* (549v.07), *par[a]* (549v.08). With all seven the count would be 537 of 563 (95.4%). These readings are by the agent that knew the key. In a blind test another agent gave the same sign for two of the seven, had it among its other choices for three and did not name it for two; it was right on 11 of 22 pieces cut from known signs. So the test does not confirm them.
- **A person then judged the eight cut signs by shape** (Brice Dudout, 30 December 2026), each among six whole signs, without seeing our readings; six covered signs with a known answer were mixed in, and all six were right. The answer was our sign for `mp` (*llegar*), `q` (*el*) and `F` (*parecido*), which now count, and for the `p` of f. 548v.13, which completes no word. It was undecided between `R` and `S` in f. 549v.07, "another sign" in f. 548v.28, `7` in f. 548v.09, and "cannot say" in f. 549v.08: these four words stay holes. All answers: [cut-signs-person.tsv](dudout/collation-3012/cut-signs-person.tsv).
- The eighth, in f. 548v.13, looks like `p` (a), where the sense wants *[e]n*. It stays a hole.
- `ben` and `en` are written as plain letters, twice each. The date sign of f. 548v.14 stands between two points, like the number 27 in f. 548v.11: a 9, then a blotted sign that may be a 7 written over another. We give no value.
- In f. 548r.11 (*resti[t]ución*) the sign on the page is not `A` (t); `g` is the nearest shape. It looks like a slip of the clerk, and the word stays a hole.

## Prior work

No reading found by the contributor. Not checked: *Corpus documental de Carlos V*; W. Luo's book on the ciphers of Charles V and Isabella of Portugal (1530-1539), which prints 38 keys; the clear letters of the same day in BNE Mss/982.

## Transcription doubts

- *de [date]* (f. 548v.14) - read: GT; checked: image, decode (by the contributor), image again (collation); 9 and a blotted sign, no value
- *[?desa villa]* (f. 549v.13-14) - read: des, uilla; checked: image, decode (by the contributor); the line end is lost
- the last signs of many lines - read: not read; checked: image, decode; lost in the inner margin, open

## Remaining gaps

- letters at line ends, and slips, about 74 words - blocker: needs-physical-access (a photograph with the volume opened wider)
- *rey de Francia* and *emperatriz* (signs `ben`, `en`) - blocker: no-key-material
- the date in f. 548v.14 and *desa villa* - blocker: illegible

## Open avenues

- W. Luo's 38 keys may have this one; it would settle the two name signs and the date.
- The clear letters of 21 April 1530 in BNE Mss/982, f. 6, have not been compared.

## Escalation

- [x] siblings: the two letters share one key
- [x] clear-pages: the clear parts of the letters used for the sense
- [x] known-keys: not needed for the letters, which all have values; Luo's printed keys not compared (Open avenues)
- [x] print: nothing found; *Corpus documental* not seen
- [x] key-rebuild: all letters have values
- [x] retry: rare signs tried in all their places

## Provenance and licence

Collation of the July signs with the page images, 30 December 2026: Brice Dudout, with Claude agents. The images are not in the repository.

Transcription, key, reading and translation: Carlos Ortega (coforfe) with Claude Code, issue #4158, CC BY 4.0 (https://github.com/coforfe/cartas-carlosv-1530).
