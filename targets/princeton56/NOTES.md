# Princeton Ethiopic MS 56, f. 22r-v: a communion chant written backwards round a table of crosses

Status: read in part (30 Dec 2026). The text is the communion chant "The hosts of the angels of the Saviour of the World", written backwards round a table of crosses. All its words but two (the first በእንተ "for the sake of" and ከመ "that") are in the passage, some only in part. Measured under fixed rules (`align.py`): 74 of 103 signs (72%) stand in pieces of the chant; shuffles of the same signs reach at most 41 (mean 23.5). The other 29 signs are single letters and pairs that cannot be placed without a second copy of this charm (see Remaining gaps). Not checked by a person who reads Ge'ez.

Princeton University Library, C0776, Princeton Ethiopic Manuscripts no. 56, "A Book of Magical Prayers With Talismanic Drawings", 35 leaves, 125 x 90 mm, dated 1800-1830 by the library: <http://arks.princeton.edu/ark:/88435/47429d885>. Images 45 and 46 = f. 22r and 22v (f. 1r is image 3; the library's own folio numbers for the drawings agree).
The library's contents list gives ff. 20r-29v as prayers for the undoing of spells, with drawings and grids. It does not mention the passage.

## Date (29 Dec 2026)

1800-1830 is the library's estimate for the whole book; it gives no reason. The passage stands between prayers on the same pages and belongs to the first making of the book as far as the images show. No year, king or metropolitan was noticed by the reader of the book. The chant itself is much older and dates nothing.

## The passage

It has almost no word dividers, and the few that stand there do not divide the words read backwards. Two lines above a table of 25 crosses (right column), two lines below it in each column, then seven lines at the top of the left column of f. 22v, up to a stop in red dots. An ordinary prayer follows.
`transcription.txt` has it as written; `decryption.txt` has every line turned round; `alignment.tsv` says which word of the chant each piece belongs to.

Best stretch, f. 22v, lines 2-5 (d2-d5), each turned round:

    ሥግሁ ድሀን ዓለም            his body; Saviour of the World
    [ን]ቅዱ[ን]ስ ወበእንተ          holy, and for the sake of
    [መ] ደሙ ክቡር ወ             his precious blood, and
    [ግወ] ንባእ ብዛሕ ቅድ[መ]       let us enter; (let us) come before

## The text

A chant of the Ethiopian communion service. The record of d'Abbadie 96, f. 151r-v, refers it to the Missal. Copies used, both in the open data of Beta maṣāḥǝft (`chant.txt`): BnF Éthiopien d'Abbadie 96, ff. 151r-v, and d'Abbadie 13 (for the end). The two copies differ in wording; d'Abbadie 13 repeats "of the Saviour of the World" after each phrase.
"angels whose curtain is of fire": our translation; the syntax is not certain.

## Checks

- Found by eye first (a model reader saw "his precious blood" and "for the sake of" backwards, without knowing the chant); then a program compared the passage with the whole corpus.
- Corpus search, runs of five consonants: the chant in d'Abbadie 96 shares 15 with the reversed passage; the passage as it stands shares at most 3 with any text, and four shuffled versions 3 to 5.
- `decode.py`, signs lying in runs that stand in the chant (reversed / as written / shuffled, mean and highest):
  runs of 5 or more 27 / 0 / 0.0, 5; of 4 or more 47 / 0 / 0.6, 9; of 3 or more 65 / 9 / 6.5, 24.
- Runs of two prove little: 85 / 49 / 45, 62. So the 87 signs of `alignment.tsv`, which include pairs and single letters placed by hand, are a proposal, not a measured reading.
- `align.py` (30 Dec 2026), the measured count: pieces of 3 or more signs, each allowed one letter of the chant left out and one shape slip from a fixed list (ሐ for ሠ, ስ for ክ, both seen in the transcription doubts below). Reversed 74 of 103, as written 27, 200 shuffles mean 23.5 and highest 41. Pieces of 4 or more: 60 / 0 / 4.1, highest 16. Pieces of 2 or more: 99 / 72 / 76.7, highest 90, so pairs are not counted. The rules let a piece match at a wrong place in the chant (b2 ውስቲ is ቀው + ክቲሁ, found at ውስተ); the shuffles have the same freedom. Output in `align_out.txt`.
- `once.py` (2 Jan 2027), a stricter question: can the chant be laid out ONCE by the pieces, with no sign and no letter of the chant used twice? Best arrangement found by integer programming (2 or more signs a piece, one slip from the same list, each piece costs one sign). Reversed: 79 of 103 signs in 25 pieces, 61 of them in pieces of 3 or more; 15 of the 26 words of the chant complete. 200 shuffles: at most 57 signs, 22 in pieces of 3 or more, and 7 words; as written 51, 9 and 6 (`once_out.txt`). So the passage is this chant once through, in pieces. The pairs inside the 79 are still partly chance; the measured count stays 74.
- Prior art: the library's description; two web searches (29 Dec 2026), which gave only the library records; nothing on this passage. The records of nos. 56 and 42 in the Beta maṣāḥǝft data do not mention backward writing.

