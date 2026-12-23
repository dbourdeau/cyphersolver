# charisius1658: "Duplicat 2", Frederik III to his envoy at The Hague, February 1658 (decoded, not read)

**Document.** Rigsarkivet (Copenhagen), Tyske Kancelli, Udenrigske Afdeling (TKUA), Almindelig del 3, no. 112 "Chiffer", Arkivalieronline unit 260610,
images 129 and 130 (ids 48691604, 48691605), headed "Duplicat: 2". Image 238 (id 48691713) is a second copy, in another hand, of the text of image 129.
Danish, 48 lines, 58 words in cipher letters and 123 code groups among clear words. No date, no address, no decipherment on the pages. Images are not
copied here; the scans belong to the Rigsarkivet.

**State: decoded, not read.** 181 cipher words (58 in letters, 123 codes): 102 sure (56.4 %), 36 probable, 43 open. Nearly every sentence has a hole. No person
has checked it. `reading.md`, `translation.md`; unedited decode `decryption.txt` (made by `decrypt.py` from `transcription.txt` and `key.tsv`).

## What it says, date and addressee

- The enemy has crossed the ice "this winter" and taken "our land of Funen". The envoy is to ask the States General for help without delay; for orders to the
  Dutch ambassador present in Copenhagen, van Beuningen, to pay out money raised on the States' credit; and to press Amsterdam in particular.
- **Date (analysis):** Funen fell on 30 January 1658 old style and the peace of Roskilde is of 26 February. The letter names Funen only, not
  Langeland, Lolland or Zealand, which the Swedes reached in the following days: about 1-10 February 1658 old style. No date is written.
- **Addressee (probable, not proved):** the cipher is that of Peder Charisius, resident at The Hague. A letter in Thurloe, vol. 6 (Charisius to
  Petkum, The Hague, 25 February 1658 new style) shows the envoy Rosenvinge beside him, asking the States for the same help; "du" may be either man.

## Key

The key was already in this repository. `research/dudout_leads_2026-12-04_charisius1659/key/CLE-CHARISIUS-v3.tsv` was built from the chancery's
interlinear glosses on Charisius's despatches of 1659-60 (unit 261383) and frozen on 3 December 2026. An index number picks one of three rows
of one alphabet of 24 letters: 1-3 (a = 5), 35-38 (a = 4), 30-33 and 39 (third row, a = 34, b = 4). Numbers from 57 up are a word list in rough alphabetical order.

What this letter adds (`key.tsv`):
- ø has its own cells: 4 in the first row, 34 in the second, 33 in the third (seen once). In the third row 34 stays a (land, stat).
- 43 of the 123 codes (15 values) are read with key v3 as filed. Four of the 15 were readings of the glosses by an AI, not checked, and fit here: 775 hand, 798 her
  ("her|verende"), 1137 med ("med en bastant"), 1250 ordre ("giffuis ordre").
- 19 values were proposed from the sentence, all in their place in the alphabet: 108 ald, 110 alene, 120 ambassadeur, 449 deris, 522 er, 819 hos, 904 interesse,
  905 isen, 1120 maatte, 1122 macht, 1224 och, 1305 paa, 1316 penge, 1763 til, 1892 wed, 1915 were, 1920 wi, 1925 wille, 1926 will (41 places). The order was known when they were proposed.
- **Those 19 values against the period glosses of unit 261383** (`work/gloss_check/`; values and rule hashed first, then a fresh agent, not told the values, listed the gloss
  over every code of the 11 glossed half-pages: 169 places). Only 3 of the 19 codes occur there; one count, by the hashed rule:
  - **confirmed, now sure (4 places):** 1122 macht ("magt", sure, v251d, a gloss key v3 had missed) and 1892 wed ("ved", probable, before 574 Fyen, v251d; an earlier AI reading
    of the same gloss had said "ved" and v3 had left it out as unchecked).
  - **withdrawn (2 places):** 522 er. Its one gloss (v250d) was read "en", probable; the strokes are low and "er" or "em" is not excluded. 522 is open again.
  - **not observed (16 values, 35 places):** still from context only.
  - 2 confirmed of 3 seen; 0.23 % of 10,000 shuffles of the 19 values do as well (best 2), and 0 when each value moves one place along the list. Three codes are too few to vouch for the other 16.

## How it was done, failures included

