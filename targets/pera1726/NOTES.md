# pera1726: the French embassy at Pera to Prince Rákóczi, 21 December 1726: deciphered in part with a key rebuilt from glosses of 1725

Status: in progress. 63 of 94 cipher words (0.670) are sure, that is, given by glosses of the time; 15 are probable (78 of 94, 0.830, with them), 8 are guesses from one context, 8 are open. Under the 80 % of sure words needed for "read in part, open avenues". No write-up page yet.
A Hungarian edition of selected letters between d'Andrezel and Rákóczi exists (Köpeczi, 1984) and **we have not seen it**: this letter, or its clear text, may be in it.

Contributed by Brice Dudout, with Claude agents. No person has checked the figures on the image.

## Document

Centre des Archives diplomatiques de Nantes, 166PO/A/130, "Correspondance avec le prince Ragoczi II, suivie du testament du prince (mars 1726-1736)", media
[87](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/4bf9lnt230jq/43468a90-bebd-4d25-ab51-58f5a6ab5604) and
[88](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/4bf9lnt230jq/cb7ee5df-d057-4f82-abea-b78e32d64672). Embassy copy, headed "A Pera le 21. Xbre 1726 a neuf heures du soir",
with "a M. le prince Ragotzky" beside it. No signature on the two media. The ambassador then was Jean-Baptiste Louis Picon, vicomte d'Andrezel; that he is the writer is our inference.
Clear text with three passages in figures, 176 groups, 98 different, from 12 to 534. No decipherment on the leaves.

The images were read in the archive's viewer, page by page, in Brice Dudout's browser; they are not reproduced.

## What it says

Baron Vigouroux leaves for Rákóczi's residence in spite of a bad shoulder. Rákóczi may (question?) him on Doctor Fonseca and M. de Bonnac. He should write a word to the Grand Vizier to put him
on his guard against what may come to him from "their" side. As people seem to want to make the writer suspect the loyalty of M. Le Noir, first dragoman, he would like to know where he
stands, through someone he could trust, and to have the Grand Vizier told of it by Rákóczi himself. See `reading.md` and `translation.md`.

## Key

`key.tsv`, 168 numbers: syllables, letters, common words, names and titles, several numbers for one value (s: 180, 229; e: 50, 59; a: 10, 19); no order seen.

- **gloss** (151): from clear text written above the figures at the time, in 166PO/A/129 (April 1725 - February 1726), media 64, 93, 94, 107, 108. On media 64 the gloss is group by group; on the
  others it is word by word and the cut into groups is ours.
- **context, repeated** (6): 218 tre, 357 sieur, 374 in, 239 t, 255 même, 85 me; each fits at two or three places of this letter.
- **context, once** (11): 412 doc, 383 fo, 395 na, 44 garde, 407 sou, 299 ns, 215 premier, 484 loi, 259 ex, 95 mi, 393 fu.
- **open** (8, one use each): 55, 61, 245, 276, 286, 377, 391, 445.

Some numbers are underlined or carry a tilde (122, 218, 378, 407, 101 here; 112, 122, 378, 413, 475 in 1725). We do not know why; the values do not change.

## Tests

Plan hashed before any calculation (`controls/PREREG.md`, in French; hashes in `controls/`), but local only: nothing was posted in the freeze registry. Before the plan was written we had seen the target and
media 64, and had noticed that both have 437 454 39 144 186 ("sur le chapi(tre)"): the idea that the cipher is the same was not blind.

1. **Key on a held-out page, once: pass.** Key frozen on media 64, 93 and 94 (98 numbers), then media 107 opened. 76 of its 106 aligned groups are covered; letters agreeing 0.955; best of 200 shuffled keys
   0.315. Pass mark: 0.85 and best control + 0.30. The three errors come from one line of media 94 that we had cut wrongly ("stipulé | par le traité"); it was corrected after the measure.
2. **Same cipher, by the letter of the plan: not passed.** Letter-trigram score of the decoded stretches of this letter against 5,000 shuffled keys: p = 0.0132, mark 0.001. The score is per letter over a short text
   and shuffled keys that repeat common syllables do well on it. The mark was not changed.

What supports the same cipher besides test 2: the sentences in `reading.md`; and a clear draft of 25 December 1726 in the same volume (media 89-90), which
hopes that Rákóczi will be informed, on the baron's return to him, "de tout ce qui regarde le docteur Fonseca" and a Sr d'Alion. This draft was found after the first decode had given
"... du [412]cteur [383]nseca", and it supports 412 = doc and 383 = fo; for this reason "docteur" and "Fonseca" are counted as probable.

Not planned, reported only: the key frozen for test 1, applied to media 108, agrees with all 110 covered groups (best of 200 shuffled keys 0.303). We cut that gloss into groups knowing the key.

## Transcription doubts

- none open in the figures of the target: a second AI reader, who did not see the first copy or the decode, gave the same 176 groups. Several 7s have lost their tail in the scan (27, 377, 87, 357, 437, 267, 172, 77);
  both readers read them as 7. 351 (media 87) has a damaged first figure. Both copies were made from the same captures of the viewer (page about 600 to 1,000 pixels high), so a fault of the captures would escape both.
- the glosses of 1725 were copied the same way; the two copies give the same figures. The name above 478 on media 64 ("cudirling"/"endirling") is uncertain and not used here.

## Prior work

- Köpeczi Béla (ed.), *D'Andrezel vicomte és Rákóczi levelezése*, Vaja, 1984: selected letters in Hungarian, known to us only from the notes of Ferenc Tóth, *Lymbus* 2024. Not seen. Köpeczi, *A bujdosó Rákóczi*, 1991: not seen.
- Köpeczi (ed.), *II. Rákóczi Ferenc válogatott levelei*, 1958 (online, machine-read text searched): no mention of d'Andrezel, Fonseca or Vigouroux.
- This repository (targets, catalogue, leads, pull requests): nothing on 166PO/A/129 or 130. The volume 166PO/A/131 is listed there as "Table du chiffre du marquis de Villeneuve" (ambassador after d'Andrezel): not compared.
- Tomokiyo, Cryptiana: no page title on Rákóczi, d'Andrezel or Constantinople in the 1720s. DECODE: not searched. An article on Daniel de Fonseca (*O Eranistis*) refused access.

## Remaining gaps

- 8 open numbers and 11 values from one context: blocker open-codes. Other ciphered or glossed letters in 166PO/A/129-130 would settle them; we did not go through either volume in full.
- Köpeczi 1984: to be consulted in a library (needs-physical-access).

## Escalation

- Siblings: five glossed pages of 166PO/A/129 used; media 61-63, 65, 66, 92 and 95-105 of that volume and 89-90 of 166PO/A/130 seen, no other figures noticed (95-105 as thumbnails only).
- Clear pages: media 65-66 of 166PO/A/129 are the "Explication du chiffre" of Rákóczi's letter of 2 November 1725; its figures were not found, so nothing was drawn from it.
- Not tried: the rest of both volumes, d'Andrezel's despatches to the court, the Villeneuve table in 166PO/A/131.
