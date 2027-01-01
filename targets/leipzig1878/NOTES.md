# Felix, Annchen and Mox: seven enciphered private notices in the Leipziger Tageblatt, 5 February to 23 March 1878

Status: read in part (27 Dec 2026; the March notices 26 Dec 2026). 140 of 154 cipher words (90.9%) are given by the key exactly as
printed. The other 14 have a wrong or missing letter in the print; each is legible and is read after a marked correction. With the
corrections all 154 words are read. The project's count takes a corrected word as a hole, so 140 of 154 is the figure used here. Key
state: recovered from the ciphertext alone (from the notices of 22 and 23 March; the same key reads the other five unchanged).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**The March notices were read in 1878.** The notice of 23 March, signed Mox, answers that of 22 March in the same cipher and says that
"others too can decipher your writing". On 24 March the editor wrote that the key had probably been found already by several people. No
printed decipherment of the time was found. No modern publication was found in our searches (Prior art). Who read the four February
notices at the time is not known.

## The notices

| Issue | Place | Words | As the key gives them | Corrected | Share without the corrected words |
|---|---|---|---|---|---|
| 5 February 1878 | p. 632, lower part, third column | 20 | 20 | 0 | 100% |
| 10 February 1878 | p. 726, first column | 22 | 21 | 1 | 95.5% |
| 17 February 1878 | p. 854, right-hand column | 13 | 11 | 2 | 84.6% |
| 22 February 1878 | p. 942, narrow middle column | 22 | 22 | 0 | 100% |
| 15 March 1878 | p. 1342, column 3 | 26 | 23 | 3 | 88.5% |
| 22 March 1878 | p. 1476, column 2 | 9 | 9 | 0 | 100% |
| 23 March 1878 | third supplement, first page (p. 1493), column 3 | 42 | 34 | 8 | 81.0% |
| All | | 154 | 140 | 14 | 90.9% |

The notice of 17 February has 13 words and two holes, so it is "read" by the short-text floor of the README Conventions.

By letters: 829 of the 840 printed letters that have a key value are right as they stand by `docs/_replay.py` (left-out letters and three
capital Js are not in the 840). Four names cut short with stars or dots are not counted as words, read or unread; counted as unread they
would make it 140 of 158. The time "2 3/4" on 22 February is in clear and is not counted.

## How the cipher works

Vowels and consonants are moved separately. Each vowel is replaced by the next vowel (a e i o u, then a again). Each consonant is
replaced by the next consonant (b c d f g h k l m n p q r s t v w x y z, then b again). The letter j is not in the series: h goes
straight to k. Word division, stops and capitals are kept, which makes the cipher look like a strange language. One worked line, the
opening of 15 March:

| clear | A n n c h e n | B e s t e n | D a n k | f u e r | l i e b e n | B r i e f |
|---|---|---|---|---|---|---|
| cipher | E p p d k i p | C i t v i p | F e p l | g a i s | m o i c i p | C s o i g |

To read, go one step back. `key.tsv` has all 25 letters. Umlauts are written out (*fuer*, *Kuesse*, *oeffentlich*) and ß is sz (*dasz*,
*Grusz*) in Mox's notice and ss in Felix's of February (*suesse*, *gruesst*). Fächer, a fan, is spelled *Fecher*.

The words that need no correction show 23 of the 25 letter pairs. The cipher letters r and z never occur, so there is no q or y in the
clear text; their values follow from the rule only. A small j never occurs. A capital J stands four times where the rule asks for capital
I (10 and 17 February, 22 March). The two capitals were often one letter in German print and hand. J has no value in the key all the same,
so the two words with it (*Jmvisp*, *EJPPDKJP*) are counted as holes. The J of 22 March is dealt with under "The names".

## Slips of the print

In every case the wrong letter is what the newspaper prints. It cannot be decided whether the writer or the compositor made the slip.

