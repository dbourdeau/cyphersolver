# Lichtenberg, Berlin, to the Landgrave of Hesse-Darmstadt, 7 July 1801 (HStAD D 12 Nr. 30/41): part of a French code

Status: **already known in clear; no solution is claimed.** A hand of the time wrote the French meaning above every number. This folder adds a transcription and the few key values those glosses give: 47 numbers, 41 different; 22 have a sure value, 4 a probable one, 15 stand in passages whose cut is not known. **Nothing is without a gloss, so the key could not be tested on unread text.**

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Document

Hessisches Staatsarchiv Darmstadt (HStAD), D 12 Nr. 30/41, views 194-197 (stamped fol. 151-152): a postscript, *Unterthänigstes P.Stum*, dated at the end *Berlin den 7. Jul. 1801* and signed *Lichtenberg*. German, with 13 short passages in numbers on views 195-197. No image is in this folder.

- The address is *Euer Hochfürstliche Durchlaucht*: by date and file, Landgrave Ludwig X (our inference; he is not named).
- The finding aid (Arcinsys record 1730948, as noted by our survey of 24 December 2026) lists "Teilweise chiffriertes Schreiben mit Mitteilungen aus Berlin, 1801"; the file is that of Lichtenberg, minister at Darmstadt, 1798-1819 (sweep of 11 November 2026).
- Neighbouring views opened: 189-193 (fol. 146-148), another letter signed Lichtenberg, all in clear, about the estate and accounts of the same Reckert. View 197 is the last. The stamps jump from 148 to 151: the letter to which this postscript belongs may be on fol. 149-150, which we have not seen.
- The sweep of 11 November 2026 (`research/sweep_2026-11-11_german/README.md`) paged all 197 images on contact sheets and mentions no other cipher. We did not repeat that.

## What it says

The late Privy Councillor Reckert (name doubtful) used to sell papers on the Prussian manoeuvres to several courts. Lichtenberg was told to find out how the Landgrave could go on getting them. He has found the man who made them, Weger, first bombardier, through whose hands secret things pass. Many of the "official" papers were in fact his own compositions, and Reckert charged the courts far more than he paid him. Weger will start with the manoeuvres of this year and the last. The Elector Palatine's clumsy agent, two years before, had gone straight to captains, who reported him. That the papers are Prussian is our inference from Berlin; the letter does not say so. Full text: `reading/letter_de_fr.md`, English in `reading/letter_en.md`.

## The code

- Numbers from 138 to 4402, one per word; names spelt with several numbers (*Weger* 4, *Bombardier* 5, both ending in 2823). No alphabetical order: 313 *je*, 714 *que*, 761 *par*, 1047 *de*, 1158 *ordre*, 1557 *ai*, 3355 *pas*.
- A small raised **b** goes with a plural: 1158 *ordre*, 1158b *ordres*; 2277b *capitaines*, 1591b *bonnes*, 625b *raisons*, 3045b *mains*. It is not always written: 3513 *manoeuvres*, three times.
- 3081 has a raised *n*, perhaps a German ending.
- Five numbers come back: 3513 (three times), 761, 1047 and 1158 with the same gloss word each time, 2823 at the end of both names. That is the only check the letter allows.

`key.tsv` is made by `verification/make_key.py` from `passages.txt` (numbers, gloss, cut). Grade A: as many numbers as gloss words, taken one to one. Grade B, probable: 2825 *du* (a noun is missing after it, perhaps *roi*), 138 *et* (blotted), 4023 *toutes* and 3045 *mains* (first and last of seven numbers under six words). Grade -: *Weger*, *Bombardier*, the middle of *toutes choses secretes sous ses mains*, and 3826 3081 = *de l'année passée*.

By the count of gloss words, 39 of 41 are sure; the blotted *et* and the *du* without its noun are not. The partial key alone, sure values only, gives 28 of the 41 (68.3%), and this is the share in `profile.json`. The text comes from the glosses. The key alone does not give the names or the uncut passages (`decryption.txt`).

## Transcription doubts

- 625 (view 197, p13) - read: 625b; checked: image, second copy; also 1125b.
- 1628 (view 196, p5) - read: 1628; checked: image, second copy; also 1128, 1428.
- 3069 (view 195, p4) - read: 3069; checked: image, second copy; also 3049, 3019. These three rest on one judgement: a tall curved stroke followed by a short one is an open 6. If that is wrong, all three change.
- 138 (view 196, p8) - read: 138; checked: image, second copy; also 538, 738. Unresolved.
- 3954 (view 195, p4) - read: 3954; checked: image, second copy; last figure blotted, also 3951.
- 2846 (view 195) and 1736 (view 196) - read: 6; checked: image, second copy; the last sign could be a b on the line (plurals *ordonnances*, *officiers*).
- 2909, 1557 (view 197) - read: 2909, 1557; checked: image, second copy; also 2989 or 2969, 1551.
- Reckert - read from the German hand, about ten times; also Reutert, Rentert, Rickert. Web searches did not settle it.

Two copies by agents of the same model: 44 of 47 numbers agree; the three that differ are the open sixes, set after a new look at the enlarged image. The first copyist worked with the glosses in view; the second had never seen the first copy, but saw glosses and numbers on the same image. The glosses agree word for word. The German text has one reader only.

## Prior art, 24 December 2026

- This repository: only the two sweep notes (11 November: seen, excluded as read at the time; 21 December: "not viewed"). No target, pull request or issue on "Lichtenberg" with this shelfmark. Nine characteristic pairs (761 *par*, 714 *que*, 3513 *manoeuvres*, 2783 *Electeur Palatin* ...) searched in all `.tsv` and `.csv` files of `targets/`: none.
- DECODE, public list, no login: "Lichtenberg" and "Darmstadt", no records.
- Two web searches on the letter (shelfmark; names and matter): nothing. **Not consulted:** Cryptiana, HCPortal, printed works on Lichtenberg or on Hesse-Darmstadt.

## Remaining gaps

- Fifteen numbers without a value of their own: another letter in this code would be needed. Lichtenberg's other reports from Berlin, 1800-1801, are the place to look.
- Fol. 149-150 not seen.
