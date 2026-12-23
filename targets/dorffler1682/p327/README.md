# dorffler1682 p327: Simon Dörffler to King Charles XI of Sweden, Warsaw, 5 March 1683, images 326 left, 327 left and 327 right (catalogue 1772)

**Status:** read in part with the known original key (`../key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0, and `../key_corrections.tsv`; `decode.py` reads them from the parent folder). With `../p326/` (Andrew Aymeloglu, PR #2705) every cipher line of the despatch now has a transcription and a decode. **Already solved:** the Stockholm clerk's decipherment stands between the lines, and he had the key. What is new is the transcription, the count, and the text in print.

| | words | as the key gives them | one digit off inside a word | holes |
|---|---|---|---|---|
| image 326 left | 165 | 140 | 3 | 22 |
| images 327 left and right | 59 | 53 | 1 | 5 |
| **both** | **224** | **193 (0.862)** | 4 | 27 |

The headline is the conservative one (a one-digit slip is a hole). With the four slips it is 197 of 224 (0.879). No way of counting reaches the bar. The two words split at the page turns, *ablauffe|n würde* and *von | Hause*, belong to the count of `../p326/` and are left out here. `work/segment.py` rebuilds `work/words.txt` from the frozen groups and prints the counts.

## Method

The test was written down and hashed before any transcription (`work/PREREG.md`, sha256 `21f3f412c2087d2942080d5fdad0eb2f07c7fe2da4f22526fb6db0a6af2b3533`): key frozen, images 327 held out, 200 controls with the key's values shuffled among values of the same length, bar 0.75 and 0.25 above the best control. Two AI sessions read the groups from crops without the key; the second had neither the key nor the repository. They have 751 and 752 groups and differ in first reading at 9 places, most of them stumps at the binding. The rule for a difference is in `work/DECISIONS.md`. The consensus was frozen (sha256 `d04637728586f9180342209e9dcd4f33a905ac6a009e5003ece1c71dba3f1ef2`) before the key was applied.

Likeness of the raw decode to the clerk's line as the second reader wrote it (`work/measure.py`):

| | key | best of 200 controls |
|---|---|---|
| images 327 (held out) | 0.930 | 0.339 |
| image 326 left | 0.933 | 0.233 |

This shows that the key fits, which was known; it is not a share of words read. Both readers saw the clerk's line, which is on the same crops. The first reader (the coordinating session) had also seen a small overview of the pages before the test was written. Mike German's rough transcription was opened only after the decode: it agrees at 518 of 537 groups on image 326 left, 181 of 189 and 24 of 25 on images 327. No person has compared the transcription with the images.

## Where the cipher and the clerk differ

- *vorgangige Erinnerung* (327L-07: 212.86.28.88.87, *vor-ga-n-gi-ge*): the clerk has *vorgangener*.
- *unterschiedlichen Mahlen* (327L-09): the clerk adds *zu*.
- *auf welchen fall* and *wie man mich berichtet* (326L-04) are clear words struck out on the page; the clerk has both. They are not in the reading.
- *wissen{schabut}* (327L-02): 70 (*bu*) as both readers allow; one reader put 20 (*f*) first, which gives *Wissenschaft*. Counted as a slip, not as read.

## Holes

- **The binding** cuts or hides a group: *Intriguen*, *dem*, *erlange*, *Pospolite*, *zu Felde*, *hintertrieben*, *eigenen*, *fürgezogen*, *verderblichen*, *anzuziehen*, *Post*, *welches*, *den*, *Chifren*, *gezeigt*, *was*, *geschrieben*, *Freund*, *visitiret*, *königlichen*. A person with the volume open could settle most of them.
- **The digits do not give the word:** *die* (189 *mag*, for 159), *Republique* (*republ*), *heilsamste* (*hexlwamste*, 37 and 136), *Schreiben* (*screiben*), *Executione* (*exeqtione*), *Brandenburgicae* (*brandenburgicasi*).
- **zwischen** (230) stands on a doubtful digit in the fold: one reader put 200 first.

Spellings counted as read: *frantzössche*, *Efect*, *dorften*, *Schazmeister* (as in `../p326/`), *konte*, *wurde* (the key has no umlauts). With *Efect* as a hole, 192 of 224.

Five words counted as read end or begin with a group that is bent into the fold but that both readers read alike: *selbst* (34), *Schlosse* (33), *gethan* (28), *dess* (158), *Wichert* (60). With these as holes too, 188 of 224 (0.839).

## What it says

The King had the Königsberg mail searched and found a letter to France by the Crown Treasurer Morstin, mostly in cipher. The Treasurer read it aloud as far as the cipher and stopped. Told to go on, since he had written it, he said he could not, but would send home for the cipher: the beginning of the story told in `../p326/`. The third page gives the answer to the Brandenburg ambassador, the Brandenburgers' complaint that their mail had been searched, and the Voivode of Posen as head of their faction.

## Sources and conditions

Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`), images [326](https://sok.riksarkivet.se/bildvisning/R0003594_00326) and [327](https://sok.riksarkivet.se/bildvisning/R0003594_00327), Public Domain Mark; no scans committed. Prior print: the searches recorded in `../p326/README.md` were not repeated.

## Contributor

Brice Dudout, with Claude agents (transcription passes, key application, count, reading and translation). Key: Mike German.
