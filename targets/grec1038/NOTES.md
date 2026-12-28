# grec1038: BnF Grec 1038, f. 152v, enciphered charms in Greek

Status: finished (key recovered, cipher read, checked by a second reader; write-up `docs/grec1038.html`)

Paris, BnF, Grec 1038 (Gallica `btv1b107226380`), view 162, left page. The book holds Synesius and other texts and is catalogued as
14th century. The note was added in a rougher hand below the end of Pseudo-Phocylides. That hand has not been dated,
so the book gives only the earliest possible date for the cipher (see Dating). Omont lists "80 et 152 v° Fragmenta cryptographica".
Found in the sweep `research/sweep_2026-12-25_bnf_greek/`.

## Result

Simple substitution, 23 signs identified, one sign per letter, with **a point after each syllable**. The plaintext is
vernacular Greek spelled by sound (κε = και, λισιν = λύσιν). 390 of the 393 cipher signs have a value. Text: `reading.txt`; English:
`translation.txt`; raw decode: `decrypt.txt`; key: `key.tsv`; transcription: `cipher.txt`.

1. **A, lines 1-4: to loose a "bound" man** (impotence by spell; the text calls him ο δεμένος in B). Write "these names" on
   unborn parchment and wear it against the skin.
2. **Lines 5-10, plain letters:** the words to write. Christ was given up to save man (the word is half enciphered,
   αν{θρο}πον), broke the gates of Hades and freed Adam and Eve; magic words; then Psalm 104 (105):20, "the king sent and
   loosed them, the ruler of the people, and let them go" (the verse is abridged).
3. **B, lines 11-19, "another":** write the letters with saffron and rosewater, dissolve them in rainwater, say the
   psalm over it 7 times, and the bound man drinks it standing on one foot. Then a strip of ringed characters.
4. **C, lines 22-24: for ague (ῥῖγος),** write on three cloves of garlic and eat them.
5. **Lines 25-26, plain letters:** for snakebite (υς δαχμα οφηδηου), magic words and an invocation.

Doubtful in the translation: μανάρα "axe" (looked at "through the hole"; no parallel found) and ν ζʹ after "7 times" (not explained). "Bowl" (καυκίν, written κα-ι-κιν) and one text per
clove are supported by the parallels below.

Line numbers jump from 19 to 22 at the four rows of ringed characters: the note has 24 lines of writing, the last numbered 26.

## Key

| α ring+arch | ε 3 | ι (also υ, οι, ει) arch | ο half ring | ου looped gamma | η barred points | |
|---|---|---|---|---|---|---|
| β looped beta | γ L | δ delta on bar | ζ long zeta | θ arch-bar-arch | κ crossed double stroke | λ stroke on bar |
| μ mu, extra stroke | ν y | ξ two bars, diagonal | π double stroke on bar | ρ b | σ bar+ring | τ stroke on bar, upright |
| φ rings facing | χ four strokes | ψ bar, strokes above and below | | | | |

**How the signs were made:** they are Greek letters turned over, mirrored or pulled apart. Upside down: τ, υ (used for ι), Γ, Π, ρ; mirrored: ε; opened or
dismantled: ο, θ, φ, χ, ψ, α; almost unchanged: β, δ, ζ, μ, ου. Not explained this way: η, κ, λ, ν, ξ, σ. This was noticed after the key was complete, so it is a check independent of the
language, and it settles φ and χ, which the solver could not separate.

It is not the usual Byzantine numeral cipher (reversed number series) and not the two-numeral split cipher.
ου has its own sign, which is just the ordinary ligature. η occurs once (πιησον).

## How it was read

Values were assigned by eye during the transcription with the plain lines in view. The points mark syllables: και (κε),
the articles and αν{θρο}πον give most of the common signs, and the rest follow from words. The order in which single values were
found was not recorded.

## Tests

- **Blind solver** (`blind_solve.py`, result `blind_solve.json`): annealing from random keys on `cipher.txt`, never reading the key,
  model `el-phonetic`. 8 of 8 runs agree with `key.tsv` on 97-99% of sign tokens (19-21 of 23 signs), score -2.17 per letter.
  The signs that differ are rare ones: φ and χ swapped (2 tokens each), η (1), and ου in five runs (7). φ/χ are fixed by sign shape and by sense
  (χαρτίν, βροχῆς, ζαφαράν, φοράς).
