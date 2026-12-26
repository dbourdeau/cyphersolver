# delahuerta1924no477: Adolfo de la Huerta to his envoy in Washington, radio message no. 477, 7 March 1924

Status: read in part (Andrew Beling, with AI agents, 26 Dec 2026). 64 of 100 cipher words come straight from the key. The sense is complete: of the other 36, 34 are mended and certain in context, *Warren* is probable and one small word is a guess. The wrong letters stand in the only copy we know. No person has checked the transcription.

[Reading](reading.md) · [English](translation.md) · [output of the key](decryption.txt) · [key](key.tsv) · [word by word](words.tsv)

> They tell me that President Coolidge declared that the revolution in Mexico had ended, echoing reports from Obregón. It is necessary to make people note the size of our movement. Although it is true that it has lost some important towns, that is because Obregón has striven to bring all his forces together again to take the large cities, leaving the revolution in control of the rest of the towns of the states. Press our reports hard, and if possible send some friend to Mr Warren(?), so that he may at least show himself impartial, and have him note my complete lack of ambition for the presidency.

(Without the marks; [translation.md](translation.md) has them.)

## The document

- FAPECFT, Archivo Plutarco Elías Calles, El Colegio de México, MX CM_CFCE_0020_1739, [PDF p. 24](https://repositorio.colmex.mx/downloads/0c483n915?locale=es#page=24), numbered 16 bis by hand ([record](https://repositorio.colmex.mx/concern/archival_documents/cf95jg201?locale=es)). The scan is linked, not copied.
- Heading in clear: "Frontera Marzo 7 Lic. J.M.Alvarez del Castillo,Wuasingthon Núm 477." Close: "Saludolo Afectte. A de la Huerta".
- 536 letters, typed mostly in tens, with *punto* and *stop* in clear. It is the last message on sheet 4 of a report signed by F. L. Pineda, head of the government radio station at Torreón, who took down the rebels' traffic for General Calles.
- Not in the catalogue. The maintainers named it as the next message to work on in issue #3492, whose five keys do not include this one.

## How the cipher works

One letter for one letter. The alphabet without *w* is cut into four blocks, and inside each block the cipher letter stands two places after the plain one:

| plain | a b c d e f | g h i j k l | m n o p q r | s t u v x y z |
|---|---|---|---|---|
| cipher | c d e f a b | i j k l g h | o p q r m n | u v x y z s t |

One word: `p x a u v n q` = n-u-e-s-t-r-o, *nuestro*.

The free search gave 19 letters. Cipher y = v follows from *revolución* (twice) and *movimiento*. Cipher l = j rests on the rule and on one mended word, *dejando*; in *Coolidge* and *hágale* the same letter stands where i and g are wanted. The rest are predicted by the rule and not confirmed, so [key.tsv](key.tsv) leaves cipher g, s, t, w and z open.

- **s and z.** Cipher s stands three times where *r* is wanted (*cierto*, *tomar*, *imparcial*), whose letter is n, and once for x (*México*). Cipher z stands twice for y (*informaciones y si*, *imparcial y hágale*) and once for z (*esforzado*). The rule predicts s = y and z = x. Taking z = y would add the two words *y*: 66 of 100. Taking s = r would add *tomar* and *imparcial*. We count neither, since the only evidence is the words they would complete.
- **w** (four times) stands three times where *t* is wanted (*cierto*, *muestre*, *absoluta*), whose letter is v, and once for *z* (*plazas*). It may be no cipher letter at all but a slip for v.
- **g and t** occur only in words that are wrong at that place.

## How it was found

From the ciphertext alone. The letter counts are those of a simple substitution (index of coincidence 0.067). A solver that swaps letters and scores four-letter groups of Spanish found the text. The block rule was seen afterwards. The solver knew nothing of it, and the 19 letters it settled all fall into it, so the rule supports the key independently.

**Could it be an accident?** ([control.py](control.py), from the repository's own word list.) The key scores -4.83 per four-letter group. On the real text the free search reaches -4.75, a little higher, because it can give the rare letters any value. On 40 shuffled copies it never gets above -5.79 (mean -5.96, sd 0.05). On the real text it returns the value of key.tsv for 512 of the 520 letters that have one. The repository's own test (`docs/_validate.py`) passes it.

## The mended words

Every mended word is in [words.tsv](words.tsv) beside what the key gives. Most have one wrong letter: *necesarao*, *obrevon*, *ciudadcs*, *cande* (mande), *presidpncia*. Two are wrong or lost in *declaró*, *México*, *esforzado* and *muestre*, among others. The heaviest:

- *Coolidge*: the key gives *aooljdge*, after *presidente*.
- *cierto*: *cie??o*, after a lost *e* of *es*.
- *informaciones* (second time): *iniormaciodeo*, three letters wrong; the first time only one is.
- *absoluta*: *absulu?u*. *notar*: *nmtcr*.
- *Warren*: *?crren*, two letters open of six. After *señor* and before *para que se muestre imparcial* the name fits; see below.
- *la*: *sc* stands there. *su* needs one letter changed and *la* two; we prefer *la* for the sense.

The operator's groups support the mending. The message goes in tens. Apart from the groups beside *punto*, *stop* and the close, five have another length, and all five fall where the reading has a letter too many or too few: 11 at *dicengme* and at *presidenete*, 9 at *Coolidge d.claró*, *bien .s* and *.odos*.

## What was happening

**The writer.** Adolfo de la Huerta, president for six months in 1920 and then finance minister, led the revolt that began in December 1923 against President Obregón and his chosen successor, Calles. After Veracruz was given up, the rebels' supreme command moved to Frontera, Tabasco (Plasencia de la Parra 1998, [p. 240](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/353_04_05_RebelionSureste.pdf#page=19)). He left Frontera on 10 March, three days after this message, and told Prieto Laurens on the way that he was going to Yucatán; he was in fact bound for Cuba, and went on to the United States ([p. 255](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/353_04_05_RebelionSureste.pdf#page=34)).

**The recipient.** Juan Manuel Álvarez del Castillo was high commissioner for foreign relations in the rebel cabinet ([p. 45](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/353_04_02_RebelionOriente.pdf#page=26)). On the same day, no. 472 passes on to Froylán Manjarrez what he had wired the day before ([manjarrez1924](../manjarrez1924/NOTES.md)).

**Why Washington mattered.** At the end of December 1923 Coolidge agreed to sell Obregón arms ([p. 247](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/353_04_05_RebelionSureste.pdf#page=26)). The decree of 7 January 1924 closed the arms trade to everyone in Mexico but him ([pp. 248-249](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/353_04_05_RebelionSureste.pdf#page=27)), after which it was nearly impossible for the rebels to buy any.

**What Coolidge had said.** On 29 February he told reporters that Obregón was "at present successful", that he did not know whether the revolt was entirely stamped out, and that he did not suppose it was ([Coolidge Foundation](https://coolidgefoundation.org/resources/press-conference-february-29-1924/)). We found no statement that it had ended. De la Huerta only repeats what he was told.

**Señor Warren.** We take him to be Charles B. Warren, appointed ambassador to Mexico on 29 February 1924, a week before; he presented his credentials on 31 March ([Office of the Historian](https://history.state.gov/departmenthistory/people/warren-charles-beecher)). This is our inference. The message gives no first name or office.

Book: Enrique Plasencia de la Parra, *Personajes y escenarios de la rebelión delahuertista, 1923-1924* (UNAM and Porrúa, 1998; [open edition, 2018](https://historicas.unam.mx/publicaciones/publicadigital/libros/353/rebelion_delahuertista.html)). It does not mention this message in the chapters opened (the east, the south-east, the epilogue).

## What was checked

A second AI agent copied the message from the image before it saw the first copy or the reading ([transcription_second.txt](transcription_second.txt)). 533 of 536 letters agreed. The three others were looked at again and changed to the second copy's letter. The same agent then tested the key and the words. The first copy was hashed before the solver ran, but the hash was not published.

## Transcription doubts

- uekaswqjcr, 2nd letter - read: e, typed over another letter; first copy had c; e gives the *c* of *cierto*; checked: image, decode, independent transcription.
- fahnauvqfa, 8th letter - read: q; faint, o or c possible; q gives *resto*; checked: image, decode, independent transcription.
- uxhxwxfaco, 9th letter - read: c; e possible; c gives *ambiciones*; checked: image, decode, independent transcription.
- c or e under a ruled line, 11 more places, and four single letters (q of *xueqpvkpia*, k of *fauekxfcfe*, q of *hcurqdhcek*, w of *uxhxwxfaco*) - read: as in `transcription.txt`; the other shapes are in the last column of `words.tsv` and in the second copy; checked: image, decode, independent transcription.

Ten of the 64 words hold such a letter. The second copy's first choice, written before any decoding, gives the word each time. Without these ten the count is 54 of 100.

`docs/_replay.py` prints 66 exact words, not 64. It does not count the extra letter in *dicengme* and *presidenete*; we count both words as mended.

## Remaining gaps

- **The 34 mended words and the guess *la*** - blocker: needs-physical-access; the wrong letters are typed plainly in the Torreón copy. The sender's draft, the Washington copy or another station's copy would settle them. None is known online.
- **The name Warren** - blocker: needs-physical-access; the same copies, or an answer from Álvarez del Castillo.
- **Cipher g, s, t, w and z** - blocker: no-key-material; they occur 16 times in all, always in a word that is wrong or stands alone. A second message in this key would fix them. The key files MX CM_CFCE_0020_1061 to 1067 hold keys of Calles's side (see [tamez1920](../tamez1920/NOTES.md)); we did not compare them.

## Escalation

- [x] siblings: every message on PDF pp. 22-24 looked at. No other is in this key. No. 407 is in [delahuerta1924no407](../delahuerta1924no407/NOTES.md); no. 466 (catalogue 11466) is unread.
- [x] clear-pages: no decipherment on pp. 22-24.
- [x] known-keys: the keys of gonzalez1924, hegewisch1924, manjarrez1924, pardio1924, ramirez1924 and delahuerta1924no244 are other substitutions.
- [x] print: Plasencia 1998 (three chapters) and web searches; no text of this message. Taracena 1960 and Monroy Durán 1924 were not seen.
- [x] key-rebuild: free search over all substitutions, then the block rule.
- [x] retry: second copy from the image; every difference settled on an enlargement.
