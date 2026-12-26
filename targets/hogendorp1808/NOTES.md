# Dutch legation at Munich: Hogendorp No 38 (25 Aug 1808) and Van Bylandt No 5 (15 Oct 1807) (NA 2.01.08 inv. 271; catalogue 12248 and 12247)

Status: decoded, not read (25 Dec 2026). No 38: 460 of 777 words sure (59.2%), 106 probable, 32 open, and 179 attested by the text of the treaty
it sums up. No 5: 75 of 130 sure (57.6%), 21 probable, 34 open. Together 535 of 907 sure (58.9%). The repository asks for 80% of sure words overall,
and 60% in each letter, before a text with gaps that can still be worked on is called "read in part"; both letters are under both limits. The words attested
by the treaty come from a neighbouring clear text, not from the key, so they do not count towards those limits. Percentages are cut, not rounded up.

Team CIARA found both letters and the eight deciphered letters in the same code, and gave the first two values, 59 = *votre* and
59' = *Munich* (issue #3636, PR #3810). The code was rebuilt here with Claude agents run by Brice Dudout from those eight decipherments
of the ministry. No code book has been found, and no person has checked this work.

No 38 summarises a treaty of commerce between the Kingdom of Italy and Bavaria made at Milan on 2 January, just ratified at
Bayonne: transit at half duty, grain, iron, cattle and wood, state monopolies, English goods, roads over Rovereto, secret
articles. No 5 reports a conversation about an exchange, with large gaps.

## What "sure" and "probable" mean here

- **sure**: every number of the word has a value fixed by a decipherment of the time on another letter, and the word fits.
- **treaty** (No 38 only): the word stands, in the same sense, in the article of the treaty that the sentence sums up, and nothing in the siblings
  speaks against it. This is a neighbouring clear text, not a decipherment, so these words are counted apart and never as sure.
- **probable**: at least one number has a proposed value (grade D: the sense, repeated use, place in the alphabetical blocks).
- **open**: a number without a value, or values that make no sense at that place.

`python decode.py` applies `key.tsv`, writes `decryption.txt` and counts `words_N38.tsv` and `words_N05.tsv`. In all, 132 of 1,622 groups are
set aside as empty (padding or stops). Of these, 86 are numbers that are also empty somewhere in a deciphered sibling; the other 46 are our judgment.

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
| T | value fixed by the treaty text, after the measurement; not measured |
| D | proposed, or cut again after the measurement; a few correct an A or B value |

## No 5 has a clear copy (26 Dec 2026, issue #4111)

minimumnz found the code clerk's clear copy of No 5 in 2.01.08 inv. 204A, scan 0254 right (`clear_copy_N05.txt`). What was to be exchanged is
**orders of knighthood**: the King and Queen of Bavaria noticed the Royal Order of Holland; the envoy thinks an exchange would please the court; the Order of Saint Hubert,
which has only grand cordons, is the one they exchange, with that of the Lion of Bavaria.

- The clerk wrote three of the letter's own groups under his text (210; 937 322 556), so the copy belongs to this letter.
- Test in the review: the values of grade A, B and N09 with two letters or more cover 100 of the 201 groups; 84 of them stand in the copy in the right order.
  500 shuffles give 28 on average and 34 at most. These values were made without this copy.
- `alignment_N05.tsv` sets all 201 groups against the copy. It was made by hand after the copy was seen, so it is not a test.
- `key_from_clear_copy_N05.tsv` has 20 new values and 6 changed ones. **They are not in `key.tsv`**, and the counts above do not change. 966' and 969' are not settled.
- `reading_N05.md` stays as it was read from the key alone. Its "drift" was right; its open places are filled by the copy.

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
- **Word by word:** 179 words pass as *treaty*. Link words (*au*, *une*, *seront*) were left out even where they stand in the treaty.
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

- No 38: 32 open words and 106 probable ones, mostly link words and the writer's own phrases, which the treaty text cannot settle. More
  deciphered letters in this code would.
- No 5: 34 words are open by the key alone. The clear copy gives them all (issue #4111). Left to do: put its values into `key.tsv` and count again.
- Alphabetical order inside the blocks was used only as a guide; a full block table is not done.
