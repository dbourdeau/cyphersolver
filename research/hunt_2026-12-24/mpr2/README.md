# mpr2: Museu da Presidência da República, second pass (24 Dec 2026)

Host: www.arquivo.museu.presidencia.pt only. 1 ready, 22 held, 2 attach groups, 3 messages read in part.

## Results

1. **Three codes are one book.** Two sheets give the code of the prime minister's cabinet, 1916: record 51414 (glossed) and record 136000
   (a clear draft with the groups). A third, 51419, is also glossed. The numbers run in the alphabetical order of the words, and they fit the
   Palma expedition code in the same order (1 fault in 756 pairs; with the words shuffled the fewest faults in 200 runs were 110). 26154 is
   *República* in both. The colonial treasury code is the same list with 3590 taken off each number. So entries 11702, 11735-11744 and 12001
   share one key (`attach.json`, test in `onebook.py`). 11702 and record 135999 can be read but for a few words, and 11740 in part, by the
   place of each number in the alphabet (`messages.json`). The other codes of this archive are not alphabetical.
2. **The text of entry 11657 is known.** Afonso Costa copied his answer to the president, of 3 February 1922, into a letter to Teixeira Gomes
   (record 129238). Entry 11657 is almost certainly that telegram; it has no image online, so this rests on sender, addressee and date.
   The full text is in `attach.json`.
3. **Foreign Ministry code of 1920:** 148 new values from two clear drafts, 140663 and 140664 (`keys_1920.json`). With the 125 of 22 December
   that makes 273. The 21 values in both lists agree. Draft 130291 has more groups, not transcribed.
4. **Ready:** record 132177, civil governor of Horta to the Minister of the Interior, 5 August 1911, 15 groups without a gloss. It is in the Interior
   code of August-September 1911; the held key reads three groups. The third sheet is missing from the record.
5. **Held with a reading in the file:** 58780, two telegrams in ten-letter code words of the American mission in Angola, July 1924 (the Ross
   inquiry). The Portuguese translation is on later pages of the same record.

## Seen

- **The 450 colonial telegrams of 1916-17:** lane mpr had opened 449 of them on 22 December (168296 has no image). About 95 were looked at again
  on its contact sheets (010, 013, 018, 022, 025, 027, 033, 038): nothing missed there. The other sheets were not looked at again.
- **The 183 private and council telegrams:** a random 40 and some chosen ones. All clear except those in `held.json`.
- **The 578 Interior telegrams of 1910-11:** about 120, of which 30 at random and the rest chosen by sender and box (CX213, CX257-260,
  CX409-562). The random ones are clear. One chosen one, 135841, has its groups inked over.
- **New ground:** all 464 result pages of the search "telegrama" were listed (9,292 records; page 93 failed with an HTTP 500), and about 250 records
  were chosen from them by office, date and wording: AAJA (CX006-CX156 and others), ASP CX006-CX033, ATG CX004-CX017, AOC CX027-CX036, CAHM CX008 and CX011.
- In all 438 records were opened and 10 more have no image online. `opened.json` has the ids, and the records of which only some images were seen. Records of
  up to four images were seen whole; longer ones only to the fourth image, except 58780, 129238 and 140664 (whole) and the three books below.
- **Books of outgoing presidential telegrams**, about 147 images each: 136333, 18 images seen; 135641, 10; 136328, 9; 135642 and 136311, 4 each. All
  clear, nearly all thanks and greetings.

## Not checked

- Items of 1914-19: the site's deciphered lists were not consulted. The web search limited to ww1ciphers.com was not run for the held items; the
  one ready item is of 1911.
- Most groups were read once, from the archive's watermarked images.

## Left, in order of promise

1. Solve the alphabetical dictionary from the ten Palma telegrams (11735-11744) and the treasury text 12001 with the joint word list in `onebook.py`.
2. The rest of draft 130291, and the 38 images of 44750 and 21 of 50073 (four seen in each; clear so far).
3. Berlin, Hague and Berne telegrams of 1914-15 described as ciphered but with no image online: ASP/CX026/0109, 0113, 0115, 0118, 0122, 0126
   (records 133350, 133358, 133362, 133368, 133373, 133384).
4. About 460 of the 578 Interior telegrams and about 140 of the 183. The random samples suggest very little.
5. Records that do not have the word "telegrama" in their description: not listed.

## Routes, robots and terms

- Search: `/results?t=<words>&s=Rank&sd=False&p=<n>&searchType=Description`, 20 a page. Images: `PublicRestServices/Description/<id>/associations`, then
  `/Representation/<r>/htmlstructure`, `/File/<f>`, then `/storageimage/?proto=vault&id=<path>`.
- One process, one request at a time, at least 3 s apart, about 2,600 requests. No 403, 429 or bot check. A few dropped connections and one HTTP 500.
- robots.txt disallows `/viewer`, `/search`, `/authorities`, `/customSearch`, the login and user pages and `/privacyPolicy`. The routes used are not named in it. The pages
  read (home, help, guide to the fonds) say "Todos os direitos reservados" and do not mention automated access. The privacy policy was not opened.

## Second reader, 24 Dec 2026

Record 132177 checked against both images: corrected, stays ready (`verified.json`). The ship is the Itasca, not Ithaca; the sender is unsigned on
the surviving sheets; the August-September 1911 Interior code is not a catalogue entry (11999 is June 1911), so it is not an attach. The held key
reads 3 of the 15 groups, as stated. Coordinator's rule received mid-check: no groups read by interpolation; none had been read that way before the
rule (the code is not alphabetical in any case). Requests: about 30 to www.arquivo.museu.presidencia.pt, one at a time, 3 s apart; no 403, 429 or
challenge. Opened in addition: CX257/0072 (record 132259, clear); descriptions of 132173 and of the eight key-source records.
