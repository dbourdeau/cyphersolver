# Second batch: the period glosses of 134 and 157L, and the end of the letter of 27 January 1679

23 Dec 2026, after the first commit of this folder. Images taken by hand by Brice Dudout; hashes in `captures_2.sha256`, no image here.
Key v4 unchanged. Transcription, comparison and translation: Claude agents (Opus 5.6). No person has checked them.

## What the images are

The view numbers of three of them are deduced, not printed on the file: the strings that `glossed_attestations_v4.tsv` gives for 00135R, 00136L and 00136R stand on them, and `NOTES.md` lists 00143L as a leaf in cipher.

| leaf | letter | gloss |
|---|---|---|
| 135R | first page of the letter of 17 Jan 1679 (135L: postscript of the 18th, all in clear) | glossed, already in the v4 list |
| 136L-R | the rest of that letter: the same text as 134 | glossed, already in the v4 list |
| 143L | end of the letter of 27 Jan 1679, goes on from 142R (143R: a clear letter to a Danish secretary and auditor) | none; its last two passages repeat the glossed 142L |
| 158L | end of the letter of 12 Feb 1679: the same text as 157L | glossed, not in the v4 list |
| 158R | first page of the letter of 15 Feb 1679, nearly all in clear | one glossed passage |

So 134 and 157L are **not first readings**: the chancery wrote the clear text over the other copy of each letter. 142R is now dated, 27 Jan 1679.

## 134 against the period gloss

Rule written and hashed before the glossed images were opened (`GLOSS_RULE.md`, `FREEZE3.sha256`). The frozen reading was not edited.
The glosses were copied by a second agent without key or reading; the main agent then set the words side by side (`compare_00134.tsv`), knowing the reading.

| of the 221 cipher words of 134 | agree | differ | no gloss |
|---|---|---|---|
| 207 sure | 199 | 4 | 4 |
| 5 probable | 5 | 0 | 0 |
| 9 unresolved, read with the proposed values | 9 | 0 | 0 |

- **Sure words: 199 of 203 = 98.0%** (agree / (agree + differ), words with a gloss only).
- **Key v4 alone: 199 of 217 = 91.7%** of all glossed words, when every word we had not marked sure counts as wrong.
- Agree = the same word; spelling, accents, doubled letters and *u/v/w* do not count. A different ending counts as differing, which is stricter than the rule.
- The four: *kraftige* / *mechtige* (the figures 191.51.305.138 give *kraftige*; the glossator wrote a near synonym), *låta* / *låtas*, *defensionen* / *defension*, *skal* / *skole*.
- *låtas* is our error: the 35 we called a stray figure before *utur* belongs to it.
- The figures of 134 and 136 are the same, 615 groups, but for two: 310 and 138 in 134 where 136 has 210 (*låter*) and 130 (*lefwa*). Both were already marked as slips.
- No gloss contradicts key v4 beyond 291 and 132.

## 157L against 158L

Sure words: 88 of 90 = 97.8% (*dhen* / *dem*, *man* / *men*). Key v4 alone: 88 of 96 glossed words = 91.7%.
We read *entreprisen*, the gloss has *Entreprise*. The figures agree but for three places, two of them hard to read on 158L.

## Key values (`key_status.tsv`; all later than the measure, none applied)

- **Confirmed:** 291 = *sl*, 132 = *få*, 215 = *mb*, 124 = *fl*, 74 = *bö*, 49 = *ac*, 240 = *ob*. None refuted.
- **Open:** 59, 76, 73, 208 do not occur here.
- **New:** 347 = *Helsingborg* (two places), 367 = *cavalleriet* (one place), 368 = *infanteriet* (by elimination: the gloss names artillery and infantry, and the cipher spells out the artillery).

## Measure

The counts published in the first commit stay. Rule 1 of `PROTOCOL.md` leaves out letters that are read elsewhere, and 157L is now one.
Without it, 142R and 152R alone: 158 groups, score 0.6818, best of 200 controls 0.1825; with the word list of PR #3011, 0.5152 and 0.1812 (`RESULT_without_157L.json`).
Passed, but this third cut was made after the fact and is small.

## 143L: reading and translation

78 groups, hashed before decoding (`FREEZE4.sha256`). 31 of 31 words read with key v4 unchanged. 142R and 143L together: 60 of 61 cipher words (*bästa* rests on the proposed 73).
Only the first passage is without a known gloss; 141R, not seen, may carry one.

[danske trouperne stå] i lägret för Landskrona; dheras förråd på fourage skal vara stor, och at alt ähr ansedt på Malmö / medh säkerhet at expediera K.M:t trompetare / om de under tiden sändes öfver Tunbyholm

*[the Danish troops should stand] in the camp before Landskrona; their stock of forage is said to be large, and everything to be aimed at Malmö / to send off Your Majesty's trumpeter in safety / if they were meanwhile sent by way of Tunbyholm*

The first figure of the group read 251 (*om*) is written over another.

## 135R: reading and translation

64 groups, read by one agent with the gloss in view, so this is a check of the key and not a blind reading. 23 of 23 words agree with the gloss.

som migh synes declinera de gierna til at svara och imedlertidh sökia dhe / deras vanlige konster at debauchera folket / til at taga tienst

*which, it seems to me, they would gladly avoid answering, and meanwhile they seek / their usual arts to debauch the men / to take service*

## Not checked

- Full-size copies were used for 135, 136, 143 and 158; the gloss of 136 was first copied from a smaller image and its doubtful places checked at full size. Five figures of that copy were wrong and are left as copied in `glosses_blind_copy.txt`: 139 for 138 (P-L08), 133 for 233 (R-L05), 10 for 19 (R-L08), 257 for 237 (R-L11), 329 for 328 (R-L15).
- The clear text was read only for context, not transcribed.

`rerun_2.py` checks the hashes and writes the tables again. The measure without 157L needs the temporary folder that `../rerun.py` builds.
