# A letter to “George,” Buenos Aires, 10 July 1839

The letter signed B. says the writer has moved from the consul’s house to that of a person named in cipher. The key and reading support **eight of ten cipher words** without resolving the two marked words. The complete main cipher consists of 35 surviving signs. Two independently made first transcriptions match in 34 positions. [Biblioteca Nacional manuscript 11.979, facsimile PDF p. 96](https://www.bn.gob.ar/micrositios/admin_assets/issues/files/04b260d42c65ec441d680a9928c96866.pdf#page=96) · [Reading](reading.txt) · [Translation](translation.md)

Status: **read** since 30 December 2026, by the short-text floor (8 of 10 cipher words). The two marked words stay open.

30 December 2026: state set to read by the short-text floor of README Conventions (at most two holes in a text of under 40 cipher words).

## Sources and prior readings

- Biblioteca Nacional, Papeles de Frías, document 11.979, date and revised document number as shown on the letter and the plate caption. The facsimile appeared in *Revista de la Biblioteca Nacional*, vol. V, no. 20 (1941). The adjacent witnesses are 11.977, 2 July (PDF p. 94), and 11.978, probably 18 July (PDF p. 97). [10 July](https://www.bn.gob.ar/micrositios/admin_assets/issues/files/04b260d42c65ec441d680a9928c96866.pdf#page=96) · [2 July](https://www.bn.gob.ar/micrositios/admin_assets/issues/files/04b260d42c65ec441d680a9928c96866.pdf#page=94) · [July companion](https://www.bn.gob.ar/micrositios/admin_assets/issues/files/04b260d42c65ec441d680a9928c96866.pdf#page=97)
- Gregorio F. Rodríguez, *Contribución histórica y documental*, vol. II (Buenos Aires, 1921), printed p. 454 (PDF p. 447), gives the cypher for the correspondence and its personal signs. At printed p. 488 (PDF p. 481), he attributes the letters signed B. to Avelino G. Balcarce with near-certainty. The name table uses a question mark. “George” is Félix Frías according to that table. Rodríguez and his editorial team state that they deciphered the principal passages of the B. letters apart from some unknown signs. Their 2 July decipherment is on p. 508 (PDF p. 501), and another family letter dated 23 July is printed with a facsimile and deciphered text (PDF p. 445). [Rodríguez’s edition](https://commons.wikimedia.org/wiki/File:Contribucion_Hist%C3%B3rica_y_Documental_-_Gregorio_F._Rodriguez_(tomo_2).pdf)
- The 1921 selection jumps from 2 July to 23 and 26 July. We located the 10 July ciphertext in the 1941 facsimile and found no running plaintext for it in the consulted 1921 selection or on the 1941 plate. Prior archival readings and publication outside the works checked remain open. This application uses the already published key for the correspondence.
- Andrew Beling with AI agents located and replayed the digitized witness, transcribed the cipher twice, and compared the 2 July word. The initial and separate cold image sessions used Sol high. The cold transcript was hashed locally before its reader opened the key and the first reading. No person has checked the signs. The Biblioteca Nacional supplied the facsimile publication and Rodríguez supplied the printed key and historical readings.

## System and replay

The 10 July alphabet combines letter substitution with lookalike printed values. The wider key includes personal signs. The 1941 issue’s p. 59 reproduces a separate alphabet with related name signs. The present replay uses the distinctive alphabet printed by Rodríguez on p. 454. [1941 alternate key](https://www.bn.gob.ar/micrositios/admin_assets/issues/files/04b260d42c65ec441d680a9928c96866.pdf#page=59)

The clear words *He dejado de estar* anchor the sentence. The cipher continues across a line break before the final name. Slashes in the [transcription](ciphertext.txt) record the word division used for the replay. The [mechanical output](decryption.txt) follows the cold glyphs and uses s and b as display defaults for the printed s/z and b/v pairs. The [marked reading](reading.txt) gives `[?casa]` and `[?Viturino]` while preserving *i*, *estoi* and *consul*. The machine's *nasa* and *biturino* therefore remain visible. The two marked words are the two holes out of ten. Clear words and the separately discussed postscript are outside this count.

Run `python3 replay.py` from the target folder. It checks both first-pass transcripts against the deposited stream, reproduces the key output and the 2 July word `mierda`, and checks the strict word count. The 2 July word is comparison evidence for the same family and is outside the 10 July count. [Printed variants](key.tsv) · [First-pass alignment](first-passes.tsv) · [2 July comparison](comparison/11977.md)

## Transcription doubts

- Sign 3 (11.979, main cipher line 1) - read: original reader V/c, cold reader descending fork/n. Checked: image, decode, two transcriptions. The short exit is compatible with c. Context supports *casa*, which is still marked.
- Initial of the name (11.979, main cipher line 2) - read: barred oval, b/v. Checked: image, decode, two transcriptions, printed alphabet. The 1921 name list gives *Victurino* for Diego Arana. The letter's seven following signs give *iturino*. The diplomatic spelling stays *[b/v]iturino*.
- S-like values of the plain H signs (11.979, line 1 positions 5, 13 and 18) - read: s in *casa*, *consul* and *estoi*. Checked: image, decode and key. The table prints a similar shape for z. The ordinary s values follow spelling in these words.
- Dark mark before the cipher (11.979, line 1) - read: cancelled. Checked: image on both passes and decode boundary. Its value is undetermined and it falls outside the surviving stream.
- E-shaped postscript mark (11.979, after “á”) - read: possibly Enrique Lafuente. Checked: image, decode from the printed name table and comparison. Rodríguez’s p. 508 expands a differently flourished 2 July abbreviation before *escondido* as Lafuente. The July 10 shape also permits an initial. This observation follows the two main-cipher readings. The postscript mark stays uncounted.

## Remaining gaps

- The fork in the second cipher word (c/n) and b/v in the final name - blocker: illegible; they leave two of ten word positions open for a conservative count. Seen again on 15 Dec 2026 on the image embedded in the 1941 PDF (1437 x 2113): the stem under the fork is shorter than the tails of the n signs and longer than a plain V has, so it stays marked.
- The E-shaped postscript mark - blocker: workable; it could be an initial or a personal sign, and its expansion remains tentative.
- The exact publication history of the 10 July reading and the writer behind B. - blocker: workable; Rodríguez qualifies his attribution.

## Escalation

- [x] siblings. Compared 2 July against the known decipherment and noted the short 18 July passage and the 22 July interlinear witness in the same family. [22 July, 11.981, facsimile PDF p. 100](https://www.bn.gob.ar/micrositios/admin_assets/issues/files/04b260d42c65ec441d680a9928c96866.pdf#page=100)
- [x] clear-pages. Read the adjacent clear words and reviewed the postscript. The consulted facsimile contains no running decipherment.
- [x] known-keys. Read the 1921 alphabet for the correspondence and distinguished it from the alternative alphabet printed on 1941 PDF p. 59.
- [x] print. Checked the 1921 key, attribution, 2 July decipherment and July sequence, and the 1941 facsimile.
- [n/a] key-rebuild. The published correspondence alphabet supplies the mappings. The primary variant is a glyph disagreement.
- [x] retry. Replayed both first readings and isolated the disputed shape and printed value alternatives.
