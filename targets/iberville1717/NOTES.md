# Louis XV to d'Iberville, Paris, April 1717 (BL Add MS 61574, DECODE R8071-R8073): a partial table of the King's cipher

Status: **already solved at the time** (the letters carry their decipherment between the lines); **key partial**; no write-up.
A partial table of 63 values for the cipher of the King's letters to d'Iberville in April 1717 was rebuilt from that
decipherment. No despatch that lacks a decipherment has been read with it, and the table by itself does not read these
three letters. `reading/R8071.md`, `R8072.md`, `R8073.md` give the French of the decipherment of 1717, and `*_en.md`
English translations: not a decipherment of ours.

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude agents.
Catalogue lead 11327 (the Add MS 61574 group): Daniel Bourdeau, DECODE residue sweep of 18 Dec 2026.

## Source and images
British Library, **Add MS 61574** (Blenheim Papers), copies of letters to Charles-François de La Bonde d'Iberville,
French envoy in London. DECODE records **R8071**, **R8072** and **R8073**. The images were viewed locally from DECODE.
**No image, crop or thumbnail is in this repository**, and none may be republished from this work.

| Record | Letter | Images | Cipher groups | Signature block on the copy |
|---|---|---|---|---|
| R8071 | Paris, **9 April 1717** (answers d'Iberville's letters of 18, 22, 25 and 29 March) | 20 (19 of letter, 1 docket) | 2553 | "Signé Louis, et plus bas Pecquet" (name read "Pecquet?") |
| R8072 | Paris, **23 April 1717** | 19 (18 of letter, 1 docket) | 2348 | "Louis", countersigned "Pecquet" |
| R8073 | Paris, **23 April 1717**, another letter (on a convention with Great Britain and the States General) | 6 (3 with cipher, 2 wholly in clear, 1 endorsement) | 388 | "Louis"; the transcription says "Phélypeaux", the signature looks like "Pecquet" |

These are copyists' copies, not autographs. R8071 and R8072 are docketed "all Cypher ... Decyphered". R8073 begins in clear (images P4, P5 and
the top of P1) before the cipher starts; an earlier version of these notes called P4-P5 a clear copy of the letter, which
they are not. An earlier local note dated R8072 to 23 August; the heading and
docket read April. Pages are numbered in image order, which is not always the order of the leaves.

## Method
- **Transcription.** Numbers and the interlinear plaintext were transcribed from the images by AI readers (Claude
  Sonnet), line by line, without pairing words to numbers. `?` marks a doubtful figure, `??` an illegible group.
- **Table** (`dudout/measure/PROTOCOLE-PARIS.md`, rules written and hashed before the draw). A number takes a word when
  it occurs on at least 3 training lines, the word stands in the plaintext of that line or a neighbouring line of the
  same page in at least 80% of them, and the binomial probability of that against the word's base rate is at most 0.001.
- **Key** `dudout/key/table-paris.tsv`: 63 values, each with the lines that support it. 20 are "sure" (at least 5
  lines, agreement 0.90 or more), 43 "probable". Mostly function words (50, 125, 31, 60 = *de*; 3 = *que*; 18 = *et*),
  and some full words: 697 = *roy* (54 of 57 lines), 791 = *suede* (18 of 18), 435 and 651 = *bernstorf*,
  469 = *baron*, 296 = *stanhope*, 228 = *prusse*, 283 = *ministres*, 415 = *prince*, 118 = *alliance*,
  527 = *admission*. A table value is a word that goes with the number; it does not show that the number stands for that
  whole word and nothing else.
- **Nulls.** A note in English on R8072 P18, "These Cyphers stand for Nothing", lists 12 numbers:
  1, 145, 656, 859, 596, 337, 443, 398, 955, 577, 856, 149. They are left out of the table and of the measurement,
  wherever they occur.

## Measurement (one run), and how far it goes
103 of the 514 usable lines (20%, `random.Random(22122026)`) were held out before the table was built.

**245 of 269 predictions fall in the window: 0.9108.** The best of 200 tables with the words permuted gives 0.3606
(mean 0.2058); the best of 2,000 also 0.3606. Pass mark fixed in advance: at least 30 predictions, 0.85 or more, and
at least 0.30 above the best shuffled table.

Read it as **indicative**, for these reasons:
- **The freeze never left the machine before the run.** The protocol
  (SHA-256 `f6568847a738a4bdecf664e8b5f03778e0bdf760110b2162dec59f135de67917`) was hashed locally at
  2026-12-21T23:36:14Z. There is no RFC 3161 timestamp and no freeze commit or comment, so the measurement does **not**
  follow the holdout convention of this repository (PR #1014). The preparation script was also dry-run once (line
  counts, same seed, nothing written to the folder) before the protocol was hashed.
- **The test is lax.** A prediction counts if the word occurs anywhere within one line of the plaintext, above or
  below. Five values (50, 125, 31, 697, 3) make 34.9% of the predictions.
