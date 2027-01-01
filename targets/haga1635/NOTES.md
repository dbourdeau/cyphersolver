# Cornelis Haga to the States General, 1635: four passages in cipher with no decipherment of the time, and the letter of 10 December 1633 as the test

Status: read in part, since the Memoriale of January 1632 was added on 29 Dec 2026; the four passages of 1635 are read. **These four passages have no earlier reading that we know of.** The clerks of the States General deciphered most of Haga's
letters as they came in, on a separate leaf or between the lines. For these four we found neither, in the volume or in print. They were
probably deciphered at the time all the same, and the clear copy is lost or filed elsewhere. The letter of 10 December 1633 was deciphered
at the time; it is here because it was the blind test of the key.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Nationaal Archief, The Hague, 1.01.02 (Staten-Generaal), [inv. 6902](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/6902)
(Haga's letters, 1633-1636; old number "S.G. 7080"). "Scan" is the archive's image number.

| letter | scans | cipher words | read | image-only | what the cipher says |
|---|---|---|---|---|---|
| 9 Feb 1635, Haga's duplicate | 537 left | 72 | 70 (0.972) | 66 | Haga will try to have the Prince of Transylvania and the Pasha of Buda, "a very great friend of mine", raise a false alarm in Hungary, so that the Hungarian Estates dare not send their soldiery out of the kingdom |
| 7 Mar 1635, original | 535 right, 536 left (duplicate: 542 right, 543 left) | 134 | 134 (1.000) | 95 | The Pasha of Buda writes that the Emperor is making peace with the German princes and Sweden; Haga will urge him to block the Emperor's levies in Hungary with a false alarm |
| 3 Apr 1635 | 541 right, 542 left | 119 | 118 (0.992) | 84 | At Haga's urging the Pasha of Buda has had the soldiery of Hungary, Bosnia and the Danube provinces kept at home under his command; the "treacherous action" of the Caimacam against Patriarch Cyril Lucaris |
| 7 May 1635, duplicate | 545 right | 87 | 84 (0.966) | 65 | The Hungarian soldiers kept at home, the Emperor forced to guard his frontier; the army marches by Konya, Sivas and Erzurum to besiege Revan |
| **the four of 1635** | | **412** | **406 (0.985)** | 310 | |
| 10 Dec 1633 (test; deciphered at the time) | 401 right to 403 left | 390 | 375 (0.962) | 308 | Abaza Pasha before Kamianets; Murad IV's copper coin; the Capuchins; the grain trade; the Transylvanian embassy |

**A fifth document in the same alphabet, added 29 Dec 2026:** the undated Latin leaf "Memoriale" bound with Haga's letters of January 1632 (inv. 6901), read in part, 295 of 324 cipher words (0.910). It is not in the table above; see "The Memoriale of January 1632".

"Read" counts cipher words (a code counts as one word; clear words of the letter do not count). "Image-only" counts the words read in
which every sign is plain on the image in both copies, no look-alike shape is taken, no slip is corrected, and the independent recount
also counted it so. `count.py` gives every figure here from the word tables.

**What the four passages add.** They are the secret side of Haga's work for the Protestant cause in 1635: he uses his friendship with the
Pasha of Buda, whose name stands in code, to keep the Hungarian soldiery at home, so that the Emperor cannot use Hungary's levies against
the confederates in Germany, and to press the Prince of Transylvania to do the same. The 1635 letters of Haga's that K. Heeringa printed
(below) leave these passages out.

## How the cipher works

Haga's alphabet of 1620 (DECODE R2118, transcribed in `targets/haga1620`) with homophones added. Every letter is a sign, written with a
dot after it; e has three signs (7, v and a round ∂), o three (ϯ, σ, θ), a three (φ, β and a looped capped 3), i three (ꝝ, π and a narrow
capped 3), u two (δ, τ). Numbers in brackets are names: (253) the Pasha of Buda, (12) the German Emperor, (206) (205) the Prince of
Transylvania, (209) the Sultan, (213) the Caimacam, (10) Germany. Clear words stand between the cipher passages. Signs and their values:
`key.tsv`, `codes.tsv`; shapes: `signs.md`.

3 April 1635, scan 541 right:

| cipher | (253) | 4 v ʃ | 4 λ | 2 ʃ d ꝝ 8 ʃ v | 8 ϯ d d 7 2 Cn σ t ℓ 7 t ʃ ꝝ v |
|---|---|---|---|---|---|
| key | den Passa van Buda | m e t | m ij | s t r i c t e | c o r r e s p o n d e n t i e |
| English | the Pasha of Buda | with | me | close | correspondence |

## The key, and how it was tested

1. **R2118** as in `targets/haga1620` (`key.tsv`, source R) read the letter of 5 February 1634 at 74.6% of its signs against the clerks'
   decipherment of the time ("Translaet uijt het Chijffer vanden Orateur Haga vanden 5en Februarij 1634", scans 415 right to 416 left).
2. Aligned with that translaet it gave the homophones and the codes 96, 121, 209, 214, 217, 288 (source F). The key was frozen.
3. **Blind test:** the letter of 10 December 1633, copied twice without the key, decoded with the frozen key: language score against 200
   shuffled keys z = 6.4; 97.2% of its letters equal the clerks' clear leaf (scans 404-405). Its leaf added θ = o and the slanted Ⱡ = n
   (source D); nothing else from it is used.
4. The 1635 passages were copied twice each, blind, and the copies were hashed before decoding. Decoded with the frozen key, each scores
   z = 5.9 to 6.5 against 200 shuffled keys. With the values shuffled among the signs, `count.py --control` spells at most 9 words in
   any letter (200 trials).

**Codes, each from a source outside the passage counted** (`codes.tsv`):

- **(253) = den Passa van Buda and (12) = den Duytschen keyser**, from the letter of 1 February 1633: its cipher (scan 645 right) reads
  "verclaert dat (253) een onbequaem instrument sijnde" and "ende daer nae als (12) sijne clachten", and the clerks' "Translaet van t'
  Chijffer vanden Orateur Hage in dato 1en Februarij 1633" (scan 643 right) has "dat den Passa van Buda een onbequaem instrument sijnde"
  and "als den Duijtschen keyser sijn clachten". Haga's 1620 list also puts the pashas together; 257 is the Pasha of Temesvár.
- **(205) Transilvanie, (206) den Prince**: the translaet of 8 March 1633 (scan 656 right) has "den Prince van Transilvanie" where its
  cipher (scan 655 right) has "(206) van (205)", twice.
- **(213) den Caimacam**: written above (213) by a hand of the time in the letter of 15 March 1634 (scan 427 left).
- **(10) Duytslant**: in 7 March 1635 Haga's duplicate has "geconfedereerdens in (10)" where his original has "in Duijtslant" in clear;
  it is counted only in 7 May 1635.
- (106) Moscovie, (166) den Granduca and (257) den Passa van Temesvar occur only in 10 December 1633, whose own leaf gives them; they are
  not counted there.

## Transcription

Each passage was copied twice from the scans by separate readers who had only the crops and the list of shapes, not the key; the two
copies agree at 92 to 97% of sign places. Where they differ, or a reader could not decide, the transcription gives both shapes, {a|b}.
**7 March 1635** exists in two manuscripts, Haga's original and his duplicate; each was copied once, and the count is made on the original,
with the duplicate as the second witness (`1635mar07_transcription.txt`, `1635mar07_duplicate_transcription.txt`). Its first cipher line in
the duplicate lies outside the copied strips and was read on the image by the second checker. Doubtful places checked on the image by
the decoder or a checker are in `doubts.tsv`; the most important are under "Shapes the copyists confused" in `signs.md`.

## The count

The rule (Andrew Beling, 26 December 2026): a word is read when its signs spell it. A doubtful sign counts as read when the image limits
it to a few shapes, the value was established independently of the passage, and only one shape makes sense; each such word is marked
"read, doubtful sign" in the word table and listed in `doubts.tsv`. Codes with no value, the writer's own slips and signs whose value
makes no word are not read.

- **9 Feb 1635: 70 of 72.** Not read: "sijer" (for *seer*, λ where e is meant) and "kenden" (for *kennen*, ℓ where n is meant); both are
  plain on the image.
- **7 Mar 1635: 134 of 134.** Two words, "beter" and "beletten", have a wrong sign in the original ("bener", "beietten") and the right one
  in the duplicate; they are counted as read, with the letter in [ ]. Without them 132 (0.985).
- **3 Apr 1635: 118 of 119.** Not read: "ackie" (for *actie*, ω = k where t is meant).
- **7 May 1635: 84 of 87.** Not read: "is diet verswijmpt" (for *is niet versuympt*, two slips) and, after "gemaeckt", a capped 3 whose
  values (i, a) make no word where the sense is *soude*. Two words, "door" and "groote", rest on θ = o (from the clear leaf of
  10 Dec 1633 and the glosses of the time of 15 Mar 1634); without them 82 (0.943).
- **10 Dec 1633: 375 of 390.** Not read: the three codes known only from its own leaf (106, 166 twice, 257); four words with the slanted Ⱡ
  (iegens, een, internuntius, divaen: n fits, but that value is not confirmed outside this letter); "passa" with an unkeyed h-like sign;
  "het" with an unkeyed sign; "bouen" with a sign under a crease; four slips of the writer (tribitaris, uuijsent, mae, miditie). The
  readers' re-copy of the 33 line starts on scan 402 left, which the first crops cut, is in the transcription.

## Who read these letters before

- **The clerks of the States General**, at the time, for most of Haga's letters in inv. 6902: clear leaves for 1 Feb and 8 Mar 1633,
  10 Dec 1633 and 5 Feb 1634; words written between the lines for 7 Jan, 23 Feb and 15 Mar 1634, and for the three short cipher passages
  of 3 Apr 1635 on scan 542 left (the Patriarch). For the 9 Feb 1635 paragraph Haga's original is in clear but stops before it; for 7 Mar,
  the first passage of 3 Apr, and 7 May 1635 we found neither leaf nor gloss.
- **K. Heeringa, *Bronnen tot de geschiedenis van den Levantschen handel* I (1910)**, prints extracts of Haga's letters from this lias,
  in order of date: no. 186 (p. 380), 3 Apr 1635, the passage on Patriarch Cyril with its cipher words in clear ("sinistre informatie",
  "verradelycke actie van den cahimacham"); no. 187 (pp. 380-381), dated 11 May 1635, the clear passages of the letter we date 7 May
  (the signature on scan 546 left reads "den vij Maij"). He prints no letter of 9 Feb or 7 Mar 1635, and none of the other cipher passages.
  https://resources.huygens.knaw.nl/retroboeken/levantschehandel/
- The *Kronijk van het Historisch Genootschap* 23 (1867), pp. 370-455, prints Haga's letters of 1631-1633 only. S. Szilágyi's editions
  of the papers of George I Rákóczi (Budapest 1883 and 1888) are the Transylvanian side; a short web search found no printing of these
  passages.
- **Earlier work on Haga's cipher in this repository:** `targets/haga1620` (Daniel Bourdeau; key DECODE R2118, from the same series of the
  Nationaal Archief) and `targets/haga1623_1628` (Brice Dudout, with Daniel Bourdeau and minimumnz), whose readings of the 1620s letters
  the alphabet here extends. `targets/haga1632` (Haga to Camerarius) is another cipher.

