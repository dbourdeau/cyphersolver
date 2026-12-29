# bnfvowels: nine BnF Latin manuscripts with words in the common medieval vowel cipher

Status: finished (427 of 432 coded words read; write-up `docs/bnfvowels.html`)

Nine manuscripts of the Bibliothèque nationale de France in which a search of machine-read text (CoMMA, 32,763 manuscripts, `research/comma_pilot_2026-12-28/`) found words in one and the same cipher, and in which
the words were then read on the BnF's own images (28 Dec 2026). One key, so one folder. Other finds of the sweep are not here: those known as cipher in print (Latin 8318, Français 571, Valenciennes 59, Berlin Phill. 1689, Oxford St John's 17),
those seen only in machine text, and those in other systems (`latin3719`, `latin6943`).

**The cipher.** Each vowel is written as the letter after it: a e i o u = b f k p x. All other letters stand for themselves. b f k p x can also stand for themselves, and the cipher does not mark it (158 times in 2,521 letters; `words.tsv`, column self).
Bischoff 1954 (MIÖG 62), p. 4, no. 11a.

## The nine

| Manuscript | Date (BnF notice) | Where | Coded words | What |
|---|---|---|---|---|
| Latin 7299A | 12th c. | ff. 56v-62v, 83v-84r (views 116-128, 170-171) | 293, 291 read | names of planets and signs and many plain words in a treatise on casting horoscopes |
| Latin 7497 | 9th c. | ff. 117v-120v (views 120-123), margins | 91, 88 read | headings beside Priscian's book on prepositions |
| Latin 13090 | none given for this leaf | f. 43v (view 48) | 23 | four verses on when Advent begins, under an Easter table |
| Latin 13360 | 9th c. (the note may be later) | f. 93r (view 193) | 5 | ownership note of Corbie, under the same in clear |
| Latin 5294 | 12th c. as recorded in the database | last leaf, verso (view 186) | 5 | ownership note of Saint-Symphorien, Metz, under the same in clear |
| Latin 17868 | 10th-11th c. | f. 17r (view 39) | 4 | title of a section of an astrological text |
| Latin 12711 | last quarter 11th c. | numbered page 154 (view 162) | 4 | poultry on the monks' feast days, in a copy of a charter |
| Latin 17848 | 1440-1460 | view 37, left page | 4 | a recipe for making trouble between two people |
| Latin 14167 | 11th c. | f. 19v (view 22) | 3 | address of a letter of Fulbert of Chartres |

Texts: `<ms>_cipher.txt`, `<ms>_decrypt.txt`, `<ms>_reading.txt`, `<ms>_translation.txt`, all from `words.tsv` and `key.tsv` (`decode.py`). 432 words, 2,521 letters; 5 words not read; in 7 words one letter is clearly written wrongly (arietis five times, uille, fuere), in 2 more perhaps (unmk, dfcñbrks), and 2 keep one letter in clear (Vndfckmx̃, mfrcxrkj).

- **Latin 7299A.** A later reader wrote many of the words in clear above the lines (seen on ff. 56v-62r, 83v), so the cipher was understood in the Middle Ages. f. 57v, line 20 is a whole coded sentence: *Skcxt bxtfm prf scrkpsk. Prkmb prb dpmknkcf npctks ckllfnkxs
  rfdit*, "As I wrote before, at the first hour of Sunday night Cillenius (Mercury) returns". Five times the scribe wrote *brkstks* for *brkftks* (arietis), s for f, which look alike with a long s: perhaps the cipher was copied by someone who did not
  read it. The text is edited in D. Juste, *Les Alchandreana primitifs* (2007), not seen here; his catalogue of 2015, pp. 85-87 (read on Persée, 29 Dec 2026), gives the text in clear and does not mention the cipher.
- **Latin 13090.** *Adventum Domini non est celebrare Decembris / post ternas nonas vel quinas ante kalendas. / Andree festo vicinior ordine quovis / Adventum Domini prima colit feria.* A rule for Advent Sunday: not after 3 December, nor before 27 November;
  the Sunday nearest St Andrew (30 November). The verses are known in plain Latin elsewhere (web search); no source found mentions this ciphered copy.