| Notice | Printed | Key gives | Meant | Needed | What is wrong |
|---|---|---|---|---|---|
| 10 February | Jmvisp | Jltern | Eltern | Imvisp | J for I |
| 17 February | EJPPDKJP | AJNNCHJN | AENNCHEN | EIPPDKIP | J for I, twice |
| 17 February | Hoi | Gie | Wie | Xoi | H for X |
| 15 March | Covoi | Bitie | Bitte | Covvi | o for v |
| 15 March | femov | dalit | damit | fenov | m for n |
| 15 March | tdxesbip | scwarzen | schwarzen | tdkxesbip | k left out |
| 23 March | Qgav | Pfut | Pfui | Qgao | v for o |
| 23 March | opcotlsiv | inbiskret | indiskret | opfotlsiv | c for f |
| 23 March | fiap | deun | dein | fiop | a for o |
| 23 March | fudh | docg | doch | fudk | h for k |
| 23 March | gasdkees | furchaar | furchtbar | gasdkvces | v left out, e for c |
| 23 March | ipvboggasp | entziffurn | entziffern | ipvboggisp | a for i |
| 23 March | ep | an | in | op | e for o |
| 23 March | Wassodkvaph | Vurrichtung | Verrichtung | Wissodkvaph | a for i |

*Furchtbar* is printed without a fault on 22 March, in the notice Mox is quoting. *An* for *in* is corrected by sense: "an" is a word, but
the idiom is *in Zukunft*, "in future".

## What the notices say

German with the corrections marked: `reading_<date>.md`. English: `translation_<date>.md`.

- **5 February (a Tuesday).** "To my sweet bride: Annchen Iaberin" (probably Jaber, see "The names"). "How did Sunday agree with you?" Felix sends a thousand greetings and
  kisses and signs "Ever yours". *Braut* was, and is, also the word for a fiancée.
- **10 February (a Sunday).** "Have your parents found and read the letter? How did 'Saturday' agree with you?" He asks for an answer by
  letter on "Monday".
- **17 February (a Sunday).** "How did 'Thursday' agree with you?" He asks urgently for an answer by letter.
- **22 February (a Friday).** "How is my brother-in-law? Better, I hope!" They are to meet again on "Sunday" afternoon (24 February)
  at the Petersbrücke, at "Polich", at a quarter to three. If the two were engaged, the "brother-in-law" may be her brother. That is a guess.
- **15 March (a Friday).** Felix thanks Annchen for her letter, asks her to fetch him that evening so that he can give her "the black fan",
  and adds: "But do come up! A million kisses!"
- **22 March.** "Annchen ....... Ich habe furchtbar steif. Komme. Felix, Wolfram v E.......ch." Word for word: "I have terribly stiff.
  Come."
- **23 March.** A stranger answers in the same cipher: "Ugh, how indiscreet! If you like loving your Annchen, you surely need not
  tell her in public that you [are] terribly stiff. Others too can decipher your writing. So be more careful in future." He or she
  greets both, wishes them "gute Verrichtung" and signs Mox.

