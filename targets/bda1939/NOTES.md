# bda1939: eight naval Enigma messages of 31 August 1939 in the W/T log of the Schleswig-Holstein

Status: in progress (136 of 184 words straight from the key, 73.9%; F.T. 1?22/49 is under 60%, and the seven other messages of the watch are only partly read, in fdu1939)
Read with the key of 31 August 1939 that Bryce Adams recovered in issue #4655; transcription, reading and translation by Bryce Adams (issue #4924, 29 December 2026), CC BY 4.0; code MIT.

[Transcription](transcription.txt) · [the open letters of the sheet](transcription_open.txt) · [key](key.tsv) · [key for the script](key.json) · [output of the key](decryption.txt) · [German](reading.md) · [English](translation.md) · [words](words.tsv) · [script](decode.py)

## The messages

US National Archives, RG 242, microfilm T1022, roll 2947 (NAID 338606843), PG/48525, frames [494](https://catalog.archives.gov/id/338606843?objectPage=494) to [497](https://catalog.archives.gov/id/338606843?objectPage=497): the handwritten W/T log of the Linienschiff Schleswig-Holstein at Danzig, afternoon of 31 August 1939, the day before the attack on Poland. Traffic of the B.d.A., Gruppe Ost, the OKM, the 1st Destroyer Division and the torpedo boat Luchs.

| Message | Frame | Letters | Words | Straight from the key |
|---|---|---|---|---|
| F.T. 1314/42, OKM to B.d.A. and F.d.T. | 494 | 72 | 15 | 10 (66.7%) |
| F.T. 1414/43, Gruppe Ost to the chief of the 1st Destroyer Division | 494 | 112 | 27 | 18 (66.7%) |
| F.T. 1434/45, Gruppe Ost to B.d.A. | 495 | 116 | 26 | 21 (80.8%) |
| F.T. 1445/46, Luchs to the chief of the 6th Torpedo Boat Flotilla | 495 | 104 | 22 | 14 (63.6%) |
| F.T. 1330/48, Gruppe Ost to B.d.A. | 496 | 84 | 14 | 14 (100%) |
| F.T. 1?22/49, OKM to B.d.A. | 496-497 | 80 | 16 | 9 (56.2%) |
| F.T. 1530/51, B.d.A. to Gruppe Ost | 497 | 100 | 24 | 18 (75.0%) |
| F.T. 1532/52, chief of the 1st Destroyer Division to Gruppe Ost | 497 | 172 | 40 | 32 (80.0%) |
| Together | | 840 | 184 | 136 (73.9%) |

`python decode.py --check` gives the counts. A word counts only when every letter comes from the key; stops (X), commas (K), the nine dummy letters that F.T. 1330/48 announces and a single letter left at the end of a message are not words. A word spelled short by the sender (SIBEN, GRUPE, EINTREFE, NUL) counts as it was sent. The finder counts 136 of 188, with four end letters as holes.

## The key

The key of 31 August 1939 (fdu1939, supporting_1939-08-31.txt): Enigma with three wheels, reflector B, wheels V, II, III, rings A T T, nine plugs AE BZ CP DV FM IT JS KY OR. Starts in key.json. The finder recovered it in issue #4655 from F.T. 1245/38 with the wording in the war diary of the B.d.A. as known plaintext. Here each message was run at every start with this key: six stood out on German trigram score, two (1314/42 and 1?22/49) only when the transcriber's open letters were kept open.

- **Test in the review:** our own simulator (decode.py) gives the finder's output for all eight letter for letter.
- **Control in the review:** with the transcriber's likelier form of every open letter, not the form the key chose, F.T. 1314/42, 1?22/49 and 1532/52 still give German at the finder's starts (1532/52: *TORPZXXFLOTTXKGRUPEOSTVONCHEF ...*).
- **The open letters:** the transcriber left 240 of 840 letters open between two or three forms of this hand (transcription_open.txt); the key chose among them, and transcription.txt has the chosen form. Of the letters given without doubt, 535 of 561 in the parts read give the letter of the reading (the finder's figures per message, from 40 of 43 to 52 of 52). Of the 136 words counted as straight, 41 have no open letter.

## Transcription doubts

- One transcription pass per message after the key was known (AI-assisted readers), no blind second copy.
- Review, 29 December 2026: frame 496 compared on the master TIFF at reduced size, F.T. 1330/48 (21 groups). Every letter of the sheet is one of the forms offered in transcription_open.txt. In seven groups the review reads the shape as another of the offered forms than the one the key chose (*zdmm*, *tcqa*, *abrw*, *ylar*, *scar*, *moad*, *sasa*, where the key needs *w*, *h*, *x*, *x*, *x*, *k*, *v*), and the operator's own repeats on the page (*srqk*, *sasa*) also have the forms the key did not choose. So in this message the key decides many letters; it is still 14 of 14 words, but on a reading of the sheet that leans on the key.

## Doubts in the reading

- F.T. 1314/42: what *1813 Anton und Bruno* means is not known; the five letters before it do not read.
- F.T. 1414/43: *CHEF* after 225 is taken as Chefsache, written in full in 1532/52.
- F.T. 1?22/49: the second digit of the time group and the second addressee are not read; *UE* before *MASZNAHME* is not understood.
- F.T. 1530/51: *KOELN* and *GENANNT* rest on three letters each and on 1434/45.
- The exchange 1434/45 and 1530/51 is the one the war diary of the B.d.A. records (roll 2948, frame 185: "F.T. 1328, 1447, 1538"), by the finder; not seen in the review.

## Prior work

No reading of these messages found by the finder, nor in the catalogue, research/ or the issues (review, 29 December 2026). The seven other messages of 31 August in this log (fdu1939, supporting_1939-08-31.txt) are the finder's check on the key of issue #4655 and are not read word by word. British decrypts were not searched.

## Remaining gaps

- 48 words of the eight messages - blocker: no-key-material; wrong or open letters in the log, no second copy known
- F.T. 1?22/49 under 60% - blocker: illegible; group 7 of the log not legible
- the seven other messages of 31 August (fdu1939, supporting_1939-08-31.txt) - blocker: workable; output of the key not yet read word by word

## Escalation

- [x] siblings: all fifteen messages of this watch (serials 38 to 52) are on this key; eight here, seven in fdu1939
- [ ] clear-pages: the war diary of the B.d.A. (roll 2948, frame 185) not compared in the review
- [x] known-keys: the key of 31 August is the finder's (issue #4655)
- [ ] print: British decrypts not looked for
- [x] key-rebuild: whole key known (left ring a convention)
- [ ] retry: a blind second transcription of the open letters
