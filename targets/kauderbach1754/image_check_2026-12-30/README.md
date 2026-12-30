# Four letters checked on the images, 30 December 2026

We looked at the pages of DECODE R1959, R1044, R2082 and R1958 for every hole of their readings. The images are private and are not in this folder. The rule and the list of holes were written and hashed before the images were opened (`HOLES-BEFORE.md`, in French). The check is not blind: we knew the transcription, the key and the readings.

The key is the one rebuilt here (`key.json`), unchanged. DECODE R936 is a key of 1761 with other numbers, so the one-digit rule of 14 November 2026 does not apply: a slip of the copyist stays a hole. A word counts only when the digits on the page are not those of our transcription and the key then gives the whole word, or when the key already gave a French word that the reading had replaced.

| letter | published | after the blind look | all digits as we first corrected them |
|---|---|---|---|
| R1044 | 210 of 223 (94.2%) | **215 of 227 (94.7%)** | 219 of 227 (96.5%) |
| R2082 | 135 of 146 (92.5%) | **138 of 144 (95.8%)** | 141 of 144 (97.9%) |
| R1958 | 178 of 193 (92.2%) | **182 of 190 (95.8%)** | 182 of 190 (95.8%) |
| R1959 | 131 of 138 (94.9%) | no change | no change |

All these counts are by the key alone; no clear copy is used. The middle column is our count: `check.py` measures it on the readings of this folder. The words that the blind look did not confirm are holes there (`blind_look.tsv`). `check.py` also prints the letters with every correction of `corrections.tsv`, which is the last column. Totals change because some old holes stood for no group, or for several words.

## What changes in the text

- R1044: *si elle s'accredite à la longue dans les plaintes tres vives*. We also read *de la propre bouche d'un* and *membres*, but the blind reader named other digits, so *bouche*, *d'un* and *membres* are holes. After *deliberations* the page has the sign S, which the reading had left out: *de [S]*. The sign is counted as a hole.
- R1044: *de [fait]* is *de f[a]cto* (47 43 29 73). It stays a hole.
- R2082: *une lettre de sa propre main pour [l'assurer] qu'il avoit une armée*; *ceux qui pour leurs interets*; *la [pitoiable] conduite*; *apres avoir eté*. The blind reader did not confirm *l'assurer* and *pitoiable*. *Certains* is one hole and not three: the page has 21 29 12 32 97, without the r.
- R1958: *ne perfectionna cette affaire à son arrivée à Hanovre*, for *ne [s'affectionnat] à cette affaire*. The key gives this since 49 was changed to *per*; no digit changes.
- R1958: *j'ai entrevu que*, for *j'ai tr[o]uvé [qu'on y]*. The key gives *entreuu que*. The next groups, 22 13 (9) 16 79, give *pas y est* and stay two holes.
- R1958: between *ici* and *et que* the page has no group, so the mark [...] goes.

## What stays open

These holes are as we had copied them, so they are slips of the copyist: *surtout*, *plusieurs*, *fois*, *ai* (R1959); *d'aujourd'hui*, *grand*, *derniere*, *sur* (R1044); *assemblée* (R2082); *assuré*, *sa*, *grande*, *meme*, *desesperoit*, *on* (R1958).

A few words counted as read carry a group too many on the page: *craint* and *avoit* (R1044), *sentoit* (R1958), *allumer* (R2082), *n'etois* and *sondé* (R1959, 94 19 63 9 63 24 44 02 92, perhaps *m'a voulu sonder*). We left them as they were counted. If they were made holes, our count would be 213 of 227 (R1044), 137 of 144 (R2082) and 181 of 190 (R1958); the last two are exactly at the bar.

Code 39 is *pr* in the key. It may be *ministre*: *un 39 à Paris auquel il etoit plus naturel de s'adresser* (R1959), *le 39 [P./.] dit hautement* (R2082), *les 39 s* before a sign and then *persistant* (R2078) or *disent* (R1043), *a entamer avec ce 39* (R2078). The two uses in R1954 give no help. No count here uses it.

## Control

In each letter we compared 36 groups fixed beforehand, 144 in all; the digits on the page agree with `cipher/` in all of them. 

## Blind look at the doubtful digits

A new AI agent, who knew neither the key nor the text, read 21 strips of digits: 11 with a digit in doubt and 10 controls, in mixed order. The rule and the expected digits were hashed before, but the hash was not published. All 10 controls agree digit for digit. A word counts only if the reader's first choice is the digit the word needs. Of the eleven strips, seven confirm the digit in question (two for *à la longue*, one each for *vives*, *elles*, *qui*, *avoir* and *d'un*). For *d'un* the reader gave another value to a neighbouring digit that the word also needs, so we make it a hole. This is stricter than the rule we wrote; by the letter of that rule R1044 would have 217 of 227 and pass. For *à la longue* the reader was unsure between an open 4 and 11.

No person has checked the digits.
