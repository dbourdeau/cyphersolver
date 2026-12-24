# Madrid to the Bavarian envoy in Vienna, 9 May 1698 (BayHStA, Gesandtschaft Wien 115): key rebuilt and tested; the letter is already known in clear

Status: **read, and already known in clear.** Someone wrote the letters above the numbers at the time. We copied them, took the key from five of the eight pages and tested it once on the other three: **750 of 753 numbers (0.996)**, best of 200 shuffled keys 0.248. We claim no new decipherment, only the key and the texts.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 115**, "Korrespondenz mit Madrid, Brüssel, Lüttich und Bon", 1698-1699, images 13 to 17 left, https://www.gda.bayern.de . Letter of four small pages in French, then six numbered notes. No signature and no address on these images: the writer is in Bavarian service in Madrid ("notre maitre" is the Elector Max Emanuel, governor of the Spanish Netherlands); that he writes to the Elector's envoy in Vienna, Mörmann, is inferred from the volume. No image is copied here.

Image 17 right has a list in pencil in another hand (Archduke, Electoral Prince, Poland, Scarlatti, Harrach, Bertier, Portugal). It was not used: neither as a crib nor to name the writer.

Files: `transcription/letter.txt` (numbers and the letters above them), `decryption/letter.txt` (output of the key), `reading/letter.md` (French), `reading/letter_en.md` (English), `key.tsv`.

## What it says

The writer calls the rumoured agreement on the Low Countries between his master, Spain and France an invention. He suspects an understanding between Vienna and Versailles over the Spanish monarchy, "un sy gros herytage" that would satisfy every claimant, and thinks the Elector's right better founded than the Emperor's. He reports on the guarantee of the treaty of Rijswijk, on the court's dislike of the Almirante of Castile, on Ceuta and the King's health. The notes say that Vienna, the Queen and the grandees each wanted the Elector out of the government of Flanders, that the King of Spain accepted 10,500 Bavarian infantry for the places of the Low Countries and about 3,000 men of the Elector Palatine for Luxembourg, and that Harrach and the Queen have a new secret plan.

## The cipher

One number of two digits for one letter, with several numbers for each letter, no code words, and a few numbers without a letter (a dash stands above 63, 88, 89, 90). The numbers follow a plan that nobody gave to the program:

| Numbers | Letters |
|---|---|
| 24-47 | the alphabet in columns of four: 24 a, 28 b, 32 c, 36 d, 40 e, 44 f; 25 g, 29 h, 33 i, 37 k, 41 l, 45 m; 26 n, 30 o, 34 p, 38 q, 42 r, 46 s; 27 t, 31 u, (35 not seen), 39 x, 43 y, 47 z |
| 48-53, 54-59 | a e i o u y, twice |
| 64-86 | b c d (e) f g h i k l m n o p q r s t u (w) x y z in order; 68, 78 and 83 not seen |

