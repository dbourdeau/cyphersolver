# Dutch legation at Munich: Hogendorp No 38 (25 Aug 1808) and Van Bylandt No 5 (15 Oct 1807) (NA 2.01.08 inv. 271; catalogue 12248 and 12247)

Status: decoded, not read (26 Dec 2026). No 38: 477 of 777 words sure (61.3%), 102 probable, 32 open, and 166 attested by the text of the treaty
it sums up. No 5: 66 of 108 sure (61.1%); the other 42 are given by the code clerk's clear copy of the letter (found by minimumnz, issue #4111). Together
543 of 885 sure (61.3%). The repository asks for 80% of sure words overall, and 60% in each letter, before a text with gaps that can still be worked on is
called "read in part"; the overall limit is not reached. Words attested by the treaty or by the letter's own clear copy do not count towards those limits.
Percentages are cut, not rounded up. The text of No 5 was known at the time: the clear copy gives it in full.

Team CIARA found both letters and the eight deciphered letters in the same code, and gave the first two values, 59 = *votre* and
59' = *Munich* (issue #3636, PR #3810). The code was rebuilt here with Claude agents run by Brice Dudout from those eight decipherments
of the ministry. No code book has been found, and no person has checked this work.

No 38 summarises a treaty of commerce between the Kingdom of Italy and Bavaria made at Milan on 2 January, just ratified at
Bayonne: transit at half duty, grain, iron, cattle and wood, state monopolies, English goods, roads over Rovereto, secret
articles. No 5 reports a conversation about an exchange of orders of knighthood.

## What "sure" and "probable" mean here

- **sure**: every number of the word has a value fixed by a decipherment of the time on another letter, and the word fits.
- **treaty** (No 38 only): the word stands, in the same sense, in the article of the treaty that the sentence sums up, and nothing in the siblings
  speaks against it. This is a neighbouring clear text, not a decipherment, so these words are counted apart and never as sure.
- **copy** (No 5 only): the word needs a value that comes from the clear copy of this same letter, or the copy corrects it. Counted apart, never as sure.
- **probable**: at least one number has a proposed value (grade D: the sense, repeated use, place in the alphabetical blocks).
- **open**: a number without a value, or values that make no sense at that place.

`python decode.py` applies `key.tsv`, writes `decryption.txt` and counts `words_N38.tsv` and `words_N05.tsv`. In all, 152 of 1,622 groups are
set aside as empty (padding or stops). Of these, 23 are the padding at both ends of No 5, shown by its clear copy; 85 are numbers that are also empty
somewhere in a deciphered sibling; the other 44 are our judgment.

## The code

Numbers 1 to 999 for words, syllables and endings in French, i/j and u/v as one letter. A small stroke over the number makes another
entry (written `'` here): 59 *votre*, 59' *Munich*. The entries stand in short alphabetical blocks, shuffled. Each letter opens and
closes with padding. Two features come from the alignment:

- **580 cancels the group before it** (all nine places in the seven siblings, one in No 38: *Tyrol* 298 580).
- **A long dash after a number is an ending**: -s, -e, -es, -r, sometimes nothing.

| grade in `key.tsv` | meaning |
|---|---|
| A | same value in at least two places of seven siblings; in the measured table |
| B | once, bounds fixed by neighbours; in the measured table |
| N09 | from the held-out letter, after the measurement; not measured |
| S | empty, stop, ending or cancel sign |
| C | value fixed or borne out by the clear copy of No 5, after the measurement; not measured |
| T | value fixed by the treaty text, after the measurement; not measured |
| D | proposed, or cut again after the measurement; a few correct an A or B value |

## No 5 has a clear copy (26 Dec 2026, issue #4111)

minimumnz found the code clerk's clear copy of No 5 in 2.01.08 inv. 204A, scan 0254 right (`clear_copy_N05.txt`). What was to be exchanged is
**orders of knighthood**: the King and Queen of Bavaria noticed the Royal Order of Holland; the envoy thinks an exchange would please the court; the Order of Saint Hubert,
which has only grand cordons, is the one they exchange, with that of the Lion of Bavaria.

- The clerk wrote three of the letter's own groups under his text (210; 937 322 556), so the copy belongs to this letter.
- Test in the review: the values of grade A, B and N09 with two letters or more cover 100 of the 201 groups; 84 of them stand in the copy in the right order.
  500 shuffles give 28 on average and 34 at most. These values were made without this copy.
