# leoli1495: Borgundio Leoli, Rome, 16 August 1495, to a colleague (copy sent to the Anziani of Pisa), read in part from the cipher alone

Status: read in part · 129 of 195 cipher words (66.2%), 152 words in letter cipher and 43 code signs; 661 of
855 cipher units stand in words that are read. Counted by `count.py` under the strict rule (a word is read only when
the key gives it with nothing supplied or corrected; code signs, doubtful and unknown signs are holes). An agent that
did not build the key or the reading reran the count from the files with its own script (see "Checks").

**Who read it before us.** Nobody, as far as we know. Unlike the other cipher pages of DECODE R1924, this page carries
no decipherment of the time, and no edition of the letter was found. What is new here: the transcription, the key,
recovered from the cipher of this page alone, and the reading and English. Earlier: upstream lead 11323 describes only
photograph 1 of the record; Daniel Bourdeau's vetting row "R1924-249" (research/vetting_2026-12-19_wave4) lists this
page as unvetted. That row gives the folio as 249 and the page as wholly in cipher; on the photograph the folio number
reads 243, and about half the text is in clear.

Sibling folders from the same DECODE record, read with the period decipherments: `targets/pisa1495` and
`targets/pisa1495lucca`. The record holds four keys: the key of this page; key A, the envoys' key of 1495-96 (the Rome
letter of November 1495, Leoli's letter of August 1495 on f. 250, and the second part of the letter of 1 March 1496;
`targets/pisa1495`, which also holds the unglossed f. 80 letter); key B1, the first part of the 1496 letter (same folder,
`key_B1.tsv`); and key B3 (Lucca, 28 Aug 1495, `targets/pisa1495lucca`). The key of this page is none of the others:
several shapes recur with other values (here 4 = a, 9 = l, 7 = b, 8 = e; in key A 9 = a, 4 = l, 7 = c, 8 = n); only
P = i and 6 = d are shared with key A. The code word "OL" recurs, unread, in the f. 80 letter of Leoli and Pietro Griffi
(`targets/pisa1495`).

## The letter

Archivio di Stato di Pisa, Comune di Pisa, letters to the Anziani, f. 243; DECODE record R1924, photograph 8
(<https://de-crypt.org/decrypt-web/RecordsView/1924>). The photograph (4368 x 2912 pixels, the leaf turned through 90
degrees) is not included; publishing it needs the archive's permission.

A copy, in a Pisan chancery hand, of a letter of Borgundio Leoli ("Borgundius Leolus"), Pisan envoy in Rome, to a
colleague, headed "Copia di lettere di messer Borgundio, le quale vi mando se per disgratia non havessen V. S. hauto le
sue" and dated "ex urbe die xvi augusti 1495". About half the text is in clear Italian; the rest, in 34 lines, is in a
substitution cipher with homophones, points between words and single code signs.

## How the cipher works

A substitution with homophones: 43 signs for 19 letters, and two signs not identified (digits, Latin-letter shapes, circles with a dot, cross or bar
inside, triangles, a crossed Z), single code signs for persons or powers, and points between words. Two-digit numbers
written close together are single signs (13 = b, 14 = d, 15 = u, 16 = f, 17 = p, 21 = h, 33 = n), "4" or "9" with a small
circle after it is one sign for n, and "VI" is one sign for s. The writer spells as he speaks (esere, letere, necesita:
single letters for double), so the key has no signs for doubled letters.

Key (`key.tsv`; letters with more than one sign): a = 4, D; i = P, f (circle with a stroke); o = t, X; e = 8, S;
u = e, 15; n = 4o, 33; r = M, H, 3; l = 9, Z, r; t = ⊙ (@), ꝗ (Q); b = 13, 7, ⊕ (&); c = V, w, y; s = VI (Y), ʒ (z),
*, ℞ (K), c; d = 6, 14, Ω (W); p = 17, +; g = m, n; f = F (a triangle with a long top stroke), 16. One sign each: h = 21, m = O,
q = Θ (T). Not identified: 2 (three times) and G (once).

