# schlesien1530 — unsigned cipher report to Duke Ulrich of Württemberg, 3 May [1530]: a journey through Silesia

Status: read in part (every gap blocked by the image: high-contrast microfilm, no other image online)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

- **Holder:** Hessisches Staatsarchiv Marburg (HStAM), Best. 3 (Politisches Archiv Landgraf Philipp) Nr. 3054,
  "Herzog Ulrich von Württemberg", 1518-1531. The report is ff. 45r-46r (images 0058 right, 0059 left and right), its
  address is f. 46v (image 0060 left). Images: `https://digitalisate-he.arcinsys.de/hstam/3/3054/hstam_3_nr_3054_00NN.jpg`
  (Arcinsys Hessen; a black-and-white microfilm, film no. 5436). Images are not committed.
- **Catalogue:** part of catalogue 1625 (vetted 3 Nov 2026, "Nr. 1491 ... and Nr. 3054", then "not online"). The
  hessen lane of the hunt of 24 Dec 2026 found Nr. 3054 online, saw all 79 images, found this letter, recovered the
  key and read parts of f. 45v-46r (`cypher-hunt500b/research/hunt_2026-12-24/hessen/held.json`, read only).
  This folder re-checks that reading on the images, transcribes the letter in full and writes it up (24 Dec 2026).
- **Not in DECODE** (known.py, 24 Dec 2026); no record on Tomokiyo's Cryptiana.

## The document

- f. 45r-46r: one letter in one hand, Kurrent German, with whole words in cipher mixed into the clear text, many
  struck words and insertions. No signature. Ends "Datum am dritten des maien" (in cipher: `gk 9tnrrci 9c7 kgnci`).
- f. 46v, the address (clear): "Dem durchleuchtigen hochgebornen fursten und herrn herrn Ulrichen herzogen zu
  Wirtemberg und Teck, grafen zu Mumpelgart, meinem gnedigen fursten und herrn, zu s.f.g. handen" (read from image
  0060 on 24 Dec 2026; the words "meinem gnedigen fursten und herrn" are read with some doubt). So the report went to
  **Duke Ulrich of Württemberg**, then in exile, whom it calls e.g. (euer gnaden) and "mein her".
- f. 47r (image 0060 right): Ulrich to Philipp of Hesse ("freuntlicher lieber gevatter"), signed "Ulrich Hertzog zu
  Wirtemberg", dated "dornerstag nach cantate im XXX jar" = Thursday 19 May 1530 (a later pencil note "1530 Mai 19"
  agrees). He sends Philipp "abermals ettlich brieff ... so mir heut dato überantwurt sind" and closes "e.l. woll die
  hierin verschlossne [?] selb verdolmetzschen" (Your Lordship will please decipher the enclosed yourself). That this
  covering letter carried our report is likely (it follows it in the file and the file's calendar has "Übersendung eines
  chiffrierten Schreibens" in May-June 1530), not proven. It also has two or three cipher words ("9c7 W" = "des [W]",
  the same W sign as f. 45v L23; the others not made out) and is not counted here.
- The year: the letter gives only "am dritten des maien". 1530 rests on the covering letter of 19 May 1530 and on the
  letter's place in the file (between material of April and May-June 1530 in the Arcinsys calendar); the lane gave 1530
  "by its place". Not proven by the letter itself.
- **Writer: not named.** One of Ulrich's agents, who travelled east and came back through Silesia, where the roads,
  bridges and fords were guarded and Duke Friedrich [II] of Liegnitz got him through "unter [..] gesind" (the word
  before gesind is a hole, perhaps "sein"); "+ freund" wanted to go on through Pomerania; the writer spoke with "dem canzler zu leon", and hopes to be back "in drei wochen". He asks for
  instructions "in der ziffer" and a sealed credential. Heyd (below) says Ulrich used Ritter Dr. [Johann von]
  Fuchsstein, "Ulrichs Rath", as his negotiator with King John Zápolya of Hungary in these years, and the calendar of Nr. 3054 has
  Fuchsstein's men captured at Kraków in July [1530]. Fuchsstein as the writer fits, but nothing in the letter names
  him: **unproven, not claimed**. "+ freund" (a name sign with "freund") who has "befelch" to make a treaty in which
  neither side accepts peace without the other and to give money for the war may be King John; also unproven.
- "twiel" (f. 46r L32) is read as Hohentwiel, Ulrich's fortress, by its usual short name; "leon" is not identified
  (Lyon, León, or a Polish or Hungarian place; open). "von nassau halb ... im bund" may be the Nassau affair (the Katzenelnbogen
  succession), which Heyd vol. 2 names among Philipp's difficulties in these years ("wegen des Nassauischen Handels"; the OCR, not the page image, was read);
  context only, the date of Heyd's passage was not checked.

