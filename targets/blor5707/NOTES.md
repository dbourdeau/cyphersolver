# BL Or. 5707, ff. 7b and 10a: two cipher notes in the margin of a Coptic arithmetic book

Status: finished (27 Dec 2026): read in part, every gap needs the manuscript.

London, British Library, Or. 5707; W. E. Crum, *Catalogue of the Coptic Manuscripts in the British Museum* (1905) no. 528, p. 260
([Internet Archive](https://archive.org/details/catalogueofcopti00brituoft)); TM 100201, LDAB 10826. Parchment; tables and problems of arithmetic in Coptic, written over a
Greek and Coptic Gospel of John (Crum no. 504; New Testament uncial 086). Later literature dates the arithmetic book about 900 (D. Fowler, *The Mathematics of Plato's Academy*, citing Crum and Drescher); the notes are undated, and by the
same hand as each other.

## What Crum printed

Two notes "in cryptogram", in one hand, on ff. 7b (two lines) and 10a. He read the start of the first, which is imperfect, "by the aid of a partly identical note"
on f. 10a: ⲁⲛⲁⲕ ⲡⲓⲣⲉϥⲉⲣⲛⲁⲃⲉ, "I, the sinner". Of the rest he wrote: "The system which solves l. 1 of the 1st note does not seem applicable to the rest."
His footnote adds: "The sign ✝ in the 1st note may be ✝ or merely ⲧ." In line 1 he takes ͵ⲃ as ϥⲉⲣ; the standard table does not explain that sign.
The signs as he prints them are in `transcription.txt`.

## Reading

The rest reads with the same key. It is the usual cipher of Coptic and Greek scribes, which reverses each row of nine numerals (α-θ, ι-ϥ, ρ-ϡ;
`key.tsv`). Crum's line 1 gives ⲑ=ⲁ, ⲏ=ⲃ, ⲡ=ⲕ, ⲕ=ⲡ, ϥ=ⲓ, three bars = ⲉ, three strokes = ⲛ. The same table gives ⲃ=ⲏ, ⲟ=ⲗ, ⲗ=ⲟ, ⲝ=ⲙ, ⲭ=ⲩ. The cross is ⲧ in two places, either
as a form of psi (ψ=ⲧ) or as a plain ⲧ, which Crum's footnote allows.

- f. 7b: ⲁⲛⲁⲕ ⲡⲓⲣⲉϥⲉⲣⲛⲁⲃⲉ [...]ⲁⲏⲗ ⲉⲛⲧⲉ ⲙⲁⲣ[ⲕ]ⲟⲩⲣⲓ ⲉⲛⲧⲉ ⲣⲁ[ⲫ]ⲏⲗ - "I, the sinner [...]ael, of Mar[k]ouri, of Ra[ph]ael", that is, probably, son of Mercurius son of Raphael.
- f. 10a: [...]ⲛⲁⲃⲉ ⲉⲛ[...] [...]ⲩⲁⲏⲗ [...] [ⲙⲁ]ⲣ[ⲕⲟ]ⲩⲣⲓ - the same man, it seems, and the same father. The two signs Crum queried before ʹⲣ (a chi and a dot) stand where ⲝⲑ = ⲙⲁ is needed.

Inferred, and marked so: ϶ (a reversed epsilon) = ⲕ, from the name, although line 1 writes ⲕ with its regular sign ⲡ; the third cross on f. 7b = ⲫ, which the key
leaves unchanged, although the same printed cross is ⲧ twice. Open: the
sign ∸ that begins the name on both leaves, and ⊻ on f. 10a. The name may be ⲭⲁⲏⲗ (Chael, short for Michael), but f. 10a has a
chi (= ⲩ) between ∸ and ⲁⲏⲗ, so this is a guess.

Counted by words, f. 7b has seven: four read with nothing supplied here (ⲁⲛⲁⲕ, ⲡⲓⲣⲉϥⲉⲣⲛⲁⲃⲉ with Crum's ͵ⲃ = ϥⲉⲣ, ⲉⲛⲧⲉ twice with the cross as ⲧ), two with one inferred letter each, one open. F. 10a is too broken to count and is *decoded, not read*.

## Checks

`key_test.py` (output `key_test.txt`) scores the part Crum left unread with a 4-gram model of the Sahidic New Testament (Coptic SCRIPTORIUM, 625,927
letters), against keys that keep Crum's values and shuffle the others.

- With the two inferred values: 3 of 200,000 shuffled keys do as well. This favours the reading: the two values were chosen by eye, and ⲕ was held
  fixed in every shuffled key.
- Without them (strict form): 7,044 of 200,000 do as well (3.5%). The passage is short and only a few letters are left free, so
  the test cannot say more.

What carries the reading is the sense: a key fixed in advance gives, in one short line, ⲉⲛⲧⲉ twice in the place where a filiation has it, two names in
-ⲁⲏⲗ/-ⲏⲗ and Mercurius, in the formula "I, the sinner, N"; and f. 10a repeats the father's name.

## Prior work

- Crum 1905, p. 260: the first two words; the rest declared not to fit.
- J. Drescher, "A Coptic Calculation Manual", *Bulletin de la Société d'archéologie copte* 13 (1948/49) 137-160, is the edition of the manual. **Not seen.** The search-only copy
  at HathiTrust gives one page with the word "cryptograms" and none of the names on it; that proves nothing.
- A. Delattre, "La cryptographie dans l'Égypte byzantine et médiévale. À propos d'un ostracon copte inédit", *Acta Orientalia Belgica* 36 (2023) 185-204 ([open access, ULB](https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/360924/Holdings)), read on 27 Dec 2026, does not list Or. 5707, nor does he give it among the numbers of F. Wisse's list (*Enchoria* 9, 1979, 101-120; not seen itself). J. Doresse (*Bulletin de l'Institut d'Égypte* 33, 1951, p. 221 n. 2) cites no. 528 as a cipher in an arithmetical text and does not read it.
- No published reading of the rest found, 27 Dec 2026. Drescher may have one.

## Transcription doubts

- ⲃ, ✝ (f. 7b, five signs) - read: ⲏ, ⲧ, ⲫ, ⲏ; checked: image, decode; queried by Crum in print, all checked on the page scan of the catalogue; the values make words
- ⲭ and dot (f. 10a) - read: [ⲙⲁ]; checked: image, decode; queried by Crum; f. 7b has ⲝⲑ in the same word, so supplied, not read
- ∸ and ⊻ - read: open; checked: image, decode; type approximations of signs Crum could not name; only the manuscript can settle them

## Remaining gaps

- first letters of the writer's name (∸, both leaves) - blocker: needs-physical-access; Crum's type does not show the real sign, and the images of the palimpsest at Münster are restricted
- f. 10a, start of the note, end of line 1, and ⊻ - blocker: needs-physical-access; broken or unnamed signs in the print
- the signs read as ⲕ and ⲫ - blocker: needs-physical-access; inferred from the names

## Escalation

- [x] siblings: the note on f. 10a read against f. 7b; Crum reports no other cipher notes in the book
- [n/a] clear-pages: marginal notes, no clear copy known
- [x] known-keys: the standard reversed-nines key fits; no other key needed
- [x] print: Crum 1905 and Doresse 1951 read; Drescher 1948/49 not available online
- [x] key-rebuild: ϶ and the third cross inferred from the names
- [x] retry: both notes gone through again sign by sign on the page scan

## Images

The figure is the passage in Crum's catalogue (1905, public domain) from the Internet Archive. The manuscript itself was not seen. The Münster NTVMR has images of the
palimpsest behind a restriction, which was respected.