## What was happening

In 1635 Murad IV marched east against Persia (he took Revan in August). Cornelis Haga, the Dutch ambassador at the Porte since 1612, worked
for the Protestant side of the Thirty Years' War: Sweden and the German confederates wanted the Ottomans, or their vassal George I Rákóczi
of Transylvania, to threaten the Habsburgs in Hungary. In spring 1635 Ferdinand II made peace with Saxony (Pirna, then Prague) and held
the diet of Sopron to win Hungarian help. Haga's letter of 1 June 1635, with an enclosure, was given to the Swedish ambassador
Camerarius at his request (resolution of the States General, 16 August 1635, 1.01.02 inv. 3194). The Pasha of Buda was accused of
taking a present from the Emir of Saida and replaced in the summer (Haga, duplicate of 26 June 1635, in clear, inv. 6902).

## The Memoriale of January 1632

**What it is.** Nationaal Archief, 1.01.02, [inv. 6901, scan 511 right](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/%406901/file/NL-HaNA_1.01.02_6901_0511) and [scan 512](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/%406901/file/NL-HaNA_1.01.02_6901_0512): a leaf headed "Memoriale" in cipher, in Latin with some words in clear, no date and no name. It holds the ten articles that George I Rákóczi, Prince of Transylvania, asked for before he would join the war against the Emperor. Found, copied and read by minimumnz with AI agents (issue #4929).

**A second copy of a text already here.** The articles are those of Munich, Clm 10401 no. 139 (`targets/rakoczi1632`, fol. 491r; `targets/rakoczi1632b`, fol. 491v-492v), in the same order. The Munich copy is in the number cipher Haga used with Camerarius; this one is in the alphabet of this folder, so it is kept here (one key, one entry). The Munich copy was deciphered at the time by Camerarius, and S. Szilágyi printed an instruction with these terms from the Camerarius papers in *Történelmi Tár* 1883, pp. 257-259 (known to us only through Kármán, below). So the text is not new; the Hague copy of it is. The two copies differ: article 6 asks for 1,000 horse here and 2,000 in Munich, article 7 has *quas expuncta* (perhaps "six points") where Munich has four points.

**Key.** `key.tsv` reads it with four additions found in the leaf itself (`1632jan_key_additions.tsv`): ς = u, μ = p, H = v (once), and 6 = p except before u, where it is q as before. `python decode_1632jan.py` writes the decryption; `--count` counts the words.

**Count.** 324 cipher words, 295 (0.910) given by the signs as they stand. The other 29 have a slip on the sheet and are listed in `1632jan_words.tsv`: for example *eppocimus* for *exposcimus*, *ftuna* for *fortuna*, *pecites* for *pedites*, *fret* for *foret*. The sense is clear at nearly all of them. They are holes under the rule of this repository.

**Compared with the scan (29 Dec 2026, by an AI reviewer, all 2,126 signs as posted).** Seven were changed:
- art. 8, "nobis": the copy had a sign t before σ that is not on the sheet, which has *obis*;
- art. 1, "substantiaeque", "iacturam", "auxilio": the three signs marked φ? are the open ϯ (o). The first two words are therefore slips; in the third, o is right, but the word is still spelled *anxilio*;
- art. 8, "possimus": the sign marked τ? is a 7 (*possimes*);
- art. 7 "aequaliter" and art. 10 "est": 7, not ∂ (both are e).

Five more slips were not named in the issue: *cummuni*, *pacom*, *inbunt*, *ingrediencem*, *manes*.

**The date.** The leaf has no date. These points speak for January 1632:
- it is bound after the end of Haga's letter of 17 January 1632 (scan 511 left);
- in the postscript of his letter no. 304 to Camerarius (Munich, Clm 10369, view 678; Kármán dates the letter 31 January 1632) Haga writes, in cipher with Camerarius's decipherment: "Cum inclusis articulis Princeps Trans[ilvaniae] tres aulicos per diversas vias ad R[egem] Sueciae et Electores Saxonem [et] Brandenburgicum ceterosque confoederatos misit";
- a later letter to the States General (inv. 6901, scan 519 right) says that one of the noblemen the Prince had sent to the King of Sweden "met de voorgesonden articulen" (with the articles sent before) had come back;
- Kármán (p. 745) records that the Prince's envoy Pál Csontos, who reached Frankfurt on 18 February 1632, asked the King for 16,000 foot and 4,000 horse, the numbers of article 3.

Against it: Gábor Kármán, "II. Gusztáv Adolf és Erdély fejedelmei" (*Századok* 152, 2018, pp. 748-749), links the Munich text with the envoy Márton Boncziday, dates it to April 1632 and thinks it very probably a forgery, because the numbers and the money differ from what the Prince had offered shortly before and the King's answer does not mention the change. A copy sent by Haga in January would remove much of that argument. It would not prove that the Prince's chancery wrote the text: neither letter quotes the articles, and no copy from the chancery is known here. So: probably January 1632, not proven.

## Remaining gaps

- **Memoriale (January 1632), 29 words** where the signs on the sheet do not give the word: slips of the writer. Blocker: open-codes (a second copy in this alphabet would show the right signs; none is known). Whether the glosses of the time on the Munich copy may settle them is an open question of counting, not of sense.

- **9 Feb 1635, two words** ("sijer", "kenden") and **3 Apr 1635, one word** ("ackie"): slips of the writer, plain on the image. Blocker: open-codes (only a clear copy of the time would show what was meant; none is known).
- **7 May 1635, three words**: "is diet verswijmpt" (two slips) and a capped 3 after "gemaeckt" that gives no word. Blocker: open-codes; Haga's original of this letter, which might have the right signs, was not found in inv. 6902.
- **10 Dec 1633, fifteen words**: three codes whose only source is this letter's clear leaf (106, 166, 257); four words with the slanted Ⱡ, whose n-value is not confirmed elsewhere; three unkeyed or creased signs; four slips. Blocker: open-codes for the codes and Ⱡ (another letter that uses them with a decipherment of the time would settle them); illegible for "bouen". The letter itself was deciphered at the time.

## Escalation

- [x] siblings: every cipher dispatch of Haga in inv. 6902 (1633-1636) was placed and checked; the four passages of 1635 are those with neither a clear leaf nor glosses of the time. For the Memoriale, the letters next to it in inv. 6901 (scans 511 and 519) and the Munich copy (`targets/rakoczi1632`, `targets/rakoczi1632b`) were opened.
- [x] clear-pages: the clerks' leaves gave the codes: 253 and 12 from the translaet of 1 February 1633, 205 and 206 from that of 8 March 1633, 213 from a gloss of 15 March 1634. No clear leaf of the Memoriale is known in inv. 6901.
- [x] known-keys: Haga's key of 1620 (DECODE R2118) is the key.
- [x] print: Heeringa's printed extracts of 1634-1636 were read; the Kronijk edition covers 1631-1633 only; the 1635 resolutions of the States General (inv. 3194) record these letters as received "houdende advertentie", with no decipherment. The print of the articles in *Történelmi Tár* 1883 was not seen.
- [x] key-rebuild: homophones and codes added from letters deciphered at the time; four values added from the Memoriale itself.
- [x] retry: the doubtful places of 1633-1635 were looked at again on the image (`doubts.tsv`); every sign of the Memoriale was compared with the scan and the leaf decoded again (29 Dec 2026).
- Not done: the papers of the Swedish ambassador Camerarius, who was given Haga's letter of 1 June 1635 and its enclosure, might hold a clear copy or the translation of the Pasha of Buda's letter.

## Transcription doubts

- Memoriale (January 1632), seven signs in "nobis", "substantiaeque", "iacturam", "auxilio", "possimus", "aequaliter" and "est" - read: as changed in the section on the Memoriale; checked: image, decode, transcription; the posted copy had other signs, and the leaf was decoded again with the new ones.

Every word read with a doubtful sign, not read, or corrected has its own row in `doubts.tsv`. The groups, from `signs.md`:

- ϯ / φ (3 Apr 1635, "correspondentie", "geremonstreert") - read: ϯ (o); checked: image, decode, transcription; both blind copies had φ, the sign on the image has a bar and a long stem.
- ℨ / & (3 Apr 1635, "geaduiseert"; 10 Dec 1633) - read: & (a); checked: image, decode, transcription; both blind copies had ℨ (i), and only a gives a word.
- ʒ / ℨ (7 May 1635) - read: ʒ (l); checked: image, decode, transcription; one copyist wrote ℨ for every ʒ, and the sense needs l each time.
- H / Ⱡ (7 Mar 1635, "waepenen", "was", "bewaeren", "in Hungarie") - read: w and n; checked: image, decode, transcription; the same slanted sign stands for both, so n for Ⱡ stays unconfirmed.
- θ, o, σ (7 Mar 1635 "geslooten", "of"; 9 Feb 1635 "of") - read: o and f; checked: image, decode, transcription; only the sense separates them.
- 8 / θ ("door", 7 May 1635) - read: θ (o); checked: image, decode, transcription; both copies had 8, the sign is a closed oval with an inner stroke.

## Files

| file | what |
|---|---|
| `<letter>_transcription.txt` | the merged blind copies, line by line; `1635mar07_duplicate_transcription.txt`: the duplicate of 7 March |
| `<letter>_decryption.txt` | the key's output for the transcription, unedited (`decode.py`) |
| `<letter>_words.tsv` | each cipher word: its signs, the word, its status and any doubt |
| `<letter>_reading.md` | the Dutch, cipher words between white square brackets |
| `<letter>_translation.md` | English |
| `1632jan_*`, `decode_1632jan.py` | the Memoriale of January 1632: transcription, key additions, decryption, words, reading, translation; the script that decodes and counts it |
| `key.tsv`, `codes.tsv`, `signs.md` | the key with the source of every value; the shapes |
| `doubts.tsv` | every word not read or read with a doubtful sign |
| `count.py`, `decode.py`, `replay.py` | the counts, the decryption, the key replay (`python docs/_replay.py haga1635`) |

No images are included; the scans are open on the archive's website.
