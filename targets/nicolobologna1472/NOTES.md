# nicolobologna1472: four letters of the spy "Nicolò da Bologna" at Colleoni's side (DECODE R5579, R5581, R5488, R5528), read with the archive's key sheet DECODE R5347 (catalogue 2628, family A of cart. 1598)

Status: read in part, open avenues. **Read in part** overall, 1716 of 1740 words the key's output (method: read after matching with key from external sources; an external decipherment of R5579 existed at the time and is cited in print). By letter (17 Dec 2026, measured with `docs/_replay.py` after the marks of "Marks in the reading" below): R5528, R5579 and R5488 **read** (201/202, 462/465, 355/356 words the key's output); R5581 read in part (698/717). Written up 17 Dec 2026 (`docs/nicolobologna1472.html`). Contributed: the sign lists, key additions and readings are by Jakub Frąckiewicz (issue #2557, 16 Dec 2026; one AI-assisted reader, Claude), folded in here on 17 Dec 2026 by a PR-review agent for the maintainers. Not checked against the DECODE images by this project, except R5528 row 1 (17 Dec 2026); a second transcription (prabal-rje's) was compared with the contributor's for R5528, R5579 and R5488 on 17 Dec 2026 (issue #2604, below). The year in the folder name (1472) is inferred from the letters' own dates and the events (R5528 is of 21 August 1471).

**Result first.**
- **Reading.** Connected Italian with English of all four letters (words of the reading texts as counted by `docs/_replay.py` after this project's `{x}` marks: R5528 202, R5579 465, R5488 356, R5581 714 and 3 bare holes; before the marks R5579 462 and R5581 711; the 747 given before for R5581 counted his editorial note on the marks). He lists his guesses and they are kept marked: R5581 has fourteen lost stretches, five damaged signs, *andarmi* (a guess on a fold), *salia* where the sense asks for *sapia*, and a null before *aria*; R5579, R5528 and R5488 have only the sign choices he lists (R5488 rows 7 and 29: *a* chosen over *q* with the help of the sense). Class (17 Dec 2026): R5528, R5579 and R5488 *read*, measured (see "Read share"); R5581 *read in part*: fourteen lost stretches of unknown extent, five damaged signs and restorations by sense. The target stays *read in part*. Still true of all four: one reader made the sign lists, and no blind second transcription exists.
- **Reproduced here** (17 Dec 2026). His four scripts, run in a scratch copy of his folder layout, reproduce each edition from its sign list and key with no departure (signs per letter: R5528 784, R5579 1,810, R5488 1,341, R5581 2,848). **Not mechanically re-decoded by the PR review of #2557:** his key tables were not in a form its parser accepts, so only his scripts were run; his key table in `r5528_key.tsv` (the archive sheet as he read it, 49 labels) and the `*_key_extra.tsv` additions are one reader's reading of the sheet.
- **Content.** A spy at Colleoni's side reports to Galeazzo Maria Sforza, Duke of Milan: R5528 (21 August 1471) that the Duke of Modena can be counted as dead and that Colleoni talks of attacking but makes no preparations; R5579 (19 February, 1472 by inference) on the mission of King Ferdinand's ambassador and Colleoni's challenge to a pitched fight, with advice to put the fight off for a year so as not to disturb the defence against the Turk; R5581 (the last day of February, 29 February 1472 as a leap year) that Galeazzo Pagnano was caught speaking with the Duke's man, Colleoni's threat to hang one of his own people, a request for a pass that does not name the spy, news from Venice, the Turk and Ferrara, Colleoni's contract; R5488 (1 March) that Pagnano is arrested, the spy is under suspicion, and he would flee to the Duke if his life is in clear danger.

## The documents
- **Letters:** Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 no. 14 (R5488), no. 54 (R5528), no. 105 (R5579) and, by his heading, cart. 1597 (R5581); all four are catalogue 2628, family A. DECODE R5579 images I30670 P1 and P2; R5581 image I30674; R5488 image I30549; R5528 image I30602.
- **Key:** the archive's own key sheet, Milan State Archives, cart. 1597 no. 47, DECODE R5347, which ends "El nome mio fia Nicolo da Bologna". It was matched to these letters by prabal-rje (PR 825, Nov 2026, `targets/sforza1598/outside_prabal-rje_2026-11-19/`), who published transcriptions and decodes without word division ("decoded, not read"). Under the vetting rule this is a held key of the collection (key_held), not a new key.
- **What he changed in the key as published** (his statement): the signs for q and r, and the closed-loop koppa, are one label in the public transcription and are separated here (the closed loop = *a*, otherwise close to *q*, *r*); the name and title signs are filled in (*Bartholomeo Capitano*, *La S. V.ra*, *El Re Ferdinando*, *El papa*, *El turcho*, *Venetiani*); one more sign, z. The lower part of the sheet's sign for King Ferdinand is under an ink blot, but both places in the letter carry the same sign and the context of R5581 row 2.31 is his ambassador.
- **Who read them before.** The Sforza chancery deciphered R5579 on arrival; Luigi Fumi, *Archivio storico lombardo* XXXIX (1912), p. 384 n. 1, cites the decipherment (19 February 1472, Potenze Estere, Venezia), and p. 386 n. 1 a letter of 23 February in which the spy speaks of returning to Milan; Bortolo Belotti, *La vita di Bartolomeo Colleoni* (1923), chs. XXIX and XXX, gives the context (Galeazzo Pagnano's arrest on 25 February 1472, after a letter of the Duke was found on him). Neither print was seen by the PR review; the contributor cites both and says Fumi summarised the decipherment without printing it. Both were read here on 17 Dec 2026 (archive.org OCR; "The printed accounts" below): that is so, and the summary agrees with R5579. So an external reading of R5579's content exists in print; no printed word-for-word text compared here. prabal-rje: first decodes of R5528, R5579 and R5488 (PR 825; his partial gloss names Pagnano and a Carlo). No earlier reading of R5581 found by him (the decode of its page 2 gave 54 signs, too few, and was not shown). Whether he had seen Fumi or Belotti before the first reading is not stated; the reply on the issue asks, and his own statement that he read "while knowing the public decodes" (prabal-rje's) is noted.
- **Date and people (his inferences, with his source tags):** Pagnano's arrest on 25 February 1472 (Belotti), Borso d'Este's death on 20 August 1471 (R5528 is of 21 August 1471). Belotti identifies Nicolò da Bologna with Ambrogio Vismara (executed April 1472); Fumi treats them as two men; he does not decide, and neither do we: the name and the identification stay open. The outside of R5581 is addressed in plain writing to *Antonio de Marliano*, the ducal counsellor through whom, according to Fumi, the reports passed.

## 17 Dec 2026: second transcription check (issue #2604)
Jakub Frąckiewicz (KubaFracek, with Claude) compared his sign lists of R5528, R5579 and R5488 (issue #2557) with prabal-rje's
earlier transcription of the same DECODE images (PR 825, `targets/sforza1598/outside_prabal-rje_2026-11-19/transcription/`),
and judged the differences on the images (in detail under "His image verdicts"). His script and verdicts are in `outside_KubaFracek_2026-12-17/second_check/`
(his commit fa6eb20, MIT). R5581 is not covered (prabal-rje did not transcribe it).
- **Agreement**, reproduced by the PR review with his `run.py` on his files and prabal-rje's as stored in this repository:

  | Page | Same sign | Same letter, other label | Class he merged | Other | One-sided |
  |---|---|---|---|---|---|
  | R5528 | 730 of 784 (93.1%) | 0 | 28 | 15 | 8 |
  | R5579 p. 1 | 1,191 of 1,280 (93.0%) | 8 | 53 | 12 | 15 |
  | R5579 p. 2 | 484 of 530 (91.3%) | 0 | 18 | 12 | 10 |
  | R5488 | 1,182 of 1,341 (88.1%) | 19 | 93 | 28 | 21 |

  "Same sign" is a label mapping learned from the alignment (pairs that recur three times or more): sign identity, not value.
- **The classes** (signs prabal-rje merges and Jakub splits): the closed loop with a stem from the middle of its foot (A2 = a, the
  second sign of the A column on R5347), which prabal-rje folds into the q-shaped r; the m with a long stroke and the g with a
  joined cross, both on the sheet's line of nulls (*Nichil importantes*), which he reads e and i t (*lettetere*, *metittere*); the
  circle with a bar left (e) against a bar right (d); in R5488 the curved x (*che*) against the plain x (s), and the I with a bar
  in front (v) against the plain one (f).
- **Two consistent key-reading differences on prabal-rje's side:** ⊢ read t in *bona* and *bonifatio* (R5488 rows 8, 20), where
  R5347 gives b; the closed loop with a middle stem read r in 39 places. Both support the key split already recorded here (q and r
  split, koppa).
- **His image verdicts.** R5528: every isolated difference and samples of each class; R5579 and R5488: every difference, every
  one-sided place and samples of each class. All support his signs; some rest on sense (R5579: *compositione*, p. 1 row 33, and
  *condictione*, p. 1 row 20; R5488: eight places, blotted or cramped signs and the nulls line). R5528 row 11 has a sign struck
  through by the writer, rightly left out. The verdicts are by the same AI-assisted reader whose lists are under test, made
  knowing both readings: a second transcription by another reader, with the differences judged by the first reader; not blind.
- **Two interlinear letters** that his list has and prabal-rje's lacks: the *u* of *augumento* (R5579 p. 1 row 20) and the *e* of
  *mezo* (p. 2 row 3).
- **R5528 row 1, the bare 3** in "de 18 d? questo": open in both transcriptions, read *de* by sense. On R5347, z is a 3 with a
  looped tail and the bare 3 is the name sign for *El S. darimino*, which gives no sense here. Seen by the PR review on the local
  DECODE PDF of R5528 (200 dpi), with the struck-out sign further down; the other verdicts were not re-checked on the images here.
- Jakub's lists were made while prabal-rje's decodes were public, so this is a check against an independent reader, not a blind
  test of his lists. He proposes no key change.

## Marks in the reading (17 Dec 2026; the marks are this project's, not the contributor's)
The replay of 17 Dec found 13 places where his reading leaves out letters the key gives, with no mark: in eleven the writer
spelled an article or a preposition with its article and then used a word sign that carries its own article (*del El papa*,
*del El Re Ferdinando*, *del El Turcho*, *lo El Re Ferdinando*, *a la La S. V.ra*, *la La S. V.ra*, *la La Ex.tia V.ra*),
in two he repeated a word or a letter (*de de la*, *praticche*). The sense is not in doubt and his reading normalises them.
`reading_r5528.txt` ... `reading_r5581.txt` are his "Reading text" sections copied from `sforza_r55xx.md` with these places
marked in braces, `{x}` = letters the key gives that his reading leaves out (the house notation of
`targets/memoire1560/mark_emendations.py`): R5579 *a {la} La S. V.ra*, *del {El} papa*, *del {El} Re Ferdinando*,
*del {El} Turcho*; R5488 *de {de} la compagnia*, *a {la} La Sublimità V.ra*; R5581 *quando {la} La S. V.ra*, *prego {la} La
Ex.tia V.ra*, *del {El} Turcho* (twice), *lo {El} Re Ferdinando*, *prati{c}che*, *del {El} Re Ferdinando*. No other letter is
changed; his own `[x]` marks stay. His files under `outside_KubaFracek_2026-12-16/` are unchanged. The decryption files
`decryption_r55xx.txt` are the key's unedited output, row by row (made with `replay.py`'s key tables).

## Read share (17 Dec 2026)
`docs/_replay.py nicolobologna1472` (adapter `replay.py`): his key tables applied to his sign lists, compared with
`reading_r55xx.txt` (words counted over the reading; numerals between points give no letters). A word is read only when it
is the key's output; marked differences and bare holes are holes. Result: every difference marked (0 unmarked).

| Letter | Words | Key output | Holes | Share | Class |
|---|---|---|---|---|---|
| R5528 | 202 | 201 | 1: *d[e]* (the bare 3) | 0.995 | read |
| R5579 | 465 | 462 | 3 marked: *l[a]*, *Bress[a]*, *aboch[a]rsi* | 0.994 | read |
| R5488 | 356 | 355 | 1 marked: *Pag[n]ano* | 0.997 | read |
| R5581 | 717 | 698 | 19: 16 marked restorations, 3 bare lost stretches | 0.974 | read in part |
| all | 1740 | 1716 | 24 | 0.986 | |

Before the marks (same day) the count was 1697 of 1734 (0.979): the 13 places above counted as holes, and the three
*El* the reading left out were not words of the reading. R5488's eight places that rest on sense (rows 7 and 29 among them,
*a* chosen over *q*) are not marked in the reading; counted as holes too, R5488 would be 347 of 356 (0.975), still read.
R5581 stays read in part although the count gives 97.4%: its fourteen lost stretches (`[..]` in the sign list) are of
unknown extent, each counted as one word, and they could take it under 95%; five damaged signs and the restorations rest
on sense.

## 17 Dec 2026: the printed accounts (escalation, print)
Fumi, "La sfida del duca Galeazzo Maria a Bartolomeo Colleoni", *Archivio storico lombardo* ser. 4 vol. XVII, anno XXXIX
(1912), pp. 357-392, and Belotti, *La vita di Bartolomeo Colleoni* (1923), read in the archive.org OCR
(`archiviostoricol39sociuoft`, `belotti-la-vita-di-bartolomeo-colleoni`; not kept here).
- **Fumi p. 384 and n. 1** summarises "Decifrazione della cancelleria Sforzesca da lettera (forse del Vismara?)", P.E.
  Venezia, no place, 19 February 1472: the king's second ambassador (Marino Tomacelli) found Colleoni unyielding; Colleoni
  hoped for a settlement repaying the costs of the challenge, paid by the Duke and by Venice; the Duke should not accept a
  settlement, at most put the challenge off for another year so as not to hinder the defence against the Turk. All of it is
  in R5579 (*che l'ha spexo*, *prorrogare el tempo del facto d'arme per uno ano, per non disturbare l'obstare al periculo del Turcho*).
  Fumi prints no text of the decipherment, so no word-for-word comparison is possible from print; the decipherment itself
  is in Potenze Estere, Venezia, not online.
- **Fumi pp. 360-362**: the spy, "Nicola da Bologna", wrote through Giovanni da Bivolco (R5579's *Zuhane Bevolcho*) and
  addressed his letters to (Antonio) di Marliano (as the outside of R5581 is); the letter N for Colleoni belongs to "the key
  of the cipher agreed between the ducal chancery and Nicola da Bologna in the cifrario (ASM, Biblioteca)" (n. 1). In these
  four letters Colleoni is the word sign *Bartholomeo Capitano*; whether R5347 is the key Fumi saw is not checked.
- **Fumi p. 386 n. 1**: Nicola's "last letter" known to Fumi is of 23 February 1472, to Gottardo da Belusco, almost all in
  cipher and signed with a cross: he had spoken with Pagnano at Brescia and asked for a safe-conduct. R5581 (29 Feb) and
  R5488 (1 Mar) are later; the letter of 23 February is not identified among the DECODE records (an open avenue).
- **Belotti ch. XXX (pp. 451-452)**: Pagnano, found with a letter of the Duke, arrested at Brescia on 25 February 1472, then
  held in the rocca of Romano and at Malpaga (R5581: arrested on leaving Brescia, taken to Romano; R5488: arrested).
  **Belotti p. 416 n. 1**: in his trial (ASM, Processi, B. 40) Ambrogio Vismara confessed that he wrote to Beolco and
  signed "Nicolo da Bologna", or sometimes a cross. That is Belotti's ground for the identification; Fumi keeps two men.
  We leave it open.

## Reading review (provisional; PR review of #2557, AI agent for the maintainers, not a person, 17 Dec 2026)
Grade B for each letter: connected Italian with English; matches the historical anchors; sign lists re-run by his scripts but not re-decoded independently; images not checked. 17 Dec 2026: R5528, R5579 and R5488 have a second transcription (prabal-rje) compared with his, and the differences judged on the images by the contributor; his key tables applied by this project's replay adapter reproduce his reading texts (table above).

## Transcription doubts
Signs listed by the contributor as doubtful (his "Uncertainties"). "Image" below is his verdict on the DECODE image unless
said otherwise; this project re-checked only R5528 row 1 on the image.
- bare 3 (R5528 row 1, "de 18 d? questo") - read: *d[e]*, by sense, marked; checked: image (PR review, local DECODE PDF, 200 dpi), decode, transcription (prabal-rje has it open too); the sheet's bare 3 is the name sign for *El S. darimino*, no sense here; stays a hole
- slanting-bar N/H (R5528 row 3, *Bartholomeo*) - read: the Bartholomeo sign; checked: image (contributor), decode, transcription (prabal-rje agrees); sense agrees
- closed-loop koppa against q (R5488 rows 7 and 29, *menava*, *abandonera*) - read: *a*; checked: image (contributor, issue #2604), decode, transcription (prabal-rje reads the closed loop r, the class he merges); rests in part on sense, unmarked in the reading, counted in "Read share"
- signs on folds (R5488 rows 13, 18: *d* of *refredato*, *e* of *me*) - read: *d*, *e*; checked: image (contributor), decode, transcription (prabal-rje); partly from sense
- first sign (R5579 row 1.01, n with a looped tail, not on the sheet) - read: null; checked: image (contributor), decode, transcription (prabal-rje); stands before two nulls
- signs on folds and holes (R5579 rows 1.19, 1.20, 1.30-1.33, 2.01; *compositione* 1.33, *condictione* 1.20) - read: as in the reading; checked: image (contributor), decode, transcription (prabal-rje); partly supplied by sense
- damaged signs (R5581 rows 1.15, 1.27, 1.32, 1.37, 1.39; `?d`) - read: *andar[m]i*, *[p]rova*, *l]a*, *s[e]rvitute* and one hole, all marked; checked: image (contributor only), decode; no second transcription of R5581, stays open
- lost stretches (R5581, fourteen `[..]`, rows 1.28-1.33, 1.35-1.39, 2.34-2.35) - read: holes, some restored by sense in `[ ]`; checked: image (contributor only), decode; extent unknown, stays open
- *salia* (R5581 row 1.19) - read: *salia* as the signs give it (sense asks *sapia*); checked: image (contributor only), decode; left as written
- null before *aria* (R5581 row 1.21) - read: null; checked: image (contributor only), decode; open
- ϙ closed or open (R5581 throughout) - read: *a* when closed, otherwise q/r; checked: image (contributor only), decode; sense helped in places, no second transcription
- Ferdinand's sign (R5581 rows 2.12, 2.31; lower part blotted on R5347) - read: *El Re Ferdinando*; checked: image (contributor), decode; both places carry the same sign and row 2.31 is his ambassador

## Remaining gaps
- R5528, R5579, R5488: second transcription (prabal-rje) compared, differences adjudicated on the images by the first reader; no blind second reader - blocker: workable; next: a blind second sign list of one letter (DECODE login)
- R5581: sign list and key additions not compared with the DECODE images, no second transcription - blocker: workable; next: a second transcription of R5581 from the DECODE images
- R5581: fourteen lost stretches of unknown extent, five damaged signs, restorations by sense (*andarmi*, *salia*, the null before *aria*) - blocker: illegible; the text is lost at the edges and around the hole, no other image
- the chancery's decipherment of R5579 (ASMi, Potenze Estere, Venezia, 19 Feb 1472; Fumi p. 384 n. 1) not compared word for word: Fumi gives only a summary, which agrees - blocker: needs-physical-access; not online
- Nicolò da Bologna's letter of 23 Feb 1472 to Gottardo da Belusco, almost all in cipher (Fumi p. 386 n. 1), not identified among the DECODE records - blocker: workable; next: look for it among the cart. 1597/1598 records and family Z singletons (targets/sforza1598)
- identity of the spy (Nicolò da Bologna and Ambrogio Vismara: Belotti from Vismara's trial, Fumi two men) - blocker: workable; next: the trial record ASM, Processi, B. 40 (Belotti p. 416 n. 1), not online

## Escalation
- [x] siblings: catalogue 2628 (family A of cart. 1598) is exactly these four records, all read here; the other families of cart. 1598 are other hands (targets/sforza1598, 14 Nov split); Fumi's letter of 23 Feb 1472 to Gottardo da Belusco is a possible sibling not found on DECODE (open avenue)
- [x] clear-pages: no decipherment on the leaves (catalogue 2628 vetting, PDFs viewed 14 Nov 2026); R5581's outside is a clear address only; the chancery decipherment of R5579 is filed in Potenze Estere, Venezia (Fumi), not on DECODE
- [x] known-keys: the archive's key sheet R5347 (cart. 1597 no. 47, matched by prabal-rje, PR 825) applied to all four; it gives every letter and word sign but the bare 3 of R5528, which is the sheet's sign for *El S. darimino*
- [x] print: Fumi 1912 (pp. 357-392) and Belotti 1923 (chs. XXIX-XXX) read 17 Dec 2026 in the archive.org OCR (section above): Fumi's summary of the chancery decipherment agrees with R5579; Belotti's date of Pagnano's arrest agrees with R5581 and R5488; no printed text to compare word for word
- [n/a] key-rebuild: the key is the archive's own sheet and gives a value to every sign of the four sign lists except the bare 3; the holes left are lost or damaged text, not unknown values
- [n/a] retry: nothing to retry with a key: the open places are fourteen lost stretches and five damaged signs of R5581 (no sign to decode) and sense-based choices that need a second reader on the images, listed in Remaining gaps

## Credits
prabal-rje (matching of the key sheet to the letters, the first decodes and the second transcription used in issue #2604, PR 825); Jakub Frąckiewicz (new sign lists, key additions, sentence readings and translations, with the historical setting; with Claude, the comparison with prabal-rje's transcription and the image verdicts of issue #2604); Luigi Fumi (1912) and Bortolo Belotti (1923) as the printed context; the Milanese chancery's key sheet; DECODE (images). Files from the contributor are copied under the MIT licence of his repository (`outside_KubaFracek_2026-12-16/README.md`).
