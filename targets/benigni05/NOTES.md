# An unsigned Hungarian letter in figures, about Thököly's marriage (Sibiu, Benigni_05; DECODE R4944)

Status: read in part. 48 of 52 cipher words by the strict count (92.3%). Catalogue 11321. Every figure has a value and every word is understood; the four holes are three slips of the writer and one figure used once, and nothing here can lift them.
Key state: recovered from the ciphertext alone. 33 figures for 23 letters (ö and ü counted apart), one to four figures a letter; no nulls or code words.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## How the cipher works
Figures stand for single letters, one figure (up to 90) for one letter; the sign *m* is used as a figure too. Common letters have several figures to choose from: *e* is 3, 88 or m, and *a* is 19, 20 or 40, so that counting the commonest figure does not give the letter away. Most have only one: *t* is always 2.

Two things mislead. The figures run on with no gap between words, so the reader must find where each word ends. And ordinary Hungarian stands between the figures, so half a sentence is open and half hidden. Names are cut to initials.

The start of page G, checked on the photograph (words in brackets are in clear; one struck figure is left out):

| figures | (V. ugy hallom) | 90 3 2 | 88 50 m 83 | 3 11 7 m 83 2 | (akar) | 5 15 30 20 60 25 6 |
|---|---|---|---|---|---|---|
| letters | | k e t | e z e r | e m b e r t | | f o g a d n i |
| English | V., so I hear, | two | thousand | men | wants | to hire |

## What was happening
We do not know who wrote this slip, to whom, or when. The one full name in it is Thököly ("Tököli").

Imre Thököly was the young leader of the Hungarian exiles whose army Transylvania had sheltered. He dealt with Vienna and with the Turks at once, and often broke his agreements with Prince Apafi [1]. In 1679 he was offered the hand of Ilona Zrínyi [2]; the same history treats him as her husband in its account of 1682 [3].

The writer passes on a rumour that "R." would have his daughter marry Thököly. That suggests a time when he was still unmarried, but this is our inference. The rest is private news: "V." is said to want two thousand men, "P." has died, and the reader should take care not to be made a fool of.

The slip adds a rumour, not an event. The initials are not explained, and we have not tried to guess the people behind them.

[1] *History of Transylvania* II (Ágnes R. Várkonyi), pp. 2-352 to 2-354, https://mek.oszk.hu/03400/03407/html/244.html. [2] The same, p. 2-353. [3] The same, p. 2-357.

## What did not go to plan (read first)
- **The first solver failed its plants.** The annealer that read ebeni1662 (letter model only) returned 20-34% of the letters on made-up ciphers of this size, because it let too many figures share a letter. A term for how the signs divide among the letters was added (`solver/ann2.c`), and the plants were run again before its result on the letter was used.
- **No frozen held-out test.** The letter is too short to set part of it aside in advance, and it was read before the cross-check below was thought of. The check is the solver's, not a blind test.
- **One transcription.** One AI reader, no blind second. The figures are large and clear; the doubts are listed below.
- **One figure was changed after decoding,** the last of page G (3 to 2), on the enlarged image.

## Document
Romanian National Archives, Sibiu, J. Benigni von Mindenberg collection, Benigni_05; DECODE record 4944, two photographs (28671 = page G here, 28672 = page H). A small slip written on both sides, 304 figures with clear Hungarian words between them. Neither writer nor recipient is named. Page H opens with the receipt of a note and is taken as the first side.

**Catalogue correction.** The entry dates the letter c. 1681 from a blue archive slip in the photograph. That slip describes another document: a sultan's firman of 20-29 April 1681 to the beylerbey of Eger about Prince Apafi. The letter has no date. It speaks of a rumour that R. would marry his daughter to Thököly, which suggests a time before his marriage to Ilona Zrínyi (see "What was happening").

## How the key was found
1. Letter model from *Régi magyar levelestár* (MEK 06208), as in `targets/ebeni1662`, with most spaces taken out to match a cipher without word division.
2. Eight made-up ciphers of this length and number of figures: 93.1-100% of the letters came back.
3. The letter: -2.80 per figure, the same key from 8 of 8 starts; three shuffles gave -3.66 to -3.70 (`solver/results.txt`).
4. **Cross-check between the two sides.** The key found from page H alone gives 122 of the 130 figures on page G that it covers the same letter as the settled key; the key from page G alone gives 148 of 163 on page H.
5. Two figures were changed from context: 42 = c (parancsolatrul, cselekedgiek) and 43 = j, used once.
The solver read a dotted 11 and a plain 11 as the same letter, m. The keys of teleki1678 do not fit: at most 1 of 19 shared figures has the same letter.