## The cipher

A simple substitution of single letters, written as Latin letters and three figures, with the words kept apart and set
into clear German. The key is reciprocal for most pairs: a=g, b=f, c=e, h=o, i=n, k=m, r=t (each both ways), and q=u/v,
x=p, 7=s, 8=l, 9=d; w, y and z stand for themselves (key.tsv). e.g. is written `ca` (= "eg"). Persons and some names
have their own signs with no letter value: a cross (+), a P-like sign, a triangle (A), a 3-like sign, W, C, a diamond,
a star, a heavy hook before "von nassau", and a barred sign at f. 46r L13. None of them is identified.

In this hand cipher 9, q and g are close; r and z; h and g; 8, l and 3; b and f; c and e. The word decides; where it
does not, the word is a hole.

## How it was transcribed

- Images 0057-0059 come from the hessen lane's downloads (scratch copies, re-cut here); image 0060 was fetched once on
  24 Dec 2026 (one request, no bot check).
- f. 45v and 46r were cut into strips and per-line crops at 2-4x and transcribed by eye, cipher words letter by letter
  (Claude, 24 Dec 2026). **Not blind**: the lane's key and its partial reading were known, so a doubtful letter was
  read toward the word the key would give. Clear words not made out are `[?]` and are not counted.
- f. 46r lines 22-26 (between "das land pomern wollen" and "die [?] von den ich oben schreib") were not transcribed: the
  clear text there is too faint to follow and no cipher word in them was made out. f. 46r L30 likewise.

## The struck gloss on f. 45r

f. 45r carries the start of the report: cipher words in the same key (legible fragments: `9g7 ca 7neo` = "das e.g.
sich"; "<+> <A> befelch" in clear), with a decipherment written between the lines and then struck through, heavily.
On this microfilm neither the gloss nor the cipher under it can be followed for more than a word or two. The lane noted
the gloss ("f. 45r has a decipherment between the lines, struck through; f. 45v and 46r have none") and says it rebuilt
the key from the ciphertext. Whether the gloss helped cannot be shown, so the method is counted as **key recovered based
on adjacent plaintext** (the more assisted category). Ulrich's request that Philipp decipher the enclosure himself
(f. 47r) suggests the gloss is the Hessian side's working, but that is not shown either.

## Measures

- 191 cipher words on f. 45v and 46r (with the margins), 13 of them holes: **178 of 191 cipher words read (93.2%)**
  (text.txt, decode.py, reading.md; `[..]` = a hole, one word each).
- Replay (docs/_replay.py): every difference between the key's output and the reading is marked; see replay.tsv.
- Control (control.py, control_out.txt): 163 of the 183 cipher words with every letter made out decode to a German word with the key;
  2000 keys with the values shuffled: mean 12.0, max 47.
- The clear words are not counted; many are `[?]` (68 on the two pages), which is why the translation has holes beyond
  the cipher's.

## Prior art

- **Jakob Wille, Philipp der Großmüthige von Hessen und die Restitution Ulrichs von Wirtemberg 1526-1535 (Tübingen, 1882)**: full OCR of the BSB copy
  (bsb11610706) searched: no Liegnitz, Lignitz or Schlesien; the letter is not printed.
- **Ludwig Friedrich Heyd, Ulrich, Herzog zu Württemberg (Tübingen, 1841-44)**, all three volumes on archive.org (OCR;
  vol. 2, Tübingen 1841, is bub_gb_sG8IAAAAQAAJ): no Liegnitz or Silesia
  except one unrelated line in vol. 3; vol. 2 names Fuchsstein as Ulrich's negotiator with King John (note 18 of the
  chapter on 1529-30, citing "St. A." and Sattler II, 219). The letter is not printed or summarised.
