# capilupi1546: check on screenshots of the pages (23 Dec 2026)

System Y (02r, 04r, 05r, 05v, 06r, 06v, 07r) was read again by digit shape, from screenshots of the library's viewer taken by hand by Brice Dudout. No other image was used. All readers are AI agents (Claude Opus 5.6).

1. The rule was written and hashed first (`PROTOCOL.md`, in French), then the readings, then our files were opened.
2. 02r, 04r, 05r, 05v, 06r and 03r were read by the agent that wrote the rule. It had seen the commit titles only (650 of 692 words; a "5 1" between the lines of 02r). 06v and 07r came later, when that agent had seen our text of them, so another agent without key or text read them (`PROTOCOL-2.md`).
3. Each difference went to an arbiter, another agent without key, which read enlarged details mixed with undisputed ones and was not told what was in question. A sign changes only if the arbiter gives the new shape without a doubt. The sense is never a reason.

| file | SHA-256 |
|---|---|
| PROTOCOL.md | `a975c54b71c856e548b777f65bb81fea7e12e509a18687ddc1c117e800d6887a` |
| PROTOCOL-2.md | `6cf9dfda1b650ccc1b5e647d227e67bacda9fe554a12b0bf8af8379475877dca` |
| reading_1.txt (04r, 05r, 05v, 06r) | `3aeb92ee7a553d3437ace44a695d7fd72a10759c85fbb8d137a5aa874b6c4835` |
| reading_2.txt (02r as p02, 03r as p03) | `93ac865a28fdc95e368d0a05e1d96ccf26d3b6c429bc2bc760f9e2dcf3bb610e` |
| reading_3.txt (06v, 07r) | `cbfc3119250fdcc12a06e2b0f5439fb98cf37c1589018ede464ea7967ea0663f` |

The hashes were made locally, with no outside time stamp.

## Result

| folio | our signs | the same | sure words before | after |
|---|---|---|---|---|
| 02r | 767 | 763 | 122 of 128 | 122 |
| 04r | 818 | 818 | 116 of 118 | 116 |
| 05r | 922 | 918 | 133 of 148 | **135** |
| 05v | 64 | 64 | 9 of 10 | 9 |
| 06r | 883 | 883 | 134 of 144 | 134 |
| 06v | 658 | 654 | 95 of 102 | 95 |
| 07r | 260 | 259 | 41 of 42 | 41 |
| total | 4,372 | 4,359 | 650 of 692 (93.9 %) | **652 (94.2 %)** |

The key is unchanged and no sure word is lost. 95 % needs 658: still read in part. All places are in `differences.tsv`. The change on 05r line 16 undoes one made on 22 Dec 2026 (7 to 9). In *Vostra* one more digit is marked [5/1] in our file: the new reading has 5, the arbiter "1?"; it is not a difference, and it is counted as 5, as before.

A sign marked doubtful on one side only, with the same shape on both, was not sent to the arbiter. The rule did not say so clearly; this was settled when the differences were listed.

**Left open.** For *fece*, *più* and *che* (07r) three blind readers now see a 9, the sign sheets of 18 Nov 2026 have 7, and the arbiter was unsure. With the three words the total would be 655 (94.7 %).

## System X, 03r

`reading_2.txt` also has 03r (lines p03). Counting 7 with 9 and 4 with 9 as our file does, 881 of 890 digits agree. But the page has two signs where our file writes 7: a short flat 7 (77 places) and a long hook (50 places). Our 9 and 4 (129 and 40 places) looked like one sign to this reader. 09r was not read. Struck digits and the small letters above the lines were noted, not checked.

## Limits

- No person has checked these signs. The readers are the same AI model as in the reading of 22 Dec 2026, so their errors may be correlated.
- The screenshots are smaller than the library's full images.
- On the undisputed details the first arbiter gave the same shapes everywhere; the second gave "7?" for two hooks of 07r that all readings have as 9. In that hand the hook is short, so its doubt on 07r line 2 says little.

## Screenshots used (SHA-256, not included)

```
f5ced2dbd651bda2d79aa457ffcef84265f7af37f0941cd4a8d503148ecd1598  f107_label03r_bas_capture.png
4313cec4bf41c1f57d86f022bac514791bbd22d51082ecc73381b57b2adac041  f107_label03r_haut_capture.png
7faae0e2eda255f1834b9cfc89abf7799b1850508c6d91bb8bb42640a1c654ea  f108_label04r_bas_capture.png
fa687bf113cee964f5c51df8b7b4d9dedd221ad47c6a0d8d2724ca028aef0236  f108_label04r_haut_capture.png
1a7780bf31dcec3c26245e9ad85498a1ace27ad84e60335499a89882760868e1  f109_label05r_bas_capture.png
685c4a0ee89525fe591cfd24ac32bc16b358cfe5af14d67129903da5b10cad31  f109_label05r_haut_capture.png
22151ea689563b0e5b902d33cc668d843d6d76ed02bff4af4f03ca0fb45ec785  f110_label06r_bas_capture.png
86fa1f89598deb41b2a32893d65edc38d3c7b04ac771bbcd61c519f2d9649e10  f110_label06r_haut_capture.png
620b15ecfcc3f7eb1f91f4658544f66dc313f81a31fa177914ce8a7a81853eb6  f111_label07r_capture.png
68d6f4ec6c484a312fe8c351f066250848a58f34a4b74bcc7c694ae67394a8fd  f112_label09r_capture.png
80b177a5d0df96a0146072acaa8cbaff715dadcd0d7d473f0d88e9f4b7a33862  label02_quinze_lignes_capture.png
136dadcda88672d864c3825ae5ad429108ff05f4e49103e2aaddbade49a9c720  label05v_capture.png
da734358042506a83e97e8fed67338a6ae8594aabdf7e176bed7f22850383683  label06v_capture.png
```
