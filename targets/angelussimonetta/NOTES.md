# angelussimonetta: "Angelus" to Cicco Simonetta, last of April, no year: the galleys of Provence (DECODE R5417)

Status: **read in part, open avenues**
Key state: recovered
Method: key recovered from ciphertext-only.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Part of catalogue 2401, which held four letters in four keys. The address names "Ciccho de Calabria", that is Cicco Simonetta, secretary of the Sforza. The writer signs "Angelus"; he is not identified. The year is not known; 1455 in the profile stands for the middle of the century. "These lands of the Pope" is taken as Avignon, and Provence points to René of Anjou: inferences, not checked.

- R5417, Archivio di Stato di Milano, Carteggio Sforzesco, cart. 1597 no. 117 (DECODE R5417): 109 of 119 cipher words, read in part

109 of 119 cipher words (91.6%), 546 signs. The contributor counts 110 of 114, without Q and Phi and with *obligati*, whose sign = stands once.

## The key

`key.tsv`. 20 signs with one letter each, and S = s and M = m, set from the sense on two words each (*sonno, paese; mercatanti, milia*). Without these two the share is about 88%.

## Open avenues

What do Q and Phi look like on the page? If they are ordinary writing, the letter has 109 of 114 words (95.6%) and is read. "7oo Lo .6." before the date is not explained. "L.m" in clear is taken as 50 thousand.

## Checked in the review (31 December 2026)

The key was applied to the copy: 109 words come out exactly. The sign Q (four times) and the sign Phi (once) were open signs in the contributor's first copy and clear writing in his second. They stand for names, so they are counted here as cipher without a value. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the DECODE image, the solver runs, and the letter against other Sforza keys but by the names of the signs. No person has checked the signs or the reading.

## Transcription doubts

- Q (lines 3, 4 and 12) and Phi (line 11) - read: open signs for names; checked: image (contributor), decode; evidence: "Del Q stamo sospecti non faccia guerra"
- S = s and M = m - read: as given; checked: image (contributor), decode; evidence: two words each

## Remaining gaps

- Q and Phi, five places - blocker: open-codes; signs for a person or a power
- the first word, *obligati*, *dicti*, *passati*, *sospecti* - blocker: workable; a second look at the image
- writer and year - blocker: workable; other letters of 30 April to Simonetta from Provence or Avignon not searched

## Escalation

- [x] siblings: R5415, R5418 and R5424 of the same catalogue entry have other keys
- [x] clear-pages: the clear words of the letter
- [x] known-keys: compared by the names of the signs with the Sforza keys in the repository, no match
- [x] print: one web search (31 December 2026) for a letter of Angelus or Angelo to Simonetta on the galleys of Provence; nothing found; the printed Sforza correspondence was not gone through
- [x] key-rebuild: 22 signs
- [x] retry: every sign was put through the key again in the review

## Credit

Mikael Hammarlind, with an AI agent: transcription, key, reading and translation. Issue [#5762](https://github.com/dbourdeau/cyphersolver/issues/5762).