- Sattler, Geschichte des Herzogthums Würtenberg unter der Regierung der Herzogen: **not checked** (cited by Heyd).
- Arcinsys / Archivportal-D calendar of Nr. 3054 (https://www.archivportal-d.de/item/7JB5S6I2I4FEINYTS272OLKAOYOGLNAA,
  read 24 Dec 2026): Sept 1519, Ulrich, driven out by the Swabian League, asks Philipp for help under their alliance;
  May-June 1530, "Übersendung eines chiffrierten Schreibens" (with Fuchsstein's complaints); July, Fuchsstein's men
  captured at Kraków; an undated cipher letter of Eck's. It does not describe this report by content.
- DECODE: none. Tomokiyo: nothing. So no reading of the cipher is known in print.

## Image terms

HLA Verwaltungskostenordnung (landesarchiv.hessen.de, Kosten und Gebühren), Nr. 445: use and reuse of reproductions
published on the internet for non-commercial purposes is free of charge. The Arcinsys page carries a general copyright
notice. The site already shows Nr. 1450 crops (eck1532) credited "Hessisches Staatsarchiv Marburg, Best. 3 Nr. 1450
..., via Arcinsys Hessen"; crops here are credited the same way, image by image.

## Transcription doubts
- `an` (f. 46r L1, "und war es an herzog friderich ... gewesen") - read: an, as the Early New High German preposition ane/an "without"; checked: image (no "nit" anywhere in L1-L2, 25 Dec 2026, after B. Dudout's review of PR #3822), decode; the sense "had it been without Duke Friedrich" rests on that reading of "an"; an editor could instead read a lost negation

- `gcb3` (f. 45v L15, after "keyser") - read: hole; checked: image, decode; last letter 3-like, the word gives "aef?", perhaps the start of "abge-" over the line end; unresolved.
- `acwo98gaci` (f. 45v L16) - read: hole ("geschlagen"?); checked: image, decode; the letters give "gewhdlagen", second and fourth letters doubtful; unresolved.
- `ig8`, `kgoct` (f. 45v L24) - read: holes; checked: image, decode; give "nal", "maher": no word; letters doubtful on the film; unresolved.
- `zyyzeal` (f. 45v L29, after "einen zug <A>") - read: hole; checked: image, decode; strokes not made out; unresolved.
- `etc9ciz` (f. 45v L31) - read: credenz; checked: image, decode; the second-last letter could be c; the sense (besigelt credenz) holds.
- `neo` (f. 45v L33, last word) - read: ich; checked: image, decode; partly lost at the line end.
- `9c7 kgnci` (f. 46r L34) - read: des maien; checked: image, decode; clear.
- `7cn3`, `g3`, `fct` (f. 46r L5-L7) - read: holes; checked: image, decode; last letters lost in the gutter or blotted.
- `oy7gacng3` (f. 46r L10) - read: hole; checked: image, decode; "hysageia?": no word; unresolved.
- `g3` (f. 46r L12, line end) - read: hole ("a?", perhaps the start of a word over the line); checked: image, decode.
- `gacc3`, `wqt3` (f. 46r L18) - read: holes; checked: image, decode; "agee?", "wur?" (perhaps "wurd"); unresolved.
- `actnct` (f. 46r L29) - read: hole; checked: image, decode; "gerier": no word; unresolved.
- `ogtr` (f. 46r L1) - read: hart; checked: image, decode; the second letter could be c ("hert"): both are the word.
- `tcneo7` (f. 46r L17) - read: reichs; checked: image, decode; first letter r/t look-alike; "des reichs" fixes it.
- `xhkcti` (f. 46r L21) - read: pomern; checked: image, decode.

## Remaining gaps

- f. 45r (image 0058 right), the first page of the report, about 20 lines of cipher and clear text under a struck interlinear decipherment - blocker: illegible; the cipher and the gloss are overwritten by the strikes, and the high-contrast microfilm is the only image online
- 13 cipher words on f. 45v and 46r (listed under Transcription doubts: gcb3, acwo98gaci, ig8, kgoct, zyyzeal, 7cn3, g3, fct, oy7gacng3, g3, gacc3, wqt3, actnct) - blocker: illegible; letters lost in the gutter, blotted or not made out on the microfilm; a better image could move them
- the name signs (+, P, A, 3, W, C, diamond, star, hook, barred sign), 28 occurrences - blocker: no-key-material; no key for them is known and the letter does not resolve them
- f. 46r lines 22-26 and L30, clear text with no cipher word made out - blocker: illegible; too faint on the film

## Escalation

- [x] siblings: all 79 images of Nr. 3054 seen by the lane; image 0060 opened here: f. 46v is this letter's address (to Ulrich), f. 47r Ulrich's covering letter of 19 May 1530 with two or three cipher words in what looks like the same key (des [W]); Nr. 1491 (the Hessian key file of catalogue 1625) is not online
- [x] clear-pages: the f. 45r gloss is the only decipherment; illegible (above)
- [x] known-keys: the eck1532 key sheet (Nr. 1450) is a different system (homophonic signs); this key is a plain reciprocal letter table
- [x] print: Wille 1882 and Heyd 1841-44 searched in full text; Sattler not checked; DECODE, Tomokiyo: nothing
- [x] key-rebuild: the key covers every cipher letter made out; 3- and l-like strokes in text.txt are letters not made out, not unknown signs
- [n/a] retry: every hole was tried again on 2-4x crops on 24 Dec 2026; the holes are image-limited

## Files

- `text.txt` transcription; `key.tsv` key; `decode.py` (writes `decryption.txt`); `reading.md`; `translation.md`;
  `replay.py` (adapter for docs/_replay.py); `control.py` / `control_out.txt`; `mk_validation.py` -> `validation.tsv`.
