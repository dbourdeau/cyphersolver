# cameron1876sc/addition_2027-01-01: Gov. D. H. Chamberlain to Sen. J. J. Patterson, Columbia, S.C., 5 December 1876 (Library of Congress, James A. Garfield Papers, mss219560409, p. 93)

Status: read (19 of 19 cipher words and 76 of 76 cipher letters, 100.0%, decoded mechanically with the existing key and no smoothing; the same 19 and 76 from the blind second reader's first-choice shapes alone). **Not a first reading:** Prof. Edward S. Holden deciphered this telegram for the Potter Committee in February 1879 and the House printed cipher, key and reading. See Prior art.

## The document

Library of Congress, Manuscript Division, James A. Garfield Papers, Series 17, Subseries 17K, `mss219560409`, p. 93 (public-domain scan linked with its checksum in `sources.tsv`, not included here). A Western Union sending blank headed `Columbia S.C. Dec 5 1876`, addressed `To Hon. J. J. Patterson, U.S. Senator, Washington D.C.`, signed in clear `D. H. Chamberlain`. Office marks: `63` in a ring and strokes like `11 W` at the upper left, a large number that looks like `719` across the printed terms, and `76 Paid` at the lower left. No decipherment is written on the blank.

The operator's `76 Paid` equals the number of cipher letters. The same holds for the four telegrams of 1 December (135, 51, 72 and 21), as the maintainer pointed out in the review of #5870, so these figures are a check on the transcription that comes from the telegraph office itself. An earlier note of ours gave 77 letters for this page; that was a miscount.

## How it was read

Forward direction (Column A plain, Column B cipher) of the table in `../addition_2026-12-31/key.tsv`. Nothing was fitted to this telegram. The original 21-letter key of 25 November (`../key.tsv`) has no value for `i` and gives 18 of the 19 words; the nineteenth, `kpis = have`, needs `i -> v`, which the 1 December telegrams supplied. The telegram uses 19 different cipher letters and adds no new pair: cipher `j`, `q` (plain `x`, `z`) are still unattested.

`decode.py --check` reproduces `decryption.txt` and checks the letter count against `76 Paid`. `control.py` scores the key unchanged: -1.6900 nats per character, against a best of -7.7601 for 25 Caesar shifts and -5.8666 for 1,000 random alphabets (mean -8.7887, z = 9.40, none as good).

## What it says

Chamberlain writes four days after the four telegrams of 1 December. Brig. Gen. Thomas H. Ruger commanded the federal troops in Columbia; on 1 December Chamberlain had called him `timid`. `Don` is probably Secretary of War J. Donald Cameron (an inference from the earlier correspondence, not stated in the telegram). The despatch to `Don` has not been found.

## Transcription doubts

Two transcriptions from enlarged line strips, the second blind (`work/readers.tsv`), and a further blind check of the whole page by an AI agent that had taken no part in the work agree on all 19 words and 76 letters. No letter had to be settled with the key.

- Two letters are struck out by the writer and were not counted: one between `x` and `s` in `xsdv`, unreadable, and one before the last `n` of `rcldn`, shaped like `n` and written again. The `76 Paid` confirms that neither was sent.
- `v` in `vks`, `rsxfpvek`, `vc`, `xsdv`, `vcdlnkv` - read: `v`; the blind reader listed `r` as a weaker shape and noted that the writer's sure `r` is different; checked: image, decode, transcription
- `z` in `uznsu` and the first `a` in `paa` - read: `z`, `a`; weaker shapes `g`, `o` listed by the blind reader; checked: image, decode, transcription

## Remaining gaps

None in this telegram. For the key, cipher `j` and `q` are still unattested (blocker: too-short; another message in this key with plain `x` or `z` is needed). The despatch to `Don` (blocker: needs-physical-access; War Department or Cameron papers).

## Prior art

`Presidential Election Investigation. Testimony taken by the Select Committee on Alleged Frauds in the Presidential Election of 1876`, House Misc. Doc. No. 31, 45th Congress, 3rd session, part 4 (Washington, 1879), contains the `Report of Professor Edward S. Holden, U. S. Navy`, dated 21 February 1879 (pp. 325-385). Addendum D (pp. 367-368) prints the Chamberlain telegrams with translations; the table on p. 330 prints the keys. Google Books `eq6KsqQxR20C`; HathiTrust `uc1.b3985546`.

| This project | Holden's number | Holden's key | Holden's reading |
|---|---|---|---|
| p. 73, 1 Dec., to Cameron | 264 | C | complete, including "See Patterson's despatches" |
| p. 76, 1 Dec., to Patterson | 265 | D | "Despatch received: Hurry up things; our friends are anxious. Any sore ? eag Ruger is tirid." |
| p. 77, 1 Dec., to Patterson | 266 | C | complete |
| p. 75, 1 Dec., to Patterson | 267 | C | complete |
| p. 93, 5 Dec., to Patterson | 268 | C | complete: "Ruger is playing the fool: see despatch (sic) to Don. Have orders sent to night. We are doing all we can." |

Where Holden's words differ from ours. As far as our copy of the print can be read (`c` and `e` look alike in it), the cipher words he prints for these places are the same as in our transcription, so the differences lie in the key, not in the signs:

| Page | Holden prints | Ours | Cipher | Which the image supports |
|---|---|---|---|---|
| p. 73 | `twenty four` | `twenty [four]` | `ocvu` | The ink has `ocvu`, which gives `fotr`. Both readings mean `four`; Holden does not mark the slip, we count it as a hole. |
| p. 73 | `Patterson's` | `Pattersons` | `fpvv=suxcdx` | The same letters; he adds the apostrophe. |
| p. 75 | `Taft's` | `Tafts` | `vpovx` | The same. |
| p. 76 | `Hurry` | `[Hurry]` | `yrddn` | The ink has a final `n`, which gives `hurrd`. Holden does not mark the slip, we count it as a hole. |
| p. 76 | `Any` | `and` | `lgn` | Ours. `n` is `d` in `Ncealboy` (`Despatch`) and `dcocvtcn` (`received`) in the same telegram. |
| p. 76 | `sore` | `some` | `efjc` | Ours. The third letter is a clear `j` with its dot, and the same `j` stands in `bvjvn`. Plain `r` already has another sign here, `d`. |
| p. 76 | `?eag` | `[weak]` | `qclk` | The ink gives `weag`, with `q = w` from the table read backwards. Holden left the first letter open. We take it as a slip for `weak` and count it as a hole. |
| p. 76 | `tirid` | `timid` | `bvjvn` | Ours, by the same `j = m`. |
| p. 77 | `Thanks, hurry up all right.` | `Thanks. Hurry up. All right.` | | The same words, other punctuation. |
| p. 93 | `to night` | `tonight` | `vcdlnkv` | The same letters, written as one word on the form. |

All other words are the same.

Holden's Key C is the forward table of this folder without plain `j`, and with one entry out of place: the table on p. 330 leaves plain `s` empty and prints `s` against plain `x`, while his own readings need `s -> x`. He prints the key of p. 76 as a separate, incomplete Key D. What remains ours: that Key D is Key C read backwards, the corrected reading of p. 76 (`and some [weak]. Ruger is timid`), the pair `m -> j`, and the link to Cameron's telegram of 25 November, which is not among the telegrams in Addendum D and for which no earlier reading was found (`../NOTES.md`, Prior art). The print was found after the reading and was not used for it.

## Provenance and licence

Contributed by Andrew Beling, with AI agents, 1 January 2027, CC BY 4.0. No person has compared the transcription with the scan yet.
