# Ambrosiana A 118 inf., f. 154r: vowel-shifted heading over a plain Latin poem (catalogue #1347)

Status: attempted, not solved. The one enciphered word was not turned into a name.

Source: Biblioteca Ambrosiana, A 118 inf., unit 1, n. 6, f. 154r (guard-leaf insert). OPAC `ambro:catalog:25605`:
"Carme cifrato, inc. Carmina edita per mfnpflrfp. Altisono similis credit regnare tirampnus..." (bot check: the OPAC
record opens in the built-in browser, not curl). Images: IIIF manifest
`digitallibrary.unicatt.it/veneranda/data/public/manifests/0b/02/da/82/80/14/a1/a6/0b02da828014a1a6.json`, canvas 319
(`319_A118inf._c.154r`, 1513 x 2000 px at `full/max`). The route works with curl.

## What the leaf holds
- Top left: a framed Latin poem of 16 lines on a tyrant and his wars ("Altisono similis credit regnare tirannus"),
  under the heading `Carmina edita p mfnpflrfp`. The body is plain Latin with ordinary abbreviations, not enciphered
  (`poem.txt`). The catalogue's "carme cifrato" refers to the heading only.
- Below and to the right: Italian verse, the right-hand column headed "Petracca" (Petrarch's *Pace non trovo*,
  *Benedetto sia 'l giorno*) in a second hand. Not enciphered.

## The cipher
- `mfnpflrfp` (9 letters; `heading_cipher.txt`) has no a, i or u and only f, p, l where e, o, i would stand. A vowel
  shift is proposed, not established: each vowel written as the next letter, a>b, e>f, i>l (j and k skipped), o>p, u>x;
  i>k is the other proposed key, and both were tested in December (below).
- Undone, the word reads ?-e-n-o-e-i-?-e-o with the seventh glyph r or x (x = u). No Latin or Italian name or word
  results from either reading. The first glyph is a ligature (OPAC: "m") and minim letters (m, n, u, i) are
  ambiguous in this hand, so the transcription of the ciphertext itself is not secure.
- Also tried: the full-alphabet Caesar shift of one (gives "lemoekqeo", no word).

## Prior art
Annali della Facoltà di Lettere e Filosofia (Macerata) vols 22-23 (1989), p. 872 (Google Books snippet, found via a tbm=bks search of the incipit): "Carmina edita per [cipher] e altro gruppo di lettere criptografiche, non decifrate, e il testo che com: 'Altisono similis credit regnare tirampnus', ai quali segue il testo della ballata Da puoi che te pur piace darmi morte (nostro n. III)"; p. 887 prints the ballad. Article title and author not seen. Both cipher groups left undeciphered there. The second group is in the top-right corner of the leaf (three glyphs, faint, above the folio number 154); not read here. Google Books API quota was exhausted, Mirabile loads blank.

OPAC lists no decipherment. Web searches on the incipit and on lines of the poem found nothing (9 Nov 2026).

## Remaining gaps
- first and seventh glyph of the heading word, reading of the whole word - blocker: illegible; the 1513-px IIIF image is the only copy, the glyphs are minim-ambiguous
- identification of the poem and its author in other manuscripts - blocker: no-key-material; no edition or incipit database found, none searchable online

## Escalation
- [n/a] siblings: no sibling cipher leaves on this folio; the rest of the codex is plain
- [n/a] clear-pages: the poem itself is the clear text
- [x] known-keys: vowel shift read off the heading; full Caesar +1 tried and rejected
- [x] print: OPAC and web searches on the incipit and lines of the poem, nothing; two more searches on the incipit found nothing, all 25 Caesar shifts of the word give no word, and the Mirabile search page loaded as an empty shell (not searched); Walther not consulted
- [x] key-rebuild: the December check (PR #1786) tried both proposed keys (i>k, i>l) and three readings of the seventh glyph, 256 strings, no word match; the earlier pass had assumed the five-vowel key
- [n/a] retry: nothing to retry with a longer text

## Lead found at the end, not followed up
The same ballad ("Da poi che te pur piace darmi morte / Morte me day chel martiro e piu forte") is quoted in E. Franceschini, *Studi e note di filologia latina medievale* (1938), p. 74, in a passage on a codex of Seneca's tragedies with Trevet's arguments ("L'Ercole Furente manca dell'argomento ..."; Google Books snippet only). If A 118 inf. is related, the tyrant poem could be a verse argument to a Senecan tragedy (Hercules furens has a tyrant, Lycus). Unchecked; no source says so.

## Next step
Compare the heading against attributions of the poem in other witnesses (Poetae latini aevi / Walther, *Initia
carminum*, Mirabile) and against the glyph shapes of the codex's other headings.
- Second look at 9x: the glyph before the last two reads as `x` (the standard u cipher: a>b e>f i>k o>p u>x), not `r`, and `l` is then a plain l, since the standard key sends i to k. Heading glyphs: [ligature] f n p f l x f p. Decoded: ?-e-n-o-e-l-u-e-o. The stretch `n p f l` decodes to "noel", as in a Manoel/Manoello/Menoello-type name, which is a guess only: the second glyph is a clear f (e), not b (a), and the tail `u e o` does not fit "-ello/-ellum". Corpus names near it: Manuello, Manolesso, Emanuele.
- Other searches (the incipit, the ballad, "Carmina edita per" + Manoellum) found nothing. Moggio Moggi da Parma's carmina (Perseus) uses "altisonos", unconnected so far.
- Still unread.

## Checking the vowel shift against the manuscript (11 December 2026)

A medieval parallel shows why reversing every apparent vowel sign can lose an author's name. In St. Gallen, Cod. Sang. 626, p. 313a, the catalogued reading of a poet's signature is *Fkkbrt* for *Ekkart*. The shift changes *e* and *a*, while both *k*s still mean *k*. The Milan heading could work this way. Its key has yet to be established. [St. Gallen manuscript description, pp. 312–313a](https://www.e-codices.unifr.ch/de/description/csg/0626/)

Keep the catalogue's initial *m*. At each of the three *f* positions allow *e* or *f*, and at each *p* allow *o* or *p*. The table counts every letter string which reproduces the whole heading, including strings that make no lexical sense. The earlier readings give *r* and *x* for position seven. The *t* column tests sensitivity to a different reading of the short stroke after *l*.

| Proposed shift of *i* | Seventh glyph *r* | *x* | *t* |
|---|---:|---:|---:|
| *i* to *k* | 32 | 64 | 32 |
| *i* to *l* | 64 | 128 | 64 |

The first row is a subset of the second. Across the six trials there are 256 different strings. None occurs as a whole word in the project's Latin or Italian lexicon. Splitting once, allowing at least two letters on each side and checking both words in the same lexicon, also gives zero matches. The lexicons have limited coverage of proper names and inflected forms. A different initial ligature, word division or cipher system remains possible. Run `python3 heading_check.py` to repeat the check.

The surrounding poem now gives a clearer quotation to search in other witnesses. Line 11 reads *Quisquis confidit fallitur in sociis* (“Whoever trusts is deceived among companions”). The ending of *fallitur* has the same raised abbreviation as *conantur* four lines earlier. The sign before *fert* recurs in lines 6 and 16, giving *confert* in both. Line 16 closes with *depellere talem*. Two readers agreed on these words from the same photograph. The author's name remains open. [Biblioteca Ambrosiana, IIIF manifest, canvas 319](https://digitallibrary.unicatt.it/veneranda/data/public/manifests/0b/02/da/82/80/14/a1/a6/0b02da828014a1a6.json)

Two sources pin down what can be checked independently. MacGregor identifies A 118 inf. as a Senecan manuscript in his discussion of the Milan copies (p. 328 n. 4). This establishes the contents of the host codex. He gives no attribution for the flyleaf poem there. The IRHT inventory lists 15 pages and 12 prints for this shelfmark (box 70, no. 166d, inventory p. 62). It gives no folio numbers for the prints, so coverage of the cryptogram remains unknown. [MacGregor, “The MS Tradition of Seneca's Tragedies”](https://electronicsandbooks.com/edt/manual/Magazine/T/Transactions%20of%20the%20American%20Philological%20Society/1971/MacGregor-1971-The%20MS%20Tradition%20of%20Seneca%27s.pdf#page=2) · [IRHT inventory](https://www.irht.cnrs.fr/sites/default/files/image_site/pieces_jointes/2-dossiers-mss-latine-a-o21ag19.pdf#page=62)

A search of 247,612 verse entries in the POSTDATA copy of *Poeti d’Italia* found no line with *altisono similis*, *credit regnare*, *fallitur in sociis*, or *confert depellere talem*. The single word *altisono* occurs on eight lines and *vellera tincta* on three. The search uses complete words within one verse entry and folds common spelling variants. Mirabile's public full-text search for *Altisono similis* also returned no result in the displayed sections. An author outside these collections, a spelling variant or a different division into lines could escape these checks. [Poeti d’Italia corpus revision](https://github.com/linhd-postdata/poetiditalia/tree/cf44c1814a28d2d57b50c61f4802698b87ac8c68) · [Mirabile search](https://www.mirabileweb.it/search/results;fulltext=Altisono%20similis)
