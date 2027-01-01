# August of Saxony to William of Orange, Torgau, November 1561: electing Maximilian (The Hague, A 11/XIV B/41-6)

Status: read in part. 56 of the 61 cipher words come from signs whose values are confirmed (91.8%). The five others hold a sign that rests on the sense only; the sense is complete.
Key state: recovered from the cipher text by OrjanLax345, and confirmed from outside: WVO 58 and 74 are in the same key and have decipherments of the time (ajbeling, issue #3182).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 11566. Solved by OrjanLax345 (issue #3182).

## The passage

> In friendly high confidence [we] do not wish to hide from Your Grace that a few days ago the [Emperor] asked us, through his stately envoys, to elect his son King [Maximilian] as King of the Romans while he, the [Emperor], is still living. We can suppose that the same will be sought in like manner from the other [Electors], which Your Grace will know how to keep secret.

German in `reading.md`, English in `translation.md`. The Emperor is Ferdinand I; his son is the later Maximilian II.

## How the cipher works
A simple substitution of German letters by figures and signs (29 signs in 312 places, with 8 separator dots). A slashed z with z or 2 is *zu*. Word signs stand for *wir*, *Kaiser*, *König* and *E.L.* (Euer Liebden); one, a square before "-ten", is open. `key.tsv` lists every sign.

## How it was read
- OrjanLax345 copied the seven lines from the WVO scan and recovered the key from this text alone. The issue does not describe the steps in detail.
- ajbeling read it separately, with the same sense, and found the outside evidence: WVO 74 (f. 19) and WVO 58 (f. 272) have decipherments of the time that give the same values. The signs for *wir*, *Kaiser*, x and the square are in neither letter.
- The review by the maintainers' AI agent applied the key to the copy with its own script and got the same text and the count below. It could not open the scans, because the Huygens server did not answer.
- Later on 22 December 2026 the server answered. An AI agent for the maintainers, not a person, compared all seven lines of the copy with the scan and found no difference in the signs. It knew the text. WVO 58 and 74 were not opened.

## Count
`count_words.py`, output in `COUNTS.json`; word by word in `alignment.tsv`: 56 of 61 words (91.8%). Holes: *[wir]*, *[Kaiser]*, *[Kaiser]s*, *Ma[x]imilianum*, *[Churfürs]ten*. OrjanLax345 counts signs: 311 of 312 have a value. `docs/_replay.py` compares only letters, so it finds one marked word (the square) and 60 of 61 words equal to the key output; the count here is stricter.

**Statistical test** (`docs/_validate.py`, `validation.tsv`, model de-1500s): pass. The key scores -1.755 a letter; 200 random keys average -6.035, and the best key fitted to shuffled signs reaches -3.227. The signs of the five hole words and the word signs are left out (276 signs tested).

## Transcription doubts
- □ (line 6, before "-ten") - read: no value; checked: image, decode; a plain hollow square; *Churfürs-* fits the sense best (ajbeling, OrjanLax345). Counted as a hole.
- Q, ♁ and Λ (*wir*, *Kaiser*, x) - read: by the sense; checked: image, decode; the signs are clear on the scan and are not in WVO 58 or 74 (ajbeling). Counted as holes.
- % (line 4, "einem") and : (line 7, "halten") - read: n, e; checked: image, decode; a stroke with two dots and two dots, once each; the words fix them.

## Who read it before
No decipherment was found. Not seen: the Dresden minute (Loc. 9941/3 ff. 268r-269v), an excerpt in Wiesbaden (Abt. 171 M, nr. 319-321), and Demandt, *Nassau-oranische Korrespondenzen* I, p. 78 no. 113. Any of these may hold the text.

## Remaining gaps
- The signs for *wir*, *Kaiser* (twice), x in *Maximilianum* and the square before "-ten" (probably *Churfürs-*) - blocker: needs-physical-access; the Dresden minute may give the words.

## Escalation
- [x] siblings: WVO 58 and 74 are in this key; WVO 53 and the letters of 1563-1566 are in others.
- [x] clear-pages: no decipherment on the letter (OrjanLax345).
- [x] known-keys: the values agree with WVO 58 and 74.
- [x] print: Demandt I no. 113 named, not seen.
- [x] key-rebuild: done from this text by OrjanLax345.
- [x] retry: the single signs were described again one by one by OrjanLax345 (the notes in `key.tsv`).

## Sources
- Briefwisseling van Willem van Oranje (WVO), Huygens Instituut, letter 57: https://resources.huygens.knaw.nl/wvo/app/brief?nr=57
- OrjanLax345, computational-philology-cryptanalysis, commit b36e2d1bc286330b16c68776eef0d0034fd51bdc, folder `cat11566`.

## Provenance and licence
Transcription, key and reading: OrjanLax345, MIT License (`LICENSE`; issue #3182, which also allows use in DECODE). No image is included.