A worked line, L19-L20 ("Di novo qui non he altro: le cose del Reame si vanno stringendo contra Franciosi"; clear words
in brackets):

    9 8 | V t V I 8 | 6 8 9 | M S 4 O 8 | [si vanno] | z @ H 4o m 8 4o 6 t | V t 4o @ M 4 | F M 4 33 V P t z P
    l e | c o s  e  | d e l | r e a m e |            | s t r n  g e n  d o | c o n  t r a | f r a n  c i o s i
    "le cose del reame [si vanno] str(i)ngendo contra franciosi"

The key gives "strngendo": the writer left out a sign for i (or the i is missing in the copy), so the reading prints
"str[i]ngendo" and the word is counted as a hole.

**How the key was found.** The page was transcribed sign by sign from the image, and the transcription was hashed
before any decoding was trusted. A simulated-annealing solver with word divisions and an Italian five-letter model
(built from two nineteenth-century printed editions of sixteenth-century Italian texts; `solver/`), given no cribs, returned P = i, 4 = a, 9 = l,
O = m, 8 = e, t = o, 4o = n, V = c and readable phrases at once ("cavalli leggieri", "novecento", "il signor",
"Novara"). The remaining values were fixed by hand from the cipher words and the sense of the letter's own clear
sentences (for example "mila" after the clear "quindici"). No other text was used.
The key and the reading were frozen (sha256) before any gloss of the record was transcribed or read (the other photographs had only been viewed for a survey). The same solver on two
shuffles of the same signs gave degenerate output (score -2231 and -2234 against -2056 for the real text).
The repository's validation (`docs/_validate.py`, input `validation.tsv` from `make_validation.py`: the 661 signs
of the words that are read) gives the reading -2.083 per letter against -4.84 for 200 random keys of the same shape
(best -3.73) and -2.881 for keys refitted to the shuffled signs (best -2.838): verdict pass.

## What was happening

