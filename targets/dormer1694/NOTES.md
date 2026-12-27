# "Ex Conde" cipher letters to Diego José Dormer, Catalonia 1693-1696 (catalogue 1272)

Status: read in part (Brice Dudout, 5 Nov 2026, recounted 26 Dec 2026; key partial by our protocol: held-out measurements 0.577 and 0.594, under our 0.60 threshold; 576 cipher words, 50 holes, 91.3% by the strict count; 39 of the 50 holes are line ends hidden in the binding).

Contributed by Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents, for your catalogue entry 1272 (BNE/Hispana sweep).
Not yet published on our site. Text only: the BNE Digital images were used for research and are not reproduced here.

## Documents

Madrid, Biblioteca Nacional de España, MSS/8387, *Cartas políticas y particulares dirigidas a Diego José Dormer*, vol. VI
(BDH bdh0000064262). The volume is served as two PDF halves; "view" below is the rank of the image in the digitisation
(1-134, 135-269), not the folio. Of 269 views, 26 carry cipher: view 10 (one line of geometric signs, another system, 1680s,
not treated) and views 132-197, all in one number cipher. Those letters are signed "Ex Conde" or "El Conde", or with
pseudonyms ("Rojo", "Zabulón", "El Chismoso"), with pseudonymous addressees on the back ("Zacarías", "Astulio"), from
Barcelona, Mataró, Hostalric and Zaragoza, 1693-1696. **The writers are not identified.** Three web searches found no source
naming a correspondent of Dormer in Catalonia in these years; we do not guess.

Two documents in `profile.json`:

- **slip190**: an inserted slip wholly in cipher, fol. 190r-v (views 196 recto, 197 verso), 974 signs, undated. Its content
  (Palamós still in Spanish hands) puts it before the French siege of June 1694. On the verso the end of every line is hidden
  in the binding.
- **passages**: the ciphered words and phrases inside letters in clear, views 132-193, 1,735 signs in version 1, 1,770 in version 2. Views 132-168 (1,474 signs)
  are the training set A on which the key was built; views 169-193 (261 signs) are the second held-out set H2.

Content. The slip: the muster at Gerona, held under a proclamation (death and twelve doubloons to informers), but leaving out
the sick and the newly arrived cavalry and not merging the officerless troops into the old companies, "all to reduce the
numbers so as not to march out of Gerona"; 2,562 foot inside Gerona, 1,500 to be drawn from Castellfollit and Palamós; the
blame laid on the generals; the verso, in fragments, on the crown, Catalonia and Castile. The passages: a night with no
generals and no rounds and the cavalry caught unsaddled ("El Chismoso", 3 May 1694, before the battle of the Ter); "Amigo
Dormer"; a deposit of money at the Treasury (Angulo, Juan de Torres); the viceroy Villena (duke of Escalona), San Martín,
Monforte, the Diputación; later (1695-1696) "I am an enemy of Bavaria", a man "coward, mad, proud, shameless", Montalto put
at the head, the blame laid on the maestre de campo general.

## System and key

Simple substitution: one number per letter, 1-25, written with dots between them (`key.tsv`): 1 f, 2 g, 3 e, 5 d, 6 c, 7 b,
8 a, 9 h, 11 i, 13 l, 14 m, 15 n, 16 o, 17 p, 18 q, 19 r, 20 s, 21 t, 22 u, 23 x, 24 y, 25 z. The alphabet is in two runs
(a-h running down from 8 with e at 3 and f, g at 1, 2; i-z running up from 11). 4, 10 and 12 were never seen; no value is
guessed for them. In the short passages word gaps are kept; the slip runs on. Two sign shapes are labelled by us: "7" for
the sign like ")" and "17" for "1)".

The key was built on the training set A only, from frequencies and a fixed list of cribs suggested by the clear text
around the passages (kept: "amigo" before "Dormer" in view 157, "Cataluña" after "Amigo" in view 168, guardias, caballo, que,
noche, Villena), then annealing on Spanish quadgrams constrained by those cribs. It was frozen (SHA-256 e40e8fd7...) before
either held-out set was decoded.

