# Felix, Annchen and Mox: three enciphered private notices in the Leipziger Tageblatt, 15, 22 and 23 March 1878

Status: read in part (26 Dec 2026). 66 of 77 cipher words (85.7%) are given by the key exactly as printed. The other 11 have a
wrong or missing letter in the print; each is legible and is read after a marked correction. With the corrections all 77 words are
read. The project's count takes a corrected word as a hole, so 66 of 77 is the figure used here. Key state: recovered from the
ciphertext alone.

**These notices were read in 1878.** The notice of 23 March, signed Mox, answers that of 22 March in the same cipher and says that
"others too can decipher your writing". On 24 March the editor wrote that the key had probably been found already by several people. No
printed decipherment of the time was found. No modern publication was found in our searches (Prior art).

## The notices

| Issue | Place | Words | As the key gives them | Corrected | Share without the corrected words |
|---|---|---|---|---|---|
| 15 March 1878 | p. 1342, column 3 | 26 | 23 | 3 | 88.5% |
| 22 March 1878 | p. 1476, column 2 | 9 | 9 | 0 | 100% |
| 23 March 1878 | third supplement, first page (p. 1493), column 3 | 42 | 34 | 8 | 81.0% |
| All | | 77 | 66 | 11 | 85.7% |

By letters: 400 of the 410 printed letters are right as they stand by `docs/_replay.py` (left-out letters are not in the 410). Four names
cut short with stars or dots are not counted as words, read or unread; counted as unread they would make it 66 of 81.

## How the cipher works

Vowels and consonants are moved separately. Each vowel is replaced by the next vowel (a e i o u, then a again). Each consonant is
replaced by the next consonant (b c d f g h k l m n p q r s t v w x y z, then b again). The letter j is not in the series: h goes
straight to k. Word division, stops and capitals are kept, which makes the cipher look like a strange language. One worked line, the
opening of 15 March:

| clear | A n n c h e n | B e s t e n | D a n k | f u e r | l i e b e n | B r i e f |
|---|---|---|---|---|---|---|
| cipher | E p p d k i p | C i t v i p | F e p l | g a i s | m o i c i p | C s o i g |

To read, go one step back. `key.tsv` has all 25 letters. Umlauts are written out (*fuer*, *Kuesse*, *oeffentlich*) and ß is sz (*dasz*,
*Grusz*). Fächer, a fan, is spelled *Fecher*.

The words that need no correction show 22 of the 25 letter pairs. The cipher letter q stands for p in one word only, *Qgav* (Pfui),
which also has a slip. The cipher letters r and z never occur, so there is no q or y in the clear text; their values follow from the
rule only. A small j never occurs. The single capital J (22 March) is dealt with under "The names".

## Slips of the print

In every case the wrong letter is what the newspaper prints. It cannot be decided whether the writer or the compositor made the slip.

| Notice | Printed | Key gives | Meant | Needed | What is wrong |
|---|---|---|---|---|---|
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

- **Annchen I******.** O stands for I by the rule. If the writer left the initial in clear it is O. The surname is given seven
  places on both days: O and six stars on 15 March, seven dots on 22 March.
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
looked at (listed under Escalation) we found only these three notices in cipher.

