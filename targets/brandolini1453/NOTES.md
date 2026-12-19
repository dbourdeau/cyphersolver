# Tiberto Brandolini to Francesco Sforza, nine cipher letters from Fosa, January-February 1453 (ASMi cart. 1598; catalogue 2630, family C of catalogue 1311)

Status: read in part (key recovered from ciphertext-only), written up 8 Dec 2026 as `docs/brandolini1453.html`. Key state: recovered (letters; three word signs; four signs unvalued).

Split out of `targets/sforza1598` (family C) because it has its own key (one key, one entry). The work log of 14-15 Nov 2026
(first hand transcriptions, solver runs, controls, key-sheet comparison) is in `../sforza1598/NOTES.md` under "family C";
the image-checked reading passes of 7-8 Dec 2026 were done in `../sforza1598/famC/hand/` and their results are copied here.

## Documents
Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 (cart. 1591 where marked), via DECODE (scans of about
1,750 px width; DECODE status N/A, no metadata). Cipher runs alternate with clear Italian (salutation, "quando", "benche",
"La V.ra Ill.ma Sig.ria"). Dates as read in cipher; no year is written.

| DECODE | cart. 1598 no. | pages | date line (read) | signs |
|---|---|---|---|---|
| R5505 | 31 | 2 | [3] January [1453], Fosa | 3,514 |
| R5506 | 32 | 2 | [7] January [1453], Fosa | 1,954 |
| R5504 | 30 | 2 | [10] January [1453] | 4,666 |
| R5514 | 40 | 1 | penultimate day of January [1453], Fosa | 1,863 |
| R5517 | 43 | 1 | [5] February [1453], Fosa | 1,662 |
| R5515 | 41 | 1 | 13 February [1453], Fose | 1,753 |
| R5518 | 44 | 1 | 27 February [1453], Fosa(?) | 586 |
| R5503 | 29 | 1 | [day not read] January [1453] | 1,606 |
| R5502 | 28 | 1 | not read [Jan-Feb 1453] | 2,245 |

Sign counts: `python docs/_check_profile.py --measure transcription_<REC>.txt` (19,849 in all).

