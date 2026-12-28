# Saqqara, graffito no. 331: a monk's name in three ciphers

Status: finished (27 Dec 2026): the second alphabet is recovered from the first version of the same text, 19 letters. The text itself was read before: Thompson 1912, and all three versions by Delattre 2023.

Graffito on the plaster of the east wall of room 1764, monastery of Apa Jeremias, Saqqara. H. Thompson, "The Coptic Inscriptions", in J. E. Quibell, *Excavations at Saqqara (1908-9, 1909-10): The Monastery of Apa Jeremias* (Cairo 1912),
p. 104 no. 331, photograph on pl. VII ([Internet Archive](https://archive.org/details/cu31924028671273), page images n119 and n182). Not dated on the wall. The present whereabouts of the plaster were not looked for.

## What the editor says

"This inscription is written three times, in different forms of cryptogram. The first however is mainly in latin letters and is quite transparent." He prints the text from it:

    ⲉⲅⲱ ⲭⲁⲏⲗ ⲉⲗⲁⲭⲓⲥⲧⲟⲥ ⲙⲟⲛⲁⲭⲟⲛ ⲧⲟⲛ
    ⲩ̅ⲥ̅ ⲁⲃⲃⲁ ⲁⲛⲧⲱⲛⲓ ⲉⲡⲓⲥⲕⲟⲡⲟⲩ ⲙⲉⲙⲫⲉⲟⲥ

"I Chael, the humble, the monk, son of Antony the Bishop of Memphis." The language is Greek, "though illiterate". Of the other two versions: "The second set of symbols is unknown to me elsewhere. The third set is the common system, already exemplified in nos. 105, 141."
He gives no table for the second set. He also notes that in the first version χ is written with Latin h in Χαηλ and ἐλάχιστος, but with q in μοναχόν. (That h is struck through twice; the plain h of the first version is λ.)

## The second alphabet

The second version runs sign for sign with the first (`signs.txt`, `key.tsv`):

- the first version has 54 letters; in the second 50 signs stand, two of them damaged (the τ before the hole, the π after it); the hole has room for the other four (ωνι ε);
- a bar stands over the first two signs of line 2, as in the first version (ⲩ̅ⲥ̅);
- 18 different signs give 19 letters: α β γ ε ζ η ι κ λ μ ν ο π σ τ υ φ χ ω. Not in the text: δ θ ξ ρ ψ;
- **the loop with a tail is ζ**, as Delattre saw: the word is μονάζον (for μονάζων, "monk"), not μοναχόν. In the first version the letter is a kind of 2, not the h of the two χ. The draft of these notes followed Thompson and gave χ two signs;
- **υ has two signs**: one like ϥ or y in υ̅σ̅, and in ἐπισκόπου the sign that elsewhere is τ. Either the writer slipped, or the two signs differ in a way the photograph does not show;
- **β and ο look the same**, an 8. The same doubt applies;
- ε (two bars and a dot) and ν (three slanting strokes) look like forms of the usual numeral cipher, which has three bars and three upright strokes. The others follow no rule found here.

Test (`key_test.py`, `key_test.txt`): if each sign gets its commonest value, 47 of the 50 agree with the first version; the other three are the two β and one υ. With the letters shuffled 100,000 times the same count is 21.7 on average and 29 at most.

## The third version

The usual numeral cipher (α = ⲑ, β = ⲏ ...; `docs/keys.json`, k-greek-numeral-complement). It gives the same text where the plaster stands. One sign does not fit: φ, which the cipher leaves as φ, is here a Λ with a bar under it.

## Transcription doubts

"Image" is the printed photograph on the Internet Archive, at full size (about 1,900 pixels across the graffito).

- second version, l. 2, after ἐπισκοπο: cup with a tail - read: υ; checked: image, decode, transcription; same shape as the three τ
- second version, l. 2, signs 4 and 5: 8 8 - read: ββ; checked: image, decode, transcription; same shape as ο
- second version, l. 1, end: a small ring after the last 8 - read: no letter; checked: image, decode, transcription; no sign stands there in the first version
- second version, l. 2, after the hole: feet of a sign - read: π; checked: image, decode, transcription; agrees with the π of ἐπισκόπου
- third version, l. 2, before the last ≡: Λ with a bar - read: φ; checked: image, decode, transcription; the cipher has ⲫ
- third version, l. 1, after ⲑⲃ: a pointed top above the break - read: ⲟ̣ (= λ); checked: image, decode, transcription; the ⲟ is what the cipher expects, not what clearly stands
- third version, l. 1, after ⲑⲩ: a stroke like S - read: ϥ (= ι); checked: image, decode, transcription; damaged by the hole
- third version, l. 1, between the last ⲑ and ⲗ: a hole - read: [ⲅ] (= ζ), supplied; checked: image, decode, transcription; Delattre draws a letter here

## Remaining gaps

- the four lost signs of the second version - blocker: needs-physical-access; lost with the plaster; the letters stand in the first version
- signs for δ θ ξ ρ ψ - blocker: no-key-material; the text does not use them
- whether β and ο, and τ and υ, really share a sign - blocker: needs-physical-access

## Escalation

- [x] siblings: Thompson's nos. 105 and 141 are in the usual cipher; no other text in the second alphabet was found
- [x] clear-pages: the first version is the clear text
- [x] known-keys: the usual cipher reads the third version, not the second
- [x] print: Thompson 1912 read. Delattre 2023 read
- [x] key-rebuild: 19 letters, all that the text has
- [n/a] retry: the text is complete

## Prior work

- H. Thompson 1912: text and translation; the second alphabet left as unknown.
- **A. Delattre 2023**, "La cryptographie dans l'Égypte byzantine et médiévale. À propos d'un ostracon copte inédit", in *Les écritures orientales ... Christian Cannuyer in honorem* (Acta Orientalia Belgica 36, 2023), pp. 185-204, p. 199 with a facsimile (fig. 6), [open access at the ULB](https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/360924/Holdings).
  He reads all three versions as one text, corrects μοναχόν to μονάζον, and describes the first alphabet letter by letter. Of the second he says that its signs are invented and that all the letters are changed, some heavily; he prints no table of it.
  Found on 27 Dec 2026 after the table here was made; the ζ was then corrected after him. His facsimile gives a letter in the third version where the photograph used here shows a hole.
- J. Doresse's (1951) and F. Wisse's (1979) studies of Coptic cryptography, and C. Wietheger's book on the monastery (1992), were not seen.

## Images

The figures are from the photograph on pl. VII, scan of the Cornell copy on the Internet Archive.
