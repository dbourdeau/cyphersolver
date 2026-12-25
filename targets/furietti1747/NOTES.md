# Giuseppe Alessandro Furietti to Luigi Gualterio, Archbishop of Myra, Rome 1746-1747: the nine cipher items of BL Add MS 20681 photographed in DECODE, read with the volume's own key sheet (DECODE R8371)

**Decipherings of the time exist, and have not been read here.** The British Library catalogue describes the volume as
"in cipher, with decipherings, and a key prefixed". DECODE photographed the key and the cipher leaves, not the
decipherings. Slivers of ordinary writing show at the edges of some photographs and through the paper of the last
leaf, and they appear to be those decipherings (below). Everything here was read from the cipher with the key sheet of
the time: a reading with a key from the archive, not a break.

Status: in progress. Read in part: 2,006 of 2,108 cipher words (95.2%) by the count this folder has always used;
1,881 of 2,108 (89.2%) if only words that the key gives as they stand are counted. All nine DECODE cipher records of
the volume (R8374-R8382) are covered. Four of the nine are below 95%.
Key state: key sheet of the time (DECODE R8371), transcribed twice and applied unchanged; nothing added or corrected.
DECODE permission: Beáta Megyesi (DECODE, Stockholm University) wrote to Andrew Beling by email on 10 Dec 2026, in
answer to his question whether he might put his transcription of a DECODE key (R5075) in this repository: "You can
upload your transcription of the key. Actually all transcriptions are open access in the database." The key
transcription here (R8371) is ours, made from the DECODE photograph; the photographs themselves are not included.

## How the cipher works
The writer replaces letters, syllables and common words by figures. Two-digit numbers stand for letters (often two
numbers for one letter) or for short words and syllables; four-digit numbers that begin with 5 stand for whole words;
the figure 4, written like a crossed H, never belongs to a letter: alone or doubled it means nothing, and in groups
such as 494 it marks a full stop. Everything is written without spaces. The opening of R8377, code by code:

| cipher | 97 | 67 | 93 | 39 | 90 | 86 | 19 | 93 | 20 19 90 09 87 97 28 23 27 | 07 67 | 93 | 5520 | 03 19 27 89 | 60 5029 | 09 11 97 | 5215 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| value | l | u | di | e | n | z | a | di | p a n c a l i e r | f u | di | 5 | qu a r ti | d HORA | c o l | PAPA |

*L'udienza di Pancalier fu di 5 quarti d'hora col Papa*: "Pancalier's audience with the Pope lasted an hour and a
quarter." The clerk also bends a code word to the form he needs by writing the new ending after it: 5062 (QUESTO) + 19
(a) = *questa*; 5018 (COSÌ) + 19 (a) = *cosa*.

## What was happening
In 1746-1747 the War of the Austrian Succession was in its last years. Giuseppe Alessandro Furietti, a prelate of the
Roman curia, wrote from Rome to Luigi Gualterio, papal nuncio at Naples (writer, recipient and dates are from the
British Library catalogue; the offices are general knowledge, not checked against a source here). The letters are
curial news in confidence. Their recurring subjects are whether the Pope (Benedict XIV) will recognise the Emperor
(Francis I) and at what price; the quarrel of Naples with its archbishop, Cardinal Spinelli; the change of ministers
at Naples, where Salas is to be replaced by Fogliani; and Spanish help to the Prince of Wales, that is, Charles Edward
Stuart, who was in Scotland from the summer of 1745 to September 1746. The identifications of persons are inferences
from time and place, not statements of the letters.

## What did not go to plan (read first)
- **A code in the first version of this folder was misread, and with it a sentence.** R8376 L11 was given as "Questo
  Austria è [...]" and glossed "this is essential for Austria". The code is 5081 (Articoli), not 5082 (Austria): the
  last sign is the clerk's footed 1. A reader who saw only a strip of the photograph, without key or context, read 1
  as well. The sentence is probably "Questo articolo è essenziale", "this article is essential". Austria is not in it.
- **Other places of the first version are corrected.** R8374 L15 "pare così stravagante" is *pare cosa
  stravagante* (the cipher has COSÌ + a). R8380 L08 has *su ciò* and *Là*, straight from the key, where the first
  version had holes. R8376 *ricordatevi*, *avete* and R8380 *contenti*, *mio*, *ritirarsi* have one digit of the
  clerk's wrong and are counted under the README's one-digit rule, which the first version did not apply. R8380
  *questa* loses its count, because the clerk wrote no *a*.
