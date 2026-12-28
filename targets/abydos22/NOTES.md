# Abydos, temple of Sety I, Coptic graffito no. 22: Anna's cipher

Status: finished (27 Dec 2026): key identified, twelve cipher signs decoded, one word clear; no sentence is read, and the gaps need the wall.

Abydos (Egypt), temple of Sety I, chamber below the Corridor of the Kings, west wall. Facsimile by Margaret A. Murray, *The Osireion at Abydos* (1904), pl. XXX no. 22;
note by W. E. Crum, *ibid.* p. 43 ([Internet Archive](https://archive.org/details/osireionatabydos00murr)). Edited again from the facsimile by A. Delattre, "Les graffitis coptes d'Abydos et la crue du Nil",
*Études coptes VIII* (2003) 133-146, no. 5, p. 141 ([open access, ULB](https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/43620/Holdings)). Undated. Delattre places the Nile-flood graffiti of the temple between the 6th
and the 10th century, perhaps early in the 7th.

## What the editors say

- Crum 1904: "Partly in cryptogram, not however on the system (θ = α, η = β &c.) usual with the Copts (cf. B. 16). Ll. 5, 6 relate to the rise of the water, perhaps in the month Thoth (cf. No. 42 &c.). Possibly two texts here confused."
- Delattre 2023 (see Prior work), p. 190 n. 18, adds "quelques inscriptions" of Abydos (Murray, pp. 42-43) to the witnesses of the usual cipher, without numbers or a decipherment, and notes that the ciphers used "ne sont pas clairement identifiables".
- Delattre 2003: "Ce graffiti est rédigé en partie selon un système cryptographique non encore déchiffré." He prints the cipher as ⲙⲕ̣ * ⲇϩⲑ * ⲑ / * ⲗⲗⲭⲑⲁⲧⲣⲉⲙ, with asterisks for the three bars and a dot under ⲕ as uncertain.

## Decipherment

The usual system fits after all, with one letter unexplained: each row of nine letter-numerals reversed (`key.tsv`), three bars for ⲉ.

ⲕ≡ⲇϩⲑ ≡ⲑ / ≡ⲗⲗⲭⲑ gives ⲡⲉⲋϩⲁ ⲉⲁ / ⲉⲟⲟⲩⲁ, and plain text goes on with ⲁⲧⲣⲉⲙ. The spaces are those of the drawing.

- **The ⲙ that opens line 2** most likely ends the plain signature of line 1: ⲁⲛⲟⲕ ⲁⲛ[ⲛ]ⲁ ϣ[ⲏ]|ⲙ, "I, Anna the little". This is an inference: the drawing shows no damage after ϣ, and Delattre
  supplies [ⲏⲙ] in line 1 and prints this ⲙ with the cipher, where the key would make it ⲝ. It was made with the key in hand.
- **ⲉⲟⲟⲩ, "glory"** (l. 3), comes out by the key with no letter changed. Murray's drawing and Delattre's text agree on the signs, two lambdas included.
- **ⲡⲉⲋϩⲁⲉ**: the key gives the numeral letter ⲋ (6), which no Coptic word has. It looks like ⲥ, so perhaps the writer enciphered ⲥ as if it were ⲋ: ⲡⲉⲥϩⲁⲉ, "her end"?
  Two things speak against it. A wide space separates the last ⲉ from the rest. And another graffito here has the feminine word, *tahaé*, "my end" (Crum on no. 27), which would give ⲧⲉⲥϩⲁⲏ or the like.
- **Another way: ⲇ for ϩ.** The usual cipher has no sign for ϩ. Some scribes used ⲇ: Saqqara no. 141 and the ostracon of Theban Tomb 1152 (Delattre 2023, pp. 193-194). That gives ⲡⲉϩϩⲁⲉ, close to ⲡϩⲁⲉ, "the end" or "the last one", which is masculine and needs no slip.
  But the next sign is a plain ϩ, so the writer would have written the letter twice, once in cipher and once in clear. Not decided.
- The two ⲁ: open. ⲁ before ⲉⲟⲟⲩ could be the preposition written ⲉ- in standard Sahidic.

The plain lines 3-7 are not read here beyond the editors: ⲡⲙⲟⲟⲩ ⲉⲓ ⲉϩ[ⲟⲩⲛ], "the water came in", and ⲑⲟⲟⲩⲧ, the month Thoth.

## Checks

`key_test.py` (output `key_test.txt`) cuts each decipherment into word forms of the Sahidic New Testament and compares it with 20,000 random keys of three kinds
(random pairs inside each row of nine; each row shuffled; all letters shuffled). Keys that do as well as the usual one, with three bars kept as ⲉ in every key:

- eleven signs, ⲇ left out: 6, 5, 10
- twelve signs: 31, 21, 94
- thirteen, with the ⲙ of line 2 counted as cipher: 396, 302, 370 (2.0%, 1.5%, 1.9%)

If the bars are shuffled as well the counts are lower. Many of the keys that tie give the same words, because they share the values that matter. The test supports ϩⲁⲉ and ⲉⲟⲟⲩ, not ⲡⲉⲥϩⲁⲉ.

The other plates of Coptic texts in Murray's book (XXV-XXIX, XXXI, XXXIII-XXXVII) show no other cipher signs; some were looked at on reduced scans. Pl. XXXII was not found in the scan used and was not checked.

## The other cryptogram, B. 16

U. Bouriant, *Mémoires de la mission archéologique française au Caire* I.3 (1887) p. 386 no. 16: Maria the little, "the Ethiopian" in Crum's translation, records her week of service. Crum (p. 42): "The final words are in a cryptogram which I can not solve."
Bouriant prints ⲙⲱⲩⲥⲏⲥ ⲃ . ϫ≡ ⲕⲁⲧⲁ̄≡ / . . . . . . ϩⲛⲗⲁⲥⲱ . . . . (eleven dots for lost signs). The usual key gives no sense beyond ≡ = ⲉ. With the bars as ⲉ and the other letters plain it gives ϫⲉ, "that", ⲕⲁⲧⲁ, "according to", and perhaps
ϩⲛ ⲗⲁⲥ, "in ... tongue". So perhaps only the ⲉ was disguised here; no connected sense was obtained. No facsimile was published; Crum used a tracing by H. L. Christie, not located. Not read.

## Transcription doubts

- ⲗⲗ (l. 3) - read: ⲗⲗ; checked: image, decode, transcription; Delattre prints the same; the two signs have one shape, unlike the looped ⲁ in the same line
- ⲇ (l. 2) - read: ⲇ; checked: image, decode, transcription; clear in the facsimile; its key value ⲋ makes no Coptic word
- ⲕ (l. 2) - read: ⲕ; checked: image, decode, transcription; Delattre dots it as uncertain; two strokes, clear in the facsimile
- ⲙ (start of l. 2) - read: plain, end of ϣ[ⲏ]ⲙ; checked: image, decode, transcription; clear in the facsimile; its place in the plain text is inferred
- oblique stroke between ϩ (l. 2) and ⲗ (l. 3) - read: tail of ϩ; checked: image, decode; it starts at the foot of ϩ and stops short of ⲗ

## Remaining gaps

- the sign ⲇ = ⲋ, taken as ⲥ - blocker: needs-physical-access; only the wall or a photograph can show whether the drawing is right
- the two ⲁ and the join with the plain text ⲁⲧⲣⲉⲙ - blocker: needs-physical-access; the next lines are damaged and may belong to another graffito (Crum)
- B. 16, the end - blocker: needs-physical-access; known only from Bouriant's print, with eleven dots for lost signs

## Escalation

- [x] siblings: B. 16 tried with the same key; the other plates searched for cipher signs, none (pl. XXXII not seen)
- [n/a] clear-pages: a graffito, no clear copy
- [x] known-keys: the standard reversed-nines key fits
- [x] print: Bouriant 1887, Murray and Crum 1904, Delattre 2003 read; J. Westerfeld, "Monastic Graffiti in Context" (2017), not seen beyond its abstract
- [n/a] key-rebuild: the key is complete
- [x] retry: the facsimile gone through again sign by sign at full size

## Prior work

A. Delattre, "La cryptographie dans l'Égypte byzantine et médiévale. À propos d'un ostracon copte inédit", *Acta Orientalia Belgica* 36 (2023) 185-204 ([open access, ULB](https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/360924/Holdings)) was read on 27 Dec 2026 and gives no decipherment of the Abydos texts. No published decipherment found. Delattre 2003 calls the system undeciphered. Westerfeld 2017 (Brill, closed access) not read and may discuss the text.

## Images

The figure is Miss Murray's facsimile (1904), from the Boston Public Library copy on the Internet Archive.

Photographs searched on 28 Dec 2026: none of no. 22 was found.

- Wikimedia Commons, about 60 photographs by Irene Soto for ISAW (2009, CC BY 2.0) and two by "Panegyrics of Granovetter" (CC BY-SA 2.0): looked through at reduced size for the three-bar signs and the opening; not seen. No caption names the room.
- Dumbarton Oaks, "Christian graffiti at the Temple of Seti I" (1931): a wall with painted crosses and Coptic texts, parts too faint to read; no. 22 not recognised. No open licence seen.
- Not reached: Westerfeld's project photographs (University of Louisville); the undated typescript on the temple's Coptic inscriptions at Dumbarton Oaks.

The page's context photograph, `docs/abydos22_context.jpg`, is Commons "26894- coptic graffiti in Abydos" (20 Dec 2020, CC BY-SA 2.0), resized. It shows the same corner as Soto's nos. XXVII and XXVIII, which are captioned as in the temple.