- **Control:** the same solver on the same signs shuffled, 8 runs: -3.76 to -4.01.
- **`docs/_validate.py`:** reading -2.216; random keys -7.64 (z 6.3); keys refitted to shuffled text, best -3.85 (z 12.3): pass.
- **Structure:** every fully read cipher group is a possible Greek syllable (0-2 consonants, one vowel, 0-1 consonant).

The model is Greek demotic prose of 1885-1910 respelled by sound, not Byzantine Greek. Transcription and reading were made by the same
model in one session: the tests support the key, not each doubtful word.

## Dating (added 25 Dec 2026)

- **The book.** D. Bianconi, "Sulla tradizione manoscritta delle epistole di Sinesio in età paleologa", *Estudios bizantinos* 3 (2015) 45-73, pp. 67-68: the watermark with the name of the Fabriano papermaker
  Andruzo (identified by J. Irigoin, 1966) puts it between the end of the first and the second decade of the 14th century, about 1308-1320, and the main hand agrees. His n. 40 reports that Follet and Mondrain (2006) prefer
  the second third of the century. The main scribe signed on f. 122r, "perhaps he too named Demetrios"; a slightly later restorer wrote ff. 128-129 and the upper margins of ff. 130-146.
- **Owners** (Pinakes, diktyon 50631): Janus Lascaris (1445-1534), Cardinal Niccolò Ridolfi, Piero Strozzi, Catherine de' Medici.
- **The note.** Firm: it was added to this book, so it is not older than about 1308. Inference only: it was more likely added before the book reached Lascaris than after, so the 15th century is a better guess than the 16th; when he got
  it was not checked. The Italian loan βέρσο and the 15th-century parallel in Bologna point the same way. Nothing links the note to the main scribe, and no source found discusses its hand.
- Not opened: Muratore 2001, Amato 2014, Follet and Mondrain 2006 (all known through Bianconi or Pinakes). W. Fritz (1905) only repeats Omont's entry for the two leaves (reported by a parallel session, not opened here).

## Second readers (25 Dec 2026)

Both are separate AI agents of the same model family, so this checks the work and is not an outside check.

- **Blind transcription** (`blind_transcription.txt`): from the images and 23 numbered shapes, with no values and no reading. Same sign on
  389 of the 390 identified signs. It also listed one extra doubtful sign at the start of line 22, which is the small cross. The other is the θ of καθένα (line 23), which the agent left open.
- **The Greek:** grade A for A, B and C, with line 17 weaker. Adopted after looking again at the image: λύεται for λύετε; καυκίν marked as an
  emendation of καικιν; "let him look" for "he looks"; μ. ζʹ for "47"; ἡ δε<μέ>νη "the bound woman" for the unexplained νι; and in the plain lines
  ὑμαίρᾳ (= ἡμέρᾳ), τὰς χαλκᾶς, τὰς πύλας, ζωήν, θαῦμα, δάγμα. γλίθες (ancient ἀγλῖθες "cloves") and σκέρδο (σκόρδο) were not found
  elsewhere in these forms; βέρσο is an Italian loan (Kriaras), which suggests a date later than the codex, not proved.
