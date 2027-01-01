# Auckland 1918: Consul-General Winslow and the US Navy, cables on unknown wireless signals (catalogue 757)

Status: read in part (18 Nov 2026, recounted over cipher words, sure words only: cable 1 15 of 15, cable 2 41 of 50, 82.0%). Was read (Brice Dudout, 28 Oct 2026; every word of both cables read, counted in letters: outgoing cable 94 of 94 letters certain; reply 305 of 305 letters read in their sense, 297 certain, 8 restored from their word (6 transmission errors, 2 overstruck letters), 0 unresolved; the final "OK" and the number 17527 are not interpreted; Daniel Bourdeau's 95% rule).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (Europe chiffrée), 28 Oct 2026. Published write-up:
https://bdudout.github.io/europe-chiffree/en/documents.html#auckland-1918

## Document

NARA, RG 59, Central Decimal File 1910–29, 763.72/9377 (file unit 763.72/9366–9450, Feb.–Apr. 1918), microfilm M367, roll 83, images 0110–0114: despatch no. 370 (26 Feb.), letter from HMS Philomel (14 Feb.), despatch no. 375 (4 Mar.), copies of both cables.
cable sent 18 February 1918; reply dated 28 February, 10 a.m., received at Auckland 1 March 1918; covering despatch no. 375 of 4 March 1918. Auckland → San Francisco; Washington → Auckland (“via Pacific”).
Sender: Alfred A. Winslow, American Consul-General at Auckland; reply: unnamed office in Washington (“usgovt”), probably the Navy Department. Recipient: the Naval Commander, San Francisco; then the Consul-General at Auckland.
NARA file unit: https://catalog.archives.gov/id/27107744 (images 0110-0114, public domain; not reproduced here).

On 12 February 1918, at 3.50 a.m., a New Zealand station heard an unknown transmitter working “automatic” on 2,000 metres, too fast to read, like Nauru in its German days. The New Zealand naval authorities asked the United States Consul-General whether it was American. Winslow queried San Francisco by cipher cable; the answer came from Washington on 1 March, also in cipher: no, and a suspicious automatic station was being heard in the United States itself. Both cables are in Vigenère, the key being the name of the month: FEBRUARY.

## System and key

Vigenère with the ordinary alphabet, key **FEBRUARY** (the name of the month), the same key for both cables.
The outgoing cable is in 5-letter groups (94 letters); the reply in 10-letter "words" (305 letters) plus the number 17527.

How it was found: on the reply alone, repeats TKUTZMS (distance 104), IFOSRLI (32) and EERMS (56) give a period of 8;
the index of coincidence is 0.062 at period 8; a frequency fit per column gives FEBRUARY. The key was frozen
(SHA-256 a1b7a242...) and applied unchanged to the outgoing cable of 18 February, which had not been used: it gives
94 of 94 letters of continuous English. None of 1,000 shuffles of that ciphertext, decrypted with the same key,
reaches its English letter-frequency score.

## Reading

First published decipherment, to our knowledge. Outgoing cable: 94 letters out of 94, with no correction. Reply: 297 of 305 letters give the text directly; the other 8 are transmission or copying errors (six transmission errors, two overstruck letters), each forced by its word; every word is read. Only the last two letters (“OK”) and the number “17527” stand outside the text.

Files: `transcription.txt`, `decryption.txt` (key under each line, garble table), `reading.md`, `translation.md`, `key.txt`.

## Notes

- The New Zealand question. On 14 February 1918 Staff Paymaster W. J. Brown, for the Naval Adviser to the New Zealand Government (HMS Philomel, Wellington), wrote that a New Zealand station had heard on 11 February at 4.20 p.m. GMT (12 February, 3.50 a.m. NZ time) an unknown station on about 2,000 metres, automatic sending too fast to tell dots from dashes, reminiscent of Nauru “whilst that station was under German control early in the war”. As an American journal reported automatic working being installed between California and Honolulu, he asked for a check by cable.
- The answer is negative, and disturbing. The Americans used no automatic working between Honolulu and San Francisco, and their wavelengths were above 4,000 m: the transmitter heard on 2,000 m was therefore not American. Washington added that a “suspicious” automatic station had been heard in the United States since 15 February on 4,200, 10,000, 11,000 and 15,000 m We have not tried to identify these transmitters.
- “From whence it came”. On 4 March Winslow wrote that he did not know which office the reply came from, “further than it was sent from Washington, D.C.”, and supposed the Navy Department. He does not say he could not read it: the key is the same as for his own cable, and he knew the subject. The State Department noted “A3 – To Navy (by CA)”.
- A makeshift cipher. A Vigenère with a monthly key (the name of the month) gave no security in 1918: the period shows in the repeats (TKUTZMS 104 letters apart, IFOSRLI 32), and the key can be guessed. The State Department had codes (Gray, Green…); these cables show a consul and the Navy, with no common code, making do with an elementary method.
- The errors. Six of the eight are transmission errors, mostly typical confusions of Morse signals (i/t, g/w, z/p, z/x); they do not come from the encipherer. Two letters are overstruck on the Auckland copy (groups 10 and 28). “PERI[O]D”: the encipherer left out an O in the clear (the key stays in step). The final “OK” and the number “17527” are not interpreted.

## Catalogue remark

The catalogue says the reply "could not be read by its recipient". Winslow's despatch of 4 March says only that he did
not know which office in Washington it came from ("I am at a loss to know from whence it came, further than it was sent
from Washington, D.C."); the key is the one he used himself, so he could most likely read it.

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

Both cables are wholly in cipher. Cable 1 (18 Feb 1918): **15 of 15 words sure**, stays read. Cable 2 (28 Feb 1918):
**50 words, 41 sure, 9 holes**: the eight words with a letter restored over a transmission garble (wireles[s], w[h]ile,
[p]eriod, febr[u]ary, [f]ollowing, fort[y], [a]nd, [t]housand; `decryption.txt`, "Garbles") and peri[o]d, where the
encipherer left out an O. **41 of 50 = 82.0%**: cable 2 and the target go **read -> read in part**. The old figures
counted letters (297 of 305 certain). The restored letters were listed only in the header of `reading.md`; they are now
marked in its text. The one-digit slip rule of 14 Nov 2026 does not apply: it covers codes of a surviving period key,
and here the key word was recovered in this project. One reviewer, no image re-read.

Across both cables there are 56 secure words of 65 (86.2%).

## Remaining gaps

- Nine words in the reply rely on restored letters (wireles[s], w[h]ile, [p]eriod, febr[u]ary, [f]ollowing, fort[y], [a]nd, [t]housand, peri[o]d) - blocker: illegible; six are transmission errors and two overstrikes in the Auckland copy, one an omitted O in the clear; no second copy of the reply and no better image is known. The final OK and 17527 are uninterpreted and outside the word count.
- Group 10 letter 7 (cable 2) - blocker: illegible; readers disagree on the overstrike. Doubt from the 11 Dec 2026 check (issue #1916): the transcription reads an overstruck h -> u; the AI readers read a u struck with an i (not an h). Vigenere FEBRUARY (key letter F) gives h -> C, u -> P, i -> D, n -> I, so only u gives "period"; the decryption keeps the printed letter and the word stays a hole. Not changed: frame 0114 has not been looked at by a person or at all here (the NARA catalogue needs an API key). Group 28 letter 10 stays an unidentified second letter, and group 6 letter 1 may be overstruck too (b with a notch; the key needs A); no reading or count changes.

## Escalation

Checked on 14 Dec 2026 (records, repo and one web search; no image was opened). Nothing here is a missing key: the whole text reads, and the holes are single letters spoiled in transmission or copying.

- [x] siblings: the file unit 763.72/9366-9450 and microfilm M367 roll 83 were swept for cipher telegrams by the OCR sweep of rolls 80-88 (`targets/kobe1918`, which used Auckland as its calibration); it found only Kobe 1918 (Red Code of 1876, a different system) and no further Auckland or Vigenere leaf. catalogue.json holds no sibling entry; DECODE was not re-queried.
- [x] clear-pages: despatch no. 375 and the Philomel letter are the clear context (subject, dates, who asked); neither carries the text of either cable, so there is no clear copy to compare with.
- [x] known-keys: the key is FEBRUARY, the name of the month, recovered here from the reply and confirmed unchanged on the held-out outgoing cable; no other key of this series exists in the record to try.
- [x] print: web search 14 Dec 2026 for the cables, Winslow and the 1918 Auckland automatic-station query found only PR #165 and issue #1916 of this repository; the Royal New Zealand Navy communications-security history (chapter 8) and the book on New Zealand wartime censorship came up but were not read for these cables. No printed decipherment found.
- [x] key-rebuild: the monthly key was recovered and checked against both cables.
- [n/a] retry: the key covers every letter and nothing is left to extend; the nine holes are restored transmission slips, and retrying them needs a second copy of the reply or a person's look at frame 0114, neither of which exists here.