- **Coverage is low.** The table covers 27.6% of the numbers on the held-out lines, 30.7% on the training lines.
- Transcription and plaintext are by one model family; no person has checked the numbers against the images.

## R8073 may not be in this cipher
Looked at **after** the measurement, so descriptive only. The protocol took the three records together as one channel.
The table covers 30.6% of the groups of R8071 and 31.1% of R8072, but only **9.0% of R8073**. 697 (*roy*) occurs 79
times in R8071 and R8072 and never in R8073, although the plaintext of R8073 has *Roy* five times; 50, 125 and 3, among
the commonest groups of the other two letters, hardly occur there. R8073 gives only 3 of the 269 predictions (2 in the
window); without it the figure would be 243 of 266. So the table is supported on **R8071 and R8072 only**. Whether
R8073 uses another table, or its line-by-line transcription is at fault, is open.

## Comparison with Châteauneuf's cipher in the same volume
A separate table, built earlier by us from Châteauneuf's glossed letters (52 values, not included here), shares 5
numbers with this one (18, 19, 115, 284, 384) and agrees on **none** of them; *roy* is 697 here and 553 there
(`dudout/measure/comparaison-table3.txt`, run after the table was frozen, nothing merged). The two are distinct keys.

## Second reading
A second AI reader, not shown the first readings, re-read 353 positions (328 that the first reader marked doubtful or
illegible, and 25 firm ones on the blurred page R8071 P10): 238 agree, 90 disagree, 11 were read by the second reader
only, 5 by the first only, 9 by neither. Both readers are Claude Sonnet models, so their errors may be correlated. The
transcriptions here, the table and the measurement are those from **before** the second reading
(`dudout/second-reader/`).

## Transcription doubts
- 328 of the 4,901 groups of R8071 and R8072 (6.7%) are marked doubtful or illegible. Adopting the agreements of the
  second reading would leave about 116 (2.4%); they are listed in `dudout/second-reader/PROPOSALS_en.md`, unresolved.
- R8071 P10: the photograph is very blurred; most of its numbers are doubtful.
- R8071 P8 L11; R8072 P3 L9, P4 L12, P10 L7, P11 L14, P16 L1: the two readers count a different number of groups.
- R8071 P10 L6, P14 L6, P16 L4 and R8072 P16 L1: struck groups, to be looked at by a person.

## Remaining gaps
- **No despatch without a decipherment has been read here.** Seven of them (R8075, R8078, R8080, R8081, R8086-R8088) were
  read elsewhere by Mark Vladimir Prizmic with another table, column III of the key form in Add MS 32263 ff. 4-5 (DECODE
  R7539): working paper of 23 December 2026, https://zenodo.org/records/25575310 (issue #4785). The twelve despatches of the volume with no plaintext over them
  (catalogue no. 294, removed in September 2026 and listed as readable with keys in hand; see lead 11327) are mostly
  Châteauneuf's and La Marck's. **This table is not their key.**
- About 70% of the groups of R8071 and R8072 have no value: most numbers occur on too few lines.
- R8073: not supported (above). Blocker: workable.
- The 116 unresolved positions. Blocker: workable (a person at the images).
- Reading files: AI readings of the decipherment of 1717, not checked by a person. The interlinear words of R8073 and of the
  blurred page R8071 P10 were read a second time at the images on 22 Dec (not blind). Doubtful words are counted as not
  read: R8071 11 of 1776, R8072 11 of 1626, R8073 0 of 267. The pages in clear are not transcribed (R8073 P4-P5). Blocker: workable.
- The King's letters of other dates: not examined. Nothing shows the table holds outside April 1717.

## Escalation
- siblings: only R8071-R8073 of this sender seen; further records of the volume not all opened (workable)
- clear pages: the interlinear decipherment used; the clear beginning of R8073 (P4-P5) not used to build the table (workable)
- known keys: none found; Châteauneuf's table from the same volume does not match (above)
- print: not searched beyond the sources under Prior work (workable)
- key rebuild: done, this table
- retry: not run; a new test would need its freeze pushed first

## Where the key might be used
The Kent History and Library Centre lists **U1590/O118**, "Report from Marechal d'Huxelles to M. Iberville, in cypher",
1717. As far as we found it is not digitised, and we have not seen it. It is from another writer than these letters, so
whether this cipher applies is unknown; a separate test would be needed.

## Prior work (checked 17-22 Dec 2026)
- `catalogue.json`, `research/leads.json`, `targets/` and the open pull requests were searched (22 Dec): no target for
  R8071-R8073 or for the King's letters to d'Iberville. Lead **11327** covers the 36 glossed records of Add MS 61574,
  these included (vetted partly read; it records DECODE status "N/A" for them). We did not reopen the DECODE Status
  field ourselves.
- The plaintext is contemporary: written between the lines at the time.
- A web search (17 Dec) found the British Library catalogue entries and no edition or study of this cipher; it was not
  exhaustive.

## Files
- `reading/`: French of the decipherment of 1717 and English translations. Page order rebuilt from the sentences and catchwords.
- Key, transcriptions, measurement: see `dudout/README.md`.
