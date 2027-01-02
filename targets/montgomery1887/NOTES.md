# montgomery1887: a husband's farewell in a reversed alphabet, Anniston, Alabama, January 1887

Status: no write-up (the key and a translation stand in the court file). Class: already solved. The key and a translation stand in the court file. 28 of 31 cipher words (90.3%) come out letter for letter; the other three have one wrong letter each, a slip of the writer.

[reading](reading.md) · [decryption](decryption.txt) · [transcription](transcription.txt) · [key](key.tsv) · [slips](slips.tsv)

> Free from the Tyrant at last! And by [m]y own treatment! I can beat Nelms, or any other, for "the habit" - My fortune is assured. My promis[e] is fulfilled. Fa[r]ewell Forever!

## What was happening

The sheet is Exhibit A in the divorce suit Montgomery v. Montgomery, in chancery, Calhoun County, Alabama. Mrs Key Montgomery gave her evidence at Fayette Court House in October 1888. She
had married Charles H. Montgomery in Calhoun County on 7 September 1883, and they had separated on 4 August 1886. He "was addicted to the morphine habbit". The letter came to her "a few months
after the separation". It was "written in Cipher, which consist merely in writing with the Alphabet reversed", and "the Tyrant refered to in exhibit A is the morphine habbit". W. A. Seymour swore on 9 October
1888 that the hand was the defendant's. Other letters of Montgomery's in the same file are in plain writing. In one of them, Exhibit B, to the editor of a newspaper (image 852), he writes: "If Madam wishes to enter suit for divorce I am going to allow it to proceed, entering a counter plea myself". The pages we read do not give the outcome of the case; it is not known to us.

Who Nelms was is not known to us either.

## Source

- Calhoun County, Alabama, Court Records 1835-1901, on FamilySearch, 1,544 images: image 837 (the cipher, with the key in pencil in two rows), 838 (the translation, on a letterhead of I. Seymour & Sons, Fayette Court House), 835 and 836 (Mrs Montgomery's evidence; 836 is ark:/61903/3:1:3QHV-F3ZR-F9PZ-6), 845 (W. A. Seymour's evidence), 848 (the commissioner's certificate with the date of that evidence, 9 October 1888), 852 (Montgomery's plain letter about the divorce, Exhibit B).
- No image is included; FamilySearch needs a free account.
- The sheet is dated "Anniston Jan 28/87". The second figure of the day (1 or 8) and the year are not quite clear; 1887 agrees with "a few months after the separation".

## How the cipher works

The alphabet is turned round: a is written z, b is y, and so on. Word division, capitals and punctuation are kept.

    Uivv uiln gsv Gbizmg zg 'ozhg!
    Free from the Tyrant at 'last!

## Count

`python decode.py --check`: 31 cipher words, 28 exact (90.3%); 126 of 129 letters. Without the six words that have a letter the image alone leaves open: 22 of 31 (71.0%). The translation in the file gives all 31 words.

## The writer's slips

| line | written | the key gives | meant |
|---|---|---|---|
| 2 | `mb` | ny | `nb`, my |
| 6 | `kilnrhs` | promish | `kilnrhv`, promise |
| 7 | `Uzrvdvoo` | Faiewell | `Uzivdvoo`, Farewell |

In the first and the third the plain letter was left as it is (m, r). The translation in the file has *my*, *promise* and *Farewell*. The three stay marked and uncounted.

## Who read it before

- Whoever wrote the key and the translation in the court file, by October 1888.
- No later reading was found: this repository, its open pull requests and issues, and the Zenodo and DataCite records were searched on 2 January 2027.

## What was checked

The counted copy was made from the image of the cipher by a reader who had not been given the key or the translation; that reader recognised *gsv* as *the* while copying, so the copy is not wholly free of the key. It reads the same text as the translation in the file.

## Transcription doubts

- `ldm` (line 2) - read: ldm, own; checked: image, decode, transcription. The m could be in, which gives no word.
- `szyrg` (line 4) - read: szyrg, habit; checked: image, decode, transcription. The r could be z (habat).
- `uli= gfmv` (lines 4 and 5) - read: f, fortune; checked: image, decode, transcription. The f has no cross-stroke.
- `zhhfivw` (line 5) - read: hh, assured; checked: image, decode, transcription. Each h could be n, which gives no word.
- `ufouroovw` (line 6) - read: o, fulfilled; checked: image, decode, transcription. A crease runs through the o.
- `Ulivevi` (line 7) - read: e, Forever; checked: image, decode, transcription. The loop of the e is nearly closed.
- `Mvonh` (line 3) - read: Mvonh, Nelms; checked: image, decode, transcription. The letters are clear; the translation has the same name.

## Remaining gaps

- One wrong letter in each of three words - blocker: needs-physical-access; the nearest label. The image shows the wrong letters clearly, so they are slips on the sheet itself and the original would most likely show the same; only the translation corrects them.

## Escalation

- [x] siblings: the other letters of Montgomery's that we saw in the file are in plain writing.
- [x] clear-pages: key (image 837) and translation (image 838).
- [x] known-keys: the alphabet reversed, as the evidence says.
- [x] print: no printed notice was found; newspapers of Anniston were not searched.
- [n/a] key-rebuild: the key is on the sheet.
- [x] retry: three places looked at again on the enlarged image; they are slips.

## Credits

- Andrew Beling (ajbeling), with AI agents: found, transcribed and counted, December 2026 and January 2027.