## The order of the pieces

Taken together, the pieces cover the chant about once (some letters twice: ይቀውሙ is drawn on in a1, a2 and b2): f. 22r holds its first half, f. 22v the rest. On f. 22v the seven lines follow the chant from the second "angels" (ክት) to "his holy" (ቅድሳቱ) at the end, though inside a line the pieces sometimes stand the wrong way round (d5: ንባእ "let us enter" before ብጻሕ ቅድ "let us come before"). On f. 22r the first half of the chant is shared out over the six short lines in an order we have no rule for.

The chant falls into short pieces, as if copied from a narrow column: ራዊተ መላእ | ክቲሁ ለመድ | ሐኔ ዓለም ይ | ቀውሙ ቅድ | ሜሁ ወይኬ | ልልዎ መላእ | ክት ዘእሳት መ | ንጦላዕቱ ለመ | ድሐኔ ዓለም | ... Several lines of the passage hold the end of one such piece and the beginning of another
(b2 = ክቲሁ ለመድ + ቀው; a1 = ዓለም ይ + ሜሁ ወ; c2 = ይኬ + ዘእሳት መ; d1 = ክት + ንጦላዕቱ ለመ; d2 = ድሐኔ ዓለም + ሥጋሁ). No rule found yet that gives the order.

2 Jan 2027: inside a line the piece on the LEFT of the page is often the earlier one by about a row of the chant: a1 ዓለም ይ before ሜሁ ወ, c1 ድሐኔ before ልልዎ መላ, c2 ይኬ before ዘእሳት መ, d2 ድሐኔ ዓለም before ሥጋሁ, d3 በእንተ before ቅዱስ, d5 ብጻሕ ቅድ before ንባእ. Six such pairs and none the other way; 3 of 200 shuffles do as well (`once.py`). Suggestive, not proved.

## The page that follows

F. 23r has more strings without dividers round a diamond of letters. They are not this cipher: the right column is Arabic in Ethiopic letters, the Throne Verse (Qur'an 2:255): ማበይነእዴ ድኂ ወመኸ[ል]ፊሁም ... ቢሽኢን ሚንኬልሞሂ ኢልቢ፡ማሸ... ኵርስይ ... = *mā bayna aydīhim wa-mā khalfahum ... bi-shayʾin min ʿilmihi illā bi-mā shāʾa ... kursiyyuhu*. The left column has pieces of the same verse (... ሙሳዋቲ ..., ... ልአርዲፊማ, *al-ard*, *wa-mā*; ደንኢሁ, *ʿindahu*); not worked through. The letters in the diamond (113 cells) are not read.
F. 8v (image 18), right column, last four lines: about 25 joined signs like invented writing, among charm signs; not read, too short.

## Transcription doubts

- a1, second sign of ወስሁሚ - read: ስ; checked: image, decode, transcription; ለ is possible
- b1, ሐ - read: ሐ; checked: image, decode, transcription; the chant has ሠ
- b2, ስ before ውቀ - read: ስ; checked: image, decode, transcription; the chant has ክ, close in shape
- d1, ሳ - read: ሳ; checked: image, decode, transcription; the chant has ዕ

## Remaining gaps

- 29 signs outside the measured pieces: single letters and pairs (a1 ሚሁስወእ, b1 ሐወ and ስ, c2 ይይኪ, d3 the two ን, d5 ግወ and ብዛ, d6 ድውእ and ተ, d7 ቱስ, and others). Some are slips for signs of the chant (b1 ሐ for ሠ), some are extra or doubled; d1 ሳ for ዕ falls inside a piece that `align.py` matched at a wrong place; `alignment.tsv` proposes a place for 22 of the 38 signs outside runs of three - blocker: too-short; one or two signs cannot be placed by any test, and no second copy of this charm is known (Princeton 42, 60, 66 and the Beta maṣāḥǝft texts searched)

Open questions, not unread text: the order of the pieces on f. 22r (no rule found); whether the last two signs, ስቱ, are written forwards (ሳቱ, the end of ቅድሳቱ).

## Escalation

- [x] siblings: the book read through by a model reader (74 images; image 70 did not download); no second passage of this kind found. Princeton 42, 60 and 66 read in the same sweep.
- [x] clear-pages: the chant in ordinary writing in d'Abbadie 96 and 13.
- [x] known-keys: reversal fits; the letter exchange (täwlaṭ) is not needed.
- [x] print: the library's description.
- [x] key-rebuild: the pieces cover the chant about once, f. 22r its first half and f. 22v the rest (30 Dec 2026); f. 22v follows it line by line, with pieces inside a line sometimes swapped; f. 22r has no rule found.
- [x] retry: fixed-rule alignment with controls (`align.py`, 30 Dec 2026), 74 of 103 signs; Princeton 42, 60 and 66 searched for a second copy, none.