Pisa had thrown off Florentine rule on 9 November 1494, when Charles VIII came through on his way to Naples, and kept its
freedom until 1509 (Guicciardini, *Storia d'Italia*, book I). In the summer of 1495 Charles was back in the north: the
League of Venice (the Pope, Venice, Milan, Spain and the Emperor) besieged his cousin the Duke of Orléans in Novara,
Ferrante II was retaking the Kingdom of Naples from the French, and Florence, still allied with France, was recovering
ground round Pisa and negotiating with the King to have the city back. That negotiation ended in the Treaty of Turin
(August 1495), under which Charles undertook to restore Pisa and its fortresses to Florence (Guicciardini, book II).

Borgundio Leoli, one of Pisa's envoys in Rome, writes on 16 August 1495 to a colleague ("Eximie doctor et frater
honorande"); the copy on f. 243 was made in the Pisan chancery and sent to the Anziani in case his own letter had not
reached them. The clear text says that news has come of the loss of the Ponte di Sacco and "la collina". The cipher says
that Leoli has sent a courier "by a safe road" and has "a harbour sheltered from the wind" ready for the Pisans "as long
as we are in need", to be kept from everyone and [discussed] with one Basilio; that the affairs of the Kingdom are
[tightening] against the French and Signor Fabrizio (probably Fabrizio Colonna) has come to terms; that the League's army at Novara is very
large; that the Florentines have "[opened] an agreement with" a party written by the code word OL, and pay a hundred and
[fifty] thousand, about Pisa; that "San Dionisi" says so openly; and that "we must keep our eyes open
and do [every]thing before we succumb". (Words in [square brackets] here rest on cipher words counted as holes.)

Who the persons are is inferred, not written in the cipher: "San Dionisi" is almost certainly Jean de Bilhères-
Lagraulas, Cardinal of Saint-Denis, Charles VIII's ambassador in Rome; "Ascanio" is Cardinal Ascanio Sforza; the
"cardinale di Siena" of the clear text is Francesco Todeschini Piccolomini; "il signor Fabritio" is Fabrizio Colonna,
who with Prospero Colonna left the French side in 1495. **"OL" is not read.** That the Florentines' agreement "with OL"
is the negotiation with Charles VIII is our inference from the date and the circumstances; the same code word stands,
also unread, in the letter of Leoli and Griffi on f. 80 (`targets/pisa1495`). "Basilio" is not identified.

## How it was read and counted

1. **Transcription.** Every sign was transcribed from deskewed line crops of the photograph (v1, hashed before any
   decoding was trusted), then corrected on the image where a higher zoom settled a doubt (v2). A second AI agent, which
   saw only the image and the positions of 40 random word groups, transcribed them blind: 38 agree. Its remark on one
   circle led to a blind sweep of all 53 circles after a 4, which corrected seven places where a full-size circle had
   been taken for the small one (v3; the key did not change). A third agent checked the shapes of the code signs.
2. **Key** (`key.tsv`), found as described above and frozen 25 Dec 2026 21:28 UTC.
3. **Decryption** (`decryption.txt`): the key applied to `transcription.txt` word by word, unedited (`count.py`).
4. **Reading** (`reading.md`): the decryption made into sentences. Every letter the key does not give is in [ ], and
   every word not read is [..] or a bracketed guess; `reading_words.tsv` holds each cipher word with its key output, its
   reading and a note. `count.py` reads a word only where the reading is the key's output with nothing in [ ].
5. **Count.** 129 of 195 words. The holes: 43 code signs; 23 letter-cipher words: words with a sign the key
   cannot give (sign 2, sign G) or a sign doubtful on the image, and words where the key gives a letter the sense does
   not want or leaves one out (male, in mano, spacciato, parlate, conferire,
   stringendo, milia, d'arme, soccorre, aperto, cinquanta, bugie, esclusa, ogni), or no word at all (aatoli, caca,
   domandava + ipo). Each is listed in `reading_words.tsv`.

**A value from context, not counted.** Before the code signs were looked at, a test was written and hashed: each code
sign's value was proposed from half its places by a character model scored on the surrounding words, and checked at the
held-back places against 28 candidate words. Only S' (an S with a hooked tail, nine places) passed, as e or et ("and").
That value comes from context, not from a key or a gloss, so it is a hole here; with it the count would be 138 of
195 words. Nearly passing: y° = che (one doubtful sign away). Not counted either: f° ("fo", once), which in the
1496 letter's second part (key A) is a code word glossed "pp" (papa) twice, and R̄, close to the barred signs glossed "Re"
once each in the two parts of the 1496 letter (keys B1 and A).

## Transcription doubts

- L07 first sign (<yy>) - read: a barred y (code sign); checked: image, decode, transcription; another agent saw it, doubtfully, as y with a circle; a code sign either way, a hole.
- L35 first sign - read: a barred b (<b->), probably a code sign; checked: image, decode, transcription; two agents that had not made the transcription both saw a barred b, not the 8 of the working file; a hole.
- sign 2 (L07, L15, L23, L29) - read: 2, value unknown; checked: image, decode, transcription; holes.
- sign G (L39) - read: a 9-like sign with a long tail curling left, unlike the 9 beside it; checked: image, decode, transcription; hole.
- T? (L29, first circle of "V P T? T e ...") - read: Θ, doubtful; checked: image, decode, transcription; the blind checker read a plain O; hole either way.
- f? (L15 "a Basilio") and W? (L34 "Idio") - read: as marked; checked: image, decode, transcription; the independent checker leans to φ and Ω but could not settle them; the words are holes. The f of L37 and the W of L15 were settled as clear.
- L14 "conferire", 6th sign - read: e (= u); checked: image, decode, transcription; partly lost under an abraded spot (blind checker); hole.
- S in "male" (L07) and "in mano" (L09) - read: S (= e); checked: image, decode, transcription; the sense wants m; left as written, holes.
- L39 "sucumbere", the two e - read: e e, settled as the ordinary e-sign on the image by the independent checker (marked e? in the working file); checked: image, decode, transcription.
- L22 "a Novara" - read: 4 9 o (the working file had 4 4? o); checked: image, decode, transcription; the doubtful sign is a 9 with a closed bowl; 4o and 9o both give n.
- L31 "se?" - read: clear text; checked: image, decode; the S has the cipher S's shape but the e is the clear hand's; if cipher, one more word and 2 more units, both holes.
- L23 "d'arme", the circle - read: ⊙ (= t, giving "darte"); checked: image (two independent checks), decode, transcription; no dot is clearly visible, so it may be a plain O (= m, giving "darme"); not settled; a hole.
- L07 first sign, L29 T?, L39 o? - read: as marked; checked: image (independent check), decode; not settled; holes.
- line 07/08 "cavalaro" - read: one word across the line end; checked: image, decode, transcription; the copyist wrote no hyphen.

## Remaining gaps

- The 43 code signs (12 kinds: S' 9, 7° 9, y° 6, ‡ 5, R̄ 3, 6° 3, α 2, OL 2, barred y, barred b, underlined iii, f°) - blocker: no-key-material; no gloss in R1924 explains them and no sibling letter in this key was found; Leoli's other letters of August-September 1495 in the Archivio di Stato di Pisa, a decipherment of one of them, or the Pisan key book would settle them.
- Sign 2 (three words) and sign G (one word) - blocker: too-short; four occurrences in all, too few to fix a value from this page; a sibling in the same key would settle them.
- Words with a sign doubtful on the image (spacciato, a Basilio, cinquanta, Idio, ogni) - blocker: illegible; DECODE's photograph is the only image; the original would settle them.
- Words where the key gives a letter the sense does not want or no word (male, in mano, parlate, conferire, stringendo, milia, d'arme, soccorre, aperto, bugie, esclusa, aatoli, caca, domandava ipo) - blocker: no-key-material; they are the writer's or the copyist's slips or second values of a sign that this page alone cannot prove; a second letter in the same key, or the writer's own copy, would show which.

## Escalation

- [x] siblings: all eleven photographs of DECODE R1924 opened; the glossed letters use three other keys (key A, which joins the tables first built as A2 and B2; B1; B3), worked in their own folders; none is this key, and none glosses its code signs (only "OL" recurs, unread).
- [x] clear-pages: the clear half of this copy frames the cipher; no decipherment is on or with the page.
- [x] known-keys: keys A, B1 and B3 compared sign by sign; two shared values (P = i, 6 = d), the rest different.
- [x] print: online searches (25 Dec 2026) for Leoli, the Anziani letters of 1494-96 and the Bollettino Storico Pisano found no edition; a 1940 Bollettino Storico Pisano article said to concern these letters was not found and **has not been checked** (upstream lead 11323 records the same).
- [x] key-rebuild: solver from the cipher alone, then values by hand from the cipher words and the clear sense; key frozen before any glossed page was opened.
- [x] retry: every hole retried with the frozen key; the code signs tested against 28 candidate words by a hashed plan (only S' passed, from context, not counted); a blind transcription sample and a blind sweep of the circles.

## Checks

- `python3 targets/leoli1495/count.py` (writes decryption.txt and counts.json; prints the count above).
- `python3 docs/_replay.py leoli1495 --check`; `python3 docs/_validate.py leoli1495` (after `python3 make_validation.py` in this folder).
- `solver/solve8.py` is the solver of the first run (`python3 solver/solve8.py transcription restarts iterations seed`);
  it needs the five-letter model that `solver/lm.py` builds from two printed texts not included here (Francesco
  Guicciardini, *Opere inedite*, vol. 9, and *Miscellanea di storia italiana*, vol. 2, 1863, both as Internet Archive
  plain text). Its output is not used for any count.
- Independent check (26 Dec 2026): an agent that built nothing reran the word and unit counts with its own parser and
  compared the reading word by word with the key; its findings (letters the earlier reading supplied without marking:
  aperto, stringendo, parlate, conferire, d'arme, bugie, milia) are applied here. Before that check the earlier count
  was 139 of 196 words, 148 with S'; the strict count here replaces it.

## Who

Andrew Beling (ajbeling) directed the work. AI agents transcribed the page, ran the solver, recovered the key, read and
translated the letter, and wrote this folder; other AI agents, which had not built them, made the blind transcription
checks and recounted the words. No person has checked the signs against the image. The files here are CC BY 4.0.