**The sense of *steif*.** Most likely Felix says that he has an erection. This is an inference. It rests on the reply, which calls the
notice indiscreet, and on the editor's ban, which speaks of "most vulgar expressions". Grimm's dictionary records *steif* "besonders vom
männlichen gliede" (of the penis in particular) and, in older student slang, *steife gedanken* for lustful thoughts; it also has the senses
stiff in the limbs and, in Low German, drunk
([Deutsches Wörterbuch, "steif"](https://www.dwds.de/wb/dwb/steif)). The phrase *steif haben* without an object was not found there in
the part read. *Gute Verrichtung* means success in what one has to do; a double meaning is a guess.

## The names

- **Annchen Iaberin.** The notice of 5 February prints the surname in full: *Oecisop*, by the key *Iaberin*. It has seven letters and
  begins with O, and so it fits the two cut forms of March, O and six stars on the 15th and seven dots on the 22nd. The three places
  support each other. J is not in the cipher, and the writer seems to have written I for it: *Jaberin*, that is Jaber with the old
  feminine ending *-in*, "Miss Jaber". The form Jaber is an inference; the letters *Iaberin* are what the key gives. In February her first
  name is spelled both *Aennchen* (5, 10 and 17) and *Annchen* (22).
- **Wolfram v. E.......ch.** On 22 March the print has a capital J, seven dots and *dk*. J is not a letter of this cipher; it stands
  for capital I, as was common in German print and hand, and I gives E. *dk* gives *ch*. E, seven letters and *ch* fit Eschenbach:
  Felix signs, it seems, as Wolfram von Eschenbach, the medieval poet, as a joke. That is an inference. On 23 March the print has E,
  eight dots and *dk*: Mox seems to have left the E in clear (by the rule it would give A), and one dot is too many for Eschenbach.
- **Mox.** *Nuy* gives Mox, and the print is clear. Max would be *Ney*. That Mox is a slip for Max is a guess.

Nobody has been identified.

## What was happening

**The paper.** The *Leipziger Tageblatt* was founded in 1807; from 1833 it was the official gazette of the city council and the main
advertising paper of Leipzig ([Wikipedia](https://de.wikipedia.org/wiki/Leipziger_Tageblatt)). It appeared daily
([Deutsche Digitale Bibliothek](https://www.deutsche-digitale-bibliothek.de/newspaper/2843668-4)). The masthead of 15 March 1878 calls it
"Organ für Politik, Localgeschichte, Handels- und Geschäftsverkehr" (for politics, local history, trade and business) and says that it
comes out at half past six in the morning in 15,300 copies.

**What a notice cost.** The same masthead asks 20 pfennigs for a line of small type ("Inserate 5gesp. Petitzeile 20 Pf."), more for larger
type, with no discount and payment in advance or collected by post. Felix's six lines of 15 March would come to at least 1.20 marks at that rate. That is our
arithmetic; the bold type may have cost more. A single copy of the paper cost 25 pfennigs.

**The column.** The notices stand among lost umbrellas, club meetings, birthday jokes and other private messages, mostly in clear. On 14 March
(image 11): "A...! Muß Dich heute sprechen, erwarte Dich zur best. Stde. Nähe d. Pleißenburg. G...." ("Must speak to you today, expect
you at the arranged hour near the Pleissenburg"). On 8 March (p. 1210): "Blauer Domino. Besten Dank für den unverdienten
Veilchenstrauß! Wollen Sie sich denn aber wirklich auch jetzt noch nicht demaskiren? D." ("Blue Domino. Many thanks for the undeserved
bunch of violets! But will you really not unmask even now?"), three days after Shrove Tuesday. On the pages we
looked at (listed under Escalation) we found only these notices in cipher.

**The meeting place.** A carnival committee's advertisement of 17 February (p. 854, the page of Felix's third notice; read on the scan)
says that tickets can be had from the watchmaker Otto Meinhardt, Petersbrücke. "Polich" is not explained in the notice. A large
clothing house of August Polich stood later at Schloßgasse 1-5 ([Leipziger Zeitung, 2021](https://www.l-iz.de/bildung/zeitreise/2021/03/das-ende-eines-leipziger-kaufhauses-im-ns-staat-das-modenhaus-august-polich-378698)).
That Felix means an earlier shop of that name is a guess; where the firm was in 1878 was not checked.

**A custom of the time.** Klaus Schmeh writes of enciphered newspaper notices that there were
thousands in the nineteenth century and that the subject has hardly been studied
([2014](https://scienceblogs.de/klausis-krypto-kolumne/2014/11/15/verschluesselte-zeitungsanzeigen-teil-2-eine-mysterioese-anzeigenserie/)),
and that most were written by lovers looking for a secret way to write to each other
([2020](https://scienceblogs.de/klausis-krypto-kolumne/2020/04/18/can-you-break-this-encrypted-newspaper-ad-from-1888/)). This repository
has many from *Le Figaro* and *Le Matin*, and one German pair from Linz in 1877 (`targets/linz1877`), in a different cipher.

**The ban.** Two days after Felix's notice of 22 March the editor answered in the letter box ("Briefkasten") of 24 March, p. 1524:

> **Mehrere Einsender.** Die in Geheimschrift abgefaßten Inserate werden ferner nicht mehr im Tageblatte erscheinen, nachdem wir uns
> überzeugt haben, daß dieselben höchst gemeine Ausdrücke enthalten. Der Schlüssel zu den Chiffren ist wohl von verschiedenen Forschern
> bereits gefunden.

"To several correspondents. The notices written in secret writing will no longer appear in the Tageblatt, now that we have satisfied
ourselves that they contain most vulgar expressions. The key to the ciphers has probably been found already by various
investigators." So several readers had written in, and somebody at the paper had read the notices.

The black fan was perhaps one that Annchen had left behind (a guess). The same page of 15 March has "Gefunden wurde Sonnabend
1 schwarz. Fächer" (a black fan found on Saturday), and the page of 5 February that carries Felix's first notice has "Schwarzer Fächer
verloren Sonnabend" (black fan lost on Saturday), between the Hotel de Pologne and Poniatowskystraße. Black fans were common, and no link
is shown.

## How it was read

1. A search of machine-read newspaper text for "Geheimschrift" gave the editor's ban of 24 March. An AI agent then searched the
   private notices of the days before it, found those of 22 and 23 March, transcribed them and worked out the rule from the letters,
   with no key and no clear text.
2. A second AI agent transcribed and solved both again without seeing the first reading. All letters agreed; one count of dots was
   corrected (eight, not nine, after E on 23 March). It then found the notice of 15 March.
3. A third AI agent transcribed the notice of 15 March before opening the second agent's text. All letters agreed. It had been told
   the rule, so this is a second transcription and not a second discovery of the key. It checked the other two notices and the
   editor's note against the scans again.
4. On 26 and 27 December the machine text of every page of January and February 1878 was searched (Escalation). It gave the four
   February notices, badly garbled. Andrew Beling saved the four page scans by hand. One agent copied the notices knowing the key, from
   smaller images; two more copied them from enlarged crops of the full-size scans, without being told the key or the sense and without seeing each
   other's copy. The three copies agree in every letter of the 77 words. The unchanged key reads them.

All the agents are ours. The third is Claude Opus 5.6, which also did step 4; the two blind copies of February are by Claude Sonnet; the
first two agents did not record their model. No person has compared the letters with the scans.

## Checks

- `decode.py --check`: the decryption and the counts are made again from the transcriptions and `key.tsv`; every difference between the
  key's output and the readings is marked and listed in `slips.tsv`.
- `docs/_replay.py leipzig1878 --check`: reproduces, every difference marked.
- `docs/_validate.py` (model de-modern, 840 letters, slips left in and three capital Js left out): reading -2.455 per letter;
  random keys -7.628 (z 10.1); keys fitted to shuffled text -5.129 (z 40.4); verdict pass.
- The rule has no free choices once the two series and the step are named, and it gives seven connected texts.

## Transcription doubts

- February notices, all 77 words - read: as printed; checked: image, two blind copies, decode; the two blind readers listed the pairs that look alike in this type (c and e, i and l, f and s, h and k, n and u) but chose the same letter every time.
- Oecisop, second letter (5 February) - read: e; checked: image, two blind copies, decode; c was possible in the heavy type; it would give *Ibberin*.
- J in Jmvisp and EJPPDKJP (10 and 17 February) - read: J; checked: image, two blind copies, decode; one blind reader allowed I. The same notices print a plain capital I nowhere, so the two shapes cannot be compared there; *It* and *Ixoh* (5 February) and *EPPDKIP* (22 February) have a different, straight I.
- Hoi, first letter (17 February) - read: H; checked: image, two blind copies, decode; not X (slip).
- i or l in bold type (15 March, *Covoi*, *kumi*, *kiavi*, *Ecipf*, *fip*, *tdxesbip*, *gidkis*, *hicip*) - read: i; checked: image, decode, transcription; the dot runs into the stem in the heavy type, but the true l of *lepp* is taller and has a flag at the top; l would give k and no word.
- hicip, first letter (15 March) - read: h; checked: image, decode, transcription; blotted, b was possible; the foot is open; b would give *zeben*.
- tdxesbip, seventh letter (15 March) - read: b; checked: image, decode, transcription; h was possible; the bowl is closed; h would give g.
- Covoi, femov, tdxesbip (15 March) - read: as printed; checked: image, decode, transcription; o, m and the missing k are certain on the enlarged scan (slips).
- Lunni, second letter (22 March) - read: u; checked: image, decode, transcription; u or n on that scan, and the same word is clear on 15 March.
- J before the dots (22 March) - read: J; checked: image, decode, transcription; the shape is certain; see "The names".
- Xumgsen, last letter (23 March) - read: n; checked: image, decode, transcription; heavy type, u was possible.
- podkv (23 March) - read: podkv; checked: image, decode, transcription; a black block between d and k is a space that has printed.
- gasdkees (23 March) - read: gasdkees; checked: image, decode, transcription; a small light v-shaped mark stands over the first e, where the missing v belongs. Whether it was printed or added by a pen cannot be told from the scan. The word is counted as a slip either way.
- fudh, last letter (23 March) - read: h; checked: image, decode, transcription; not k (slip).
- dots (23 March, after E) - read: 8; checked: image, decode, transcription; counted on the enlarged scan by eye and by the dark columns.

## Remaining gaps

- Jmvisp (1 word, 10 February), EJPPDKJP and Hoi (2 words, 17 February) - blocker: needs-physical-access; read only after a correction of the print (*Eltern*, *Aennchen*, *Wie*), which shows each letter clearly. Only the copy handed in at the newspaper office could show what was written, and none is known.
- Covoi, femov, tdxesbip (3 words, 15 March) - blocker: needs-physical-access; read only after a correction of the print, which shows the slip in each; the key is rebuilt here, so a corrected word stays a hole. Only the slip of paper handed in at the newspaper office could show what was written, and none is known.
- Qgav, opcotlsiv, fiap, fudh, gasdkees, ipvboggasp, ep, Wassodkvaph (8 words, 23 March) - blocker: needs-physical-access; the same. For gasdkees another copy of the issue would show whether the v-shaped mark is print or pen.

Not cipher words, not counted: the names cut short (O****** and seven dots for Annchen's surname, very probably the one printed in full on 5 February; J.......dk and E........dk, where Eschenbach is an inference).

## Escalation

- [x] siblings: four more notices found in February 1878 on 27 Dec 2026. January and February were searched by machine only: the text of all 1,067 pages of the 59 issues in the Deutsche Digitale Bibliothek, with a test for letter patterns that are not German (77 pages of share prices left out) and a search of all the pages for common words in this cipher. The text is very poor for this type (the second test missed two of the three known March notices), so further short notices may be hidden there. In the 27 daily issues of 1 to 27 March 1878 no fourth notice was found. What was looked at there:
  - by eye, the pages with private notices (image numbers): 1 March 13-14; 2 March 11-12; 3 March 18-21; 4 March 8-10; 5, 6, 7 and 8 March 13-14; 9 March 11-12; 10 March 17-20; 11 March 9-10; 12 March 12-13; 13 March 13-14; 14 March 11-13; 15 March 13-14; 16 March 12; 17 March 19-20; 18 March 9-10; 19 March 12; 20 March 12; 21 March 12-14; 22 March 14; 23 March 11; 24 March 19, 20 and 24; 25 March 10-11; 26 March 13-14; 27 March 11-12.
  - by machine only, all 518 pages of these issues: a text reader and a test for this cipher, for plain alphabet shifts and for words written backwards. It found the three known notices and no other. The reader is weak on the German type, so a notice in that type, or in another kind of cipher, could have been missed on a page not read by eye.
  - not looked at: 1877 and earlier, 28 March 1878 and later.
  - Lines in shorthand (2, 4, 6, 11, 18, 25 and 27 March) look like calls to a shorthand club's meetings; they were not read.
- [x] clear-pages: the editor's note of 24 March and the clear private notices around the three March notices were read; those around the four February notices were only looked over; none gives a key or names the writers.
- [n/a] known-keys: no key needed; the rule was found from the letters.
- [x] print: the seven pages were read on the library's full-size scans. For the March issues only one copy of each is online at SLUB Dresden (not checked for February); no second edition is known.
- [x] key-rebuild: complete; 23 of the 25 cipher letters occur, and the other two follow from the rule.
- [x] retry: each slip was looked at again on the enlarged scan; none is our misreading.

## Prior art

Read in 1878 by Mox and, by the editor's word, by others. Searches of 26 Dec 2026: web searches in German and English for the
notices, their words and enciphered notices in the *Leipziger Tageblatt*, and the pages of Klaus Schmeh's blog cited above, gave no modern
publication. A web search of 27 Dec 2026 with words of the February notices gave nothing either.
This repository had no Leipzig newspaper target, issue or pull request before 26 Dec 2026. The searches were not exhaustive;
printed histories of the paper and of German private advertisements were not seen.

## Sources and licence

`sources.tsv` lists the pages, the scans used and their SHA-256. Scans: SLUB Dresden, sachsen.digital, collection *Leipziger Tageblatt und
Anzeiger* (id 453042023). The library's own METS record of each of the four issues (15, 22, 23 and 24 March) carries "Public Domain Mark 1.0" and
"Open Access"; the records were downloaded and read on 26 Dec 2026. For the four February issues the record was not looked up. The
library's site asks AI crawlers to stay away (robots.txt); the February scans were therefore saved by hand by Andrew Beling. No image is stored here. The page scans open without an account.

## Files

For each notice (`<date>` = 1878-02-05, 1878-02-10, 1878-02-17, 1878-02-22, 1878-03-15, 1878-03-22, 1878-03-23): `transcription_<date>.txt`, `decryption_<date>.txt` (the key's output, not
corrected), `reading_<date>.md`, `translation_<date>.md`. For all: `key.tsv`, `slips.tsv`,
`sources.tsv`, `decode.py`, `replay.py` with `replay.tsv` and `replay.json`, `validation.tsv`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents: finding, transcription, key, reading, translation and notes, 26 and 27 December 2026. Mox read the cipher first, in 1878.
