# hess1861: Charles Hess's cipher in music, offered to Abraham Lincoln, February 1861

Status: read in part (state left to the maintainers). With Hess's own enclosed clear solution of the same message, all 18 of 18 cipher words count as read (1.000); by the key alone, 13 of 18 words (0.722) and 69 of 76 letters come out exact, and the other five words (seven letters) are Hess's own encoding slips (see "Recount of 30 December 2026").

A man in Cincinnati wrote to the President-elect to offer a cipher. By telegraph it is a string of letters. By mail
it is a piece of violin music. He enclosed a specimen in both forms and its solution, and kept back the key: "for prudential
reasons. the key is omited". The key is recovered here by setting his solution against his notes.

- **What this is:** a decipherment of the cipher text. The notes and the telegraph letters are worked out one by one, and the key is rebuilt.
- **What was known already:** the message. Hess enclosed it in clear, and the Library of Congress site carries it in the Knox College transcription. We used it to find the key; we did not read the music from nothing.
- **Who may have read it before:** Lincoln's office had the solution slip, so the message could be read in 1861. Somebody there, or anyone Hess gave his key to, may also have
  read the music itself. That is quite possible, but we have no evidence of it, and we found no earlier explanation of the key (list below).
- **The idea is older than Hess.** Ciphers that use the pitch and the length of a note go back centuries.

Contributed by Andrew Beling, with AI agents (Claude Opus 5.6), 21 December 2026. One agent recovered the key. Another copied
the telegraph lines and the music without the key. A third, who had not built the work, copied both again, checked the key and
corrected the notes. No person has checked the readings yet.

## The document

Library of Congress, Manuscript Division, Abraham Lincoln Papers, Series 1, General Correspondence: Charles Hess to Abraham
Lincoln, Cincinnati, February 1861. Four images: https://www.loc.gov/item/mal0748200/

| Image | Stamp | What it is |
|---|---|---|
| 1 | 7482 | A slip with the solution in clear |
| 2 | 7483 | Page 1 of the letter: the telegraph lines and the music |
| 3 | none seen | Page 2 of the letter, signed "Charles Hess / Box 1575" |
| 4 | 7484 | The back, with an office note: "John Hess / 1861. Cinti Ohio / Telegraph Cypher" |

- **Date.** Hess left the day blank. The Library's date, 25 February, seems to rest on a pencil "25" at the head.
- **Name.** The office note says John. The signature is clearly Charles.
- **Rights.** The item page says: "No known restrictions on use or reproduction." and "The Library of Congress's digital scans of the papers of
  Abraham Lincoln are in the public domain." The images are linked here, not copied.

Differences from the Knox College text: it prints the telegraph lines too garbled to use ("Olderhatertattfgdsdecgfefs...") and gives the music only as
"[Musical Notation]". It has "included" for *inclosed*, "a different one and having" for *a different one. each having*, and "information" for
*informations*. It leaves out Lincoln's address and the office note. The clear text of the message agrees word for word.

## How the cipher works

Each letter is one note. Two things count: its pitch, one of the five notes from C to G in the middle of the staff, and its length, one of
five. That makes 25 cells.

| | C | D | E | F | G |
|---|---|---|---|---|---|
| eighth | a | e | i | o | u |
| quarter | (b) | g | l | **t** | v |
| sixteenth | c | h | m | r | (w) |
| thirty-second | d | (j) | n | s | (x) |
| half | f | (k) | p | (q) | (y) |

Letters in brackets are predicted, not seen. The 18 others stand in his message.

- **Vowels** are the eighth notes, in order: a e i o u.
- **Consonants** run in alphabetical order, four to a pitch: bcdf on C, ghjk on D, lmnp on E, qrst on F, vwxy on G. Within each four the lengths go
  quarter, sixteenth, thirty-second, half.
- **One exception:** *t* is a quarter, where the order gives a half. Presumably *q* and *t* changed places.
- **No cell is left for *z*.**
- **Fillers.** Rests, the notes below this C, and the high C in the last bar stand for nothing. A dot does not change the letter.
- **Words.** Each word has a bar to itself, 18 in all. Three more bars hold no letters.
- **By telegraph** each note becomes two letters, pitch then length: *fq* is F quarter. The last letter of a word is doubled to show its end. He does this at 14
  of the 18 words.

**One bar worked through.** Bar 1 has, after a low C that stands for nothing:

| Note | C thirty-second | D eighth | C half | D dotted eighth | E thirty-second | C thirty-second |
|---|---|---|---|---|---|---|
| Telegraph | ct | de | ch | de | et | ct + t |
| Letter | d | e | f | e | n | d |

