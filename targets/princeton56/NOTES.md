# Princeton Ethiopic MS 56, f. 22r-v: a communion chant written backwards round a table of crosses

Status: in progress (29 Dec 2026). The method and the text are known: the communion chant "The hosts of the angels of the Saviour of the World", written from right to left. 65 of 103 signs (63%) stand in runs of three or more that are in the chant; with single letters and pairs placed by hand 87 (84%), but that figure is soft (see Checks). Under the 80% bar, so no write-up yet. Not checked by a person who reads Ge'ez.

Princeton University Library, C0776, Princeton Ethiopic Manuscripts no. 56s, "A Book of Magical Prayers With Talismanic Drawings", 35 leaves, 125 x 90 mm, dated 1800-1830 by the library: <http://arks.princeton.edu/ark:/88435/47429d885>. Images 45 and 46 = f. 22r and 22v (f. 1r is image 3; the library's own folio numbers for the drawings agree).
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
- Prior art: the library's description; two web searches (29 Dec 2026), which gave only the library records; nothing on this passage. The records of nos. 56 and 42 in the Beta maṣāḥǝft data do not mention backward writing.

## The order of the pieces

The chant falls into short pieces, as if copied from a narrow column: ራዊተ መላእ | ክቲሁ ለመድ | ሐኔ ዓለም ይ | ቀውሙ ቅድ | ሜሁ ወይኬ | ልልዎ መላእ | ክት ዘእሳት መ | ንጦላዕቱ ለመ | ድሐኔ ዓለም | ... Several lines of the passage hold the end of one such piece and the beginning of another
(b2 = ክቲሁ ለመድ + ቀው; a1 = ዓለም ይ + ሜሁ ወ; c2 = ይኬ + ዘእሳት መ; d1 = ክት + ንጦላዕቱ ለመ; d2 = ድሐኔ ዓለም + ሥጋሁ). No rule found yet that gives the order.

## The page that follows

F. 23r has more strings without dividers round a diamond of letters. They are not this cipher: the right column is Arabic in Ethiopic letters, the Throne Verse (Qur'an 2:255): ማበይነእዴ ድኂ ወመኸ[ል]ፊሁም ... ቢሽኢን ሚንኬልሞሂ ኢልቢ፡ማሸ... ኵርስይ ... = *mā bayna aydīhim wa-mā khalfahum ... bi-shayʾin min ʿilmihi illā bi-mā shāʾa ... kursiyyuhu*. The left column has pieces of the same verse (... ሙሳዋቲ ..., ... ልአርዲፊማ, *al-ard*, *wa-mā*; ደንኢሁ, *ʿindahu*); not worked through. The letters in the diamond (113 cells) are not read.
F. 8v (image 18), right column, last four lines: about 25 joined signs like invented writing, among charm signs; not read, too short.

## Transcription doubts

- a1, second sign of ወስሁሚ - read: ስ; checked: image, decode, transcription; ለ is possible
- b1, ሐ - read: ሐ; checked: image, decode, transcription; the chant has ሠ
- b2, ስ before ውቀ - read: ስ; checked: image, decode, transcription; the chant has ክ, close in shape
- d1, ሳ - read: ሳ; checked: image, decode, transcription; the chant has ዕ

## Remaining gaps

- 38 signs outside the runs of three or more; 22 of them have a proposed place in `alignment.tsv`, 16 have none. Some may be slips for signs of the chant (ስ for ላ, ስ for ክ, ሳ for ዕ), others are extra - blocker: workable; needs another copy of the same charm
- the order of the pieces on f. 22r and in the first line of f. 22v - blocker: workable; perhaps the scribe copied from a page laid out differently

## Escalation

- [x] siblings: the book read through by a model reader (74 images; image 70 did not download); no second passage of this kind found. Princeton 42, 60 and 66 read in the same sweep.
- [x] clear-pages: the chant in ordinary writing in d'Abbadie 96 and 13.
- [x] known-keys: reversal fits; the letter exchange (täwlaṭ) is not needed.
- [x] print: the library's description.
- [ ] key-rebuild: a rule for the order of the pieces.
- [ ] retry: compare with other books of the same kind (Princeton has more).
