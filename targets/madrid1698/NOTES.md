# The Bavarian court's number cipher, 1698 and 1702: two letters from Madrid and the Elector Max Emanuel to Count Monasterol; all three known in clear

Status: **read, and already known in clear.** Someone wrote the letters above the numbers at the time. We copied them, took the key from five of the eight pages and tested it once on the other three: **750 of 753 numbers (0.996)**, best of 200 shuffled keys 0.248. We claim no new decipherment, only the key and the texts.

**Added on 1 January 2027: a letter of 8 November 1702 in the same key** (Jacob Houtrouw, [issue #5845](https://github.com/dbourdeau/cyphersolver/issues/5845)), read: **244 of 269 cipher words (90.7%)** from the key alone. He found the table from the numbers, without knowing of this folder. The text has been in print since 1888.

The letters of 1698 and the key were contributed by Brice Dudout, with Claude agents; the letter of 1702 by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, CC BY 4.0. No person has checked the copies against the images.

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

## Third letter: the Elector to Count Monasterol, Ehingen, 8 November 1702

**Source.** Nationaal Archief, The Hague, States General, 1.01.02 inv. 6586 (secret letters from Vienna), [scan 102](https://service.archief.nl/iip/iipsrv?IIIF=e4/4b/47/4b/ad/c0/44/d9/94/60/dc/a0/73/ac/d1/77/803f7d4d-0ba7-4d98-b6db-6bfb09857f9e.jp2/full/2800,/0/default.jpg) left (foot) to [scan 103](https://service.archief.nl/iip/iipsrv?IIIF=e4/4b/47/4b/ad/c0/44/d9/94/60/dc/a0/73/ac/d1/77/c6cd95a9-45fd-44e5-bb17-af6d55e8791b.jp2/full/2800,/0/default.jpg) left (top). It is a printed sheet of 1703. The Emperor's side had intercepted the letter and printed it, numbers and all, with other letters of that autumn. The Dutch envoy in Vienna, Hamel Bruyninx, sent the sheet to The Hague on 14 February 1703. Maximilian II Emanuel, Elector of Bavaria, writes in French to his envoy in Paris, half in clear and half in numbers.

**Same key.** All 57 letter numbers that this table and `key_june.tsv` have in common are equal. So the Elector's service still used the cipher in 1702. New are the numbers 10 to 23: they mean nothing and stand mostly between words (222 of 1,378 numbers). `key_1702.tsv` is `key_june.tsv` with these fourteen numbers added. The contributor gives 63 = *a* from its place in the table only; no letter has it. In 1698 a dash stands above 63, so it stays empty here.

**How it was solved.** From the numbers alone, by a solver (contributor). He did not know of this folder. It is an independent proof of the key of 1698, which was there first, from letters written above the numbers.

**In print since 1888.** Melchior de Vogüé printed a clear copy from Munich in *Villars d'après sa correspondance*, vol. 2, Appendice no. 29, [pp. 238-240](https://archive.org/details/villarsdaprssa02vog), without a word about cipher. The contributor found it after his reading. The review compared the two texts: they agree sentence by sentence, with small differences of wording.

**Order.** The sheet has two stretches in the wrong order, as if two leaves had changed places: after "quoy croire" it goes on with "magne font entendre". `transcription/1702nov.txt` keeps the printed order in its comment lines and has the words below in the right order, which is also that of the copy of 1888.

**Count.** 269 cipher words by the spaces of the reading. 25 have a wrong or missing number in the print: 244 of 269. The contributor counts 245: in "perdre. Le comte" the print has one number too many (33, *i*), which his reading passes over; it is marked as a hole here. With the copy of 1888 all 269 words are sure.

**What it says.** Villars was to cross the Black Forest and join the Elector, and has not come. Max Emanuel is outraged that Paris suspects him. He blames the French envoy Ricous (the print has Ricour) for false reports and for a letter written without cipher, which was intercepted and made the ground of the ban. Money comes "goutte a goutte". Without help he will lose his troops, his states, his liberty or his life. Could a large sum in coin be got to him through Switzerland, to Memmingen?

**Checked and not checked.** The key run by script gives the contributor's output letter for letter. The top 27 lines of scan 102 right were compared: no difference; the slips 64, 48, 82, 42, 32 and 50 are in the print. Not checked: the rest of scan 102 and scan 103, the solver runs, the time stamp of his sealed reading, Pelet, Lamberty and the *Feldzüge des Prinzen Eugen*.

**Another letter that may be in this key.** Catalogue no. 11626: Max Emanuel to Monasterol, in the state archive at Marburg (HStAM 340 Milchling von Schönstadt, 612), undated, not digitised. It may be a copy of this very letter. Not tested.

## Transcription doubts

- the doubtful numbers of 1698 (marked `?` in the transcriptions) - read: as marked; checked: image, decode, transcription; see the two tests above.
- 64, 48, 82, 42, 32 and 50 in the letter of 1702, where the word wants another number - read: as printed; checked: image, decode, transcription; they are slips of the print and count as holes.

## Prior art (24 Dec 2026)

No edition, reading or key found. Searched: this repository (files, issues, pull requests: Mörmann, Gesandtschaft Wien, BayHStA, Bertier, Baumgarten); all key files of this repository, by program, for sixteen of the values, none fits; two web searches; and, after this folder was first written, the public lists of DECODE and the site and blog of Cryptiana. In DECODE the 170 records that start in 1695-1700 and the 329 records for Madrid were looked through: none is Bavarian; nothing comes up for Mörmann, Moermann, "Wien 115", Bertier or Baumgarten. The records for Bavaria were looked through in part, and no image was opened. Cryptiana has no article on this correspondence; three of its longer pages were not opened. **Not consulted:** Adalbert de Baviera and G. Maura, *Documentos inéditos referentes a las postrimerías de la Casa de Austria en España* (2004 edition), which prints Bavarian letters from Madrid of these years and may hold this one; Gaedeke, Heigel and Legrelle.

## Remaining gaps

- 35 and 83, not seen in either letter, and 62, 63, 78, 89, 90, seen once - blocker: workable; other letters from Madrid in the same volume, not searched for this folder.
- Comparison with *Documentos inéditos* - blocker: not attempted.
- Writer and recipient by name - blocker: workable; other letters of the volume in the same hand.
- 1702: 25 words with a wrong or missing number in the sheet of 1703 - blocker: needs-physical-access; the intercepted letter itself. The copy printed in 1888 gives every one of these words.

## Escalation

- [x] siblings: the letter of 5 June 1698 in the same volume was added; the letter of 1702 was found in The Hague (issue #5845).
- [x] clear-pages: all three letters are known in clear: letters above the numbers (1698), the copy printed in 1888 (1702).
- [x] known-keys: the table of 1702 equals the key of 1698 in all 57 common numbers; no other key here fits.
- [x] print: Vogüé 1888 has the letter of 1702. For the letters of 1698 see "Prior art"; *Documentos inéditos* was not consulted.
- [x] key-rebuild: numbers 10 to 23 added as empty.
- [x] retry: every spoiled word of 1702 was compared with the copy of 1888.
