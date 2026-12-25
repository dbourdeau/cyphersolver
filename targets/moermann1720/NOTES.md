# Vienna and Munich, December 1719 to August 1720 (BayHStA, Gesandtschaft Wien 137): the key of `mirandola1723` fits; decoded, not read

Status: **decoded, not read**. The key published in `targets/mirandola1723` (PR #3366), unchanged, was tested on the enciphered passages, which carry no clear text: **passed**. 262 numbers: 162 take a value of the published key, 69 a value added here, 28 have no value and 3 are not settled.

Contributed by Brice Dudout, with Claude agents. The key is Brice Dudout's work with Claude agents, #3366. No person has checked the copies against the images.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 137**, 86 images. German drafts of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann (named in the addresses, images 008 and 085), to the Elector Max Emanuel, and letters from Munich "ex commissione" of the Elector. Dates were read by one agent.

| Images | Date | What |
|---|---|---|
| 046 right | 5 Dec 1719 | draft |
| 022 right-025 left | 9 Dec 1719 | draft on the North and the peace with Spain |
| 042 | 12 Dec 1719 | letter from Munich, repeats the numbers of 046 |
| 015 right-016 left | 19 Jan 1720? (image 020) | draft on Mecklenburg and Moscow |
| 013 right-015 left | 22 June 1720? | draft on the Swedish succession |
| 025 right-026 | 13 July 1720 | draft of a postscript |
| 030 right-031 left | 24 July 1720 | draft |
| 071-073 | 27 July 1720 | draft |
| 056 | 29 July 1720 | letter from Munich |
| 032 | about 6 Aug 1720 | draft |
| 034 | Aug 1720 | letter from Munich, repeats the numbers of 032 |
| 036, margin | Aug 1720 | note beside a postscript on the congress of Cambrai |

All 86 images were looked at on contact sheets, those above enlarged. No clear text of the passages was found above the numbers or beside them. A single number in a page of clear text can have been missed: two on image 015 left (588 and 655) were seen only after the test and are not in the transcription.

## The knot is an 8

In the drafts a lying knot of two loops stands inside many numbers. The first pass of `moermann1723` (PR #3779) took it for one or two zeros; its second pass, made after this folder on full-size images, reads it 8 as well. The clear text of the 1723 drafts shows it: "164w" for the peace of 1648, "wbris" for 8bris. Here a letter from Munich repeats numbers of a draft in another hand, with an upright 8:

| Draft | Letter from Munich |
|---|---|
| image 046: 46**w** 723 15 5**w**7 437 167 72 265 20 77 60 | image 042: 46**8** 723 15 5**8**7 437 167 72 265 20 77 60 |

Both blind copyists saw the knot in the draft. In the letter one wrote 8, the other left 8 or knot open. The draft of image 032, and the letter of image 034 that repeats it, write the same title, *e general com-mi-ss-*, with an upright 8 (587). The protocol fixed w = 8 everywhere before the copies were opened. It also says that the coordinator had noticed that this makes one group readable (image 023, *me-c-h-l-e-n-bu-r*).

Three loops after a 2 are 8 and 0, or 0 and 8: 280 *er* (images 013, 014, 023, 026, 072) or 208 *si* (016). The shape does not tell which; the sense decided, after the test.

## Images

Copies made on images **900 pixels wide for a double page**, enlarged five times. The archive's full-size images were not fetched. Terms of use as in `targets/mirandola1723/NOTES.md`; no image is copied here.

## Test

Protocol, program and copies were hashed before the coordinator opened the copies (`verification/PROTOCOLE.md`, `GEL.txt`; local hashes, no outside time stamp). Measured once. The question is whether the key gives more German than the same key with its values shuffled: mean log-probability of the letters that pass from one number to the next, letter model from *Simplicissimus* (Project Gutenberg 55171). The letters of images 034 and 042 were left out, since they repeat the drafts.

| | Result | Required |
|---|---|---|
| Numbers on which the two copies agree | 237 (copies: 261 and 262) | |
| of these, in the key | 135 | |
| Pairs of neighbours, both in the key | **68** | 40 |
| Score of the key | **-2.735** | above every shuffled key |
| Best of 5,000 shuffled keys | -2.890 (mean -3.598) | |
| Best of 5,000 keys shuffled among values of equal length | -2.874 | above 99 % of them; above 100 % |

Without a criterion: with the knot read as 0 or 00, the score is -2.930, below the best shuffled key (-2.876): **the same test would have failed** (`verification/ANCIEN-NOEUD.txt`).

The test shows that this is the same code, three years earlier. It does not show that any given number was copied right.

**Known before the protocol was written:** the coordinator had seen the images, the key and the work on `moermann1723`, and had recognised some groups. The two copyists had seen none of this.

## Values added after the test (`key-additions.tsv`, grade D, no score)

23 values from the context and the alphabetical order of the table. One, 523 *England*, is taken over from the first pass of `moermann1723`; the 5000 of that pass is 588. The other values added in that pass (37, 137, 272, 656, 763) do not occur here; its 2000 *er* is simply 280 *er* of the published key.

The second pass of `moermann1723` (`key-additions-2.tsv`, 36 values, grade D) shares seven numbers with the list here, with the same values: 57, 71, 475, 523, 588, 883 and 1012. This is no independent support: that list gives this folder as the origin of six of them, and 523 came from there. Of its other numbers only 102 *uz* occurs here, in *wi-n-di-sche-g-re-[102]*; it would give *Windischgreuz*. It is not entered: 102 stays without a value and the counts are unchanged.

Two names can be checked outside the document:
- **Cadogan** (image 032, August 1720) comes from published values alone, *ca-do-ga-n*. Lord Cadogan was British ambassador in Vienna in 1719-1720 (list of British ambassadors to the Emperor, Wikipedia).
- **Neidhat**, "president of the chamber in Silesia" (image 016): Johann Baptista Neidhart was Silesian Kammerpräsident from 1711 to 1722 (VieCPro database, seen through a web search only). *Neidhat* needs 35 *i*; *president* and the *s* of Silesia are additions.

Starhemberg as ambassador to London (image 023) was searched for and not confirmed.

`reading/phrases_en.md` lists the phrases. They are not a reading of the drafts: the clear words around them were not copied twice.

## For `moermann1723` (PR #3779)

Done there. Its second pass, with new copies of full-size images, reads the lying knot as 8 by a rule fixed before the copies: 460 is 468 *der*, 2000 is 280 *er*, 5000 is 588, 370 is 378. The published key then scores -2.519 on 139 pairs of neighbours (best of 5,000 shuffled keys -2.979); the first pass had -2.699 on 101 pairs. That folder is still "decoded, not read".

Before that pass we had tried the first copies again with the knot read as 8: -2.596. That was a look back on data already measured, not a test, and the second pass replaces it. That folder is not touched here.

## Transcription doubts

- 102 (036, after *wi-n-di-sche-g-re*) - read: 102 in both copies; checked: image; *z* is expected, and 82 is *z* in the key. The second pass of `moermann1723` gives 102 *uz* from one place (grade D). Left without a value.
- 207 (032, 034) - read: 207 *se* in both hands; checked: image, second hand; "Commissarius" would want another value.
- "an" or 22 (014 left, between 150 and 57) - read: open; checked: image; 22 *l* would give Holstein.
- 1012 (036, 072 left) - read: 1012, doubtful; checked: image; copies have 182, 1052, 1072, 1872.
- the lines settled on the image after the test, by an agent that knew the key, are in `verification/settled-lines.tsv` (43).

## Prior art (25 Dec 2026)

Searched: this repository, its pull requests and issues (Mörmann, Gesandtschaft Wien, 137): nothing on this volume. `windischgraetz1720` and `windischgraetz1720b` hold the Emperor's letters to the same Count Windischgrätz, in other ciphers. Two web searches found the archive's file titles, nothing on a cipher. **Not done:** DECODE for this shelfmark, Cryptiana, printed works.

## Remaining gaps

- 28 numbers without value (635, 655, 723, 1006, 386, 431, 563 ...), mostly persons and courts - blocker: open-codes; more letters of these years would give them.
- 3 places not settled, 19 numbers doubtful - blocker: illegible at 900 pixels; the full-size images should settle most of them.
- The clear text of the drafts - blocker: workable; not transcribed.

## Escalation

- [x] siblings: same code as `mirandola1723` (Feb 1723) and `moermann1723` (Oct-Nov 1723).
- [x] clear-pages: no clear text for these passages on the 86 images; two letters from Munich repeat the numbers.
- [x] known-keys: `mirandola1723` fits; the French codes of `torring1718` and `torring1721` were not tried.
- [ ] print: not searched.
- [ ] key-rebuild: 23 values added; more need more text.
- [ ] retry: at full image size.

## Files

`transcription/minutes.txt`, `decryption/minutes.txt` (unedited output of the key), `key-additions.tsv`, `reading/phrases_en.md`, `verification/` (protocol and copying rules in French, hashes, two blind copies, line selection, settled lines, programs, results).