1. **16 letter tables, none fits** (`work/first_test/`, protocol hashed first): the 15 filled tables of the register in the same volume (images 157-201) and key K3
   of krag1660. Best score -4.182 (image 187); 984 of 5000 shuffled draws do as well. A made-up letter passes with every table, so the negative counts.
2. **Exploration, outside that protocol** (`EXPLORE.txt`): the letters were solved from the ciphertext alone (three rows moved by one place). Best -2.274; 10 solves of shuffled
   numbers -3.363 at best. It read 49 of 58 words. Two of its readings were wrong or short: "l|mc" is "land" and "wfortuit" is "wfortøuit", because 34 is also a letter.
3. **Key v3 found afterwards** in our own files, while checking prior art. The two agree on the rows. The register test above did not include it: it should have been compared first.
4. **Second protocol** (`work/second_test/`, hashed before the third transcription was read):
   - M1, key v3 as filed, on a third transcription by a fresh agent: -2.371 against a best of -3.765 in 5000 shuffled alphabets, 2 misses in 364 letters: **pass**.
   - M3, blind search on one half, scored on the other: -2.154 and -2.747, against bests of -3.852 and -3.917 for 200 shuffled texts put through the same search: **pass both ways**.
     An index absent from the searched half could not be found, and the second half gave wrong shifts for 31 and 34.
   - Not blind: the letter had been decoded before this protocol, and a pass was expected. What is independent is the key, made without this letter.
   - The codes have no test here (see the gloss check under Key). The hashes were local; nothing was time-stamped outside.
   - To run again, from the repository root: `PYTHONPATH=targets/charisius1658/work/first_test python3 targets/charisius1658/work/second_test/measure2.py .
     targets/charisius1658/transcription_pass3.txt research/dudout_leads_2026-12-04_charisius1659/key/CLE-CHARISIUS-v3.tsv`
5. After the tests: the ø cells and the code values above.

The other systems: K3 (krag1660, catalogue 5490-5493) is a different cipher with another list; nothing here helps those letters. The register's sheet headed Charisius (image 179) was
one of the 15 tables and does not fit.

## Prior art

- Checked 22 December 2026: catalogue.json, research/leads.json, targets, open pull requests and issues (`gh`): no entry for these pages. Issue #1129 describes
  the unit; the project's key hunt (targets/biermann1675/keyhunt.md) had noted the pages
  as a letter to the Statholder in Norway; "de HEr Stater General aff de forEenigde Nederlande" on image 129 shows that the envoy is at The Hague. DECODE and Cryptiana: no hit in our earlier sweeps of the unit; not searched again today.
- Print: Thurloe, vol. 6, February and March 1658 (British History Online) has letters on the same event, not this one.
- **Not checked:** Becker, *Samlinger til Danmarks Historie under Kong Frederik den Tredies Regiering*; Aitzema; and the chancery's own registers and drafts at the
  Rigsarkivet, where a clear copy may well exist (the site did not answer on 22 December 2026). No claim of novelty is made.

## Transcription doubts

- 1375 or 1371 (129-11) - read: 1375; checked: image, transcription; left open, no value given.
- 7 522 (130-01) - read: 7, 522; checked: image, transcription; a faint mark parts them, and "tilforne" needs the 7.
- 26 or 20 (129-24) - read: 26; checked: image, decode, transcription; "yderste" needs 26.
- 1137 or 1134 (129-08) - read: 1137; checked: image, decode, transcription; "med en bastant".
- 500 (130-15) - read: 500; checked: image, transcription; a stroke from the margin runs through it, perhaps a deletion.
- 34 (129-04, 129-06, 129-14, 130-14) - read: 34; checked: image, decode, transcription; same in all three passes.

## Remaining gaps

- 41 code places with no value (522, 560, 1676, 1627, 637, 1887, 601, 607, 984 and others) - blocker: workable; more glossed despatches in this cipher, or the word list itself.
- 16 values proposed from context - blocker: workable; the glossed pages of unit 261383 do not have these codes, so other glossed despatches are needed.
- aabet and eo - blocker: workable; perhaps slips of the clerk.
- a clear copy in the chancery's registers - blocker: needs-physical-access; Rigsarkivet, letters to the envoys in the Netherlands, February 1658.
- a human reader for the three transcriptions, all made by AI agents - blocker: workable.

Prepared with Claude agents, for Brice Dudout.
