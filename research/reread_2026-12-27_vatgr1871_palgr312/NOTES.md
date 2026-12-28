# Second look at two Vatican Greek leads (27 Dec 2026)

Leads 12898 (Vat. gr. 1871, ff. 166v-167r) and 12899 (Pal. gr. 312, f. 243r-v), proposed in PR #4458. Both stay **read in part**. Neither reaches 95 %.
The sweep `research/sweep_2026-12-27_vatican_greek/` (same PR) found both notes, named the cipher and read most of what is read. This file adds an
earlier reader, a stricter count and a few places.

## 1. Vat. gr. 1871: Canart had read the note, at least its opening

Paul Canart, *Codices Vaticani graeci. Codices 1745-1962*, vol. 2 (Introductio, addenda, indices), Vatican City 1970, seen as OCR text on archive.org
(item `01-giovanni-mercati-ed.-codices-vaticani-graeci-1-329_20210504`):

- index of first words: "Δέξαι, ὦ φίλε, μικρὸν ἐκ πόθου δῶρον", two iambic verses, 1871, f. 166v, with a pointer to the section "Annot." (the OCR garbles the Greek; the words are plain all the same);
- s.v. *Versus*: two iambs, 1871 (Annot.), same first words;
- s.v. *Cryptographice scripta*: an *invocatio*, 1871 f. 166v (Annot.); among the small notes, 1871 f. 167 (Annot.) and, with a question mark, f. 1;
- s.v. *Nicolaus*: an Italo-Greek Nicolaus, 1871 (Annot.).

So the note was deciphered in print by 1970. **Verse 1 is his.** He knew the text was an invocation in cipher, so he had probably read more.
The description itself is in vol. 1 under Vat. gr. 1871, which we could not open: it is not among the files of the archive.org items we listed.
Until someone opens it, nothing below may be called unpublished. The statement in the sweep that no reading was found should be corrected.
(Canart 1979, *Les Vaticani graeci 1487-1962*, also seen as text: it mentions the book, not the note.)

## 2. Vat. gr. 1871: count

Criterion written and hashed first (`CRITERION.md`, `CRITERION.sha256`). Two copies of the signs by shape. The second copyist had only enlarged
crops, no key, no reading and no language (`second_copy.md`). `count.py` holds the place-by-place result.

| | Places | Share |
|---|---|---|
| Sure (both copies, key gives the letter) | 86 of 140 | 61.4 % |
| Agrees (one copy, the other in doubt) | 27 | 19.3 % |
| Open | 27 | 19.3 % |
| Sure words | 9 of 33 | 27.3 % |

Sure words: ὁ, πόθου, δῶρον, καὶ, τοῦ, ὁ, δινα, ἀκουσίων, τε. The sweep gave 104 + 15 of 135 (88 %) with one reader and a looser rule;
the lower figure is a stricter count, not a loss of text. The scan (1151 x 1502 px a page) is the limit: enlarging and raising the contrast brought out no new letter in the worn parts.

What changes in the reading:

- **φίλε.** The missing "λε" is probably at the end of the line on f. 166v: after "μοικρον" stands a clear sign for λ, then the trace of a turned epsilon.
  A cross with dots stands after δεξε and another just before this "λε". A thin line hooks under the ι of "φι". It looks like an omission made good at the line end. The sweep left that place open.
- **χήρας.** The last sign of the right margin of f. 167r is a flat oval with an upright inside, the sign this writer uses for σ (δῶρον, *ὥσπερ*, χορισ.., ἀκουσίων), not the narrow sign with a long bar that he uses for α.
  Both copies agree on the shape. So the ς is on the page, and the α is the trace before it. "χηρ" itself is still three uncertain spots.
- **δούλου (σου).** Traces before "υ ὁ δινα" at the start of the foot of f. 166v leave room for "[σο]υ". Not counted.
- After "χορισ" there are traces of one or two letters and two more above the line. χωρήσ(ω) or χώρησ(ον) would suit the verse; this is a guess, not a reading.
- Left margin, end: below "τε κε" stand ο and a mu- or nu-like trace, with one more trace above; (τ)ὸν / (τ)ῶν is possible before "ακο..". Not counted.

