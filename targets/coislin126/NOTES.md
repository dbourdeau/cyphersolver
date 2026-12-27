# coislin126: BnF Coislin 126, f. 86r, a prayer to the Virgin in invented signs

Status: finished (key recovered from the clear copy beside it; 69 of 73 signs, the rest on damaged parchment; write-up `docs/coislin126.html`)

Paris, BnF, Coislin 126 (Gallica `btv1b10038025d`, view 173), lower margin. The book (Sayings of the Fathers) is catalogued as 11th century;
Pinakes (diktyon 49270) gives "10-11" for most of its texts and "11" for others, and Wortley (De monacho superbo: BHG 1450x, *Florilegium*) lists it as 10th-11th century.
The note is a later addition or a contemporary one: no published dating of the hand was found, so the date of the book is only the earliest date.
Not opened: Guy 1984, pp. 16-41 (detailed description of the book according to Pinakes), Olivier 2011, p. 64.
Devreesse's catalogue (1945) lists "F. 86 invocation à la Vierge" and "f. 86 quelques lignes qui semblent des cryptogrammes" (a few lines
that look like cryptograms). Found in the sweep `research/sweep_2026-12-25_bnf_greek/`.

## Result

One hand wrote one short prayer three times: in ordinary letters (`cleartext.txt`), in the usual Byzantine numeral cipher (left block,
`numeral.txt`, known key) and in **invented signs** (right block, `cipher.txt`), the subject of this record.

> We have you, Mother of God, as our hope and protection; we do not fear the plots of enemies, for you save our souls.

The invented signs are a simple substitution, one sign for one letter, no word division. 73 signs (72 on eight lines, and the traces of line 9 counted as one), 69 of them identified, 20 kinds. At 94.5% this is just under the 95% bar for a complete reading.
Key: `key.tsv`; decode: `decrypt.txt`; reading: `reading.txt`; English: `translation.txt`. The four signs left are three at damaged or blurred line ends and
the traces of a ninth line at the lost corner.

The cryptograms are the prayer that stands beside them. The catalogue does not connect the two.

## How it was read

- **Left block, numeral cipher.** Each number-letter is replaced by its opposite in the units (α θ, β η, γ ζ, δ ϛ), the tens (ι ϟ, κ π, λ ο, μ ξ) and
  the hundreds (ρ ϡ, σ ω, τ ψ, υ χ); ε, ν and φ stay. Read at sight; it gives εχονμεν σε θκε ελπη|δα κε προφασυαν εχρον επηβουλας ου πτο.υμεθα οτι
  εσοζης τ(ας) ψηχας ημον.
- **Right block.** The clear prayer laid along the signs gives every value; the repeats agree (ο 10 times, ε 9, σ 7, α and υ 6 each).

The spelling is a second check: the signs follow the sound spelling of the numeral block, not the clear copy. Both write ελπηδα with η, εχρον without θ
and -υαν for -ιαν, and the sign for υ in that word is the one used in ου. The numeral block has the same sign order at the same line
breaks only in part.

**A blind second transcription** (`blind_transcription.txt`), by a separate AI agent of the same model family given the images and a shuffled list of shapes with no values, chose
the same sign in 68 of 69 places, nine of them with a mark of doubt; it also proposed β for the last signs of lines 5 and 8, which is not adopted. The other place was a sign first taken as a separate sign for φ (προσφασυαν, as in the clear copy). The agent saw the
sign for τ. On the image it is an upright on a bar, like the other three τ, so the signs have προστασυαν = προστασίαν, "protection", the
right word, which the clear copy (προσφασιαν) and the numeral block (προφασυαν) both spoil. Adopted; the kinds of sign fall from 21 to 20.

`docs/_validate.py`: too short for the statistical test (69 tokens). The evidence is the clear copy itself.

## The signs

Some are altered Greek letters: ε and κ (a mirrored letter with dots), τ (upside down), θ (a triangle or square with a dot), μ and ψ (with extra strokes). ⊥ for τ is also in the key of
Grec 1038 and of Grec 2228; the other signs differ, so this is a different key. γ, ξ, φ and ω do not occur.

## Earlier work

Devreesse 1945 as above. Montfaucon's catalogue (1715) was not opened. Pinakes lists nothing on the note. Not in Ruelle's survey (1913) as far as it was
read. The project's harvest of DECODE has no record with this shelfmark. One web search for the wording of the prayer found no source; it is not claimed to be unknown.

## Remaining gaps

- end of line 4, the letter between ἐπ and βουλάς - blocker: illegible; a small ring at the dark edge; η is wanted.
- end of line 5, after ου - blocker: illegible; a flat stroke with a long tail; line 6 starts with ου again, so it may fill the line.
- end of line 8, after ψυχ - blocker: illegible; only a tail in the shadow of the corner.
- line 9 - blocker: illegible; tops of two or three signs at the damaged corner; ἡμῶν is wanted.

## Transcription doubts

- s17 (line 3, προσ.ασυαν) - read: τ; checked: image, decode, transcription; first read φ after the clear copy; the blind transcription and the shape give τ.
- s17 (line 6, first after π) - read: τ; checked: image, decode, transcription; its bar runs into the next sign.
- s18 (line 7, fifth) - read: ι; checked: image, decode, transcription; on stained parchment, occurs once.
- s15 (line 8, after ψ) - read: υ; checked: image, decode, transcription; inside a dark stain.
- ζ-like sign (numeral block, line 2, first) - read: δ; checked: image, decode; it should be ϛ (6); the shape is close to ζ or ξ.
- πη (numeral block, line 3) - read: plain letters; checked: image, decode; they do not fit the cipher; perhaps a false start of ἐπη- in clear.
- ε (numeral block, line 4, before σοζης) - read: ε; checked: image, decode; blotted; ἔσωζες or a stray letter.

## Escalation

- [x] siblings: f. 86r is the only leaf the catalogue marks; the other clear invocation, "f. 192v, to St Michael in favour of the emperor", is not on f. 192v (view 387) but on **f. 122v** (view 246, upper left margin; the numbers 122 and 123 are legible on views 245 and 247), so the
  catalogue's number looks like a slip. It is in ordinary letters, about eleven short lines, faded at the edge; legible are παντοκράτωρ, κατ' ἐχθρῶν and βασιλεῖ τῷ φιλοχρίστῳ ("for the Christ-loving emperor"). No emperor's name was made out, so it
  dates nothing yet. It looks more practised than the writing on f. 86r; whether one person wrote both was not settled.
  The whole book was fetched (707 of 710 views); only the 40 lower margins and 32 other pages with the most ink were looked at. No second cipher seen. A line at the foot of f. 141v (view 284), after a cross, is not Greek and was not read: Armenian or
  Georgian handwriting by eye. The catalogue says the quires are signed in Armenian.
- [x] clear-pages: the clear copy stands between the two blocks and gave the key.
- [x] known-keys: the numeral cipher fits the left block and not the right; the keys of Grec 1038 and 2228 do not fit.
- [x] print: Devreesse, Pinakes, one web search: no reading.
- [x] key-rebuild: all 20 signs that occur have values.
- [n/a] retry: the open places are damaged parchment, not doubtful values.
