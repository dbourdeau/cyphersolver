# Piero Strozzi to Montmorency, Stabbia, 30 January 1556, in the second fr. 3053 cipher (BnF fr. 3053 ff. 85-88; DECODE R4248)

**2 Jan 2027 (Alex4DB, issue #6118):** the letter is signed "Pietro Strozi" and dated Stabbia, "XXXe jour de janvier 1555" (1556 new style).
The older sections below were written before this was known and still say "1536" and "writer not identified".

Status: read (the whole letter; 143 of 147 cipher words, 97.3%). Method unchanged: read from the decipherment of its own time (f. 86).

## 2 Jan 2027: sender, date, key table and the whole letter (Alex4DB, issue #6118)

Source: [issue #6118](https://github.com/dbourdeau/cyphersolver/issues/6118). The contributor did not know our entry and came to the letter from S. Tomokiyo's page.

**Who and when.** Signed "Pietro Strozi". Stabbia, 30 January 1555, which is 1556 in the new style. The cardinal is Carlo Carafa ("Domp Carles", don Carlo). The text fits that winter: the treaty of the cardinal of Lorraine with the pope.
Our "1536" came only from the place in the volume and was wrong. The addressee, Montmorency, stands.

**Earlier work.** The decipherment of the time, f. 86. S. Tomokiyo made the key table from "one fragment on f. 85", without a sender or a date. L. Romier, *Les origines politiques des guerres de religion*, vol. II, printed extracts with the addressee and said that the letter was in cipher (from the contributor; not checked here).

**The key.** `key.tsv`: Tomokiyo's second fr. 3053 table under the contributor's names for the shapes, with these additions:

- the four-lobed sign is *le cardinal de Lorraine* (twice, f. 85v); f. 86 has the name;
- X° is *pape*;
- z is the looped sign without a cross-stroke (*voz*, *praticz*); with a cross-stroke it is x (*mieulx*);
- X is f.

This settles what the 14 Nov 2026 block left open: our label `CL`; the "ringed x" that was i, x and *pape* under one name; and "aaiette", which is *Gayette* (Gaeta): one sign is g, not a.

**Count.** 714 signs in 11 cipher passages (our own transcription of 14 Nov 2026 has 712). Every sign has a value. 147 cipher words, 4 holes: *estoie[n]t*, *vouloie[n]t*, *passe[n]t*, *chose[s]* lack a letter in the cipher. 143 of 147 = 97.3%.
The review had counted 3 holes; *chose[s]* was found in the build. The clerk's own spellings are kept in the reading: *adreser*, *remettrre*, *jugemennt*, *home*, *acordé*, *commme*, *mesmmes*.
`python docs/_replay.py r4248 --check` reproduces: 141 words exact, 4 marked, none unmarked (it counts the two signs for a name by letters, so its total is 145).

**The nine differences of 14 Nov 2026** between our transcription of f. 86 and our decode of the cipher are settled for the cipher: the contributor's reading has the cipher's text in all nine places, and the contributor says that it follows f. 86. So `reading.txt` and `translation.txt` replace `R4248.md` and `R4248_en.md`, which stay as the older version.

**A second letter in this cipher:** BnF fr. 3126, no. 18 (Gallica btv1b9060172s), Strozzi, Rome, 6 February 1556. It is printed in full in *Archivio storico italiano*, 1st series, XII (1847), pp. 386-387 (from the contributor, not checked here). It has signs for *Roy*, *je*, *cardinal Caraffe* and double letters. Its signs are not in the issue.

Credits: decipherment of the time; S. Tomokiyo (key); L. Romier (extracts, addressee); Alex4DB (sender, place and date; key additions; transcription; whole text and translation).

## Transcription doubts

- ⌸ (f. 85v, passages 7 and 10) - read: mm; checked: decode; the words come out as *commme* and *mesmmes*, one m too many; perhaps only one m
- the two places with a blot on f. 85r - read: nothing lost; checked: decode; the words around them are whole

## Remaining gaps

Nothing is open in the cipher: the four missing letters were left out by the writer.

- none. In the clear text one word near the end, "ceulx [?] des munitions", is doubtful to the contributor; it was not looked at here.

## Escalation

- [x] siblings: fr. 3126 no. 18 has the same cipher
- [x] clear-pages: f. 86
- [x] known-keys: Tomokiyo's second fr. 3053 table
- [x] print: Romier II; *Archivio storico italiano* XII (by the contributor)
- [x] key-rebuild: `key.tsv`
- [x] retry: a new transcription of all 714 signs

Not checked here: the scan, the signature, Romier, *Archivio storico italiano*, fr. 3126. No person has checked the signs or the reading.

Read in the session of 21 Sept 2026 under `targets/rome1536/` (catalogue item 180).

**Split on 14 Oct 2026 from `rome1536`** under the one-key rule (George Lasry): R4248 is not in Mascon's cipher,
the key of the cardinal de Mâcon's other letters in fr. 3053, but in a second, unrelated cipher, and it was read from
the contemporary decipherment bound with it, not with any key. The cardinal's letters are a different cipher, with
their own page (`docs/rome1536.html`). `R4248.md` (the reading) and Tomokiyo's second fr. 3053 table
(`img/francisMacon2.png`) moved here; the DECODE page crops are git-ignored in the main checkout
(`targets/rome1536/img/IMG_R4248_*`).

## The record

DECODE R4248, catalogued with the eight fr. 3053 letters "Unknown sender (Rome) to Anne de Montmorency". Images: P2-P3 =
f. 85r/v (clear + cipher), P5-P6 = continuation (clear), P8-P9 = f. 86 (clear decipherment). No date, place or
signature on the crops; the letter ends "Hors deux jours je seray a Rome …" (folio 87). 1536 by its place in the
volume. Writer not identified.

## The cipher

The glyph set (ǂ, W, ~, α, ∞, Ɛ, ꝗ, looped ʃ, φ, #, 11, z, k, 30) is not Mâcon's; with Mâcon's key it decodes to
nonsense. It matches **Tomokiyo's second fr. 3053 table** (nulls 30, ǂ, 22; I/J = ~; L = 7/11; R = W; O = 3; U = α;
P = ʃ), and Tomokiyo notes that the f. 85 fragment is "deciphered on f. 86". After *et partant* the cipher
"ꭓ m Ɛ 3 30 11 ǂ" starts JE LE CO[NSEILLOIS], as in the decipherment. The table was not rebuilt then; `key.tsv` (issue #6118) has it now.

## Reading (from the f. 86 decipherment)

About 20 cipher lines. f. 86 is a full clear copy of the ciphered part, transcribed in `R4248.md` (~85 % of words
secure in the secretary hand). It agrees with every clear connecting phrase left on f. 85 (*et partant*, *fumee et
vent*, *Je luy dys davantaige*, *car en fin il falloit*, *Et seroit chose trop longue …*). The writer, after a day in
the country with "monsieur le cardinal Carafe(?)", urged him that everything, above all the conduct of the war,
should pass through Montmorency's hands and that anything else was "fumee et vent"; the cardinal seemed persuaded,
and added that the cardinal of Lorraine, in his capitulation with the pope, had conceded things "never thought of
before", which they meant to undo, leaving the whole matter to Montmorency.

Doubtful words of the decipherment: *Carafe*, *[pouvoir?]*, *[Roy?]*, *partir [?]*, *rompre [?]*.

## Open

- The key could be tabulated by aligning f. 85 against f. 86 (the plaintext is complete); not needed for the reading.
  (14 Nov 2026: the values used to check the transcription are listed in `R4248_decode.md`.)
- f. 86 (Gallica view 159) should be re-read against the cipher decode: nine differences, see the 14 Nov 2026 block.
- Settled 2 Jan 2027 (issue #6118): the writer is Piero Strozzi, the cardinal is Carlo Carafa.

## Assumptions for George's review

- No Lasry credit on this entry: his Mascon's-cipher table does not apply to R4248, and no file of his covers it.

## 14 Nov 2026: the cipher transcribed and decoded (audit section I, "no transcription file")

- No transcription was in the folder and DECODE R4248 has none (nine images, no text; full-size images need a login).
- Gallica has the volume: BnF Français 3053, ark `btv1b90601432`, 162 views. **f. 85r = view 157, f. 85v = view 158,
  f. 86 (the decipherment) = view 159**, f. 87 = view 160. Fetched at full size through
  `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90601432/f157/full/max/0/default.jpg`. openapi.bnf.fr answered
  HTTP 500 for view numbers that do not exist (169-173, my first guess) and dropped some connections; retries worked.
- The cipher is longer than the September estimate: **26 lines** (12 on f. 85r, 14 on f. 85v), **712 signs** (measured
  with `_check_profile.py --measure` on the sign labels), broken by clear words. `R4248_transcription.txt` gives every
  sign with a shape label; 8 signs are marked doubtful. A single AI transcription, not checked by a person.
- Check by decoding: `R4248_decode.md`. One value per label, taken from Tomokiyo's second table where the sign matches
  it and from the f. 86 decipherment otherwise. All 26 lines come out as French and follow the decipherment, clear
  links included. Nulls: 30, 22, 19, the three-barred cross, the 3 in a curve.
- Not resolved: one word in line 16 (decoded "aaiette", where R4248.md has "partir [?]"); the ringed x, which is i/j
  but also stands where x ("mieulx") and "pape" are expected (probably more than one sign typed alike); the barred oval
  (r and h) and the reversed c (c and o), look-alike pairs not told apart; one sign with no letter value where the
  decipherment names the cardinal de Lorraine (labelled CL).
- **The decode differs from the transcription of f. 86 in R4248.md in nine places** (table in `R4248_decode.md`). The
  ones that change the sense: "faire fondement dessus vous, qu'est et le scavoir et le pouvoir" (R4248.md: "de vous
  seul, car c'est a scavoir le premier [pouvoir?]"); "qu'il debveroient totallement se remettre en vostre jugement"
  (R4248.md: "qu'il cognoistroit totallement le [Roy?] en ce jugement"); "par vostre moien reordonner les conditions"
  (R4248.md: "par leurs moyens [de] rompre [?]"); "toute capitulation de qui ilz vouloient entierement dependre"
  (R4248.md: "toute l'application de qui vouldroient entierement se rendre"); "ung seur fondement" (R4248.md: "ung
  seul fondement"). f. 86 was not re-read on the Gallica scan in this session, so R4248.md is left as it is and the
  differences are recorded, not settled; `R4248_en.md` has a note pointing here.
- The key is not written as a file: the values are Tomokiyo's table and the contemporary decipherment. Method and
  class unchanged.
