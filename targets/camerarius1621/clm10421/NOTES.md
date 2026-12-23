# Three letters of May-July 1622 in the code of camerarius1621 (BSB Clm 10421, scans 73-77)

Status: **decoded, not read.** A proposed reading and an English translation are given (`reading.md`, `translation.md`), but nobody else has reviewed them and no person has compared them with the manuscript.
Prepared with Claude agents, for Brice Dudout (22-23 Dec 2026). The working files of 22 Dec are in French.

| letter | cipher words | sure | probable | open | sure | sure + probable |
|---|---|---|---|---|---|---|
| L1 | 80 | 43 | 35 | 2 | 53.7% | 97.5% |
| L2 | 40 | 17 | 12 | 11 | 42.5% | 72.5% |
| L3 | 10 | 4 | 6 | 0 | 40.0% | 100% |
| all | 130 | **64** | 53 | 13 | **49.2%** | 90.0% |

Codes are included (60 of the 130). Most of the 34 probable codes are values guessed from the sentence and the alphabetical place, so the last column is not a share read.

## Documents

Munich, Bayerische Staatsbibliothek, Clm 10421 (Collectio Camerariana), digitised microfilm [bsb00116469](https://www.digitale-sammlungen.de/en/view/bsb00116469?page=73), Public Domain Mark 1.0. No image is in this folder. The BSB describes the volume as letters of Rusdorf, vol. III, 1620-1626, mostly autograph drafts, the rest copies.

| id | scans | date on the leaf | recipient |
|---|---|---|---|
| L1 | 73-74 (f. 36) | 26 June / 6 July 1622 | "Al cancelliere de Heidelberg" |
| L2 | 75-76 (f. 37) | 5/15 June 1622 | not named |
| L3 | 77 (f. 38) | 8/18 May 1622 | not named |

**Writer: not established. Johann Joachim von Rusdorf is possible.** The leaves are unsigned.
- For: the volume is his. In L1 the writer says that he has been to Ödenburg twice; L2 reports what "rusdorf" saw and heard there.
- Against: L2 names "rusdorf" in the third person, beside an "io". This is weaker than it looked: in the same code Camerarius writes of himself in the third person (n.194).
- Open: L1, L2 and L3 speak of a Resident as someone other than the writer (in clear in L3, a guessed code in L1 and L2). If Rusdorf was that Resident, the writer is someone in his service.
- The code shows that the writer belonged to the Palatine service. It does not name him, and nothing points to Camerarius.

**Place: not established**; Vienna is likely. **Recipient: established for L1 only.**

## What the letters say

Sure, or in clear:
- **L1**: letters are delayed; the writer will use the way by Nuremberg. Duke Christian's defeat has raised joy at court. The Emperor has answered the Hungarian grievances graciously, but the diet does not go as easily as was thought. Nethersole has been sent. The writer has been twice to the place of the diet. The Margrave of Jägerndorf is said to be coming with many Hungarians. The writer hopes that his papers will be sent to the King of Bohemia, and speaks of the danger "we" are in.
- **L2**: the Danish ambassador's negotiation and his departure from Vienna; copies sent to Nethersole at Mannheim, the King of Great Britain and Brussels. Letters go by Nuremberg to "our good Mr Bosch", who earlier sent letters for Jägerndorf and others, passed on "not without danger". Cossacks cross Bohemia towards the Palatinate; peasants rise in Moravia.
- **L3**: are the roads free after the victory of the King of Bohemia and his "miraculous return"? Mr Andreas Pawel has been kept informed. The writer hopes for a promotion, or to be recalled.

Probable only (guessed codes): the Empress to be crowned in a few days; the summons of an imperial diet to Regensburg for 1 September; help from "Gabor" (Bethlen); letters sent by Stuttgart.

## The key

The maintainer saw that the letter key first drawn from this volume is the table of camerarius1621 with the additions of pull request #3161. `redecode/decode.py` checks it: **36 numbers in both, 36 the same** (`redecode/identity.txt`). Four more numbers are known only from the glosses of this volume: 10 = b, 35 = m, 40 = l, 69 = t.

The code list also agrees. The key as used is in `redecode/key-used.tsv`; `../key.tsv` and `../n59-60/key_extension.tsv` are not changed.

**A value contradicted: 1683.** `../key.tsv` has *König in Dennemarck*. In these letters it must be the *King of Bohemia*:
- L3 speaks of the victory and return of "il 1684" (König in Böhmen), then of "il ritorno del detto 1683": the same person.
- On scan 493 of this volume two agents, working apart, read a faint gloss over 1683 as "Roy de Bo[..]".
- On Clm 10397 scan 749, one of the two sources of the entry, the glosses over 1683 and 1684 look the same to our agent; on scan 582, the other source, the gloss ends like "Bemen", not like "Dennemarck" over 1687 on the same page. For its author to decide.
- The gloss "Conseil ..." noted here for 1683 on scan 499 probably belongs to 628 on the line above.

**Other points for the key, not applied to it:**
- 2453 is glossed *Regenspurg* and 2748 *Straßb.* on Clm 10397 scan 749.
- 43 is *o* wherever it occurs here.
- 501 is a person called "signor", so [?Cardinal] does not fit well; it stays open.
- 918 *Angleterre* in the first key of this volume is probably 118: two agents read 118 on scans 493-494, and it fits the order (Anglia).
- 48 stands where *q* is wanted (quem, qui); 68 once (quale); 36 once for *h* (bosch); 21 once for *d* (edinburg). One to two places each; not added.

**Guessed codes** are in `redecode/words.tsv` with the reason for each: 226, 421, 654, 1146, 1354, 1530, 1651, 2054, 2089, 2172, 2185, 2453, 2473, 2496, 2679, 2753, 2852, 2904, 3109. **Open**: 501, 599, 870, 911, 1127, 2144, 2622, 2759.

## Second decode (23 Dec 2026)

- The rule (`redecode/RULE.md`) was hashed, and stamped by freeTSA (RFC 3161, `RULE.tsr`, 05:07:05 UTC), before the key was applied by script and before the images were opened again. **It was not blind**: the operator had seen the numbers, the keys and the maintainer's comment, and had already recognised many words.
- The hashed transcriptions are unchanged. 33 changes to numbers are in `redecode/corrections.tsv`, each with its reason. Two drop a number cut at the edge. In two, no earlier reading had the new number; those can only give a probable word. In the others one of the three earlier readings already had it.
- Added after the rule: the glosses of scans 493-494 and of Clm 10397 scans 582 and 749. They were used only for probable values and for 1683; they make no word sure.
- C1, passed: where the first key had no value, the two blind text readers of 22 Dec, who never saw this key, had proposed 63 letters (21 without 15); all 63 are those of the key. Best of 5,000 shuffled keys: 0.889.
- C2, passed: Italian four-letter score above all 5,000 shuffled keys, z = 5.39 (bar 5, the one that the first key failed with 4.45).
- The controls support the letter table. They do not test the codes.

| | sure | probable | open | cipher words |
|---|---|---|---|---|
| 22 Dec, first key | 21 | 44 spelled (+ 6 codes, counted as holes) | 68 | 133 |
| 23 Dec, new key, numbers unchanged | 54 | 57 | 19 | 130 |
| 23 Dec, with the corrected numbers | 64 | 53 | 13 | 130 |

The total differs because the words are divided differently (for example *t* + *ermine* is one word). The rules differ too: on 22 Dec every code was a hole, now a code with a value counts.

## First decode (22 Dec 2026)

1. Transcription of the scans without a key (`A-v73-77/`), then a second blind one at full size (`A-v73-77-HD/`): 385 of 440 positions agree (87.5%).
2. Key from the glosses of the time on another letter of the volume (scans 497-503, `B-mesure-cle/`): on glossed words kept aside 25 of 25 covered letters right, best of 5,000 shuffled keys 0.40, by an operator who had seen the pairs.
3. Two tests, both failed (`C-lecture/`): 15 = a (the procedure found only 13 of 24 known letters again) and the language test (z = 4.45, 5 required). The new key gives 15 = a from contemporary glosses.
4. Two text readers working from the key output alone, then a third reading of the disputed numbers (`D-departage/`). Count: 21 sure, 44 probable, 9 open, 59 codes; 21 of 133 (15.8%).
5. The code list of camerarius1621 had been refused as a source: 3 of 4 codes glossed in both agreed, under the 0.80 fixed beforehand. The fourth was 1683, discussed above.

`first-decode/` holds that output; `tools/export.py --check` rebuilds it from the frozen files (on Windows too: paths with forward slashes, files read as UTF-8). Its hashes were made on one machine, with no outside timestamp.

## Prior work

**No earlier publication found.** Searched by OCR, so a miss does not prove absence: Rusdorf, *Consilia et negotia politica*, ed. Loen, 1725 ([bsb11056958](https://www.digitale-sammlungen.de/de/view/bsb11056958)); Cuhn, *Mémoires et négociations secrètes de Mr. de Rusdorf*, 1789, vols. [I](https://www.digitale-sammlungen.de/de/view/bsb10717032) and [II](https://www.digitale-sammlungen.de/de/view/bsb10717033); the pamphlet *Nachtrab Anhaltischer Cantzley*, 1624 ([bsb10514675](https://www.digitale-sammlungen.de/de/view/bsb10514675?page=33)), whose two Rusdorf letters from Vienna are of September 1621, not these. DECODE (keywords), Tomokiyo's list, `catalogue.json`, `research/leads.json`: no entry for Clm 10421 on 22 Dec 2026.
Not opened: VD17; Tübingen Fo XII a 413; Halle; the 1727 issue of Loen; Schubert (1955).

## Transcription doubts

- numbers with `?` in `redecode/decryption.txt` - read: as printed there; checked: image, three readings; not settled
- 24 53 (scan 73, "zu ... den 1 Septemb.") - read: 2453; checked: image; the 24 may be struck out
- 131 (scan 74), 49 for 44 (scan 75) - read: 31, 44; checked: image, decode; the word stays probable
- 48 at the end of *accommodat-* (scan 73) - read: 48; checked: image; 43 = o is wanted

## Remaining gaps

- 13 open words, 34 probable codes - blocker: workable. The other letters of Clm 10397 n.129-210 are glossed in the same code and should give many of them.
- no review of the reading by someone else - blocker: not-attempted

## Files

| file | content |
|---|---|
| `reading.md`, `translation.md` | proposed reading, English translation |
| `redecode/` | rule, corrections, words with reasons (`words.tsv`), output, counts, controls; `decode.py --check` rebuilds |
| `first-decode/`, `tools/export.py` | output of 22 Dec and its script |
| `A-*`, `B-mesure-cle/`, `C-lecture/`, `D-departage/` | frozen working files of 22 Dec, unchanged |

Some frozen scripts still carry a folder path of the machine they ran on. `C-lecture/tests.py` and `redecode/controls.py` need five Project Gutenberg texts that are not included (hashes in `redecode/controls.json`). `C-lecture/test-10424.*` is a side test on another volume, without result. Listed in the hash files but not included: the images, and an OCR extract of Cuhn II.

## Credits

- **lccompany (WAINUT)**: the key of camerarius1621.
- **Brice Dudout** (dudout), with Claude agents: the letters, the glosses of Clm 10421 and the letter signs of Clm 10416, this decode and translation.
- **The maintainer**: saw that the two keys are one.
- The glosses are the work of unknown hands of the time.
