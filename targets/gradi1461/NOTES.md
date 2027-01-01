# gradi1461: letters of Blasio de Gradi, the Duke of Milan's agent in Genoa (DECODE R5391, R5568 first slip, R5574, and the unsigned slips R5459, R5460), read with the key "Cum nobili Blasio de Gradi" in Cremona, ms. Albertoni 97 (catalogue 2641 in part, 2408 in part, 2404)

Status: read (written up 17 Dec 2026, docs/gradi1461.html). Method: key recovered based on adjacent plaintext, for the three signed letters; read after matching with key from external sources, for R5459 and R5460. Six letters, 744 cipher words, 4 holes (99.5%). R5414 (image 2) was added on 30 Dec 2026 by Mikael Hammarlind (issue #5411), who recovered the key again from its ciphertext. Contributed: for the first five letters the sign lists, key tables, readings and translations are by Jakub Frąckiewicz (issues #2572, #2573 and #2580, 17 Dec 2026), made with one AI-assisted reader (Claude); there is no blind second transcription of any letter. Folded in here on 17 Dec 2026 by an intake agent for the maintainers. The year in the folder name is inferred: the key is of 22 Nov 1458; R5574 fits March 1461 to January 1463, R5459 and R5460 1459 or 1460.

**Result first.**
- **Reading.** Five texts in connected, Genoese-coloured Italian with English. Measured on our reading files (`reading_r*.md`, clear words left out): R5391 85 cipher words, 0 holes; R5568 first slip 166, 0; R5574 224, 1; R5459 47, 0; R5460 82, 0. Together 604 words, 1 hole.
- **How the key was obtained, in order.** The contributor first took the letter values from the decipherment of the time written at the foot of R5391 (identified and transcribed first by Andrew Beling, PR #2017), lined up with the cipher signs; read R5568 and R5574, which have no clear copy, with those values; and only then found the register sheet. So for the signed letters the key came from adjacent plaintext, and the sheet confirmed it afterwards.
- **Key sheet.** "Mcccclviii xxii Novemb. ... Cum nobili Blasio de Gradi", Albertoni 97 (DECODE R2853, image P97, left page). The issue review saw it: a = T / long p-pair / 2; b = two slants / a with a bar; c = T with a bow / lying 8; e = 8 / crossed double stroke; f = barred b; g = 7; h = 9; i = 6 / phi agree with his table; his *v* with a tail for *i* is not on the sheet, as he says. Names on the sheet: Papa, Re de Franza, Zenoa, Adorni, Spinoli, Fregosi, Johane dal Carreto ...
- **Controls.** R5391 against its old decipherment: 0.966 (difflib ratio over letters), best of 200 shuffled keys 0.231 (review) / 0.242 (contributor). Not independent for R5391, because the values were taken from that text; it shows that the sign list and the old decipherment agree. For R5459 and R5460 his bigram score from the three signed letters (-2.56 against -3.71 for the best of 200 shuffles) is weak on its own; the sheet is the evidence.
- **Reproduced.** Our decoder (data files only; his code not run) gives his edition from every sign list with no departing row (`decryption_r*.txt`). The two key tables (exp33, 40 labels; exp34, 65 labels) agree on every shared label (`key_albertoni97_gradi.tsv` is their union).

## The documents
- **R5391** (Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 no. 91): on the truce; signed "Idem Blasius"; 8 rows; the decipherment of the time at the foot (`outside_KubaFracek_2026-12-17/clear_r5391.txt`; Beling's transcription `targets/sforza1597/r5391_parallel_text.md`, which called it "a decipherment or a parallel draft": the alignment shows it is a decipherment of the cipher passages). The contributor's reading gives values for Beling's open words *introduro*, *vegano*, *concerna*, *inzegno* (not checked on the image).
- **R5568** (cart. 1598 no. 94), first of three slips: Antonio the Venetian, gouty, and a negotiation of the lords Fregoso that went cold; 14 rows. Slips 2 and 3 are in other ciphers and are **not** read (they stay in catalogue 2641).
- **R5574** (cart. 1598 no. 100): the doge ready to hand the Castelletto to the archbishop (Paolo Fregoso); Blasio ("io, Biaso") and Cristoforo press him to take the state; Savona held by the French; signed "Idem servitor Blasius"; 20 rows.
- **R5459** (cart. 1597 no. 159): Genoa, 21 December: the galleys left on the 10th; Scarinchio and "the Florentine" have gone raiding with those of Provence; 6 rows; unsigned.
- **R5460** (cart. 1597 no. 160; the leaf is marked 153): Genoa, 20 December: the galleys of Genoa and Provence back from the Kingdom, six parted by a storm; the King of Sicily at Capua; a clear postscript "soto p(ro)misione de la fede che retornera de qui a uno meise" on the son of lord Tiberto; 11 rows. Address leaf of both slips: the Duke *in manibus magnifici domini Cicchi* (Cicco Simonetta), as he reads it. The slips also use the sheet's nulls and its word signs *Galee*, *Zenoa*, *Re de Sicilia*.
- **Correction to our own earlier notes** (`targets/sforza1597/NOTES.md`, 6 Nov 2026, and catalogue 2404): the R5460 postscript reads *promisione de la fede ... meise*, not *pretensione de la fera ... mese* (the issue review checked it on the full-resolution image), and R5460 is cart. 1597 no. 160 (leaf marked 153), not "cart. 153".

## R5414, image 2: a sixth letter (30 December 2026, issue #5411)
Mikael Hammarlind, with Claude, sent the sign list, key, reading and translation of the cipher letter on image 2 of DECODE R5414 (cart. 1597 no. 114, pencil 117), signed *Blasius*, no place or date. DECODE has the record as a key; this image is a letter.
- **What it says.** The doge wants money and secretly bargains to give the castle to the artisans. The archbishop heard of it and wants to threaten the go-between; Blasio talked him out of it. Ibietto and the other Fregosi are against the bargain.
- **Count.** 137 of 140 cipher words (97.9%); 581 signs, 33 signs with a value and one null. `decryption_r5414.txt` is the unedited output. Holes: *duce*, twice (its *c* is a sign that is not in our copy of the register sheet, and it stands only in this word), and the signature, which the signs give as *bladius*. An *a* is written twice.
- **How the key was found.** He says that his solver found it from the ciphertext alone, that he corrected the rest from the sense, and only then compared it with `key_albertoni97_gradi.tsv`. We did not run his solver. The table was on this site before (17 December 2026).
- **Check.** Our script applied his key to his signs: the result is his printed decryption, row by row. His 32 signs that can be compared with the table all have its value (`key_labels_r5414.tsv`; the null h too). The signs were paired by their descriptions, not on an image.
- **Not checked.** The DECODE image, which needs a login. His SHA-256 of the transcription agrees after his own correction in the thread.
- **Doubts.** *di che* could be divided in another way (*di qui*, *dice che*); *vedata* is taken as *vietata*, prevented; *perstat* and *se soprastato* stand as written.
- **Date.** The doge, an archbishop who is not doge, and Fregosi against the bargain fit the time of R5574 (March 1461 to January 1463). This is an inference.

## R5524 and R5529: two more letters in this key, decoded, not read (1 January 2027, issue #5806)
Mikael Hammarlind found that DECODE R5524 (cart. 1598 no. 50) and R5529 (cart. 1598 no. 55) are written with this key ([issue #5806](https://github.com/dbourdeau/cyphersolver/issues/5806)). prabal-rje had decoded both before from the ciphertext alone (PR #825, #929), without knowing the key sheet. The key table is Jakub Frąckiewicz's.
- **Checked.** Our key file applied to his signs gives his decode, row by row. R5524: 1,104 groups, 979 with a value, 9 nulls, 116 open. R5529: 776 groups, 670, 18 and 88.
- **The match holds.** On rows 1-18 the output is 0.682 alike prabal-rje's decode of R5524, and the best of 200 shuffled keys gives 0.236. For R5529 it is 0.599 against 0.249. Two transcriptions and two keys found in different ways agree.
- **Not read.** Some lines can be made out (R5524 rows 1, 15 and 19), but the lines do not join into sentences. The contributor's word counts (56.5% and 58.0%) take strings such as *mche*, *noole* and *oqoi* as words, so they are not used. Both stand outside the count of this folder; the six letters above are what "read" means here.
- **Files.** `transcription_r5524.txt`, `decryption_r5524.txt`, `transcription_r5529.txt`, `decryption_r5529.txt`. The images were not compared (login).
- **Next.** Put the sheet's values on prabal-rje's rows 1-18 of R5524, where the signs are often clearer, with rows 19-28 of the new copy. Look again at the sign C, which seems to be two signs (*t* in 8 of 10 places).

## How it was done (outside, then checked here)
1. Nov 2026: this project's sign reader and a CTTS run on R5460 gave a weak signal, no reading (`targets/sforza1597`). prabal-rje recovered a ciphertext-only key for R5574 and published fragmentary rows (PR 825; `targets/sforza1598/outside_prabal-rje_2026-11-19/key/R5574_p1_decode.txt`), which already show the archbishop, Savona and the French.
2. 12 Dec 2026: Andrew Beling identified and transcribed the small text at the foot of R5391 (PR #2017).
3. The contributor aligned R5391's signs with that text, took the values, read R5568 slip 1 and R5574, then found the sheet P97 (exp33 at 7731354); later read R5459 and R5460 with the same sheet (exp34 at 4aa7fa3).
4. 17 Dec 2026, issue reviews: sheet P97 fetched and spot-checked; R5460 postscript and row 1 checked on the full-resolution image; R5391's image extracted but not compared sign by sign; R5568, R5574, R5459 not spot-checked.

## Date and people (inferences, the contributor's)
- R5574: between March 1461 and January 1463: Genoa without a French governor, Savona with the French, Paolo Fregoso archbishop and not doge (doge briefly May 1462 and Jan 1463); messer Lodivigo probably Lodovico Fregoso (doge from July 1461). Sources at Wikipedia level; not checked against the DBI. Cristoforo may be Cristoforo Panigarola (keys with him at Genoa in the same register, 1461 and Jan 1462).
- R5568: "these lords Fregoso" in power suits the time after July 1461; Antonio the Venetian and Gottardo not identified.
- R5459, R5460: 1459 or 1460 (galleys of Genoa and Provence together under French rule; John of Anjou sailed from Genoa in Oct 1459; the French lost Genoa in March 1461). Unsigned; "probably Blasio" (his key, from Genoa); *Luixi* then a brother, Luigi de Gradi. Scarinchio is probably the corsair Scarincio; Tiberto perhaps Tiberto Brandolini (unproved).
- R5391 does not name the city; Blasio's post makes Genoa likely.

## Reading conventions
`reading_r*.md`: his edition rows joined; `{clear}`; `{+x}{-y}` one-letter emendations inside a word read from the cipher (*qua a i* read *quali*; *a{+l}tre*, *E{+l}*, *{+l}i*); `[sign = Galee]` a word sign read with its value; `[...]` holes. *invagita* (R5459 row 5) is clear sign by sign; its sense (*invaghita*?) is open and it is counted as read.

## Transcription doubts
The signs the contributor marked doubtful (`?` in his sign lists), with the value the key gives. Each was looked at on the full-resolution DECODE image (extracted from the PDFs kept git-ignored in `targets/sforza1597/pdf` and `targets/sforza1598/pdf`, enlarged 2x, no overlay) on 17 Dec 2026 by the write-up agent (a model, not a person). None has an independent transcription; the marks stay where the image does not settle the sign.
- `L` (R5391 row 04) - read: o; checked: image, decode; on the image the sign after the barred T has an upstroke rising above the line, so it looks like a tall cross rather than a plain inverted T; o gives the word; mark kept
- `r` (R5460 row 01) - read: t; checked: image, decode; the first sign of the row is a small r-shaped hook with a dot or flourish to its left, smaller than the other r signs; t gives the word; mark kept
- `7` (R5568 row 06) - read: g; checked: image, decode; a small slanting stroke crossed near its top, between 7 and x in shape, with a dot before it; g gives the word; mark kept
- `o^` (R5568 row 09) - read: u; checked: image, decode; drawn as a small o, the stroke above that marks o^ is not clear on the scan; u gives the word; mark kept
- `o^` (R5574 row 05) - read: u; checked: image, decode; the sign after 7 lies under a small brown spot, a circle with a stroke above shows through; u gives the word; mark kept
- `b+` (R5574 row 15) - read: f; checked: image, decode; the sign stands at the edge of the hole in the leaf, its upper part lost; f gives the word; mark kept

## Remaining gaps
- R5414: *duce* (twice) needs a sign that is not in our copy of the sheet; the signature reads *bladius* - blocker: too-short; the sign has only these two examples, and the letter is complete
- R5574 rows 16-17: one word lost in the hole of the leaf, supplied as *[et]* from the sense (*de ordine [et] consentimento*) and counted as the one hole - blocker: illegible; the paper is gone, no image can restore it

## Open checks (not unread pieces)
These do not leave any word of the five texts unread; they are checks still owed on a reading that reads.
- R5524 and R5529, in this key, are decoded and not read (section above): the transcriptions need another look at the image, the sign C first.
- R5568 slips 2 and 3 are in other ciphers and not part of this target (one key, one entry); they stay in catalogue 2641. Slip 2 was later identified (Mikael Hammarlind, issue #6009, 1 January 2027): Prospero da Camogli to the Duke of Milan, Reims, 13-17 August 1461, printed from the decipherment of the ducal chancery in Mandrot, *Dépêches des ambassadeurs milanais en France*, I, no. VII. The slip itself was not compared here; slip 3 stays unread.
- the sense of *invagita* (R5459 row 5): the word is clear sign by sign, its sense (*invaghita*?) open.
- the years: R5574 1461-63 and R5459/R5460 1459-60 by inference (not checked against the DBI).
- the sign lists were compared with the images only at the doubtful signs (above), at R5460 row 1 and postscript (review of #2580) and at the sheet (review of #2572); no full sign-by-sign comparison and no blind second transcription.
- his readings of Beling's open words in the R5391 old decipherment (*introduro*, *vegano*, *concerna*, *inzegno*) not checked on the image.
- the printed Sforza correspondence not searched.

## Escalation
- [x] siblings: R5459 and R5460 (catalogue 2404) read with the same sheet; prabal-rje's R5574 rows (PR 825) compared; R5568 slips 2 and 3 are other ciphers.
- [x] clear-pages: the small text at the foot of R5391 is the contemporary decipherment (Beling, PR #2017) and gave the letter values.
- [x] known-keys: the register sheet "Cum nobili Blasio de Gradi" (Albertoni 97, DECODE R2853 P97 left) found and spot-checked (a to i) by the review of #2572.
- [n/a] print: no word of the five texts is unread; the printed Sforza correspondence was not searched for parallels (open check above).
- [n/a] key-rebuild: the key is the register sheet; every sign of the five texts has a value.
- [n/a] retry: the doubtful signs were looked at on the images (Transcription doubts); no unread group is left to retry.

## Credits
Mikael Hammarlind (`hammarlind`: R5414 image 2, issue #5411; the match of R5524 and R5529, issue #5806); prabal-rje (`prabal`: first decode of both, PR #825, #929).
Jakub Frąckiewicz (`kubafracek`: alignment with the old decipherment, key values, sheet match, sign lists, readings, translations; issues #2572, #2573, #2580); Andrew Beling (`ajbeling`: identification and transcription of the R5391 decipherment of the time, PR #2017); Prabal Gupta (`prabal`: first ciphertext-only key and rows of R5574, PR 825); the anonymous decipherer of the time (R5391); the Milanese chancery's register (key); DECODE (images). Files from the contributor are copied under the MIT licence of his repository (`outside_KubaFracek_2026-12-17/README.md`). Prior art: `PRIOR_ART.md`.