- **Latin 12711.** The charter (of Charles the Bald for Saint-Germain-des-Prés, by the sweep's note) lets the monks have, for three days at Christmas and three at Easter, meals *de volatilibus cum pulpastis*, supplied by the abbot. Only the words for the poultry and the
  *pulpastis* are in cipher; a later hand wrote them in clear above. What *pulpastis* means was not established. That the words were hidden because monks were not supposed to eat poultry is a guess. **The coded words are in print:** *Recueil des actes de Charles II le Chauve*, II (Tessier), p. 310, note g: "de upltklkbus cum pxlpastks I, de uplbtklkbus cum pxlpastks JK L" (search extract); I lacks the b, as Latin 12711 does. The volume names 12711, but that I is this manuscript was not seen.
- **Latin 17848.** *Item si quis vellet ponere* [scandalum inter duas personas], *accipe de ista herba in uno die Iovis de nocte et pone supra hostium per quod transibunt ille due persone. Et collige die xii lune si vis operari pro medicina.* If one wants to set two people at odds,
  one takes the herb on a Thursday, at night, and puts it over the door they will pass through. Only the harmful purpose is in cipher. **Already solved:** Marco Ponzi printed the recipe from this manuscript (f. 35v in his count) with the coded words and their solution, "A transcription and translation of the so-called 'Alchemical herbal'", Medium, 15 Dec 2023
  (https://medium.com/viridisgreen/a-transcription-and-translation-of-the-so-called-alchemical-herbal-dcb741200488). The herbal survives in several copies; Latin 17844, a sibling, was not checked for the same words.
- **Latin 14167.** *Frī* (Fratri) [Theodericho Fulbertus sacerdos], before the letter "Quod te pridem ordinare noluimus". The edition of 1585 prints the names in clear. **The cipher is in print:** W. Levison, *England and the Continent in the Eighth Century* (1946), prints
  "Fri thfpdfrkcp-fxlbfrtxs-sbcfrdps" with its solution (f. 111v of a manuscript whose shelfmark the extract does not show), and F. Behrends, *The Letters and Poems of Fulbert of Chartres* (1976), prints the cryptogram from several manuscripts and notes that the solution is written above it (in Latin 14167 nothing is written above). Both seen as search extracts.
- **Latin 7497.** Note 6 is not read, and notes 7, 25 and 28 are incomplete; line beginnings are cut off by the binder. F. Cinato, *Priscien glosé* (2015), cites the manuscript (p. 544); not seen. The date of the hand of the headings was not checked.
- **Latin 13360, 5294.** The same words stand in clear just above. **For Latin 5294 the cipher is in print:** *Archiv der Gesellschaft für ältere deutsche Geschichtkunde* 7 (1839, ed. G. H. Pertz), notice of the manuscript, prints "Likbfr sck skmphprkbnk mfttfnsks cfnpbkk, d. h. Liber sancti simphoriani mettensis cenobii" (full text read; OCR).
- **Latin 17868.** The same title stands in clear in Latin 7299A, f. 81v. **The cipher is in print:** L. Thorndike, *History of Magic and Experimental Science* I (1923), p. 715, quotes the title and deciphers it as "Incipiunt proportiones competentes in astrorum industria" (full text read).

## Earlier knowledge

The BnF's online notices of all nine were read (28 Dec 2026), and where a notice has separate pages for its parts, that was checked too: only Latin 13090 lists parts, by title. None mentions cipher. The scanned bibliography cards linked from the notices were not opened, nor were the editions
and studies named above. 
A full-text search of archive.org for the coded words themselves (29 Dec 2026, prompted by a second Claude session) showed three of the nine deciphered in print: 5294 (1839), 17868 (1923) and Fulbert's address in 14167 (1946, 1976). All were found after the reading. For the words scbndblxm (17848),
pxlpbstks (12711), scrkpsk (7299A), tfrmknbntxr (13090), lkbfr sbnctk and cprbfkf (13360) the search gave nothing; for several other words, and for all of 7497, the service returned errors. A miss proves little.
The charter of 12711 is printed in clear (R. Poupardin, *Recueil des chartes de l'abbaye de Saint-Germain-des-Prés*; *Recueil des actes de Charles II le Chauve*); no mention of the ciphered copy was found.
So for none of the nine is it claimed that the cipher was unnoticed; for four of them (7299A, 12711, 13360, 5294) the clear words are on the page itself.

**Wider search of 29 Dec 2026** (at the user's request, to settle whether any is a first reading). Google Books and HathiTrust full text for the coded words; web searches on each shelfmark; specialist books.
Known before: 5294, 17868, 14167 (above), 17848 (Ponzi 2023), 12711 (Tessier's edition). Controls: "lkbfr sbnctk" (Berlin, Rose 1893) and uplbtklkbus were found by both services; mksfbxrk (Latin 8318), spurklknfmp and thfpdfrkchp were not found by Google Books, though known, so a miss proves little.
- 7299A: no coded word found. Juste's 2007 edition, searched by word on HathiTrust: 7299A and voyelles occur; cryptographique(s), cryptographie, cryptogrammes, crypté(s), codé(s), "consonne suivante" do not; chiffré or chiffrés does, page not seen. The words are glossed in clear by a medieval reader.
- 13360: no coded word found. Ganz, *Corbie in the Carolingian Renaissance* (1990) names the manuscript; none of cryptographic, cryptography, cryptogram, cipher, cypher, code occurs in it. The same words stand in clear on the page.
- 7497: no coded word found. An article of 2022 on glosses to Priscian (10.1080/17597536.2022.2055960) describes the manuscript without mentioning cipher. Cinato 2015 (pp. 544-545, 569) could not be seen: the one book that must be checked before any claim.
- 13090: no coded word found; no study of the leaf found. The verses are known in clear.
Not usable: archive.org search (errors), Academia.edu (bot check), the Rome Latin Grammarians page (error); Google stopped the search with a bot check after about 25 queries.
So no first reading is claimed for any of the nine.

## How the words were read

A program tried the vowel rule and ten other simple rules on every line of the database, against wrong keys as a control; AI agents read the strangest lines. The words were then read letter by letter on the BnF images. No second, independent transcription was made of these nine.

## Transcription doubts

- brkstks, arkstks (Latin 7299A, five times) - read: s; checked: image, decode; *arietis* needs f; the gloss above has arietis; a scribe's slip.
- unmk (Latin 7299A f. 58r line 1) - read: unmk; checked: image, decode; glossed *imi*; unsure.
- xkllk (Latin 7299A f. 59r line 1) - read: xkllk; checked: image, decode; glossed *uille*; last letter k for f.
- prkmbtbre nfq. (Latin 7299A f. 59r lines 2-3) - read: not settled; checked: image, decode; the gloss *primat breneque* gives no sense.
- (septi)mo (Latin 7299A f. 59r line 2) - read: not settled; checked: image, decode; glossed vii.
- plrfs (Latin 7497 f. 117v) - read: plrfs; checked: image, decode; it looks like prfs; *plures*.
- sxfrf (Latin 7497 f. 119r) - read: sxfrf; checked: image, decode; long s for f; *fuere*.
- cfntxxm lfgks kt?f (Latin 7497 f. 118v) - read: not settled; checked: image, decode; the line start is trimmed and the words give no sense.
- upl.tklkbus (Latin 12711) - read: a point for the missing b; checked: image, decode; the clear word above is *volatilibus*.
- bmfn (Latin 13360) - read: bmfn; checked: image, decode; the last letter runs out into a flourish.

## Remaining gaps

- Latin 7497, note 6 (three words) - blocker: illegible; the line start is cut off.
- Latin 7299A f. 59r lines 2-3, two words - blocker: illegible; crowded, and the gloss makes no sense.

## Escalation

- [x] siblings: the machine text of the nine manuscripts was searched with the same key.
- [x] clear-pages: glosses and clear copies on the same pages used as a check.
- [x] known-keys: the common vowel cipher fits.
- [x] print: the nine BnF notices, web searches, and full-text searches of archive.org, Google Books and HathiTrust for the coded words.
- [n/a] key-rebuild: the key is complete.
- [x] retry: doubtful words read again on enlarged images.
