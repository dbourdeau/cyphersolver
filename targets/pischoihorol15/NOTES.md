# Hamburg, Fragm. copt. Pischoi Horol. 15: a scribe's note partly in cipher, 1262

Status: read since 30 December 2026, by the short-text floor (8 of 9 cipher words; read in part on 27 Dec 2026). Most of the cipher was read by O. H. E. Burmester in 1975. Added here: the first three letters of the one word he left open and its join over the line end, ⲉⲥⲥⲣ[ⲑ]ⲓ, perhaps a name, and one correction. The name is not identified.

30 December 2026: state set to read by the short-text floor of README Conventions (at most two holes in a text of under 40 cipher words). The word that Burmester left open stays open.

Staats- und Universitätsbibliothek Hamburg, Fragm. copt. Pischoi Horol. 15, leaf A, from the monastery of Abba Pisoi (Pischoi) in Scetis: a book of hours, Coptic (Bohairic) and Arabic. One side has Ps 118 (119), 1-3; the other only this note.
Scan: <https://digitalisate.sub.uni-hamburg.de/recherche/detail?tx_dlf%5Bid%5D=50687> (PPN1697015581, image 2; Public Domain Mark 1.0).
Printed: O. H. E. KHS-Burmester, *Koptische Handschriften 1* (VOHD XXI,1), Wiesbaden 1975, p. 149; mentioned in the introduction as "a note in cryptogram". L. Störk, VOHD XXI,3 (1996), p. 30: the manuscript now has three leaves (A, B = Horol. 27, C = Horol. 5) and deserves notice for its date and scribe's name.

## Text (from the scan)

    ·ⲥⲙⲟⲩ ⲁⲙⲏⲛ ⲉⲥⲉϣⲱⲡⲓ ϥ̅ⲁ̅
    (year of the Martyrs) ϡⲟ̅ⲑ̅ ⲕⲟⲓⲁⲕ ⲕ̅ⲉ̅
    [ⲙ]ⲉⲧⲁⲛⲓⲁ ⲁⲣⲓⲫⲙⲉⲩⲓ ⲙⲡⲓⲥⲃⲟⲩⲓ
    ⲛϫⲱⲃ ⲛⲣⲉϥⲉⲣⲛⲟⲃⲓ  | cipher: ⲣⲁⲫⲁⲏⲗ
    cipher: ⲡϣⲏⲣⲓ ⲡⲛⲁⲧⲓⲕⲟⲛ ⲉⲥⲥⲣ
    cipher: [ⲑ]ⲓ ϩⲓⲛⲁ ⲛⲧⲉ ⲫϯ ⲛⲁⲓ ⲛⲁϥ
    ⲁⲙⲏⲛ ⲉⲥⲉϣⲱⲡⲓ

"... bless. Amen. So be it. 91. Year of the Martyrs 979, Koiak 25 (21 December 1262). Repentance. Remember the weak, sinful disciple Raphael, the spiritual son (of) Essr[th]i (?), that God may have mercy on him. Amen. So be it."

91: Burmester takes it as a slip for 99, the number of "Amen". In the cipher ⲑ is written ⲁ, so half-enciphered ϥⲑ would give ϥⲁ. That is a possibility only.

## The cipher

The usual one of the Coptic scribes (nine units, nine tens, nine hundreds, each row reversed), as in the other Coptic targets here. The middle letters ⲉ and ⲛ are written as three level and three upright strokes; ϣ, ϩ and ϯ stay as they are. `decode.py` applies the table to `signs.txt`: 40 signs, nine words.

## What is new against the print

- **The open word.** Burmester prints the signs ≡ⲱⲱⳉ at the end of line 5 and answers them with "--- ⲣ"; at the start of line 6 he prints ⲁϥ and answers ]ⲑⲓ. He assumed a loss at the left of each line. On the scan the loss is very small there: line 4 begins with its ⲛ, line 5 with its ⲕ, line 7 lacks only part of its ⲁ, and the text runs on in all of them. So the two pieces are one word: ⲉⲥⲥⲣ + damaged letter + ⲓ. One lost letter before the damaged one cannot be ruled out, since line 3 lacks its ⲙ.
- **The damaged letter.** What is left is a right-hand stroke with a blob on top and a tail along the line. Beside the scribe's own letters it fits ⲁ best (= ⲑ, as Burmester has it); ⲙ (= ⲝ) is possible. ⲗ (= ⲟ) is less likely; not ⲕ, ⲡ or ⲑ. A second reader (a separate model session, blind) got the same 40 signs and the same view of this letter.
- **ⲡⲛⲁⲧⲓⲕⲟⲛ.** The sign before the last strokes is ⲗ (= ⲟ), as the cipher needs; the print has ⲁ.

After "spiritual son" one expects the spiritual father's name. ⲉⲥⲥ- would suit an Arabic by-name with its article (es-S...), and the ending -ⲓ an Arabic adjective of origin. No such name was found; this is a guess.
A conjecture from the second reader: if the scribe forgot the cipher at the line break, the visible signs ⲁϥ are plain letters and the word is ⲉⲥⲥⲣⲁϥ, Arabic aṣ-Ṣarrāf, "the money-changer". The half-enciphered 91 for 99 would be a like slip. Against it: it needs a slip, one expects ⲉⲥⲥⲁⲣⲣⲁϥ, and ⲁ is the damaged letter. No parallel was looked up.

## Checks

- The table is the known one; the eight other words give correct Bohairic, and Burmester's reading of them is the same.
- The scribe's own letters were set beside the damaged one at the same scale (crops from the scan).
- No other cipher on the six images of the manuscript.

## Transcription doubts

- line 6, first letter - read: ⲁ; checked: image, decode (ⲑ gives no known word), independent transcription; damaged at the edge, ⲙ possible

## Remaining gaps

- the word ⲉⲥⲥⲣ[ⲑ]ⲓ: one letter damaged, name not identified - blocker: illegible

## Escalation

- [x] siblings: all six images of the three leaves looked at; no second note
- [x] clear-pages: none names the father
- [x] known-keys: the usual cipher of the Coptic scribes
- [x] print: Burmester 1975, Störk 1996; volumes 1 to 3 of the series searched for the scribe Raphael, only this manuscript
- [n/a] key-rebuild: not needed, the table is the known one and reads every other word
- [x] retry: ⲱ taken as a plain ⲱ in either place gives no better word

## Prior art

Burmester 1975 (above). Not in A. Delattre's survey as far as the parts seen here go; the survey was not checked entry by entry for Hamburg.