- `verification/key_tested.tsv`: the tested key, 58 numbers, from pages 1, 2, 3, 5 and 6.
- `key.tsv`: made **after** the test from all pages, 59 numbers. It adds 86 z, and changes 37 and 72 to *k*: the letters above them, looked at again at high zoom, are *k*. The first copy had put the letter the sense asks for (*l'en eloigner*, *leur compte*); the writer took the wrong number, and the decipherer wrote what his table said.

## Test

Protocol, copy, second copy and program were hashed before the run (local hashes only, `verification/FREEZE.txt`).

| Pages kept out | Right |
|---|---|
| image 15 left | 149 of 149 |
| image 16 right (notes 2, 3) | 321 of 322 |
| image 17 left (notes 4-6) | 280 of 282 |
| **All** | **750 of 753 (0.996)**; best shuffled key 187 (0.248); required 0.85 and 0.30 above |

The three misses: 86 is not on the key pages; twice 65 (*c*) has *e* above it, where the key gives the right word (*cecy*, *succession*). **Limits:** the copyist saw numbers and letters together, had looked at small images of all pages before writing the protocol, and may have been helped by the sense, as 37 and 72 show. A test on one letter with its own notes says the key holds for this letter, not for others.

A second agent, without key or first copy, copied eight of the 32 image parts, those with the doubtful places: 636 of 642 numbers alike (`verification/COMPARE.txt`). The six others were kept as in the first copy: 79 not 77, 29 not 79, 80 not 86, 40 (doubtful) not 48, 56 not 50, 48 not 98.

## Reading

460 enciphered words, each letter checked by program against the key (`verification/tools/check_reading.py`). Slips of the writer, kept and marked (sic): *ea* for *la* (40 for 41), *uenne*, *keur* (72 for 73), *domunatyon* and *mayntenur* (52 for an *i*), *emyssures*, *yntryue* (59 for 69), *rysuych*, *ll* for *il*, *perty*, *uien* for *rien*, *elokgner*, *gouuerndmens* (66 for 67), *uiegne* (25 for 26), *fatalte*, *noitre*. Six letters are supplied, `{+x}`.

Open words: *parrer des troupes* (*passer* or *parer*), and *noitre a renouvellé*, a word in cipher that we take for "nostre".

## Second letter: Madrid, 5 June 1698 (images 112-116 left), also already known in clear

Same writer ("ma precedente du 9. du mois dernier"), same cipher, same recipient ("la cour de Vienne ... ou vous estes"). Letters of the time stand above the numbers here too, in ink on images 112-114 left and, it seems, in pencil and in another hand from 114 right on. **No new decipherment is claimed.** The letter serves as an outside test of the May key.

**Test.** The May `key.tsv`, unchanged, was applied once to the June numbers. One agent copied the numbers, another the letters above them, neither with the key, the May letter or the other's copy. Rule, copies and program were hashed before the run (`verification/june/`, local hashes only; the freeze lists name the copies `copyA` and `copyB`, here `copy_numbers.txt` and `copy_letters.txt`).

| Page | Right |
|---|---|
| image 112 | 203 of 213 |
| 113 left, right | 255 of 258; 307 of 310 |
| 114 left, right | 177 of 180; 217 of 225 |
| 115 left, right | 70 of 73; 230 of 236 |
| 116 left | 117 of 130 |
| **All** | **1,576 of 1,625 (0.970)**; best of 200 shuffled keys 620 (0.390); required 0.85 and 0.30 above |

The rule counts as wrong every number whose letter the copyist marked doubtful. With all letters counted, and the three new numbers given their values (after the test), 1,610 of 1,625 agree. The 15 others: ten times 65 and once 32 (*c*) under a letter copied as *e* (the decipherer's *c* often looks like an *e*, and *c* is the letter the words need), and four faint pencil letters.

**New numbers** (`key_june.tsv`, `key.tsv` left as it was): 68 *f* (twice) and 78 *q* (once), both where the plan of the key puts them; 62 has a dash above it, in *fran-ois*.

**Reading.** `reading/june.md`, `reading/june_en.md`. 314 enciphered words, elisions counted apart: 311 sure, 3 with letters supplied (*u{+n}{+e}*, *fran{+c}ois*, *s{+i}*), none open. `verification/june/tools/build_june.py` checks every letter in italics against the key. Slips kept: *eraint*, *resfources*, *folble*, *nuoisin*, *postirieur*, *connuenience*, *piefereront*, *du dudit*, *cette cette*, *icu*, *incorpoter*, *electiur*, *emperaeur*, *suuccession*. Open in the clear text: *jnucation* (invention?), *sort souhaitable*. The two copies of the clear text differ at 10 places in some 5,560 letters; those were settled by the sense and, for some, on the image. No person has checked the copies.

The letter describes a divided and inactive court; the right of the Electoral Prince, whose mother's renunciation is called an illusion; the French offer of ships and troops for Ceuta, declined; Harrach's claim to the credit for it; and advice to cultivate the "ministre mitre" and Hop. A postscript in clear treats the rank of envoys and ambassadors.

**Limits.** The copyist of the numbers could not avoid seeing the letters above them, nor the copyist of the letters the numbers below. The coordinating agent had the May key and saw small images of all pages before writing the rule. *Documentos inéditos* (2004) was not consulted and may print this letter too.

## Prior art (24 Dec 2026)

No edition, reading or key found. Searched: this repository (files, issues, pull requests: Mörmann, Gesandtschaft Wien, BayHStA, Bertier, Baumgarten); all key files of this repository, by program, for sixteen of the values, none fits; two web searches; and, after this folder was first written, the public lists of DECODE and the site and blog of Cryptiana. In DECODE the 170 records that start in 1695-1700 and the 329 records for Madrid were looked through: none is Bavarian; nothing comes up for Mörmann, Moermann, "Wien 115", Bertier or Baumgarten. The records for Bavaria were looked through in part, and no image was opened. Cryptiana has no article on this correspondence; three of its longer pages were not opened. **Not consulted:** Adalbert de Baviera and G. Maura, *Documentos inéditos referentes a las postrimerías de la Casa de Austria en España* (2004 edition), which prints Bavarian letters from Madrid of these years and may hold this one; Gaedeke, Heigel and Legrelle.

## Remaining gaps

- 35 and 83, not seen in either letter, and 62, 63, 78, 89, 90, seen once - blocker: workable; other letters from Madrid in the same volume, not searched for this folder.
- Comparison with *Documentos inéditos* - blocker: not attempted.
- Writer and recipient by name - blocker: workable; other letters of the volume in the same hand.
