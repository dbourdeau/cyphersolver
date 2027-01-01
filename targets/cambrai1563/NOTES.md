# cambrai1563: The Bishop of Cambrai to Cardinal Granvelle, Valenciennes, about 30 September 1563: German extract in cipher, with a covering note

Status: **read in part, open avenues**
Key state: recovered
Method: key recovered from ciphertext-only.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Not in the catalogue. The French original of the letter has been in print since 1817 (Arnoldi, *Historische Denkwürdigkeiten*, no. 42; Groen van Prinsterer, *Archives*, 1st series, vol. 1, [no. LXII](https://www.dbnl.org/tekst/groe009arch01_01/groe009arch01_01_0094.php); [WVO 4456](https://resources.huygens.knaw.nl/wvo/app/brief?nr=4456)), so the content was known. New are the German version, its cipher and the note. Both stand without date or name in a volume of cipher keys of the counts of Nassau, scans [142](https://digitalisate-he.arcinsys.de/hhstaw/171/k_569/00142.jpg), [144](https://digitalisate-he.arcinsys.de/hhstaw/171/k_569/00144.jpg), [145](https://digitalisate-he.arcinsys.de/hhstaw/171/k_569/00145.jpg). The keys of the same volume used in [nassau1573](../nassau1573/NOTES.md) and [nassau1574](../nassau1574/NOTES.md) are number keys, not this one.

- The extract, Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 171 Nr. K 569, scans 144 and 145: 244 of 289 cipher words, read in part
- The covering note, Hessisches Hauptstaatsarchiv Wiesbaden, Abt. 171 Nr. K 569, scan 142: 29 of 33 cipher words, read in part

273 of 322 cipher words (84.8%), 1542 signs. The six numbers 31 and 71 count as read because the French print confirms them. A sign that stands only once has no second witness: its word is a hole.

## The key

`key.tsv`. The signs cannot be typed; the names are the contributor's, with the shape beside each. Kind *once* = the sign stands in one place only, not used by `decode.py`. Eight signs for o stand in a row in the note as a filler; no word rests on them.

## What the German adds

By the contributor: "persecuting the Christians" is not in the French. The third article of the French extract, on Denmark and Sweden, is not among the signs, so a leaf may be missing.

## Checked in the review (31 December 2026)

All 1,544 signs were put through the key: the 64 lines come out as printed by the contributor. The words were counted from the reading. Groen, vol. 1, no. LXII was opened: the French text stands there and says the same in the same order. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the scans 142, 144 and 145, Arnoldi and Paillard. Not checked in any item of this author: the time stamps and seals, the solver runs, and whether the second copies were blind. No person has checked the signs or the reading.

## Transcription doubts

- um (A12) and sun in *aus* (C1), marked ? by the contributor - read: um, sun; checked: image (contributor), decode; evidence: both words count as read
- box with or without a dot (*sachen*, *ich* B2, *darzu* B2) - read: open; checked: image (contributor), decode; evidence: the words count as holes

## Remaining gaps

- ends of lines B1, B6, B7, B11, B16, B17, B20 and B23 - blocker: illegible; hidden in the fold; a photograph of the volume pressed open would show them
- signs that stand only once (ten words) - blocker: no-key-material; the key or another letter in this cipher is not known
- 20 words with a letter left out or mistaken by the writer - blocker: illegible; slips of the writer
- *abst* (A25) and the unknown signs gx, hs - blocker: workable; to be tried again with a second text

## Escalation

- [x] siblings: the contributor went through the 234 scans of K 569 and through C 667 and Z 1807
- [x] clear-pages: none
- [x] known-keys: Orange's ciphers of these years with Saxony, Hesse and Schwarzburg, no match (contributor)
- [x] print: the French original
- [x] key-rebuild: done
- [x] retry: every sign was put through the key again in the review

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with an AI agent: transcription, key, reading and translation. Issue [#5743](https://github.com/dbourdeau/cyphersolver/issues/5743), CC BY 4.0.
