# wohlgemuth1803: Captain Wohlgemuth's cipher line in a correspondence register, 5 pluviôse an XI (catalogue 7273)

Status: in progress (maintainer review of issue #1744, 10 Dec 2026). Youngwoo Yoon's partial reading (with OpenAI
ChatGPT), filed here from the issue: 5 of 8 cipher words read (62%). The printed source and the key's provenance are
checked; the later issues of the periodical (a printed answer?) and the original register are not, so the target stays
open (Remaining gaps).

Catalogue 7273 (claimed for Youngwoo Yoon, issue #1744). The only witness is a print: *Chercheurs et curieux* no. 36,
March 1954, "Cryptogrammes à déchiffrer", question 1, p. 97 (sent by Gabriel Liber), from the register of
correspondence of "citoyen Wohlgemuth, capitaine à la 67e demi-brigade de ligne", where the line "interrupts the clear
text" under the date 5 pluviôse an XI. Scan of the page: https://scienceblogs.de/klausis-krypto-kolumne/files/2017/01/Wohlgemuth-Cryptogram.jpg
(Klaus Schmeh, Cipherbrain, 10 Jan 2017; opened and read here on 10 Dec 2026). The register itself is not located.

## The text (`transcription.txt`)

`32 725131 71932 62 3459 de 61 648429 ts 48 St. (signe illisible), 156.`

Checked on the scan, 10 Dec 2026: the print reads exactly so. Question 2 on the same page (the 1834 letter to Scaevole
Saint-Just) is a different text; Norbert's comment of 10 Jan 2017 on Cipherbrain separates them and repeats this line.

## Key (`key.tsv`) and where it comes from

1 a, 2 e, 3 i, 4 o, 5 u, 6 l, 7 m, 8 n, 9 r: the five vowels in order, then l, m, n, and r; the other letters are
written in clear (de, ts, St.). Thomas Ernst found the same nine assignments on a French postcard of 1904 (comments of
1 and 10 Sept 2026 on Klaus Schmeh's "Who can solve this encrypted postcard from 1904?", klausschmeh.net, read here on
10 Dec 2026: "a = 1, e = 2, i = 3, o = 4, u = 5, then she added the three sequential consonants l = 6, m = 7, n = 8, and
randomly closed with r = 9"). That card is a century later and has no known link with this register.

Within the text, `71932 62 3459 de 61` = MARIE LE IOUR de LA fixes eight of the nine figures; 8 = n is then the only
value left, and the same values give 32 = IE (je) and 156 = AUL after St., without being chosen for them.

**Outcome method: read after matching with key from external sources** (Ernst's 1904 postcard alphabet, found here to
fit), as the contributor says. The key is not fitted to this line in the sense of being built on it: its nine values
are a fixed published pattern. The contributor also ranked all 362,880 assignments of the same nine letters with
n-gram counts from six Gutenberg texts (rank 1 with 4- and 5-grams). Our rerun with this repository's models
(10 Dec 2026, `lang`, per-character score of the decrypt with spaces, norm `early`): rank 111 of 362,880 with
`fr-modern` (order 5) and rank 28 with `fr-grand-siecle`; the best-scoring assignments are not French ("ne meiana marne
le noir de la louoer", "ia laueie leria ma iour de me monoar"). So the rank test depends on the corpus and is not the
evidence; the evidence is the five words that read, the external alphabet and the date below.

## Reading (`decryption.txt`, `reading.md`, `translation_en.md`)

Decryption: `IE MEUAIA MARIE LE IOUR de LA LONOER ts ON St. (signe illisible), AUL.`
Reading: *Je [?MEUAIA] marie le jour de la [?LONOER ts ON] St. [P]aul.* "I [?am going to] marry on the day of the
[?Conversion] of St [P]aul."

The date of the entry, 5 pluviôse an XI, is 25 January 1803 (an XI began on 23 September 1802; four months of 30
days), the feast of the Conversion of St Paul, which agrees with St. … AUL and with the six letters of LONOER ts ON
that *conversion* shares. That is a check on the context, not proof that a wedding took place.

Count (cipher words only, strict): 8 cipher words (je, MEUAIA, marie, le, jour, la, the word written 648429 ts 48,
the word written (sign) 156); read 5: je, marie, le, jour, la. **5 of 8, 62%.** By printed cipher groups, 5 of 10
(the nine figure groups and the illegible sign). Holes: MEUAIA (*me vais*? needs the last 1 to be s); LONOER ts ON
(*conversion*? three letters differ); [P]aul (AUL is given; the P is the sign the 1954 editor could not read).

## Review, 10 Dec 2026 (Claude for the maintainers)

- Print checked on the scan: as transcribed.
- Key provenance checked: Ernst's comments say what the contributor reports.
- Decryption recomputed: as in the issue.
- Rank test rerun with this repository's models: the key is not first (above); the contributor's own corpus is not
  rebuilt here.
- Date conversion checked by hand (above).
- Prior art: Cipherbrain post of 10 Jan 2017 and its four comments, read: no decipherment of this line (Norbert calls
  it "eine harte Nuss"). Catalogue vetting of 8 Dec 2026: none in DECODE, Cryptiana, Lasry. The later issues of
  *Chercheurs et curieux* (1954), where an answer to question 1 may have been printed, are not checked by anyone.
- Doubt: MEUAIA and LONOER ts ON do not read as printed. Whether the writer, the 1954 transcriber or the printer erred
  (a handwritten c, v or s taken for 6, 4, 5 or 1, as the contributor's proposals need) can only be seen on the register.

## Transcription doubts

- the whole line (p. 97 of the print) - read: as printed; checked: image (the scan of the print), decode, transcription (Norbert, Cipherbrain 2017; the contributor); the three agree
- sign after St. - read: unread ("signe illisible" in the print); checked: image (print only), decode; a P written in clear would give St. Paul, not counted
- 725131 and 648429 ts 48 - read: as printed; checked: image (print only), decode; possible misreadings of a manuscript (c, v, s as figures), which the print cannot settle

## Remaining gaps

- MEUAIA (725131) - blocker: workable; does not read as printed; the register, or an answer printed in a later issue of Chercheurs et curieux, would settle it
- LONOER ts ON (648429 ts 48), proposed *conversion* - blocker: workable; three letters differ from the proposal; same sources
- the illegible sign before 156 (P?) - blocker: illegible; unread by the 1954 editor, and the register is not located
- later issues of Chercheurs et curieux, 1954 (answers to question 1) - blocker: workable; not searched
- the register of Captain Wohlgemuth, 67e demi-brigade de ligne (an XI) - blocker: workable; holder not identified (Service historique de la Défense?), not searched

## Escalation

- [ ] print: later 1954 issues of Chercheurs et curieux for an answer to question 1; not searched
- [n/a] siblings: one line; no other cipher of this register is printed
- [n/a] clear-pages: the clear text of the register around the line is not printed
- [x] known-keys: Ernst's 1904 vowel-and-LMNR alphabet fits; no other key tried
- [x] key-rebuild: all nine figures have values; the open words are not key gaps
- [ ] retry: the open words against the register, once found