- **The frozen decoder had a bug** (first three letters). `verification/test/freeze/decode.py` treated every
  transcription line that begins with the cipher sign `#` as a page heading and skipped it: 11 of the 72 lines were left
  out of the registered measurement. The test passed without them. The decoder used since fixes only that line
  (`verification/test/v2/decode.py`).
- **The frozen script and the frozen protocol disagree on one setting**: word length 4 in `PROTOCOL.md`, 3 in the
  script. Both were run, and both pass.
- **The six further letters had no stamped test of their own.** The key had already passed on the first three. The
  check for all nine is `docs/_validate.py` (below), run after the reading.
- **Independent check, 24 Dec 2026.** An AI agent that had no part in the reading transcribed 24 lines blind from the
  photographs (780 signs; four differ, none of them a sure error here) and looked at all 77 words that rest on a sign settled on the photograph
  or on a one-digit slip. "Ma" (R8382 L23) could not be settled and is now a hole. The margin over 95% is three words;
  without the class `ending` the count would be 1,950 (92.5%).
- **Several signs were settled after decoding had shown that something was wrong**, so there was a risk of seeing what
  the sense wanted. Those strips, with others where nothing was at stake, were given to a reader who had neither key
  nor context; where that reader did not agree (*trovandolo*, R8377 L56) the word stays a hole. In the counts these words are kept apart (class `image`).

## Documents
British Library, Add MS 20681: "Letters of [Giuseppe Alessandro Furietti] to L. Gualterio, Archbishop of Myra,
relating to political affairs", 25 Jan 1746 - 1 Aug 1747, Italian, "in cipher, with decipherings, and a key
prefixed" (searcharchives.bl.uk). DECODE records 8371 and 8374-8382, entered 20 Sep 2024. "Undated" means no date was
seen on the photographed pages. A DECODE record may hold pieces of several letters.

| DECODE | leaves | date | subject |
|---|---|---|---|
| R8371 | key | [1746-1747] | key sheet: `key.tsv`, `KEY.md` |
| R8374 | 3r | undated; runs on into R8375 | Prince of Wales; departing nuncios |
| R8375 | 3v-4r, 6r-v, 8r | undated | recognition of the Emperor; Parma and Piacenza; Salas |
| R8376 | 10r | undated, end of a letter | Acquaviva; Camerino |
| R8377 | 12r-13r, 15r | undated | Pancalier's audience; Valenti's dinner |
| R8378 | 18r, 20r-v, 22r-v, 24r-v | "25 del 1746" (month not read) | Salas and Fogliani; Castro; Piazza di Spagna |
| R8379 | 26r-27r, 29r, 30r, 32r, 34r, 35r, 36r | undated | Prince of Wales; Vienna; change of ministers |
| R8380 | 38r-v | Rome, 1 August 1747 (clear) | Carvajal; concordats |
| R8381 | 40r-v | undated | Spinelli and Sant'Angelo a Nido |
| R8382 | 42r-43r | undated | the French demand for a promotion of cardinals |

### Where the decipherings are
The photographs give a leaf-by-leaf clue. The cipher leaves photographed are 3-4, 6, 8, 10, 12-13, 15, 18, 20, 22, 24,
26-27, 29-30, 32, 34-36, 38, 40 and 42-43. The leaves between them were not photographed, and what can be seen of
three of them is ordinary writing that follows our reading of the leaf before:
- **f. 23**, a strip above the top edge of f. 22r (photograph 38761): "Aquaviva ha do[...] [...]ilia". Our R8378 L45
  has "Aquaviva à domandato sicuramente di andar in Sicilia".
- **f. 25**, above the top edge of f. 24r (38763): "[...]liani è giunto a". Our R8378 L76 has "Fogliani è giunto a
  [Madrid]"; the name of the place is cut off.
- **f. 44**, showing through the blank half of f. 43r (38784): "[...] sostanza è che il [...]", "[...]nghilterra è
  p[er] l'Abb[ate]", "nominato dalla". Our R8382 L23-L25 has the same words.