- `clear_copy_N05.txt` was compared again with scan 0254 (2,000 pixels wide) after the count, with the transcription in view: no word differs.
- `alignment_N05.tsv` sets all 201 groups against the copy. It was made by hand after the copy was seen, so it is not a test.
- `key_from_clear_copy_N05.tsv` is minimumnz's list of 20 new values and 6 changed ones. They are now in `key.tsv`, with the changes below.
- `reading_N05.md` has the reading made from the key alone, before the copy was found, and the reading with the copy.

### The values in the key, and the new count

`clear_copy/values.tsv` lists every entry set or changed, with who proposed it. 51 entries now have grade C: 26 new or changed, and 25 that the key of 25 Dec had
as proposals and that the copy bears out.

- **Check on No 38: criterion not met.** The rules, the values and the script were hashed on our machine before one run (`clear_copy/`); no third party has a time stamp.
  17 of 24 words made only of A, B, N09 and C values fit a word list from the siblings and the treaty (0.708; 0.80 was asked). The best of 2,000 shuffles is 7 of 24 (0.292).
  Seen afterwards: four of the seven misses are forms that the list lacks (*fixée* twice, *fixer*, *cinquième*), one is *l'échange*, cut after *chang* with no dash, one is 539 standing alone, and one is
  814 13' (see below). The check was not run again. It was not blind: No 38 had been read before.
- **Count, same rule as before.** In No 38 only the 17 words that passed become sure: 4 were probable and 13 stood by the treaty. The other seven stay as they were.
- In No 5 a value taken from the letter's own copy cannot make a word sure. The share goes from 57.6% to 61.1% while the sure words go from 75 to 66: the
  padding is no longer counted as words, and pieces are joined into whole words. That is a better cut, not more reading by the key.
- **969' is empty; it is not *Cour*.** In No 9 it stands among empty numbers after *les moindres choses*, and in No 38 at all four places among empty numbers. The ministry's text of No 9 has
  *à cette (Cour,)*, with *Cour* in brackets, where the letter has only 392 for both words. No 5 has the same. So 392 stands for *cette Cour*, or the clerk supplied the word both times.
- **966' is *sup*.** No 71 has *démission, supposant* as 624 814 966' 479' 548'. The cut *mis-sion suppos-ant* was ours. *mission sup-pos-ant* fits as well, agrees with No 5 (*sup-po-sant*), and puts 966'
  in its alphabetical place between 959' *sont* and 970' *ta*. The values of 814 (*mission*) and 479' (*pos*) follow from it and are grade D.
- **Changed from minimumnz's list.** *expliquer* is cut ex-pli-quer, 532 364' 452': 364' stands between *per* and *polites*, 452' between *que* and *qui*. 394' is *rent* (*fi-rent*). 548, *sant*, stays grade D:
  it stands between *general* and *gne*, so it may be 548', *ant*, without its stroke. The other new values fit their places in the blocks.
- **Two numbers of the siblings corrected on the image:** No 70, line a14, has 77', not 77, so nothing speaks against 77 = *ag*; No 71, line a03, has 659 (*es*, *oppos-és*), not 639.
- 801 is *lui* in No 5 and No 67 (*selon lui*). No 73 has it in *Milice*; 881, *mi*, was probably meant.
- `verification/` is untouched: the measured table keeps its old values for 966', 814 and 479', and letter No 9 was not measured again.

## The siblings (all inv. 271, all in French)

PS07 = Van Bylandt, P.S. of 29 Oct 1807; N09 = No 9, 6 Mar 1808; N64, N67, N70, N71, N73, N75 = the letters of 1809 with those numbers. The decipherments of 1809 are
in French too, only their formulas are Dutch (the issue has them as Dutch). `siblings/` holds groups, clear texts and the alignment.

- Cipher: two blind copies from the 5000-pixel scans. Siblings 1,869 of 1,883 groups alike; targets 1,611 of 1,622. Every difference
  was settled on the image; one group of No 38 stays blotted (23 or 28), one is overwritten (607' or 667').
- Clear texts: two blind copies. They differ only in capitals, accents and punctuation, never in a word.
- No 38 has about 1,421 groups on 97 lines, not 1,850.

## The test

