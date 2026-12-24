# normann1801ligny: Normann to the Duke of Württemberg, Ligny, 28 October 1801: a second Württemberg table, rebuilt from the cipher and its clear copy

Status: read, already known in clear. The dispatch (HStA Stuttgart, A 16 a Bü 710, views 1-3) is followed in the same file by a clear copy of its ciphered passages ("ad No. 1", views 4-5). What is new here is the key: 201 values rebuilt from the pair. It is not the table that reads the same envoy's reports of January 1801 (`targets/normann1801`).

Contributed by Brice Dudout, with Claude Opus 5.6 agents, 24 Dec 2026. No human palaeographer checked the copies.

## Document

Hauptstaatsarchiv Stuttgart, A 16 a (Gesandtschaftsberichte) Bü 710, record 13119630, views 1-5. Geheimer Rat von Normann, on his way to Paris, Ligny, 28 Oct 1801, five in the evening. German with ciphered German and French. 633 cipher groups, 204 different. No image is reproduced here.

The cipher was copied once, from the screen of the archive's viewer, by one AI agent who had the clear in view. The clear was copied twice, see below. Doubtful signs are marked in `frozen/source_transcription.txt` (notes in French).

## Is it the table of January 1801? No

The table of `normann1801` (Bü 402), with the scorer of that folder unchanged: 7 of 103 decoded words are in the clear copy (6.8 %); the best of 200 shuffled tables gives 10.4 %. None of the 99 numbers that are letters here has the same letter there, and none of the 47 code words the same word. It is not Abel's table either (`abel1797`: numbers 1-99 are letters there and all numbers from 100 up are nulls).

So Normann changed tables between January and October 1801.

## The key

`key.tsv`: code, kind, value, grade, evidence.

| | sure | probable | one occurrence | open |
|---|---|---|---|---|
| numbers that are letters | 81 | | 15 | 3 |
| numbers that are nulls | 19 | | 25 | 2 |
| code words | 22 | 25 | | |
| three-letter nulls | 2 | 7 | | |

- Numbers up to 207: one letter each, with many homophones (ten or more for e), or nothing. "Sure" for numbers means at least two occurrences agreeing and at least 80 % of all occurrences. A null seen once is only the best alignment.
- Codes of one to three letters: words. "Sure" means that the place of the code between known words isolates its meaning; "probable" that the meaning was shared out inside a group of codes.
- Three-letter codes beginning with b or c, and `qla`: nulls.

**A check that was not planned.** The first 19 code words were placed by position alone. 17 of them are in German alphabetical order: ga Betref, io Churfürst, lr der, mu ein, sp Gouvernement, tg halten, ub hierauf, vf in, vi Indemnisation; and afw Reise, agt Russisch, aiv sein, aoi ungewiß, avp werden, axd wollen, axi Würde, ayf zu kommen. The two others broke the order: `wk`, first taken as *antwort*, is now *Kalitscheff* (*antwort* is `ch`), and `ro`, first taken as *mein*, is left open. The rest of the list was then filled with the help of that order, so its agreement is not a further proof. The two-letter codes run from A to K, the three-letter ones from M to Z.

## Test of the number table

Rule written and hashed before any program was run (`frozen/PROTOCOL.md`). 21 groups had been matched by eye before that, all in the training part. Segments (stretch of cipher, stretch of clear) were cut by hand and hashed before the alignment.

- Training: view 1 and the left page of view 2. Held out: the rest, 244 numbers.
- The table rebuilt from the training part knows 211 of the 244 and gives a letter for 194. 174 of these fall on the same letter of the clear copy: **89.7 %**. Best of 200 permuted tables: 39.4 % (mean 31.5 %). Required: 85 % and 30 points. **Pass.**
- Limits: the held-out part was not blind for the copyist, who had the clear in view, nor for the cutting of the segments.

After the test the table was completed with all segments (`complete.py`): each segment is aligned with the counts of the others. A first run with letter frequencies as prior turned rare letters into nulls; a uniform prior replaced it. Four values were then set by hand (189, 106, 102, 55), and four nulls (7, 81, 83, 125) by position. With the agreed clear the program finds 189 = u and 106 = q by itself. None of this changes the measure.

## Second copy of the clear

A second agent copied the clear (views 4-5) from the images without seeing the first copy, the cipher or the key (`second_copy/clear_copy2.txt`). `compare_clear.py` finds 346 words in each copy, 6 differences of words or letters and 23 of case, accent or punctuation only. The first agent then looked at the six on the image: the second copy is right in all of them.

| first copy | second copy, kept |
|---|---|
| liées | liés |
| moi | mois |
| Churfürstliche | Churfürstl.de (abbreviation, last letters doubtful) |
| nachmahl | mehrmahl |
| [chur?]fürstlichen[?] | geistlichen |
| hinzu | hierzu |

- *geistlichen* had been read from the cipher (173 109 149 82 151 185 73 82 174 102 157 144) before the second copy was made, which bears it out. The cipher then has `io`, *Churfürst*; the clear copy has *Würde*. Kalichev asked about the ecclesiastical electors or their dignity.
- With the agreed text (`second_copy/clear_agreed.txt`, `segments_agreed.tsv`) both tests were replayed; the hashed files are unchanged. Test A: again 7 of 103. Test B: 181 of 189 (95.8 %), best control 39.9 %. This is a replay, not a new measure. The rise comes from one word of the training part, which moves the alignment to another optimum; correcting the held-out part alone leaves 89.7 %. **The figure to quote stays 89.7 %** (`second_copy/replay.txt`).
- In the key, 39 and 46 are now open: one of them is the m of *semblans*, and 39 may be s if the sheet has *mois*.

## Prior art

Checked on 24 Dec 2026: targets, catalogue and leads of this repository, open and merged pull requests. Nothing on Bü 710; `normann1801` lists it as not opened. The search for that folder (public DECODE, web) had found no study of the Württemberg ciphers of 1801. Hölzle, *Württemberg im Zeitalter Napoleons* (1937), was not seen.

## Remaining gaps

- Cipher copied once, not second-read; `rd` (Marcoff or geheim), `ro`, `we`, `vd`/`vf`, `vw`/`rw`, `wf`/`wh`/`wk` may be copying slips - blocker: not-attempted
- 61 numbers between 1 and 207 do not occur here; 41 are seen once (one of them, 77, has no value; 46 and 55 are graded open, the 38 others single) - blocker: no-key-material
- 39 and 46 (m, null or s), 55 (a or ai), 59 (m, but unexplained in *Ungewißheit*), 147 (c or null) - blocker: open-codes
- Other ciphered dispatches of Bü 710 (views 7 to 150) not copied; some have a clear copy (ad No. 11, 14, 15, 16, 20, 26, 29) - blocker: not-attempted
- E 70 a Bü 469 (cipher of the Paris legation, 1801-1811, named in `abel1797`) may hold the original table - blocker: not-attempted

## Escalation

- [ ] siblings: other dispatches of Bü 710 not copied
- [x] clear-pages: the clear copy of the time is the source of the key
- [x] known-keys: the tables of `normann1801` and `abel1797` do not fit
- [ ] print: Hölzle 1937 not seen
- [x] key-rebuild: done here
- [ ] retry: second copy of the clear made and compared; second copy of the cipher not made