**A custom of the time.** Klaus Schmeh writes of enciphered newspaper notices that there were
thousands in the nineteenth century and that the subject has hardly been studied
([2014](https://scienceblogs.de/klausis-krypto-kolumne/2014/11/15/verschluesselte-zeitungsanzeigen-teil-2-eine-mysterioese-anzeigenserie/)),
and that most were written by lovers looking for a secret way to write to each other
([2020](https://scienceblogs.de/klausis-krypto-kolumne/2020/04/18/can-you-break-this-encrypted-newspaper-ad-from-1888/)). This repository
has many from *Le Figaro* and *Le Matin*, and one German pair from Linz in 1877 (`targets/linz1877`), in a different cipher.

**The ban.** Two days after Felix's second notice the editor answered in the letter box ("Briefkasten") of 24 March, p. 1524:

> **Mehrere Einsender.** Die in Geheimschrift abgefaßten Inserate werden ferner nicht mehr im Tageblatte erscheinen, nachdem wir uns
> überzeugt haben, daß dieselben höchst gemeine Ausdrücke enthalten. Der Schlüssel zu den Chiffren ist wohl von verschiedenen Forschern
> bereits gefunden.

"To several correspondents. The notices written in secret writing will no longer appear in the Tageblatt, now that we have satisfied
ourselves that they contain most vulgar expressions. The key to the ciphers has probably been found already by various
investigators." So several readers had written in, and somebody at the paper had read the notices.

The black fan was perhaps one that Annchen had left behind (a guess). The same page of 15 March has "Gefunden wurde Sonnabend
1 schwarz. Fächer" (a black fan found on Saturday). Black fans were common, and no link is shown.

## How it was read

1. A search of machine-read newspaper text for "Geheimschrift" gave the editor's ban of 24 March. An AI agent then searched the
   private notices of the days before it, found those of 22 and 23 March, transcribed them and worked out the rule from the letters,
   with no key and no clear text.
2. A second AI agent transcribed and solved both again without seeing the first reading. All letters agreed; one count of dots was
   corrected (eight, not nine, after E on 23 March). It then found the notice of 15 March.
3. A third AI agent transcribed the notice of 15 March before opening the second agent's text. All letters agreed. It had been told
   the rule, so this is a second transcription and not a second discovery of the key. It checked the other two notices and the
   editor's note against the scans again.

All three agents are ours. The third is Claude Opus 5.6; the first two did not record their model. No person has compared the letters
with the scans.

## Checks

- `decode.py --check`: the decryption and the counts are made again from the transcriptions and `key.tsv`; every difference between the
  key's output and the readings is marked and listed in `slips.tsv`.
- `docs/_replay.py leipzig1878 --check`: reproduces, every difference marked.
- `docs/_validate.py` (model de-modern, 410 letters, slips left in): reading -2.623 per letter; random keys -7.618 (z 10.8); keys fitted to
  shuffled text -5.031 (z 20.3); verdict pass.
- The rule has no free choices once the two series and the step are named, and it gives three connected texts.

## Transcription doubts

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

- Covoi, femov, tdxesbip (3 words, 15 March) - blocker: needs-physical-access; read only after a correction of the print, which shows the slip in each; the key is rebuilt here, so a corrected word stays a hole. Only the slip of paper handed in at the newspaper office could show what was written, and none is known.
- Qgav, opcotlsiv, fiap, fudh, gasdkees, ipvboggasp, ep, Wassodkvaph (8 words, 23 March) - blocker: needs-physical-access; the same. For gasdkees another copy of the issue would show whether the v-shaped mark is print or pen.

Not cipher words, not counted: the names cut short (O****** and seven dots for Annchen's surname; J.......dk and E........dk). The writers left the letters out, so no source of the text can supply them; Eschenbach is an inference.

## Escalation

- [x] siblings: no further enciphered notice on the pages we looked at. What was looked at, in the 27 daily issues of 1 to 27 March 1878:
  - by eye, the pages with private notices (image numbers): 1 March 13-14; 2 March 11-12; 3 March 18-21; 4 March 8-10; 5, 6, 7 and 8 March 13-14; 9 March 11-12; 10 March 17-20; 11 March 9-10; 12 March 12-13; 13 March 13-14; 14 March 11-13; 15 March 13-14; 16 March 12; 17 March 19-20; 18 March 9-10; 19 March 12; 20 March 12; 21 March 12-14; 22 March 14; 23 March 11; 24 March 19, 20 and 24; 25 March 10-11; 26 March 13-14; 27 March 11-12.
  - by machine only, all 518 pages of these issues: a text reader and a test for this cipher, for plain alphabet shifts and for words written backwards. It found the three known notices and no other. The reader is weak on the German type, so a notice in that type, or in another kind of cipher, could have been missed on a page not read by eye.
  - not looked at: February 1878 and earlier, 28 March 1878 and later.
  - Lines in shorthand (2, 4, 6, 11, 18, 25 and 27 March) look like calls to a shorthand club's meetings; they were not read.
- [x] clear-pages: the editor's note of 24 March and the clear private notices around the three were read; none gives a key or names the writers.
- [n/a] known-keys: no key needed; the rule was found from the letters.
- [x] print: the three pages were read on the library's full-size scans. Only one copy of each issue is online at SLUB Dresden; no second edition is known.
- [x] key-rebuild: complete; 23 of the 25 cipher letters occur, and the other two follow from the rule.
- [x] retry: each slip was looked at again on the enlarged scan; none is our misreading.

## Prior art

Read in 1878 by Mox and, by the editor's word, by others. Searches of 26 Dec 2026: web searches in German and English for the
notices, their words and enciphered notices in the *Leipziger Tageblatt*, and the pages of Klaus Schmeh's blog cited above, gave no modern
publication. This repository had no Leipzig newspaper target, issue or pull request on that day. The searches were not exhaustive;
printed histories of the paper and of German private advertisements were not seen.

## Sources and licence

`sources.tsv` lists the pages, the scans used and their SHA-256. Scans: SLUB Dresden, sachsen.digital, collection *Leipziger Tageblatt und
Anzeiger* (id 453042023). The library's own METS record of each of the four issues (15, 22, 23 and 24 March) carries "Public Domain Mark 1.0" and
"Open Access"; the records were downloaded and read on 26 Dec 2026. No image is stored here. The page scans open without an account.

## Files

For each notice (`<date>` = 1878-03-15, 1878-03-22, 1878-03-23): `transcription_<date>.txt`, `decryption_<date>.txt` (the key's output, not
corrected), `reading_<date>.md`, `translation_<date>.md`. For all: `key.tsv`, `slips.tsv`,
`sources.tsv`, `decode.py`, `replay.py` with `replay.tsv` and `replay.json`, `validation.tsv`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents: finding, transcription, key, reading, translation and notes, 26 December 2026. Mox read the cipher first, in 1878.