## Writer, recipient, date
Signed in cipher: R5506 "Servitor Tibertus Brandolinus" (read in full), R5504 "[...] Brandolinus"; R5503 "Servitor [...]
Tiber[to] <Brandolinus>" and R5505 "servitor [...] <Brandolinus>" with the name partly conjectured. A cipher passage of R5503
says that the sign written apart below stands for his name ("el segno soto scrito e seperato: importa lo nome a mio"). Tiberto Brandolini, condottiere, captain of Venice until 4 Nov 1452, went over to
Francesco Sforza in mid-December 1452 and took refuge at the Mirandola; arrested 21-22 Apr 1462, died Sept 1462 (DBI 14,
1972, P. Partner). R5505 opens "on New Year's day I reached the territory of the Mirandola", which with the DBI dates the run
3 January - 27 February 1453. "Fosa" may be Fossa, a place near the Mirandola: not checked. Recipient: Francesco Sforza
("Illustrissime princeps", "la V.ra Ill.ma Sig.ria"), not named in the letters.
People named: conte Iacomo (probably Jacopo Piccinino; not checked), ser Cristoforo (conte Iacomo's cancelliere), ser
Francesco (Brandolini's cancelliere), Iacomo Antonio Marcello (elected proveditore, refused), Ghirardo Dandolo(?), Loredan,
Braccio Baglione, conte Carlo, ser Andrea Gualengo (orator, of Modena), ser Antonio da Pesaro, messer Manfredo da Correggio,
messer Galeotto, the lord of Carpi and his cancelliere Damiano, lo signore Guglielmo, Lodovico Pisano, ser Benedetto, Tomasino
da Castrocaro. Places: la Mirandola, Fosa, Bondeno, Ferrara, Legnago, Castiglione and Medole, Rivolta, Cremona, Novellara,
Cento, Cesena, the Marca, Urbino, Lombardy, Romagna. None of the identifications is checked in a source beyond the DBI entry.

## Cipher and key
A homophonic substitution with a few word signs and many nulls, written in runs between clear words.
- Letters (key `key.json`; the token `#` of the working files is `cr` here): a = + T D1 o TT; b = r; c = 1 M u Pd; d = v 5;
  e = 2 d f - q; f = E z (and dotted d); g = 3; h = H (and L, 1 where the dots are lost); i = 4 X; l = p; m = h; n = S Q qq;
  o = 6 t a; p = cr; q = 7; r = L; s = 8 R; t = b e; u/v = O y pp; x = n; z = Z. The square cup u is c in the key but
  stands as a null in several places ("q[u]vatrocento").
- Word signs: SS and SB = che; l and A (lambda, with or without a dot) = con/com; < = como (two places).
- Nulls (value "" in key.json): P (p with a raised ring), the ct ligature (tokens c, ct), crossed m (line ends), k, BYG (joined b y 3), od, Eb,
  the six-armed star, w (barbell o-o), the group "2 o", Xd (also an opening mark after the clear salutation and before
  "servitor"); the clear word "quando" stands as a null inside cipher words.
- Look-alikes the scans do not separate, read as value sets: t = o/i/a, + = a/o/i, p = l/u, E and e = f/t, q = e/i/m,
  o = a/u, L = r/h, 1 = c/h, r = b/a (Gamma vs tau shape), 3 = g/m.
- Unassigned: olo (opens a clause), phi (o with a vertical, between words), B6 (stands where a party noun is wanted:
  "per haverme tolto [B6] tuti li mei cavali"; the Venetians?), Q alone (non?), and a dozen rare shapes.

## How it was read
1. 14 Nov 2026: R5518 transcribed by hand (563 signs); CTTS (Lasry's homophonic solver, run headless) recovered the letter
   key from the ciphertext alone (ratio 1.55 against shuffled). Joint solve with R5514: ratio 2.01.
2. 14-15 Nov: the key, fitted on R5518 + R5514 and corrected by hand (`key_h4`), decrypted R5517, R5503, R5502, R5506 and
   R5504, R5505 (lines 1-16 only) out of sample: dictionary-word share 0.40-0.47 against 0.10-0.23 for the same signs
   shuffled. A re-solve on all eight letters (ratio 2.39) differed from the hand key in 12 rare signs; only P = i was adopted.
3. 15 Nov: the 208 key sheets of cart. 1597/1598 compared with the key: none matches.
4. 7 Dec: every page cut into line crops; each letter re-read line by line against the image by one reader (model
   subagent) following `work/READ_BRIEF.md`: tokens corrected, untranscribed lines and pages added (R5502 foot, R5503
   signature, R5506 ll. 24-35 and p. 2, R5504 rest of p. 1 and p. 2, R5505 ll. 9-38 and p. 2, all of R5515). Word signs and
   nulls found on the images. First-pass read share 31-61 % per letter.
5. 8 Dec: CTTS re-solve on the corrected tokens (7,266 signs, word signs and nulls removed, two seeds; `cf5a.txt`): the
   frequent signs take the hand key's values; rare signs differ and were not adopted.
   `work/lattice2.py`: a beam decode in which the look-alike tokens take one of their observed values (5-gram
   it-cinquecento). Second reading pass with the lattice decode as a guide (`work/READ2_BRIEF.md`): 67.2 %.
6. 8 Dec: third pass, an image check of every line still holding an unread run (`work/READ3_BRIEF.md`).

## Independent key (prabal-rje, PR #825)
prabal-rje recovered a key for family C from the ciphertext alone, independently, on R5504 p. 1 and R5505 p. 2, and decoded
those pages without reading them (`../sforza1598/outside_prabal-rje_2026-11-19/key/R5504_p1_*`, `R5505_p2_*`). Its review
(`../sforza1598/NOTES.md`, 20 Nov 2026) found 245 of the 392 letters (62 %) of our 15 Nov decryption of R5504 p. 1, lines 1-16, in blocks
common with his decode, against at most 45 % for 100 shuffles of his key values. His decode of R5504 l. 1 runs
"...d o a u n a l e s t r a r i c i t t a ...", our reading "rispondo a una vostra ricevuta". By his own record he did not
use our work. No sign-by-sign comparison of the two keys is recorded.

## Key replay
`python docs/_replay.py brandolini1453` (`replay.py`, `replay.tsv`) applies `key.json` to the transcriptions with the declared
look-alike sets and compares the readings (`reading_<REC>.md`, built from the `read:` lines of the last pass). Before marking,
some words the readers counted as read differed from the key output without a mark: look-alike values beyond the declared
sets and signs read as nulls in place (D1, Q alone, "2 o", the cup u, a star typed X). `work/mark_replay.py` marked each as a
conjecture `<reading: key output>` and each sign left out between words as `[·]`. Now: 2,704 of 4,608 words exact, 74.8 % with
the declared sets, 231 marked, 932 unread, none unmarked ("reproduces").

## Read share
Letters inside read words, counted over the `read:` lines of the last pass (`work/assemble.py`, `counts.json`), less the
1,365 letters of the words the replay marking turned into conjectures (`work/marked_letters.json`); conjectures (< >) and unread
letters ([ ]) apart; clear text and nulls not counted.

- R5502: 1165 of 2074 letters (56.2%) read under the key; 451 in conjectures, 458 unread (pass 3; the readers counted 1385 as read)
- R5503: 1294 of 1556 letters (83.2%) read under the key; 138 in conjectures, 124 unread (pass 3; the readers counted 1355 as read)
- R5504: 2724 of 4504 letters (60.5%) read under the key; 831 in conjectures, 949 unread (pass 3; the readers counted 3088 as read)
- R5505: 2525 of 3398 letters (74.3%) read under the key; 489 in conjectures, 384 unread (pass 3; the readers counted 2708 as read; p. 2 l. 1 token 32 read 6 in place of S on 18 Dec 2026, issue #2687 by Jakub Frąckiewicz, checked on the image: "da mi [Iacomo?] da Cesena", a conjecture)
- R5506: 1072 of 1813 letters (59.1%) read under the key; 408 in conjectures, 333 unread (pass 3; the readers counted 1249 as read)
- R5514: 1111 of 1791 letters (62.0%) read under the key; 241 in conjectures, 439 unread (pass 3; the readers counted 1200 as read)
- R5515: 933 of 1643 letters (56.8%) read under the key; 342 in conjectures, 368 unread (pass 3; the readers counted 1069 as read)
- R5517: 1007 of 1536 letters (65.6%) read under the key; 247 in conjectures, 282 unread (pass 3; the readers counted 1100 as read)
- R5518: 358 of 525 letters (68.2%) read under the key; 72 in conjectures, 95 unread (pass 3; the readers counted 400 as read)

All nine letters: 12,189 of 18,840 letters (64.7%) read under the key; 3,219 in conjectures, 3,432 unread;
read and conjectured together 81.8%. The readers' own count before the replay was 13,554 (71.9%).
Below the 95% read bar: read in part. Statistical validation (`docs/_validate.py`, `validation.tsv`, the key's own values,
it-cinquecento): pass (-2.459 per letter against -4.401 for random keys and -2.963 at best for a key annealed onto shuffled
tokens).

## Remaining gaps
- unread runs where the sign is one of a look-alike pair the scan does not separate (t/+, p/crossed p, E/e, q/Q, L dotted/plain, r Gamma/tau, 3/looped 3), in all nine letters - blocker: illegible; the dots and strokes that tell these signs apart are below the resolution of the DECODE scans (about 1,750 px a page); each run was checked on the image in the third pass and the value sets tried; better images exist only at the archive
- runs under stains, holes, folds and tears: R5517 ll. 7-8 (hole, brown stain), R5505 p. 2 ll. 22-23 (scraps by the fold), R5503 and R5514 lower lines, the faint parts of R5515 - blocker: illegible; paper damage and faded ink on the only images
- runs whose signs agree with the image but form no word under the key (for example R5505 p. 1 l. 12, R5517 ll. 5, 18, 22); the date line of R5502 and the day of R5503 (only 'ianuario' read) - blocker: open-codes; a sign value or word sign not yet found, or a misread sign the image does not settle; listed per run under 'Still unread' in passes/read3_<REC>.md
- unvalued signs olo, phi, B6 and Q standing alone, and about a dozen rare shapes - blocker: open-codes; too few places to fix a value; B6 stands where a party noun is wanted (the Venetians?), Q alone reads as a null in three places of R5503 and fits 'non' in others, so its value is not settled

## Escalation
- [x] siblings: all 110 letters of cart. 1598 grouped by hand (`../sforza1598/split1311.py`); no other letter in this key
- [x] clear-pages: the clear leaves of cart. 1598 checked; none is a decipherment of these letters
- [x] known-keys: the 93 key sheets of cart. 1598 and the 115 of cart. 1597 compared: no match; prabal-rje's independent decode shares 62 % of letters in common blocks with ours on R5504 p. 1 ll. 1-16 (shuffles at most 45 %)
- [x] print: DBI entry (Partner 1972) read; no edition or calendar of these letters found
- [x] key-rebuild: CTTS on hand transcriptions, re-solve on corrected tokens, look-alike value sets, word signs and nulls from the images
- [x] retry: three reading passes against the image; every unread run of the third pass checked on the image; 8 Dec 2026 lexicon search of every unread run through all look-alike values (work/p4/wordlat.py): segmentations are word salad out of context, nothing adopted

## Transcription doubts
- t / + (all letters) - read: o, a or i by sense; checked: image, decode, transcription (prabal-rje, R5504 p. 1 and R5505 p. 2); the short left arm that separates them is often not visible at the scan size; unresolved where no word forms
- p plain / crossed p (all letters) - read: l or u by sense; checked: image, decode; nearly every p carries the crossed stroke, so the shapes do not separate the values
- E long-barred / e plain-barred o (all letters) - read: f or t; checked: image, decode; the bar length is not always measurable
- q / Q (all letters) - read: e, i or m (q), n (Q); checked: image, decode; the second cross stroke is faint; Q standing alone (non?) unresolved
- L dotted / plain inverted T (all letters) - read: r (dotted), h (plain); checked: image, decode; dots lost at the scan size, value by sense
- r Gamma / tau shape (all letters) - read: b or a; checked: image, decode; settled where a word forms
- 3 / looped 3 / Z (R5504, R5505, R5517) - read: g or m; z where the tail is looped; checked: image, decode
- six-armed star typed X, barred o typed O, phi typed E or q (R5504, R5505 first passes) - read: null, f, unvalued; checked: image, decode; corrected in the third pass
- signature lines (R5517 R1-R2, R5518 foot) - read: not read; checked: image, decode; "Tiberto Brandolinus" not found in them
