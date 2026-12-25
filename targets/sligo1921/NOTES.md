# R.I.C. figure wire, Divisional Commissioner Athlone to County Inspector Sligo, May 1921

Status: no write-up. **Already known in clear** (read at the time, in part). Contribution: transcription of the wire and of the
partial key it carries. No new decipherment. (Brice Dudout, with Claude agents, 23 Dec 2026.)

## The sheet

Military Archives (Dublin), Collins Papers, IE-MA-CP-04-31, PDF p. 16 (archive no. XIV): the Sligo Brigade
Intelligence Officer to G.H.Q., 16 May 1921 (stamped 18 May). "The enemy is now using number codes in place of letter
codes in this area." He copies a wire sent "on Saturday" (14 May 1921, from the date of the letter) by the Divisional
Commissioner, Athlone, to the County Inspector, Sligo: three lines of figures, 35 pairs, with pencil letters above the
pairs. https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_04_31.pdf#page=16

p. 17 (G.H.Q. to the same officer, 19 May 1921): para. 2 encloses "the key for the Figure messages" and warns that
"some of the equivalents" may be incorrect; para. 5 says the wire of the 16th "must have been transcribed
incorrectly" and gives its sense. The pencil letters are therefore most likely G.H.Q.'s; the hand is not identified.
The enclosed key is not in the file.

## The system

A homophonic substitution of letters by two-figure numbers, not a printed code book.

- G.H.Q. to East Waterford, 10 Feb 1921 (IE-MA-CP-05-02-12, PDF pp. 5-6): the divisions into groups of five do not
  count; divide the figures into pairs and look each up against the index letters.
- Liam Archer, Bureau of Military History witness statement 819, printed pp. 17-18: a figure cipher giving each letter
  from two to six two-figure numbers, according to its frequency. His examples are not this table: of them only
  23 = A agrees with the wire.

## What the wire gives of the table

`key.tsv`: 31 pairs for 15 letters (A E F G H I L M O P R S T U Y), out of 100 possible pairs. No value for
B C D J K N Q V W X Z. This is a partial table, not the system. Two entries (59 = M, 60 = E) are probably artefacts of
miscopied figures, and G.H.Q. itself warns of wrong equivalents. Internal agreement: 05 = F and 56 = L each occur
twice with the same letter; 91 occurs twice, O once and a struck letter once.

The values apply to the Sligo table in use about 14 May 1921. G.H.Q. sent "new Figures" tables on other dates (27
April, early July and 3 August 1921, 05-02-12), so nothing shows that these values hold elsewhere.

## Transcription

`transcription.txt` (pairs) and `decryption.txt` (pencil letters as written). A first pass, then a second blind
transcription of the pencil letters and figures by a separate AI agent (Claude Opus) given only three crops of the
block, without the G.H.Q. letter or the first pass. The two agree on 34 of 35 pairs (the other: 20, first read 70)
and on the pair each letter belongs to. Letter shapes differ or are doubtful at 73, 24, 97 and 45 (see key.tsv). No
person has checked the transcription.

## Looked for, 23 Dec 2026

- Other wires of the same system in IE-MA-CP-04-31: none seen (all 69 pages viewed as thumbnails, so a short pencil
  item could be missed). Later letters mention code messages to be sent on; none is attached.
- The figure tables, or other enciphered figure wires, in IE-MA-CP-05-02-12 (72 pages, thumbnails): the covering
  letters are there, the enclosures and the wires returned to G.H.Q. are not. The letter of 10 Feb 1921 quotes the
  first eight pairs of a Waterford wire (50 91 46 66 83 54 75 37) under an earlier table, without their letters.
- This repository (origin/main 00cc53bfc0c), its open pull requests by title, and issues (searched for Sligo, Athlone,
  police cipher, Collins Papers, R.I.C.): no figure wire of the R.I.C. and nothing on this one. The R.I.C. folders
  (nenagh1921, elphin1921, aerial1921, waterford1921, cahir1921, mullinahone1921, gowna1920) deal with letter ciphers.
- Three web searches: nothing on this wire. The HCPortal AI register has no record of it (searched in the review of
  #3361).
- **Not done:** DECODE (no browser available for the search); Cryptiana's thematic pages; Mahon and
  Gillogly, *Decoding the IRA*; British archives.
- **Still to do:** find a second, independent copy of the clear or of the table. The Military Archives' catalogue
  notes for BMH CD 280/2 (police cipher telegrams and a presumed key, June 1921; reading room only, not seen) are the
  first place to look.

## Sources and conditions

Images: Military Archives' public PDFs, used privately, none in this repository. robots.txt read 23 Dec 2026
(https://www.militaryarchives.ie/robots.txt): `/uploads/` not disallowed; no terms-of-use page found.