## What it says
The writer has had a note from the recipient. The people meant by C. V. and R. are inconstant. There is a rumour that R. would marry his daughter to Thököly. The recipient must be careful not to be made a fool of. V. is said to want to hire two thousand men, perhaps for a revenge. The writer asks for true news so as to steer his own affairs, and mentions that P. has died. The initials C. V., R., A., K., P., V. and q. are not explained and are not identified here.

## Who read it before
No decipherment is on the slip. The catalogue vetting of 18 Dec 2026 found none. Benedek Láng, *Real Life Cryptology* (2018), lists no letter from the Benigni collection. *Teleki Mihály levelezése* I-VIII (ed. Sámuel Gergely, 1905-1926; free scans at https://eda.eme.ro/collections/aec6664c-6128-42ba-b9a1-ecd36b16f86a) was searched on 21 Dec 2026 by a spelling-tolerant match of the whole reading against every page, and by names and phrases in volumes VII and VIII. The letter is not printed there: no page shares more than 0.07 of its seven-letter pieces, against 0.94 to 0.99 for a printed page respelt as a control. The edition stops in 1679 and the letter is undated, so it may be later than anything printed there. We know of no earlier reading.

## Corrections in the reading, each counted as a hole
| place | key gives | read as | ground |
|---|---|---|---|
| G04 | tudosocson | tudos[i]cson | 35 (o) is plain on the image; the clear text has "tudosicson" twice |
| G05 | allapotiarhl | allapotiar[u]l | 9 (h) for 13 (u); figure followed by an odd double point |
| H13 | nigiaon | [v]igia[z]on | 25 (n) for 27 (v), and z left out |
| H14 | iü | [j]ü | 43 occurs only here |

## Transcription doubts
- 35 (G04, "tudosicson") - read: 35; checked: image, decode; plain, a slip of the writer.
- 9 (G05, "allapotiarul") - read: 9; checked: image, decode; the shape is the writer's 9.
- 2 (G10, last figure, "magat") - read: 2 with a heavy comma run into it; checked: image, decode; first copied as 3.
- 25 (H13, "vigiazon") - read: 25; checked: image, decode; plain, a slip of the writer.

## Remaining gaps
- Three slips of the writer (G04, G05, H13) - blocker: no-key-material; nothing here can lift them, the figures are plain and the words not in doubt.
- 43, used once (H14) - blocker: no-key-material; a second letter in this key would settle it.
- Clear words at G08 ("az mar nin z üttig") and H10 ("firmat") are not surely read; they are not cipher and are not counted - blocker: illegible to this reader.
- The initials - blocker: no-key-material; other letters of the same correspondents would be needed.

## Escalation
- [x] siblings: the key sheets R4950, R4951, R4953 and R4954 of the same collection were looked at; none gives these values. R4943 uses compound figures and was not worked.
- [x] clear-pages: both sides read; no gloss.
- [x] known-keys: the five keys of teleki1678 compared, none fits.
- [x] print: see "Who read it before".
- [x] key-rebuild: all 33 figures valued.
- [x] retry: every correction looked at again on enlarged crops, 21 Dec 2026.

## Sources and credits
- Photographs: DECODE database (de-crypt.org), record 4944, from the Romanian National Archives, Sibiu. Not included here.
- Letter model: *Régi magyar levelestár, XVI-XVII. század*, https://mek.oszk.hu/06200/06208/ (text not included). The scripts in `solver/` expect the model files made by `targets/ebeni1662/solver/buildlm.py`.
- *History of Transylvania* II, From 1606 to 1830, chapter VI by Ágnes R. Várkonyi (English edition online, Hungarian Electronic Library), https://mek.oszk.hu/03400/03407/.
- Catalogue entry 11321 and its vetting: Daniel Bourdeau, 18 Dec 2026.
- Work by Andrew Beling with AI agents (Claude Opus 5.6), 21 Dec 2026. A second AI agent (Claude Opus 5.5) recounted the words with its own script: the same 48 of 52. No person has checked the transcription, key or reading yet.
