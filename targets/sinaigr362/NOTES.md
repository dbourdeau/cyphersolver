# sinaigr362: Sinai gr. 362, back flyleaf, the Golden Rule with letters replaced by dots

Status: finished (key found from the plain letters around the signs; write-up `docs/sinaigr362.html`)

St Catherine's Monastery, Sinai, gr. 362, John Chrysostom, homilies on Genesis. Library of Congress microfilm [00279380034-ms](https://www.loc.gov/item/00279380034-ms/), frame 0242, right-hand page: the flyleaf after f. 234. One line and a word in a hand later than the book.
The book is of the 11th century for Gardthausen (1886) and of about 900 in the Library of Congress list. The hand of the note looks like the 15th to 17th century; that is an estimate from the photograph, not checked by a specialist.
Research lead 12882, found on 27 Dec 2026 in the sweep `research/sweep_2026-12-27_sinai_microfilm/`; read again from the image in this folder the same day.

## Result

Most letters are plain. α, π, λ, μ, once τ and once the word καί are replaced by dots (`key.tsv`). 20 signs, 19 of them read:

> Οἷα πρὸς ἄλλου μὴ παθεῖν ὅπως θέλεις, / [τα]ῦτα καὶ σὺ μηδὲ δρᾶν ἄλλῳ θέλε. [..]

**"What you do not at all wish to suffer from another, do not wish to do to another either."** This is the Golden Rule in its negative form, as two lines of verse.

- The note has ὅπως ("how") where the clear text has ὅλως ("at all"). The sign there is the one for π: one dot above two. It is a slip, or a carelessly placed λ, whose three dots stand two and one.
- The clear text also has σοι and ἄλλο where the note has σὺ and ἄλλῳ; these may be only spelling.
- The first letters of ταῦτα are hidden in the fold.
- After the verse stand an ε and one torn sign. They are not read.

## How it was read

The plain letters leave few choices: `θε:·ε` ends the verse, `:·:·` stands doubled before ου and ω (ἄλλου, ἄλλῳ), `‥ηδε` is μηδέ, `∴ρος` is πρός. The bar with two dots is then α. Two passes made separately in the sweep agree. The sign for τ and the short sign for καί occur
once each and were settled by the sentence and the clear text.

**The clear text is known and was found after the line had been read.** The Ghent database of Byzantine book epigrams, occurrence [18124](https://www.dbbe.ugent.be/occurrences/18124), has the couplet in Vatican, Reg. gr. 75, f. 101r, dated 982, among "maxims in iambics" (`cleartext.txt`).

**Blind check.** A separate reader (an AI agent that was given only the crops) copied the shapes on 27 Dec 2026. Its dot groups agree with `cipher.txt` in number, place and kind. It also saw a single large dot between θε and the λ of θέλεις, and an extra
dot under the α of παθεῖν; both are taken as stains.

## The image

The image was fetched by the sweep on 27 Dec 2026 under a browser name, before it was known that the library's image host refuses this project's own user agent. No further request was made. The page therefore shows the signs redrawn, not a crop, and links the item.

## Earlier work

None found for the note. V. Gardthausen, *Catalogus codicum graecorum Sinaiticorum* (1886), no. 362, describes the book (parchment, 35 x 26.6 cm, 11th century, the first three leaves supplied later) and says nothing of the note. `known.py` and web searches: nothing.
**Not opened:** Kamil's and Clugnet's lists, studies of the decoration of the book, the monastery's own site (closed to robots). The signs were not found in a published list of Greek ciphers, but only Gardthausen's chapter was searched.

## Remaining gaps

- the ε and the sign after the verse (end of line 2) - blocker: illegible; the leaf is torn there and the microfilm is the only image reached.

## Transcription doubts

- ∴ (L1, in ὅπως) - read: π; checked: image, decode, transcription; the clear text needs λ. Kept as written.
- ·· (L2, in ταῦτα) - read: τ; checked: image, decode, transcription; seen once; the clear text has ταῦτα.
- ⋱ (L2) - read: καί; checked: image, decode, transcription; three falling dots with a grave accent, seen once.
- dot under ω (L2, ἄλλῳ) - read: iota subscript; checked: image, decode; not a sign of the cipher.

## Escalation

- [x] siblings: the signs were looked for in the other books of the microfilm sweep, seen after this one (from gr. 366 on), and did not come back.
- [x] clear-pages: the plain letters of the line itself; the clear couplet of 982.
- [x] known-keys: the numeral cipher and the dot ciphers for vowels do not fit: consonants are replaced here.
- [x] print: see Earlier work.
- [x] key-rebuild: key.tsv is complete for the signs that occur, except the torn one.
- [x] retry: read again on the enlarged image on 27 Dec 2026, and copied blind.
