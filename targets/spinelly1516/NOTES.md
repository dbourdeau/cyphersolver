# Thomas Spinelly to Henry VIII, Brussels, 1 February 1517 (BL Cotton MS Galba B V ff. 40-41; DECODE R8416)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue no. 100 (DECODE refill, rule-scored class C). Worked 21 Sept 2026.

Outcome: **read.** The one cipher passage in the letter is deciphered in full; it had not been printed.

## The record

DECODE R8416 ("Thommas Spynelly to unknown recipient", 1516, London, Non-decrypted, 4 pp.) is Spinelly's autograph
despatch to Henry VIII ("Please it your hyghnes to understand"), dated at the foot "Written at ~~Methlyn~~ Bruxells
the fyrst day of february M.D.XVJ", signed "your most humble and ... seruant Thommas Spynelly". The year is old style:
the letter reports the Emperor Maximilian at Lier and Mechelen with the young King Charles, the French embassy at
Vilvoorde and the cession of Verona to Lautrec (January 1517), so the date is 1 February 1517 new style. The place is
Brussels, not London; the recipient is the King. Old foliation 33-34 shows on the leaves.

Image order on DECODE: P1 = f. 40r, P3 = f. 40v, P4 = f. 41r, P2 = f. 41v (end of the letter, subscription).

The letter is in clear English except five lines on f. 40v (P3), after "and of this opinion is the". Nothing is
written between the lines; there is no contemporary decipherment.

## Prior art

Letters and Papers Henry VIII vol. II no. 2862 (Brewer 1864; British History Online, Feb 1517 1-10) calendars the
letter under "Galba, B. v. 33" and summarises the cipher sentence: "about the 15th of this month the Emperor will go
to Cambray". The calendar gives no text of the passage, does not name the Audiencier's companion (Marliano) and does
not mention the King's entry into Brussels. So the gist was known; the passage itself was not printed. Checked 21
Sept 2026, after the decipherment had been made.

## The cipher

A simple substitution with invented signs, most of them Greek or Latin letters used for other values, plus a few word
signs. Word division is kept. `transcription.txt` has the signs; `plaintext.txt` the reading.

| plain | sign | plain | sign | plain | sign |
|---|---|---|---|---|---|
| a | φ | i/y | e | r | c |
| b | τ | k | λ | s | ʃ |
| c | 4 | l | v (triangle), σ? | t | k |
| d | ʒ | m | y | u | δ (w = δδ) |
| e | o | n | b | | |
| h | ρ | o | 7 | p | q |

Word signs: ϑ = of; ꝁ (k with stroke) = this; w̄ = that; ✱ (star with superscript) = the Emperor; ʒ at the end of line
2 after "the" = probably the King (Charles); δ̄ = ll (shall).

## Reading

> and of this opinion is the Audensier and misser Loys de Merlien. The which Audensier saythe that the [King] in the
> laterende of this wicke shall make his entree in to this town, and [the Emperor] about the xv day of the present
> monethe so to Cambray.

The Audiencier (named only by office, here and in clear throughout the letter) is the audiencier of Charles's
chancery, probably Philippe Haneton (C). "Misser Loys de Merlien" is Luigi Marliano, Charles's physician and councillor, later bishop of Tuy.

Grades: the alphabet is certain (about 40 letter tokens with every value used at least twice, all words English).
Doubtful: σ as a second l in "Loys" (C); the word sign after "the" at the end of line 2 read as the King (C, the
subject of "make his entree"; the Emperor has his own sign later in the sentence. The clear postscript on f. 41v
says "his magestye"'s entry was put off to await German princes, which may mean the Emperor); ✱ = the Emperor (H, from L&P's summary); "xv day" for xbʒφe (H, L&P "15th"; b here as the numeral v).

## Steps

1. Downloaded the four images with the DECODE cookie (targets/bordeaux/decode/cookie.txt); images git-ignored.
2. Read the pages: clear English despatch, cipher only on f. 40v.
3. Crib: the 9-sign word repeated twice with equal signs at positions 4 and 8 = "audensier" (spelled so in clear
   on the same page); φbʒ = "and"; kρo = "the"; k7 = "to"; then "present monethe", "Cambray", "entree", "this town".