Letter No 9 was kept out of the construction. The protocol, the table (A and B only), the transcription and the script were hashed, and the
manifest was time-stamped by a third party (freetsa.org, RFC 3161, 25 Dec 2026 06:11:42 UTC) before the single run.

| | value |
|---|---|
| groups of No 9 with a value in the table | 162 of 291 |
| letters agreeing with the ministry's text | 464 of 517, 0.898 |
| best of 1,000 shuffled tables | 0.179 |
| best of 1,000 shuffled within equal length | 0.248 |
| criterion set before | at least 0.85, and best control + 0.30, with 40 known groups: met |

This supports grades A and B. It says nothing about grade D. `verification/` holds the files (`MANIFESTE.txt` names them by their working
paths; the contents are the same). The protocol is in French.

## The treaty (added 25 Dec 2026)

A French copy of the treaty, with the King of Bavaria's ratification of 13 August 1808, is in the Bayerisches Hauptstaatsarchiv, Gesandtschaft
Paris 6418, [scans 19-26](https://www.gda.bayern.de/show/aa7dc68f-6d81-422f-825e-95f9f0baea0b/19) (29 articles and 5 separate ones). `treaty/treaty_text.txt` is our
transcription, from two blind copies.

- The rules (`treaty/PROTOCOL.md`, in French) and the reading of No 38 were hashed on our machine before the articles were read. No third party has a time stamp of that.
- **Overall check, run once:** of 153 different probable words of five letters or more, 72.5% have a match (first five letters) in the treaty.
  Words of the same lengths drawn 2,000 times from the sibling letters: 39.3% on average, 48.3% at most (`treaty/control.txt`). The limit set before was 68.3%.
- **Word by word:** 179 words pass as *treaty* (166 since 26 Dec: 13 are now sure). Link words (*au*, *une*, *seront*) were left out even where they stand in the treaty.
- **Our proposals that were wrong:** 70 277' 24' is *abolis*, not "autorisés" (the opposite sense); 546 *garde*, not "balance" (*gar* in No 71); 808' 778' 561'
  *succession*, not "possession"; 677 645 *fine*, not "filée"; "la digue" is *l'Adige*.
- **Cuts that the siblings bear out without the treaty:** 622 *da*, 638' *ss* (No 9, *l'honneur d'assurer*; No 5, *d'après*); 505' *pos*, 717' *te*, 976' *tes* (*poste*, *postes*,
  *proposition*, *exemptes*). `treaty/key_changes.tsv` lists every change. 424' *pal* (*spalera*) stands without sense at the end of No 5. The measured table in `verification/` is untouched and was not measured again.
- Four groups set aside as empty are now letters (271' *o* in both *Primiero* and *Schio*, 446' *pu*, 506 *dro*), so the word and padding counts moved a little.

## Checked and set aside

- The "Traduction" on scans 216-218 is of No 39, 1 September 1808, not of No 38.
- Rebuilt codes of the same record group (spaen1808, bourdeaux1799, 1806 and 1808, buys1800, dedem1788 and 1799, vanhaeften1798, toulon1803 and
  others) do not fit: 0 or 1 equal value on 15 to 375 shared numbers.
- The code of the legation at Vienna in 1808-1809 (issue #3908, 122 values) is another code: 1 of 71 shared numbers has the same meaning, as chance gives (shuffles: 0.4 on average,
  4 at most). No value was borrowed and the counts here do not change. The Vienna code is the one of `vanhaeften1798`.
- No printed text of the treaty was found in five web searches.
- Images are not in the repository; they are free on the Nationaal Archief site.

## Remaining gaps

- No 38: 32 open words and 102 probable ones, mostly link words and the writer's own phrases, which the treaty text cannot settle. More
  deciphered letters in this code would.
- No 5: none open. 42 words rest on the letter's own clear copy.
- 392, 548, 814 and 479' rest on one or two places each; another deciphered letter could settle them.
- Alphabetical order inside the blocks was used only as a guide; a full block table is not done.

## Escalation

- Siblings: all eight deciphered letters of the volume are used; No 9 was the held-out one.
- Neighbouring texts: the treaty (No 38) and the clear copy (No 5) are used up. minimumnz found the copy in inv. 204A, the clerk's papers.
- Known codes: those of the other Dutch legations do not fit (see above).
- Left to try: other deciphered letters from Munich in the clerk's papers; the ministry's code book, not found so far.