## 3. Pal. gr. 312, f. 243r-v: eight words, not six

The sweep counted six words in Hebrew letters. There are **eight**: two more stand on f. 243v, at the start of lines 13 and 17.
ה stands for ε and a dot after a letter for ι; the scribe writes the ending -ον as ו + נ.

| Place | Letters as we take them, right to left | Greek | Context in clear | State |
|---|---|---|---|---|
| 243r, line 1 of the recipe | כ ט(ֵ) נ · נ | κτένιν | ἔπαρον ... | fits (here) |
| same | א ט(ֵ) ה נ ט · כ ו נ | α(ὐ)θεντικόν | after it: καὶ γλύψον ἐν αὐτῷ | fits (sweep; the υ is not written) |
| same | א ה ט ו נ | ἀετόν | κρατοῦντα | fits (sweep) |
| same | א ש כ ו נ | ἀσκόν | after κρατοῦντα | fits (sweep, which also allowed ἄσπιν: there is no ι, and -ון is -ον) |
| 243r foot | כ(ַ) [מפ] ש י | καμψί | ποίησον ἕνα ... καὶ γράψον καὶ ἐν αὐτῷ | fits, one letter doubtful (here) |
| 243v, line 1 | כ(ַ) מ פ ש י א ו | καμψίου | βάλε ταῦτα πάντα μετὰ τοῦ ... ὑποκάτωθεν τῆς λεκάνης | fits (here) |
| 243v, line 13 | פ ש כ · ... | ψ..., open | ἄνωθεν δὲ ἵνα ἔχῃ ... σίτιν(ον) | open |
| 243v, line 17 (next recipe) | כ or פ (ַ), then doubtful | open | λάβε ὕδωρ ... μετὰ τοῦ | open |

"Take a genuine comb and carve on it an eagle holding a wineskin." The small box or case (κάμψα, diminutive καμψίον) is written on, and then
the spices are put under the bowl with it. The same word in two sentences, once as object and once after τοῦ, is what speaks for it. We did not find
the diminutive in a dictionary we could open.

**By the criterion no word is sure (0 of 8).** Six fit and two are open. The second copyist could not tell כ from ב or final ן from ו in this hand, and
named the א shape ע or צ, although he saw one shape recurring. A reader of Hebrew cursive could settle this quickly.

Prior reading: none found. Delatte, *Anecdota Atheniensia* I (1927) and *La catoptromancie grecque* (1932), seen as OCR text on archive.org, do not name Pal. gr. 312
as far as the text layer shows. That layer garbles or drops the Greek, so a parallel recipe is **not excluded**: his index sends *λεκανομαντεία* to
pp. 44, 45, 54, 472, 554, 586, 588, 591 and 617. We looked only at the text of pp. 54, 554, 586, 591 and 617 and saw no match. CCAG V was not opened.

## 4. Departures from the criterion

- The first copy was written down after the second had come in. Its crops had been opened before that, but it is not independent on paper.
- Both copies were made by agents of the same model family from the same small scan. No person has checked the signs.
- Where the second copy says "damaged, shape sure", the sign is counted as sure if the first agrees.
- The mu-like sign is taken as ν, since the text hand of the page writes ν that way; the second copy calls it mu.

## 5. Sources

Images: DigiVatLib, © Biblioteca Apostolica Vaticana, not reproduced here: Vat. gr. 1871, images 0336, 0337, 0372; Pal. gr. 312, images 0489, 0490.
Fetched on 27 Dec 2026 under the name `private-research-fetch/1.0`, 11 s apart (robots.txt asks 10 s).

What would help most: vol. 1 of Canart (1970) at Vat. gr. 1871, a better or ultraviolet photograph of the opening, and a reader of Hebrew cursive.