- **Key replay** (`docs/_replay.py`): the reading respelled by sound is the key's output, word for word, except the places marked in `reading.txt`.
- **Third reading of lines B11 to B16, 28 Dec 2026** (Brice Dudout, with a Claude agent, issue #4628): copied from the image before any file of this folder was opened. All 158 cipher signs are the same. It corrected the ν of line 14. Also an AI agent of the same family, so not a full outside check.

## Earlier work

No decipherment found. Omont (1886-98) only lists the leaf; Ruelle (1913, no. 13) describes only the ringed characters on ff. 80 and 152v, as unidentified, not the cipher. DECODE has no record. Zellmann-Rohrer's
2016 Berkeley thesis on Greek and Latin incantations (631 pages, searched in full text, copy supplied by the user) never cites Grec 1038, nor does
the 2018 article. Two web searches found no edition; Cryptiana's index page names no Greek cipher (only the index was searched).
Not opened: the studies of the literary texts cited by Pinakes, and Delatte's *Anecdota Atheniensia* I (1927), known here only through the thesis.

## Parallels (Zellmann-Rohrer 2016, catalogue numbers of ch. 2 and 5; found after the reading)

- **2.6.3, Bologna 3632 f. 362v (15th c.), "to loose a bound man":** Christ breaks the gates of death; Ps 104:20; write in a new καυκίν, wash it off with
  water, he drinks it; gird the strap κατὰ σάρκα. The same procedure as A and B, with the same key words.
- **5.4.15.1-3:** Ps 104:20 used by itself to loose a bound couple (.4 is for binding in general) (Paris suppl. gr. 636 and Athens manuscripts).
- **5.7.1, Paris gr. 2315 f. 240v, εἰς ῥιγίον:** write on three leek or garlic leaves, a different text on each (two psalm verses and the words from the cross), to be eaten. Compare C. The third text in 5.7.1 as printed ends "θεοῦ θεῖον θαῦμα"; θαυμα is also in the third plain word after C, so those words may be the three texts (a possibility only).
- **5.4.14.1:** "read the psalm over water seven times", as in line 14.

## Remaining gaps

- Line 17, two signs after ας ένι "let it be" - blocker: too-short; each occurs once, not letters elsewhere. The first resembles a sun sign.
- Line 17, first sign, before -α το καμις - blocker: too-short; sense wants ν (να), the shape is not the usual ν.
- Line 17, κε οσ δισασ - blocker: too-short; deciphered. ὡς δύσῃ, ἂς βλέπῃ "when it sets, let him look" is a conjecture.
- Line 19, ι-δε-νι-γι-νε-κα - blocker: too-short; deciphered. "The bound woman", with one syllable skipped, is a conjecture.
- Plain lines 9, 24, 25, 26, the magic words - blocker: too-short; not cipher. βρισκ δηθ ... belongs to a known family (Zellmann-Rohrer 2016 pp. 149, 324).
- Ringed characters on f. 152v, f. 80r and in the two circles on f. 153v - blocker: no-key-material; magical characters to be copied, with no repeats or plain text to work from.

## Transcription doubts

- first sign (line 17, before -α) - read: ?; checked: image, decode; long stroke with a bar on top, the usual ν is forked.
- two signs (line 17, after ας ένι) - read: ?; checked: image, decode; no other occurrence.
- numbers (line 14, end) - read: ζʹ, ν ζʹ; checked: image, decode (plain numerals, not enciphered), transcription; first taken as 47, then as μ. ζʹ ("7 days"?). On 28 Dec 2026 the letter was read as ν: a straight stem and one cup, like the ν of ονοματυ in the last line and unlike its μ. The second overline covers ζ only.
- κα ι κιν (line 11) - read: as given; checked: image, decode (the ι sign, as in reading.txt); a wide gap and no point between κα and ι.
- θ of καθένα (line 23) - read: θ; checked: image, decode, transcription; the blind reader saw a ring with a faint second ring and left it open; the word requires θ.
- third group (line 1) - read: σιν; checked: image, decode; first typed σαν by mistake, corrected.

## Escalation

- [x] siblings: ff. 80r, 152r, 153v and the flyleaves opened: no key and no more cipher text; f. 153v has two circles of magical characters. DECODE has no neighbouring record.
- [x] clear-pages: the plain lines 5-11 and 24-26 are the words to be copied, not a decipherment; no clear copy on the leaves opened.
- [x] known-keys: the alphabet at the end of the list in Grec 2228 f. 12v is a different key (only ⊥ = τ and ∩ = υ agree); the numeral ciphers do not fit, since δ, μ, ζ, φ keep their own value.
- [x] print: Omont, Ruelle, Gardthausen, Zellmann-Rohrer 2016 and 2018: no reading; parallels above.
- [x] key-rebuild: blind annealing gives the same key; sign shapes explain it.
- [x] retry: line 17 and the plain lines read again with the parallels; lines 8, 11, 24 and 25 improved, line 17 not.