**He also had to write music.** The time signature is common time, and he filled his bars with care. When a letter would have made a bar too long he wrote it as a
tiny grace note, which takes no time. With the tiny notes left out, 20 of the 21 bars add up to exactly four beats. The one that does not is bar 17,
*God*, too long by a thirty-second of a whole note. There he wrote a sixteenth, *c*. A thirty-second would have been the right letter, *d*, and would
have filled the bar exactly. The copyist who had no key noted the same overrun.

This count is not fully independent. In bars 12, 18, 19 and 20 a dot, a rest or the size of a note is doubtful, and there we took the reading that fills
the bar. No letter depends on it. The other 17 bars were read as drawn, and 16 of them fill.

He claimed that it would "pass any where for what it appears a piece of music rather strange as to its melody but correct in its construction". The
bars bear out the second half. A sarabande, though, is usually in three-time, not four. As a cipher it is one sign for one letter, which a
single message of moderate length would let an expert break (our opinion).

## The slips

Seven letters differ from his solution. The four wrong letters stand the same in the music and in the telegraph lines, so they are not misreadings here.

| Word | Written | Should be | |
|---|---|---|---|
| forts | cq, *b* | ch, *f* | right pitch, wrong length |
| close | ct, *d* | cs, *c* | c and d changed |
| God | cs, *c* | ct, *d* | c and d changed the other way |
| leave | ee, *i*, at the end | de, *e* | one step too high |
| the (before "rest") | *rest* | *the* | he wrote "rest" twice (three letters) |

The telegraph lines also leave letters out: 163 of the 172 that the music calls for. All 9 differences are missing letters and none is a wrong one. *forts* lacks its t,
*mail* the end of its l, and the first *rest* its s. The first and last *the* lack only the doubled e.

## Recount of 30 December 2026

Daniel Bourdeau decided in PR #4889 that a word spoilt by the cipher clerk counts as read when it stands in a clear copy of the same message. Here Hess enclosed his own clear solution slip (`solution_hess1861.txt`, Library of Congress `mal0748200`, image 1) with the specimen message itself; it runs word for word beside the 18 cipher bars. All five slip words (*forts*, *Close*, *leave*, *the*, *God*) stand at their exact places between the same neighbours in `solution_hess1861.txt` ([clear_words_2026-12-30.tsv](clear_words_2026-12-30.tsv)).

| Text | Cipher words | By the key alone | With Hess's enclosed solution |
|---|---:|---:|---:|
| Specimen message (`hess1861`) | 18 | 13 (0.722) | **18 (1.000)** |

No image was opened for this recount; the words are verified against `solution_hess1861.txt` and `music_hess1861.tsv` by `python3 targets/hess1861/recount.py --check`. `scripts/decode.py --check`, `scripts/check.py`, and `docs/_replay.py hess1861 --check` stay unchanged and pass. The state `read in part` and `reading_review` are left as they were. No person has checked this recount.

## Why we trust the key

A key made from the answer can always be made to fit a little. These are the checks (`scripts/check.py`):

- **It has little room to fit by chance.** The 76 letters fall in 19 cells. The key gives 69 right, and no key at all could give more than 70. With the letters of the text shuffled
  20,000 times, the best possible key reached 28 on average and 37 at most.
- **Words predict each other.** Reading each word with a key made only from the other words gives 59 of 73 letters.
- **The table has an order that nobody put in.** All 13 consonants seen stand on the pitch the order gives (chance about 1 in 700 million); 12 of 13 also have the
  length. The order was noticed after the table was made.
- **The two forms agree,** as said above. That tests how a note becomes two letters. It does not test the values.

Weak points: c f g m u v each rest on one correct note. The seven predicted cells rest on the order alone, and *q* only on the odd place of *t*. The cell for *b* does
occur once, as the slip in *forts*.

## Older ciphers of this kind

The article "Music cipher" on Wikipedia (read 21 December 2026; the originals were not seen) describes a manuscript of 1432, the sermon booklets of Friar Nicholas Philip, with five
pitches and four lengths, 20 signs in all. That is Hess's plan with one length fewer. It also describes the note alphabets of Giambattista Porta. Whether Hess knew any of these is unknown.
In this repository the nearest relative is catalogue 1175, letters of the prince de Condé disguised as scores, which are unread.

## What was happening

