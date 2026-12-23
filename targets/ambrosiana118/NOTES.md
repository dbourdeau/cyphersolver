# Ambrosiana A 118 inf., f. 154r: vowel-shifted heading over a plain Latin poem (catalogue #1347)

Status: read in part. The heading word was deciphered on 12-13 Dec 2026 (issue #2088, Luca Müller, GitHub Luca43): `mfnpflrfp` = `perleonem`, the vowel shift undone and the word read right to left. One word, with no outside check; the second cipher group is unread. Outcome: key recovered from ciphertext-only. History of the failed attempts below.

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

## The heading read backwards: perleonem (12-13 Dec 2026; issue #2088, Luca Müller)

Contributor: Luca Müller (GitHub `Luca43`; name as he gave it in the thread), working with Claude (he names the model Fable 5.2). He added one step to the vowel-shift hypothesis above: the word is written right to left.

```
as written      m f n p f l r f p
vowels undone   m e n o e l r e p     (4th sign p = o, 9th sign p = p; a>b e>f i>k o>p u>x)
right to left   p e r l e o n e m
```

- `perleonem` = per + Perleonem, the accusative of Perleo. The clear `p` with the stroke through its descender just before the word is `per`; the heading would read `Carmina edita per Perleonem`, "poems composed by Perleone". The odd first glyph (a looped M-like ligature running below the line, unexplained so far) is the final -m. Check: `"perleonem"[::-1].translate(str.maketrans("aeiou","bfkpx")) == "mfnpflrfp"` holds.
- His `reverse_check.py` (kept in the issue, run from the repository root with `lang/lexicons`), rerun here on 13 Dec 2026: the same 256 preimages as `heading_check.py`; forwards no Latin or Italian hit (as in December); reversed, Latin gives `per` + `leonem` and `peu` + `leonem` (the second if the seventh glyph is x), Italian nothing.
- Control run here (not in his script): 1,000 random 9-letter headings of the same shape (5 positions f or p, the rest consonants), same reversed test with the Latin lexicon: 7 hit (0.7%); forwards 4 (0.4%); Italian reversed 44 (4.4%). A crude control (random consonants, not Latin letter frequencies). The lexical hit alone is weak (leonem is a common word and the reversal is one more degree of freedom); what carries the reading is the grammar (per + accusative) and the explanation of the first glyph.
- Crop `docs/ambrosiana118_head.jpg` looked at on 13 Dec 2026: stroked p before the word, looped M-like first glyph, seventh glyph r or x as before. The seventh glyph is r on the notes of 12 Dec and x in the notes of 9 Dec; x gives `peu`, not a name.
- Perleonem is a name that exists: Pietro Perleone of Rimini (Petrus Perleonus, d. 1463) and Giuliano Perleoni, called Rustico Romano, whose canzoniere *Perleone* was printed at Naples in 1492 (the contributor, from a Bodleian entry; not checked here). No witness of the poem naming either was found. The alternative division *per Leonem* gives the same nine letters; the name is the simpler reading.
- Nothing outside the leaf confirms it. Next step: a witness of the poem (Mirabile, Walther, Initia carminum) that names Perleone or Rustico as author would be the outside check.

## Remaining gaps
- second, faint cipher group in the top right corner of the leaf (three glyphs, above the folio number 154) - blocker: illegible; described as faint on 9 Nov 2026 and never read, not re-examined on 13 Dec 2026; only the 1513-px IIIF image

## Escalation
- [n/a] siblings: no sibling cipher leaves on this folio; the rest of the codex is plain
- [n/a] clear-pages: the poem itself is the clear text
- [x] known-keys: vowel shift read off the heading; full Caesar +1 tried and rejected
- [x] print: OPAC and web searches on the incipit and lines of the poem, nothing; two more searches on the incipit found nothing, all 25 Caesar shifts of the word give no word, and the Mirabile search page loaded as an empty shell (not searched); Walther not consulted
- [x] key-rebuild: the December check (PR #1786) tried both proposed keys (i>k, i>l) and three readings of the seventh glyph, 256 strings, no word match; the earlier pass had assumed the five-vowel key; 12 Dec 2026 (issue #2088): the same strings read right to left give per + leonem
- [n/a] retry: the second cipher group is three faint glyphs, too short to test an extended key; it was not re-examined on 13 Dec 2026 (listed in the gaps); the poem is plain Latin

## Transcription doubts

- first glyph (heading) - read: final -m of perleonem (looped M-like ligature); checked: image (crop docs/ambrosiana118_head.jpg, 13 Dec 2026), decode; the OPAC also reads m; c+n and o+n were the earlier guesses, no independent transcription
- seventh glyph (heading) - read: r; checked: image, decode (x gives peu leonem, t nothing); the contributor and the notes of 12 Dec prefer r; no independent transcription


## Lead found at the end, not followed up
The same ballad ("Da poi che te pur piace darmi morte / Morte me day chel martiro e piu forte") is quoted in E. Franceschini, *Studi e note di filologia latina medievale* (1938), p. 74, in a passage on a codex of Seneca's tragedies with Trevet's arguments ("L'Ercole Furente manca dell'argomento ..."; Google Books snippet only). If A 118 inf. is related, the tyrant poem could be a verse argument to a Senecan tragedy (Hercules furens has a tyrant, Lycus). Unchecked; no source says so.

## Next step
Compare the heading against attributions of the poem in other witnesses (Poetae latini aevi / Walther, *Initia
carminum*, Mirabile) and against the glyph shapes of the codex's other headings.
- Second look at 9x: the glyph before the last two reads as `x` (the standard u cipher: a>b e>f i>k o>p u>x), not `r`, and `l` is then a plain l, since the standard key sends i to k. Heading glyphs: [ligature] f n p f l x f p. Decoded: ?-e-n-o-e-l-u-e-o. The stretch `n p f l` decodes to "noel", as in a Manoel/Manoello/Menoello-type name, which is a guess only: the second glyph is a clear f (e), not b (a), and the tail `u e o` does not fit "-ello/-ellum". Corpus names near it: Manuello, Manolesso, Emanuele.
- Other searches (the incipit, the ballad, "Carmina edita per" + Manoellum) found nothing. Moggio Moggi da Parma's carmina (Perseus) uses "altisonos", unconnected so far.
- Still unread (until 12 Dec 2026: see the section below).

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

## 12 December 2026 · Letter forms and a test without the initial

The seventh sign after *per* has a short left stem bending to the
right at the foot and a small shoulder. Compare the *r* in *Carmina*
on the very same line and in *formidine* on line 3. The final *x*
of *felix* on line 2 has a descending diagonal that is hard to see
in the disputed sign. The *t* in *credit* on line 1 extends farther
right at its head. I favor the catalogue's *r*, provisionally. The
loop and descending tail of the first sign remain unexplained.

The *p* immediately before the cryptogram has a stroke across the
bottom of the stem for *per*. Neither apparent *p* inside the group
shows this. A third form occurs on line 13. A short stroke above
*p* precedes the letters *lia*, giving *ad p[re]lia* (“to battle”).
Compare [Thompson on the overbar for pre](https://upload.wikimedia.org/wikipedia/commons/8/82/Handbook_of_Greek_and_Latin_palaeography_%28IA_apl0171.0001.001.umich.edu%29.pdf#page=126)
and [Isidore, Etymologiae XVIII.1.10](https://www.thelatinlibrary.com/isidore/18.shtml)
for the spelling *prelia*. Lines 8 and 12 also begin alike. Both
have *Et* and a *pos* group ending in a descending q-shaped form
with a wavy stroke above it. The expansion *postquam* in line 8
also fits line 12. These changes concern the plain verse alone.

To compare the letter forms, run the following in this folder using
Pillow and [canvas 319](https://digitallibrary.unicatt.it/veneranda/data/public/manifests/0b/02/da/82/80/14/a1/a6/0b02da828014a1a6.json)
at 1513 × 2000. The second command needs only standard Python.

~~~sh
python letter_samples.py /path/to/folio.jpg /tmp/letter-samples.png
python suffix_check.py
~~~

For the dictionary test, discard the first glyph completely. Allow
any prefix, including none, before the remaining eight symbols. Try
*r*, *x* and *t* at position seven and both earlier shift keys. Allow
one more substitution, insertion or deletion anywhere in the suffix.
Even this relaxed test finds no single word among the 37,769 Latin
or 89,239 Italian entries. The control hides the first sign of the
nine-letter *imperator* and replaces the fifth by *z*. Both keys
recover *imperator* as the only Latin match and one of seven Italian
matches. This checks the search mechanics. Neither word list can
exclude an unlisted personal name or a phrase.

## Independent verification (22 Dec 2026, Jakub Frąckiewicz)

AI-assisted blind verification (`Gemini Helium High`, orchestrated by `Gemini Neon`; no human palaeographer check). Before checking out or reading any file in `targets/ambrosiana118/`, the heading of `f. 154r` was transcribed blindly from lossless IIIF TIFF crops of canvas 319 (`Veneranda Biblioteca Ambrosiana`, `A 118 inf., unit 1, n. 6, f. 154r`, `1513 × 2000 px`), saved with Unix LF endings to `verification_kubafracek/blind_transcription_f154r.txt` (LF SHA-256 `1a4011243ef12f277519a5cda3f5cf395dd8720b809f448747d4c9bcf6750fe2`), and frozen before comparison. Blind-order caveat: the SHA-256 digest is first published alongside the result in this PR, so the blind order rests on our own record.

- Blind reading: `Carmiā edita p̲ a?ɔ?fnpflt?fp.` (cipher token alone: `a?ɔ?fnpflt?fp.`).
- Comparison (`verification_kubafracek/compare_blind_kubafracek.py`): **7/9** exact match across repo positions (`7/7`, 100%, on all unambiguous blind slots: `f, n, p, f, l, f, p`); final punctus `.` kept blindly and omitted in `heading_cipher.txt`. The only two differences are the exact two positions flagged `?` blindly and already listed under *Transcription doubts*:
  - Position 1 (`m` in repo/OPAC; blind `a?ɔ?`): genuinely ambiguous from the ink alone. Its closed left-pointed bowl differs from this scribe's three-minim `m` (*Carmina*, *formidine*, *male*, *armari*, *fames*), while its sweeping right descending hook closely matches both the `con-` mark (`ɔ`, L11/L16) and the descending tail of this scribe's **final `-m` in *talem* (L16)** and *regem* (L6) — an unremarked parallel supporting a looped final `-m` reading without fully removing the palaeographic doubt.
  - Position 7 (`r` in repo; blind `t?`, alternatives `r/c/x`): side-by-side 6×/8× comparison against *credit* (L1) and *formidine* (L3) favours `r` (identical left-protruding headbar/serif and curved foot; *credit*'s `t` stem rises above its crossbar and *felix*'s `x` has a full lower-left diagonal), though `t` and `x` remain minority possibilities at this resolution.
- Cipher replay: `perleonem[::-1].translate(str.maketrans("aeiou","bfkpx")) == "mfnpflrfp"` (and likewise for `i>l`) holds; all 6 distinct cipher letters are covered by `key.tsv`. Full details in `verification_kubafracek/report.md`.
- Note on the top-right corner group above folio number `154`: it appears dark and crisp rather than faint on canvas 319 (`x=1060..1480, y=50..260`), but was not analysed here; the existing gap entry and all prior text/scores/readings remain unchanged.