4. Prior art checked afterwards: L&P II 2862, gist only.

Removed from the catalogue 21 Sept 2026.

## Second letter in the same alphabet: Spinelly to Wolsey, 14 December 1516 (Cotton Galba B VI ff. 101-102)

Added 31 Dec 2026 (catalogue 12932, from Brice Dudout's sweep of the volume). **Not a first reading: the text is in
print.** Letters and Papers II no. 2672 (Galba B VI 83, Brussels, 14 Dec 1516) quotes the whole sentence in clear,
although it describes the letter as "Hol., one passage in cipher, undeciphered". The note can only mean that no
decipherment stands on the leaf: ff. 101r, 101v and 102v were looked at and carry no other cipher.

The seven lines at the head of f. 102r (view 219 of the British Library manifest vdc_100176987055.0x000001) were
transcribed from the full-size image and the alphabet of R8416 was applied to them mechanically: 196 of 206 letters have a
value in that table, and the other 10 are the three letters it lacks (g, f, x). The result gives English words throughout,
apart from the word signs. The calendar text had been on screen earlier the same day, so this was not a blind test, but no
sign value was changed to fit it. The comparison confirms every word and gives the names behind the word signs.

> Toison d'Or shewed me in gret consaill that he was sent by the [Lord Berghes] unto the [Lady Margaret] with a certain
> messagge, and how the next morning in the king's chambre he was kallid and declared to him [what] he hade at do with
> suche besinesse, affermyng to me that all things been immediately knowen by the [Lord Chievres] and [the Chancellor].

The calendar modernises the spelling and prints "with certain message". This is an independent check of the 1517 key: the
values it gave on 21 Sept 2026 hold on a text of the same writer seven weeks earlier. It does not settle the open word
signs of R8416 (the King, the Emperor), which do not occur here.

Correction: when the lead was vetted earlier on 31 Dec 2026 the calendar's word "undeciphered" was taken at its face, and
the entry said the passage was unread. That was wrong; the entry is out of the catalogue.

## Transcription doubts

- `{ꝁ}` (14 Dec 1516, line 6, before "knnowen") - read: a cancelled k; checked: image, decode; two long strokes cross it, and the next word begins with the cipher sign for k, so the writer had begun "knowen" in clear. In R8416 ꝁ is the word sign "this", which gives no sense here.
- `q`-like loop (14 Dec 1516, lines 1 and 4, three times) - read: he; checked: image, decode, calendar; the same shape is p in R8416 ("present"), p gives no sense here.
- `ß` (14 Dec 1516, line 1) - read: opening mark of the paragraph; checked: image, decode, calendar; the sentence is complete without it, and the calendar prints nothing for it.
- σ (R8416, line 1) - read: l; checked: image, decode; gives "loys", but l is elsewhere the triangle sign, so it stays doubtful.
- ʒ standing alone (R8416, end of line 2) - read: the King; checked: image, decode; as a letter it is d, which gives no sense. It stays doubtful.

## Remaining gaps

- R8416, the single sign ʒ after "the" (the King?) - blocker: open-codes; occurs once, and the letter of 14 December 1516 does not use it
- R8416, σ in "loys" - blocker: open-codes; occurs once
- R8416, "xv" day, b for the numeral v - blocker: open-codes; supported only by the calendar's "15th"

## Escalation

- [x] siblings: Spinelly to Wolsey, 14 Dec 1516 (Galba B VI f. 102r) deciphered 31 Dec 2026, same alphabet; it has none of the three open signs. The other Spinelly letters in Galba B V (DECODE R8409-R8427, marked decrypted there) were not opened for them
- [x] clear-pages: the clear parts of both letters were read; neither carries a decipherment
- [n/a] known-keys: the alphabet is already known
- [x] print: Letters and Papers II nos. 2862 and 2672
- [x] key-rebuild: g, f, x and six word signs added from the letter of 14 Dec 1516
- [x] retry: the open signs of R8416 were compared again on 31 Dec 2026; no change