Seven states had left the Union by the beginning of February 1861. Lincoln, elected but not yet in office, passed through Cincinnati on 12 February on his way to Washington and spoke there twice, once to a German
club (his printed speeches). He took office on 4 March. Hess's message is a policy in eighteen words: hold the federal forts in the South, close its ports, stop its mail. The war began
at one of those forts on 12 April. We found no answer from Lincoln and no other letter from Hess in the Knox College transcriptions.

## Who Hess was

From the letter: an "adopted citizen" who had lived "the greatest part of his manhood in the south" and had left it "within the last few weeks" with his family because of his oath
to the United States.

A musician of the same name fits this closely, and his life can be followed from Ghent (searched 22 December 2026).

- **Ghent and Brielle.** Born in Ghent on 5 October 1817 as Jacob Israel Hess. As a "muzykmeester" (music master) at Brielle in the Netherlands he married Johanna Maria Kluit of
  that town on 3 July 1841 (Brielle marriages 1841, no. 10, Streekarchief Voorne-Putten, https://www.openarchieven.nl/svp:4B7771E1-CD7F-330C-E053-050011AC1609). The town's register of 1840 already calls him Jean Charles.
- **Leaving.** A daughter was born in London about September 1847. When she died at Brielle on 27 March 1848 her father, "Charles Jacob Hess, Muziekmeester", was staying at Liverpool (Brielle deaths
  1848, no. 43, https://www.openarchieven.nl/svp:4B7771E4-5AE6-330C-E053-050011AC1609). His ship was not found.
- **Tennessee.** A son was born there about 1851. In 1857 the Nashville directory prints an advertisement for an "Academy of Music, No. 24 S. Vine Street", "Principal, Charles Hess", with the teaching "the same as that pursued in the
  Royal Academy in Paris"; page 106 lists him as "professor of music" (HathiTrust, uva.x000962145, pp. 21-22 and 106). In 1858 he came from Chattanooga to the Baptist Female College at Brownsville (Pamela R. Dennis,
  *Tennessee Baptist History*, Fall 2009, p. 7 and note 8).
- **Brownsville, 1860.** The census has Charles Hess, 42, "Professor of Music", born "Belgium Ghent", with Johanna M., 39, "Brielle", Mary, 17, and Charles, 16 (published transcription by Kathleen Race, *Belgians in America*; the census page was not seen).
  Wife and children match the Brielle registers.
- **Cincinnati.** No music teacher Hess in the directories of 1860 (Williams, chi.21056193, p. 160) and 1861 (machine text only). In 1862 "Hess Chas., music teacher, s.s. Coggswell al. nr. Auburn" (p. 167), in 1863 "h. Mt. Auburn" (mdp.39015069410036, p. 195). In 1868
  "Hess Charles & Son, Principals of Cincinnati Normal Academy of Music" (p. 259); the son is Charles M. A., and the boy registered at Brielle in 1844 was Charles Marie Adrien.
- **Chicago, 1870.** "Musician", 52, born in Belgium (census, same transcriber).
- **Songs and piano pieces.** "Onward row", Nashville 1856. "The volunteer's wife", Cincinnati 1861. "Put it through", with W. J. Flagg, 1863 (Online Books Page). "I dream my dream", 1855, is dedicated to a Miss Yeatman of Nashville
  (University of Louisville sheet music list).
- **"Lincoln's funeral march",** Cincinnati 1865, dedicated "to the nation" (Ford's Theatre, Remembering Lincoln, from the Library of Congress sheet music collection). It was the dirge the city band played when Lincoln's body
  reached Indianapolis on 30 April 1865, "composed expressly for the occasion by Charles Hess, of Cincinnati" (*Indianapolis Daily Journal*, 1 May 1865, in the Indiana Historical Bureau's transcription).

That these records are one man is as good as certain for Ghent, Brielle and Brownsville, and very likely for Nashville, Cincinnati and the composer.

**That this man wrote the letter is an inference.** If he did, the person who offered Lincoln a cipher in music in 1861 wrote his funeral march in 1865. Name, trade, family, the years in the South and the
date of the move all agree. "The greatest part of his manhood" fits only loosely: he had been in Tennessee about ten years and was 43. No source ties the letter or Box 1575 to him.

## Search for an earlier explanation

None found. Searched on 21 December 2026:

- Harold Holzer, *Dear Mr. Lincoln* and *The Lincoln Mailbag*, the two collections of letters to Lincoln, by word search in HathiTrust's search-only copies: "Hess" is in neither. "Cipher" is on one page of the first (p. 243, not visible) and nowhere in the second.
- HathiTrust full text, all volumes including those only searchable: "Charles Hess" with "Sarabande for the violin", and with "musical cipher": no result.
- Google Books: "Charles Hess" with "Sarabande", and "baffle the scrutiny of the most expert": no result. Two looser searches gave nothing to the point.
- The general web, about nine searches; the printed Lincoln volumes at hand; Wikipedia's article; this repository.

Not searched: newspaper databases, and the text of books on ciphers that neither service indexes. David Kahn's *The Codebreakers* was not opened; it was reached only through the two full-text services.

## Files

- `letter_hess1861.txt`: the letter. `solution_hess1861.txt`: his own solution.
- `music_hess1861.tsv`: every note and rest of the 21 bars. `telegraph_hess1861.txt`: the telegraph lines, as written and divided.
- `key.tsv`: the 25 cells, with recovered and predicted ones marked.
- `decryption_hess1861.txt`: unedited key output. `reading_hess1861.txt`: the reading, slips marked.
- `scripts/decode.py`, `scripts/check.py`, `replay.py`, `clear_words_2026-12-30.tsv`, `recount.py`.
- `audio/`: the cipher piece played on a sampled violin, and Hess's "Lincoln's Funeral March" of 1865 on a sampled piano, with sources and scripts (`audio/README.md`).

## Transcription doubts

- first note of "forts" (bar 3) - read: C quarter; checked: image, decode, transcription; a filled head with a thin stem; the telegraph line has cq. The sense wants a half note, so it is a slip.
- first note of "ports" (bar 7) - read: E half; checked: image, decode, transcription; first read C by one reader; the telegraph line has a looped e.
- half note in "defend" (bar 1) - read: C; checked: image, decode, transcription; could sit a step higher; the telegraph line has ch.
- small note before "close" (bar 5) - read: C thirty-second; checked: image, decode, transcription; could sit on D; the telegraph line has ct.
- G notes in "leave" (bar 13) and "constitution" (bar 20) - read: G; checked: image, decode, transcription; could sit a step higher; the telegraph lines have g.
- second dots in the two "and" bars (12 and 18) - read: one dot each; checked: image, decode, transcription; a second small mark follows in both, taken for a dot by one reader in bar 18 and by both in bar 12. One dot fills the bar. A dot does not change the letter.
- last rest in bar 19 - read: quarter rest; checked: image, decode, transcription; a blunt block that looks like a half rest. A quarter fills the bar. A rest carries no letter.
- second small E in "constitution" (bar 20) - read: small; checked: image, decode, transcription; a little larger than its neighbours. Small fills the bar; the letter is the same.
- D notes in bars 8 and 16 - read: D; checked: image, decode, transcription; perhaps C; fillers, so no letter depends on them.
- c of "constitution" (telegraph line 3) - read: c; checked: image, decode, transcription; blotted; the music has C sixteenth.
- c or e at ten places, and s or t in "constitution" (telegraph lines) - read: as in telegraph_hess1861.txt; checked: image, decode, transcription; the reader without the key gave both letters as possible. The second reader settled them by shape, knowing the system.
- g and q (telegraph lines) - read: g for a pitch, q for a length; checked: image, decode, transcription; Hess gives both the same shape, and the place in the pair decides.
- "Southern", "sympathizes" (letter) - read: so; checked: image, decode, transcription; perhaps "Southren" and "sympathises".

## Remaining gaps

- Cells for b, j, k, q, w, x, y - blocker: too-short; none of these letters is in the message. A second message in this cipher, or the key he offered to supply, would settle them.
- How he meant to write z - blocker: too-short; the same source would settle it.
- Whether the letter-writer is the musician - blocker: needs-physical-access; a post office box list, his naturalization record or a signed manuscript of the musician would settle it; none was found online.

Not gaps: the five words with Hess's encoding slips (*forts*, *Close*, *leave*, *the*, *God*), which stand in clear at their exact places in Hess's own enclosed solution slip (`clear_words_2026-12-30.tsv`). Only his key sheet or a second copy of the specimen could still show why he wrote those seven wrong letters.

## Escalation

- [x] siblings: the four images of the item; no other letter from Hess in the Library's transcriptions of the Lincoln Papers.
- [x] clear-pages: image 1 is Hess's own solution and is the source of the key.
- [n/a] known-keys: he kept back the key, and no other cipher of his is known.
- [x] print: Holzer's two collections, HathiTrust, Google Books and the web, as listed above.
- [x] key-rebuild: 18 letters recovered from the text, 7 predicted from the order of the table.
- [x] retry: every slip looked at again on enlarged images, in both forms.
