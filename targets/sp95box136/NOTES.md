# sp95box136: Carl Gedda ("Wilkinson") from Stockholm to London, 1748 to 1755: number code (TNA SP 95/136)

Status: **read in part, open avenues**
Key state: recovered
Method: key recovered based on plaintext from external sources.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue: 345. The National Archives calls the volume "Letters not deciphered". They were deciphered: the clear French of 27 of the 28 letters lies in SP 95/101, and the last page of the 28th (25 February 1755) in SP 95/102. The writer is Baron Carl Gedda, chamberlain at the Swedish court and secret correspondent of the British government. New here are the key and pages 1 to 7 of the letter of 25 February 1755, for which no copy has been found. The letter of the marquis del Puerto that shared this entry is another cipher: [delpuerto1748](../delpuerto1748/NOTES.md).

- 25 February 1755, page 1, The National Archives, Kew, SP 95/136, letter of 25 February 1755, page 1: 190 of 225 cipher words, read in part
- 25 February 1755, page 2, The National Archives, Kew, SP 95/136, letter of 25 February 1755, page 2: 197 of 251 cipher words, read in part
- 25 February 1755, page 3, The National Archives, Kew, SP 95/136, letter of 25 February 1755, page 3: 186 of 232 cipher words, read in part
- 25 February 1755, page 4, The National Archives, Kew, SP 95/136, letter of 25 February 1755, page 4: 199 of 245 cipher words, read in part
- 25 February 1755, page 5, The National Archives, Kew, SP 95/136, letter of 25 February 1755, page 5: 179 of 225 cipher words, read in part
- 25 February 1755, page 6, The National Archives, Kew, SP 95/136, letter of 25 February 1755, page 6: 214 of 264 cipher words, read in part
- 25 February 1755, page 7, The National Archives, Kew, SP 95/136, letter of 25 February 1755, page 7: 194 of 243 cipher words, read in part

1359 of 1685 cipher words (80.7%), 2388 numbers (2288 without the fillers, the numbers that have no value and one that is not legible). Counted are only pages 1 to 7 of 25 February 1755; the other letters are known from the copies of the time.

## Files

`transcription.tsv`: one number to a row, with letter, page, line, the French of the London copy, the output of the key and its grade. `key.tsv`: 899 numbers (526 well supported, 135 well supported in several forms, 89 seen once, 121 guesses, 28 without meaning). `letters.tsv`: the letters and the folios of their copies. `london_gaps.tsv`: places where the numbers say more than the copy.

## Where the French column comes from

Stuart Hind copied the French of the London copies from State Papers Online (Gale) and sent it with the numbers; it is filed with the maintainer's consent of 31 December 2026. No picture from that site is in the repository, and none of the contributor's photographs.

## What the numbers add

The London copies have crosses or dots where the clerk could not read. *Un gros vaisseau* +++ (25 November 1748) is "soi-disant marchand", a so-called merchant ship; *La Diette* +++ (8 November 1748) is "la dizette", the shortage of food; a row of dots on 10 January 1749 is "l'Angleterre". One letter of July 1749 is dated the 25th in cipher and the 5th in the copy.

## Open avenues

The full clear text of 25 February 1755 may lie in SP 95/102 just before f. 74. Eight values used in the reading are not in the contributor's list (1584 i, 1617 bat, 1820 indépendan, 1449 équip, 1980 gi, 1883 som, 1635 clé, 1946 régn); they are guesses and the words count as holes. 1449 fits "équipages" on page 1 but not page 2, line 9. The colonel "P-he-[1584]-f" is probably Per Gustaf Pfeiff (contributor).

## Checked in the review (31 December 2026)

The key was put to the 2,388 numbers of pages 1 to 7 and set against the contributor's French word by word. 326 words are guesses, completed from the sense or not read, so 1,359 of 1,685 words are read, 80.7%. Among the read words are 227 where the number stands for another form or spelling of the word (the key has *ordre*, the sentence needs *ordres*); they stand in plain brackets in `reading.md`. The replay script counts in another way and finds 1,313 of 1,662 words exact, 79.0%. `docs/_replay.py` repeats the comparison.

Not checked: the photographs, the folios, the London copies, the contributor's two tests, and Schuchard's book. No person has checked the signs or the reading.

## Transcription doubts

