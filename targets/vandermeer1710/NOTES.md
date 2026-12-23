# Vander Meer, envoy in Savoy, 1708 and 1710 (Nationaal Archief 1.01.02, inv. 11715 and 11718): key rebuilt from the clear text of the time

Status: **already solved at the time**: the registers have the clear text between the lines of both letters. New here are the transcription and a **partial key rebuilt from it**. No new reading is claimed; no write-up.

Contributed by Brice Dudout, with a Claude agent (claude-opus-5-6). No person has checked the transcription or the key against the images.

## Documents

Two letters of the envoy of the States General in Savoy, copied in the registers of incoming secret letters under the heading "Savoijen". The 1708 copy is signed "A. Vander Meer".

| Id | Place and date | Inventory, scans | Passages in cipher | Groups | Different |
|---|---|---|---|---|---|
| turin | Turin, 24 May 1710, received 14 June | 11718, 403-404 | T1-T8 | 306 | 169 |
| maurienne | camp at St-Jean-de-Maurienne, 28 July 1708, received 17 August | 11715, 510-511 | M1-M7 | 220 | 147 |

The Turin letter runs over scans 402-405; its date (402) and signature (405) were read only in the machine transcription (HTR) of Open Archieven. The other scans were read on the images. `maurienne` is complete.

In 1710 he reports on a plan for a rising in Dauphiné: an agent to go back to Geneva, money, arms and powder. In 1708 he gives the plan for the next days: Rhebinder's march over Mont Genèvre to invest Exilles. Dutch texts and English translations are in `reading/`.

The clear text between the lines **runs ahead** of the figures: it is written in one go over the first rows, and the last rows of a passage are bare. So it does not say which group stands for which letters. That had to be worked out.

## System

222 different groups in the two letters.

- **1-200**: single letters with homophones (*e* has 16 groups), a few pairs (*oo*); no alphabetical order (4038 pairs in order, 4406 against).
- **from 218**: words in alphabetical order: 218 *aldaar*, 236 *ander*, 241 *armee*, 244 *artillerie*, 251 *betaalen*, 296 *daar*, 325 *deselve*, 351 *een*, 363 *ende*, 390 *generael*, 400 *haar*, 422 *het*, 440 *in*, 450 *is*, 470 *meer*, 499 *niet*.
- **barred numbers** (written `13^` here) carry the same alphabet on after *niet*: 13^ *om*, 17^ *onder*, 23^ *op*, 26^ *over*, 44^ *sal*, 49^ *sijn*, 56^ *soo*, 65^ *sullen*, 68^ *te*, 76^ *tot*, 84^ *van*, 122^ *wat*.
- **numbers with a circumflex**, also written `^`: names and titles: 117^ the Duke ("Syne Con. Hoogh."), 161^ *Turin*, 172^ *Dauphine*.

The alphabetical order was **seen after** the values of 1710 had been set. In the words from 218, 1202 pairs are in order and 2 against (*dan* 295 before *daar* 296 and *daarin* 299); in the barred words, 382 against 1. It supports the values seen only once there. For the letter 1708 the agent knew of it.

## How the key was found

1. **1710.** A program (`verification/align.cpp`) cut the clear text into consecutive pieces, one per group, and looked for the cutting in which each group keeps one value. Eight starts. 46 repeated groups had the same value in at least six of the eight.
2. The same search on 200 copies with the groups shuffled inside each passage: real score -1347.3; the 200 copies from -1667.5 to -1593.3 (mean -1636.6, standard deviation 12.6), and at most 7 stable groups against 46.
3. The agent settled every group by hand from that cutting (`verification/alignment1710_frozen.txt`, 169 groups).
4. **1708.** That key was tried on the second letter, first on the HTR, then on the image; then the second letter was used to extend it.

### The key of 1710 on the letter of 1708

- **HTR, bar set before:** 151 of 168 letters (0.899) of the values the key gives are found in order in the clear text of 1708; the best of 200 keys with the values exchanged reaches 0.583, the mean 0.507. The bar was: above all 200, by 0.15 or more.
- **Image, afterwards:** the key covers 157 of the 220 groups, and 154 fit the clear text. The three others are 88 at M2.1, 119 at M4.24 and 364 (*ende* for *enden*).

So both letters use the same table. This was **not a blind test**: the agent had seen the 1708 page in HTR and noticed some agreements before writing the protocol, and set the values on the image while knowing the key. `verification/check_key.py <this folder> test` gives the first figures again.

### Departure from the protocol

The protocols (in French) were hashed locally before each run (`verification/SHA256-freeze.txt`), without an outside time stamp. The first version of the program lost part of the text on some shuffled copies (numbers too small for the machine), which gave them false high scores. 66 of those runs had been seen when this was found. The program was corrected, with a check that no text is lost, and everything was run again; the score of the real text did not change.

## Key

`key.tsv`: group, value, attestations, positions (passage.place), grade, note. It covers only the groups seen in these two letters.

| Grade | Groups | Meaning |
|---|---|---|
| sure | 128 | the same value at two or more places |
| probable | 89 | seen once, or (119) with a conflict |
| none | 5 | 48, 67^, 72^, 170, 179 |

Conflicts: 192 is *e* twice, but at T2.22 the clear has *na*; 119 is *k* in *konnen* (T5.17) but stands for the *l* of *Col* (M4.24), probably a slip of the copyist; 88 is *g* elsewhere, but M2.1 stands where the clear has *van de* (88^, perhaps with the bar left out).

The cipher and the clear differ in small ways: *seggen* and one *is* (T7) have no group; the clear has *te* where the cipher has *tot* (M2, M4, M6, M7); the cipher spells *derwaars*, *gedruckt*, *conschientie*, *kruyt*.

## Transcription doubts

- 52 (T2.38) - read: 6, 52; checked: image; written "6,52" with a comma between, could be taken as 652.
- 499 (T7.17) - read: 499; checked: image, decode; added small between 452 and 88, the first figure could be 1; *niet* fits.
- 172^ (T2.10) - read: 172 with a circumflex; checked: image, decode; the same sign stands on 161 and 117 in 1708.
- 192 (T2.22) - read: 192; checked: image, decode; does not fit *na*.
- 117 (T7.113) - read: 117; checked: image, decode; the last figure is written over another.
- 119 (M4.24) - read: 119; checked: image, decode; does not fit the *l* of *Col*.

One reading only, by an agent who also knew the clear text; no second reader.

## Prior work

Searched on 22 December 2026: this repository (catalogue, leads, targets, research, open pull requests) for the shelfmarks and the name; the AI register of the HCPortal (2184 records); nothing. In DECODE, record 2804 is a **key** "van der Meer 1723" (Nationaal Archief 1.10.29, inv. 5345, 47 pages, sign-in required): not seen, so **not compared**. The record search of DECODE could not be used by script. Printed editions, among them the Heinsius correspondence, were not opened.

## Remaining gaps

- Scans 402 and 405 of inv. 11718 have more groups of the Turin letter, not read on images.
- A letter of 1707 (inv. 11713, scans 443-445 and 475) has several hundred groups with clear text in the margin; it was not used and would extend the key.
- DECODE record 2804 should be compared.

## Images

Nationaal Archief, The Hague. Not in this repository.