## Validation

`validation.txt`. There is no contemporary decipherment, so the measure is M5: the share of the decoded letters of a held-out
set that a maximum-coverage segmentation covers with Spanish words of at least 5 letters (your `lang/lexicons/es.json.gz`,
plus 45 names fixed in advance), against 200 keys made by shuffling the key's values (seed 1693). Criterion fixed in advance:
M5 >= 0.60 and M5 >= best control + 0.30.

| Held-out set | signs | M5 | best of 200 controls | margin | result |
|---|---|---|---|---|---|
| H: slip fol. 190r-v | 974 | 0.577 | 0.033 | 0.544 | partial |
| H2: every passage of views 169-193 | 261 | 0.594 | 0.042 | 0.552 | partial |

Both independent measurements clear the margin by far and both miss the 0.60 threshold, so **the key is partial by our
protocol**. We see two causes, after the fact, and we changed nothing for them. First, the slip's verso: its 24 line ends
lie in the binding, which leaves short fragments that 5-letter words cannot cover (with a few spellings of the writer, such as
"guntos" for juntos, and the abbreviation MRA). Second, H2 is small: 261 signs in 25 segments, many of them a single word
(CULPA, CARGO, MADRID), so a few short words weigh heavily. H2 was meant to be a fully ciphered block of at least 400 signs,
but none exists in views 169-194. The change was declared in a hashed amendment before transcription, and the real count
(261) was declared before decoding. The transcriptions that were measured were not changed afterwards.

## Reading

Second version, 26 Dec 2026. Files: `transcription_slip_v2.txt`, `transcription_passages_v2.txt` (each lists its changes at the top),
`decryption_slip_v2.txt`, `decryption_passages_v2.txt` (mechanical, line for line), `reading_slip.md`, `reading_passages.md`,
`translation_slip.md`, `translation_passages.md`, and `recount_v2.py`, which counts the readings and checks that each plain word
stands in the mechanical decryption. The version 1 transcriptions and decryptions are kept as they were measured.

Strict count (only words whose every letter comes from a visible sign and the key; a probable, supplied, hidden, blotted or slipped
letter makes the word a hole; only cipher words):

| Piece | words | holes | read | state |
|---|---|---|---|---|
| Slip, recto (view 196) | 135 | 2 | 98.5% | read |
| Slip, verso (view 197) | 91 | 24 | 73.6% | read in part |
| View 150 | 81 | 4 | 95.1% | read |
| View 158 | 55 | 8 | 85.5% | read in part |
| View 140 | 12 | 6 | 50.0% | read in part |
| The other 18 views | 202 | 6 | 97.0% | read (at most 2 holes each) |
| All passages (views 132-193) | 350 | 24 | 93.1% | read in part |
| **All** | **576** | **50** | **91.3%** | read in part |

The first version gave 91.7% on 290 words. It counted 11 probable words as read; by the strict rule it was 255/290 = 87.9%. So the
strict share has gone up by 3.4 points on twice as many words, and the published figure goes down by 0.4. The 95% bar is not reached.

What changed, all seen on the images at 3x to 9x:
- Our own misreadings corrected: view 196 "cada dia biene" (11, not 21), which had been left unresolved; view 197 "algunas", "mino";
  view 150 "patrullas", "faltaron", "tenientes", "sillas", "montado"; view 158 "danzaba", "Benedid"; view 161 "solemne" twice;
  view 167 "banidad i locura"; view 169 "Babiera"; view 193 "la sequedad de Billena", where nothing is missing.
- View 149 (fol. 143r, Barcelona, 17 April 1694) has three short ciphered phrases that version 1 missed.
- Views 132-168 are graded word by word. They are the set the key was built on, so they are no evidence for the key; the evidence is
  the two held-out measurements above. Held-out set alone: slip 226 words, 26 holes; views 169-193 52 words, 1 hole.