These scraps were read by someone who knew the text they were expected to match. A second reader without that knowledge
confirmed only "-viva" on f. 23 and "è che", "nom[...]" and "Dalla" on f. 44. They are not used in any count. The likely
leaves are therefore 5, 7, 9, 11, 14, 16-17, 19, 21, 23, 25, 28, 31, 33, 37, 39, 41 and 44 (inferred, except the three
seen in part).

## Cipher and key
A two-part nomenclator in figures (`KEY.md`): letters with one or two two-digit homophones, 29 two-digit syllables and
short words, about 300 four-digit code words beginning with 5, and the figure 4 reserved for nulls (4, 44, 464, 474,
484) and signs (434 colon, 494 full stop, 404 new paragraph; the letters also use 424, probably the sheet's "Parentesi
4?4"). The clerk's 1 has a foot and is easily taken for 2, his 2 has a wide arch and sometimes a long opening stroke
from below the line, and his 8 ends in a raised tip that can come loose and leave something like a 5. His commonest
slip is 62 (g) for 61 (te).

## How it was read
1. **Key.** Transcribed twice from the DECODE photograph, the second reader blind; settled on enlarged crops
   (`KEY.md`, `verification/keyA/`, `verification/blind_helper/key_B.tsv`).
2. **First three letters** (R8374, R8376, R8380), 11 Dec 2026. Transcribed twice, then a **frozen test before any letter
   was decoded** (`verification/test/freeze/PROTOCOL.md`, stamped by DigiCert's RFC 3161 service, 11 Dec 2026 19:16:00
   GMT): share of decoded letters covered by Italian words of 4 letters or more, against 1,000 keys with shuffled values.
   Registered result 0.580 over 817 letters; shuffled keys mean 0.189, maximum 0.294; pass mark 0.45 and above all
   1,000. With the page-heading bug fixed, after the test: 0.585 against a maximum of 0.322
   (`verification/test/result/RESULT.txt`). A cold check by a second AI agent followed the same day.
3. **R8381**, 12 Dec 2026. A second reader transcribed both pages from the photographs before opening the first
   transcription or the key; the two agreed on 1,059 of 1,066 signs.
4. **R8375 and R8382, then R8377-R8379**, 20 Dec 2026. Each page was transcribed by two readers who did not see each
   other's text until both were fixed, without the key; differences were settled on the photographs. For R8377-R8379,
   212 of 268 lines agreed outright.
5. **This revision**, 24 Dec 2026. About 45 disputed or important places were looked at again on the photographs, and 37
   strips were read by a reader without key or context (above). Every word of the nine letters was then put in one table
   (`words.tsv`) and recounted.
6. **Reading.** The decryptions (`decryption_*.txt`) are the unedited output of `key.tsv`. The readings divide them into
   words. Nothing in the key was changed to make a word read.

`docs/_validate.py` on all nine letters: 7,001 tokens, reading -2.130 per letter; random keys -4.924; a key fitted to
shuffled cipher at best -3.250. Verdict: pass.

## Counts
`count_words.py` checks every row of `words.tsv` against `key.tsv`, the transcriptions and the readings, and writes
`COUNTS.json`. Words in clear are not counted. It gives two figures, which should not be mixed:
- **strict**: only words that the key gives as they stand, with no doubtful sign;
- **convention**, the count this folder has used from the start and the one in `profile.json`: strict, plus words with a
  sign settled on the photograph (43), code words with a new ending as in *questa* (56), and words with a single wrong
  digit under the README's rule of 14 Nov 2026 (27). Each such word is listed at the foot of its reading file.

| letter | cipher words | strict | share | convention | share | holes |
|---|---|---|---|---|---|---|
| R8374 | 60 | 53 | 88.3% | 58 | 96.7% | 2 |
| R8375 | 241 | 215 | 89.2% | 229 | 95.0% | 12 |
| R8376 | 58 | 50 | 86.2% | 52 | 89.7% | 6 |
| R8377 | 315 | 289 | 91.7% | 308 | 97.8% | 7 |
| R8378 | 436 | 386 | 88.5% | 412 | 94.5% | 24 |
| R8379 | 571 | 511 | 89.5% | 541 | 94.7% | 30 |
| R8380 | 101 | 88 | 87.1% | 97 | 96.0% | 4 |
| R8381 | 141 | 128 | 90.8% | 137 | 97.2% | 4 |
| R8382 | 185 | 161 | 87.0% | 172 | 93.0% | 13 |
| all | 2,108 | 1,881 | 89.2% | 2,006 | 95.2% | 102 |

Holes are words on a code whose last digit is in the key sheet's fold (*Napoli*, *lettera*, *occasione*), words
where the clerk left something out (*cond{+o}tta*), whole-word groups that are wrong, and runs that fall out of step.
Longer changes of ending (*grandissimo* from GRANDE + ISSIMO) are holes too. The total passes 95% only by the second
count and by a narrow margin; R8376, R8378, R8379 and R8382 do not pass it by themselves.

## What the letters say
- **R8374 and R8375.** The Spaniards are helping the Prince of Wales in earnest; whether the French will, the writer would
  not swear. Paolucci and Stoppani are fuming at having to leave. The Pope will surely recognise the Emperor. The Queen
  of Spain has ordered that Parma and Piacenza be taken in her name, not in that of the Infante Don Philip. Acquaviva
  has lost the sight of one eye. The removal of Salas is settled between the King and his mother.
- **R8376.** Acquaviva's endless lies have been exposed in Spain and in Rome, over the governorship of Camerino and
  Spoleto. Salas is thinking of the change; an article (not named) is essential.
- **R8377.** Pancalier, who speaks for the Emperor, has an audience of an hour and a quarter. The Pope complains of the
  wrongs done him by Vienna and says the wound between the two courts was opened in Rome. The writer tells him he would
  have put it right in his place. Valenti three times invites Pancalier and a Cardinal Alessandro (perhaps Alessandro
  Albani) to dinner; they plead Friday, and then a headache.
- **R8378.** Salas will leave and Fogliani will come. The dispute over Castro and Ronciglione is being settled. Acquaviva
  wants to go to Sicily, to leave Rome with honour. "We shall never do anything good with an inconstant Pope who has no
  system in affairs." The writer cannot understand the recipient's silence on the events of Piazza di Spagna.
- **R8379.** Spain had promised the Prince of Wales help once he had landed in Scotland; the writer has
  no news that the French have sent him help (L62-L63; at L53 "the French have sent 4 ships and" breaks off at the foot of a page), and in the winter they will seek peace, and unless God intervenes he will be sacrificed. The Queen of
  Hungary's request that Mellini be promoted as a preliminary has been refused. Acquaviva is giving up Spain's affairs.
- **R8380** (Rome, 1 August 1747). Carvajal is master of Spain; the King of Naples must be prudent. Rome thinks only of
  new concordats, the ruin of the Holy See: one with Florence, one coming with Naples (a code in the fold), which would
  reduce the bishops to their state in Venice.
- **R8381.** The Pope thinks Spinelli could have spared much heat in the affair of Sant'Angelo a Nido, will not accept his
  resignation, disapproves of excommunication, and wants to mend the King's ordinance by gentle means.
- **R8382.** The King of France demands the promotion of the cardinals named by the Crowns without waiting for a seventh
  vacancy. No embarkation for the Kingdom will leave Trieste. The Queen of Spain was treating in secret, and Noailles
  has left to prevent it.

## Who read these letters before
Someone at the time deciphered them, probably in Gualterio's office; those decipherings are in the volume (above). No
modern reading or edition was found: DECODE has status N/A and no transcription attached, nothing was found upstream
beyond this folder, and a web search for Furietti's letters to Gualterio found only the catalogue entries (11 Dec 2026).
Satoshi Tomokiyo's pages on Cardinal F. A. Gualterio's ciphers and on George Lasry's solutions do not mention this volume
(checked 11 Dec 2026). The first three letters were published in this folder on 12 Dec 2026.

## Transcription doubts
Signs that matter to a word are listed at the foot of each reading file. The main ones:
- 5081 or 5082 (R8376 L11) - read: 5081; checked: image, decode, transcription; the last sign has no arch, unlike the 2 on either side; the blind strip reader read 1.
- 20 19 or 20 99 (R8375 L30, Stoppani) - read: 20 19; checked: image, decode, transcription; upright without a tail; the blind strip reader agreed.
- 5281 or 5781 (R8375 L14, sempre) - read: 5281; checked: image, decode, transcription; arched top; the blind strip reader agreed.
- 28 or 25 (R8375 L24, Filippo), 18 or 15 (R8377 L24 aggiunse, L62 Congregazione) - read: 8; checked: image, decode, transcription; the raised tip of the 8 stands apart; the blind strip reader read 8 each time, 5 as the alternative.
- 26 or 1 26 (R8377 L55) - read: 26; checked: image, decode, transcription; one long opening stroke; the blind strip reader read one figure.
- 93 struck once or twice (R8378 L13) - read: 93 struck and written again; checked: image, decode, transcription; a stroke runs through the 9 into the blotted 3; the blind strip reader agreed with some doubt.
- 5265 or 5263 (R8382 L34, Regno) - read: 5265; checked: image, decode, transcription; the blind strip reader read 5.
- 60 or 86 (R8379 L55, credo) and 88 or 58 (R8379 L44, preliminare) - read: 60, 88; checked: image, decode, transcription; ink showing through the paper, and an open loop.
- 98 or 95 (R8382 L23, Ma) - read: 98; checked: image, decode, transcription; the paper is broken there, and only the lower part and the raised tip of the figure remain.
- 62 or 61 (R8375 L45; R8376 L13, L14; R8377 L13; R8380 L08; R8381 five times; R8382 L07, L08) - read: 62 as written in the transcriptions, the word counted under the one-digit rule; checked: image, decode, transcription; some of them could be the clerk's footed 1, in which case there is no slip.
- 01 or 02 (R8376 L09) - read: 01 (che); checked: image, decode, transcription; same footed 1 as in 1078 on that line.
- a lone 9 (R8376 L12; R8379 L03; R8381 L22) - read: as written; checked: image, decode, transcription; the run is out of step there and the words are holes.

## Remaining gaps
- The decipherings of the time (probably ff. 5, 7, 9, 11, 14, 16-17, 19, 21, 23, 25, 28, 31, 33, 37, 39, 41 and 44) are not photographed in DECODE; they would settle nearly every hole below - blocker: needs-physical-access.
- Codes whose last digit is in the binding fold of the key sheet (5173-5208), or whose time word is hidden: Napoli, Napolitani, lettera, lettere, Madrid, Italia, Inghilterra, Inglesi, necessaria, negozio, occasione, Nunziatura, ministro, ministero, medesima, mese, mesi, giorni; the order of the sheet fits 5191 Medesimo and 5193 Ministri, but the figures themselves are hidden; a photograph of the key sheet with the fold opened would settle them - blocker: needs-physical-access.
- Words where the clerk dropped, doubled or misplaced a figure (condotta, fermezza, creduto, credere, strade, Ensenada and the like), and runs out of step at R8376 L12, R8379 L03 and L21, R8381 L22, R8382 L37; the cipher alone cannot supply what is missing, the decipherings can - blocker: needs-physical-access.

## Escalation
- [x] siblings: the key sheet and all nine letter records of the volume on DECODE (R8374-R8382) read.
- [x] clear-pages: all 34 photographs of the volume searched for decipherings, edges and show-through included: slivers on three, no full page.
- [x] known-keys: the volume's own key sheet applied unchanged under a frozen, time-stamped test (pass).
- [ ] print: British Library catalogue read; a web search for an edition of Furietti's letters to Gualterio found none (11 Dec 2026); no printed calendar of the Naples nunciature for 1746-1747 was searched.
- [ ] key-rebuild: not needed for the groups that read; the fold digits need the volume itself.
- [x] retry: every open word was tried again on the photographs or on the figures on 20 and 24 Dec 2026; what is left is in Remaining gaps.

## Open avenues
Photographs from the British Library of the key sheet with the fold opened and of the leaves listed above. A search of
printed calendars of the Naples nunciature.

## Sources and credits
- Key sheet and letters: British Library Add MS 20681, photographed in the DECODE database (de-crypt.org), records
  8371 and 8374-8382, entered 20 Sep 2024 (contributor not named on the records). Images are not included here.
- British Library catalogue entry for Add MS 20681 (searcharchives.bl.uk), for writer, recipient and dates.
- Work: Andrew Beling (ajbeling), with AI agents: pairing, transcriptions of key and letters, frozen test, readings,
  checks. No person has checked the transcriptions, the key or the reading.