- numbers copied from photographs - read: as given; checked: image (contributor), decode; evidence: 48 are marked as not legible
- 26 July 1748, the first number (1209) - read: as given; checked: image (contributor), decode; evidence: the table has 1,033 numbers, the earlier list of the contributor 1,032; by the key 1209 has no meaning, so the text is the same

## Remaining gaps

- 326 words of pages 1 to 7 - blocker: workable; the clear copy may lie in SP 95/102 before f. 74; the guessed numbers need more text
- numbers 1031, 1146, 1252, 1447, 2004, 2032, 2040 and 2076 - blocker: open-codes; no value
- pages of 18 April 1749, 8 September 1749, 30 March 1750 and 2 November 1750, and the letter of 27 December 1754 but for its cover - blocker: needs-physical-access; not photographed; their clear copies are known

## Escalation

- [x] siblings: all letters of the volume that were photographed
- [x] clear-pages: the London copies in SP 95/101 and 95/102
- [x] known-keys: the key sheets of the Deciphering Branch for Swedish correspondents belong to other people
- [x] print: Schuchard 2011 named by the contributor, not seen
- [x] key-rebuild: 899 numbers
- [x] retry: the reading was compared with the key again in the review

## Credit

Stuart Hind (HindStu), with an AI agent: photographs, transcription, the match with the clear copies, the key and the reading of 25 February 1755. Issue [#5650](https://github.com/dbourdeau/cyphersolver/issues/5650).

## Earlier record

The notes of 28 September 2026, before anyone had seen the volume, kept as written. Two guesses there were wrong: these are not intercepts, and they were deciphered. The part on the marquis del Puerto is now in [delpuerto1748](../delpuerto1748/NOTES.md).

Status then: blocked (offline only: neither volume is digitised free; images only through Gale's State Papers Online or a
TNA copy order. Closed on 28 Sept 2026 at Daniel's choice, with the keys located; reopen when images are in hand.)

Session of 28 September 2026. Catalogue entry 345. Goal set by Daniel: solve it.

### What the target is

- **TNA SP 95/136**, "Supplementary: Letters not deciphered", 1748-1755 (Discovery C3189519). Its series, SP 95
  (State Papers Foreign, Sweden), is mainly in-letters from British envoys at Stockholm. Discovery gives no item-level
  description, no extent and `digitised: false`; the volume has no children in the catalogue.
- **TNA SP 87/24/33**, ff. 96-97: "Undeciphered letter from the marquis del Puerto, Spanish ambassador to The
  Hague", 19 March 1748 (Discovery C9072127, `digitised: false`). SP 87 is State Papers Foreign, Military
  Expeditions (the Duke of Cumberland's papers, Low Countries campaign): a letter taken during the Breda/Aix
  negotiations.

**Correction to the catalogue premise.** The SP 95 series description (Discovery C13634) says there was "a complete
rupture of diplomatic relations between Britain and Sweden ... between 1748 and 1763". SP 95/136 therefore cannot
be a British envoy's despatches from Stockholm: there was no envoy. It must hold intercepts (Swedish letters opened in
the British or Hanoverian posts) or letters of unofficial British correspondents in Sweden. The catalogue's reading
("the Deciphering Branch intercepts it failed on") is plausible but unconfirmed until the volume is seen. "Not
deciphered" may also mean only that no decipherment was filed with the copy (the same caution as for
Cryptiana's "undeciphered": a filing statement, not proof that the office failed).

### Access (all checked 28 Sept 2026)

- TNA Discovery API: both records `digitised: false`; no scanned lists; no free download.
- DECODE (full list of 10,106 records, `research/catalogue_harvest/decode/list.json`): no record from SP 95 or
  SP 87; the only 1748-55 ciphertext records from the Deciphering Branch volumes are clear letters (R9218).
- Web search: no edition, calendar or article prints either item. SP 95 is not in TNA's free digital-microfilm set.
- Route left: Gale State Papers Online (subscription) or a TNA copy order. Daniel chose not to pursue either now.

### The keys exist: the Deciphering Branch's own key sheets on DECODE (BL Add MS 32253-32310)

Searched DECODE's list for BL Deciphering Branch key records dated 1744-1760 and opened the ones for Sweden and
Spain with the project cookie (images in the scratchpad, not committed; BL images are not public domain).

Spanish (BL Add MS 32301):
- **R7801, f. 38**: docket (image P1) "Grimaldi to Canis at Stockholm, 1752. & Marq. del Puerto at the Hague". Image
  P2 is the key the Branch rebuilt: a Spanish syllabic nomenclator numbered 1-500 (seen filled to about 460), syllables
  and words (*contra, correo, corte, despues, interesse, intelligen-, Ingalaterra, Hanover, Viena, S.M.Xma*,
  *Su Magestad Brit.*), many numbers followed by a string of lower-case letters (e.g. "20 - a.b.f.h.i.m.o"), which
  look like the letter suffixes the Branch saw attached to that number. **So by 1752 the Branch read del Puerto's
  correspondence.** Whether the 1748 letter in SP 87/24/33 is in this key, an earlier one, or one of the 1747 keys
  below is the first thing to test once the image is in hand.
- **R7793, f. 28**: headed "Huescar with Wall 1747" (read from the rotated heading of image P1); a Spanish
  code of 1-1100 (e.g. 601 *ell*, 603 *Parma*, 761 *Newcastle*, 768 *plenipotenciario*, 913 *Toscana*, 973
  *Suecia*). Huéscar was Spanish ambassador in Paris and Ricardo Wall envoy in London in 1747-48, during the peace
  talks that also involved del Puerto at The Hague.
- R7794 (f. 29, Wall 1747), R7795 (f. 31, Carvajal 1747), R7796-R7800 (ff. 32-37, Wall, Ensenada 1749-50),
  R7802-R7809 (ff. 39-49, Grimaldi, Abreu, Massones 1752-55): the rest of the Spanish run, not opened.

Swedish (BL Add MS 32287):
- **R7721, ff. 97-98**: docket "Wynantz avec Scheffer 1749". Image P2 is a code of at least 500 groups mixing French
  and Swedish (1 *up*, 3 *marche*, 45 *penningar*, 35 *sina*, 36 *mycket*, 211 *Stockholm*, 313 *Copenhague*, 322
  *walpole*, 374 *Riks-rad*, 474 *Chesterf.*, 480 *Carteret*).
- **R7723, ff. 101-106**: "Scheffer" 1752, twelve images, a code running past 1400 (P1: 1001-1200; P2: 1201-1400), with
  groups declared *nulle*.
- R7722 (ff. 99-100, "B. de Scheffer"), R7724 (ff. 107-108, Wynantz 1753), R7725 (ff. 109-110, Wynantz): further
  Swedish keys; R7724 P1 and R7725 P1 are blank covers or dockets only (R7725 docketed "Wynantz").
- Carl Fredrik Scheffer was Swedish minister in Paris 1744-52. So the Branch broke the Swedish diplomatic codes of
  1749, 1752 and 1753; SP 95/136 may hold letters in other Swedish systems of those years, or letters it filed without
  a decipherment although the key existed.

### What would read it

1. Images of SP 95/136 (whole volume) and SP 87/24/33 ff. 96-97.
2. List the letters in SP 95/136 by writer, date and system (numeric code, and range of numbers).
3. Apply the matching Add MS 32287 key (Wynantz-Scheffer 1749, Scheffer 1752, Wynantz 1753) and, for del Puerto, R7801,
   then R7793-R7795. Where no key fits, the 1749/1752 codes are the sibling material for a key rebuild.

### Remaining gaps
- SP 95/136, every letter - blocker: needs-physical-access; not digitised free (Gale SPO or TNA copy order only)
- SP 87/24/33 ff. 96-97, del Puerto 19 Mar 1748 - blocker: needs-physical-access; not digitised free (Gale SPO or TNA copy order only)

### Escalation
- [x] siblings: DECODE list searched for SP 95/SP 87 and 1744-60 Branch records; none holds these letters
- [n/a] clear-pages: no images of the letters to check
- [x] known-keys: Branch keys located on DECODE (R7801 del Puerto 1752, R7793 Huescar-Wall 1747, R7721 Wynantz-Scheffer 1749, R7723 Scheffer 1752, R7724/R7725 Wynantz 1753); cannot be applied without the ciphertext
- [x] print: web and catalogue search; no edition or calendar prints either item
- [n/a] key-rebuild: no ciphertext in hand
- [n/a] retry: no ciphertext in hand