- On the verso of the slip most line ends lose only one to three signs, so the sentences run on. The supplied words are listed in
  `reading_slip.md` and every one is a hole.

Check of the new signs, made after we had read them and so not blind; the criterion was written and hashed before the script was run
(SHA-256 b25046e6..., folder `check_v2/`); the script stopped once on a wrong letter index in the second test, fixed before that test gave a figure. With the frozen key the letters of view 149 are covered at 0.645 by lexicon words of at least 4 letters; the best of
1,000 shuffled keys gives 0.419. Of nine words holding a corrected sign, seven are in `lang/lexicons/es.json.gz` (not "patrullas",
"danzaba"); with a random other value in place of that sign, no draw in 10,000 gives more than three. No word changed grade because of this.

The subscription we had given as "Ex Conde" looks to us like **"ex corde"** ("from the heart") on views 157, 158, 169, 180, 184 and
187, where it stands beside "Vale" or "Vale et iube". If so it is a closing formula and not a pseudonym. The title keeps the old form until
someone else has looked.

## Remaining gaps

- Slip verso (view 197): 23 words cut by the binding - blocker: needs-physical-access; an image of the volume opened flat, or the original.
- Views 136, 138, 140, 158 (left-hand pages): 16 words cut by the binding - blocker: needs-physical-access; the same request.
- Eight words with a sign the clerk wrote wrongly or left out (soldados, nuestra, capitan, ni, campo, dexado, acaba, papel) and three with a blotted or doubtful sign (alla, se, fue) - blocker: illegible; the sense is plain, but with a rebuilt key they stay holes.
- Signs 4, 10 and 12 never occur - blocker: too-short.

With the 39 words in the binding read, the share would be 565/576 = 98.1%: the one step that can bring this entry to the bar is a photograph
of fols. 190v and of the left-hand pages of those four views with the volume opened flat.

Also open, not blocking: the identity of the writer and of the pseudonyms (Rojo, Zabulón, El Chismoso, Zacarías, Astulio).

## Escalation

- [n/a] siblings: the other Dormer volumes at the BNE (MSS/8382-8386, vols. I-V) were not opened; their catalogue records do not mention cipher, and BNE Digital is not reachable from the write-up session (5 Nov 2026), so they stay a lead for a session with access.
- [x] clear-pages: the clear text around every passage was read for context and cribs; no contemporary decipherment, gloss or key in the volume.
- [x] known-keys: no key for this correspondence is known in print, on DECODE or in this repository.
- [x] print: no edition or study of these ciphered passages found (web searches, Tomokiyo, DECODE, 5 Nov 2026).
- [n/a] key-rebuild: the key was rebuilt here; 4, 10 and 12 never occur.
- [x] retry: every doubtful sign re-read by the sense with the frozen key and regraded; the measured transcriptions were left as they were. 26 Dec 2026: every passage looked at again on the images (version 2).

## Not gaps of this entry

Noted 5 Nov 2026, at the write-up:

- View 10 (one line of geometric signs, 1680s) is another system and so another entry (one key, one entry): it stays open in catalogue 1272, narrowed to it.


## Prior work

Catalogue: open (vetted 4 Nov 2026: the cipher seen on ff. 129-130, no decipherment). Our check before the attempt found no
target folder, PR or issue for Dormer or 1272 here, nothing at Tomokiyo's, and no edition or reading of the ciphered
passages on the web. If an edition holds a reading, we will credit it.

## Method

One agent transcribed the slip first and set it aside, then transcribed the training set, built and froze the key, and
measured once. A second agent wrote and hashed an amendment for H2 before transcribing it, measured once with the same key and
script, and read the pieces. Images at 120 ppi, no human check against the images yet. The second look (26 Dec 2026, Claude Opus 5.6
agent) worked on the same 120 ppi images; again no human has checked it.
