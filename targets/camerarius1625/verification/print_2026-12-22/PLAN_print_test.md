# Frozen before the print was opened: our 1625 readings against Schybergson 1881

Written 21 Dec 2026 (evening, local time), before any printed page of the letters was opened by this agent.

**What is tested.** `runs_before_print.tsv` (321 cipher runs of fifteen letters of Ludwig Camerarius to Axel Oxenstierna, 1625, as merged
upstream on 14 Dec 2026: 157 marked strict, 125 read with a slip or a gap, 39 not read) and `key_before_print.tsv` (the R5037 table).
**Against what.** M. G. Schybergson, *Sveriges och Hollands diplomatiska förbindelser 1621-1630* (Helsingfors 1881), which prints the same
letters with the numbers and, in brackets, the words they stand for. The print is transcribed from page images, not from its text layer.

**Exposure.** This agent was told that the print exists, that it gives the numbers in full with the words in italics in brackets, and that
S. F. Hammarstrand lent copies and supplied the key. It has not opened a page, the text layer, or the earlier agent's notes on the print
(`output/stuck_sources_2026-12-22/`). Our readings were made on 14 Dec 2026, when nobody here knew of the print.
The print is not certain to be independent of the R5037 table: if Hammarstrand made both, agreement shows that we read the copies and
applied the table as he did, not that the table is right.

**Matching rule (numbers and place only, never the readings).** Within each letter, printed cipher runs and our runs are aligned in order by
their number sequences (edit distance over whole numbers; a `?` token of ours matches any one number at no cost).
- identical: every number we read equals the printed one and the lengths agree (`?` allowed);
- near: not identical, at least half of the longer sequence agrees in order, or the clear words on both sides are the same;
- unmatched: neither. Runs joined or divided differently are compared as the joined sequence.

**Scoring rule.** Folding: lower case, accents, spaces, hyphens and brackets dropped, j=i=y, v=u=w, ae/oe kept (a printed æ/œ = ae/oe).
For each matched run where the print gives a word:
- same: our folded reading equals the folded printed word;
- same word, other ending: both share the first three folded letters or more and differ only in the last four letters or fewer, or differ only
  in spelling of one or two letters of a proper name;
- wrong: anything else. "Not read" runs of ours are never wrong or right; they are counted apart.
Where the print gives the numbers but no word, the run is counted as "print silent" and left out of the rates.
Two rates are reported, each with numerator and denominator, over identical + near matches and again over identical only:
(A) strict readings: same / matched strict; (B) not-strict readings: same / matched not-strict, and same + other ending.
Expected if our work was sound: A at least 0.95. Below 0.90 the strict count must be called unreliable, and said first in every report.
Every reading scored wrong or other-ending is listed.

**Key check.** Over matched runs whose printed word has as many letters as the run has numbers, every number's key letter is compared with the
printed letter; numbers whose printed letter differs from the key in two or more places and in more than half of their places are listed as
suspected wrong values.

No file named here is changed after the stamp. Later readings go into new files.
