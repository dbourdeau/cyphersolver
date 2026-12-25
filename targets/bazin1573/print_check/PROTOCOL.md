# Protocol: cover words of bazin1573 pp. 191-198 against the printed text (Noailles 1867)

Written 2026-12-23 13:16 CET, before any cover-word value was computed.
Already known when this was written: the whole printed text; the order of the pages found by fitting each line
(letters only) to the print, 191, 192, 195, 196, 193, 194, 197, 198; the opening lines of the mechanical decode,
where <cur> stands at "l'Empereur" and <may> <Januier> visibly stands near "Vostre Majesté". So the values of
<cur>, <may> and <Januier> are not blind. The known p. 189 values (cur, fortitudo, Nouus) come from tttzqw's folder.

1. Inputs: pp191_198_transcription.txt and key_bazin1573.tsv as on main at 8510d647ed7, unchanged;
   the printed text (copy 1). Editor's glosses in round brackets are removed. i=j, u=v, accents dropped.
2. Global alignment in the page order above. Match +2, mismatch -1, unread sign 0, gap -1 per letter.
   At a position holding one or more cover words, printed letters may be skipped at -0.1 per letter, up to 60.
   The aligner knows that a cover word is there, never which one.
3. An occurrence is anchored when, of the 12 letter signs before and the 12 after, at least 12 of 24 match.
4. Its value is the printed words of which at least half the letters are skipped at that place. Function words
   (le la les l de du des d a au aux et en que qui ce ledict dudict audict ladicte) are ignored in comparisons.
   The 11 spellings listed as chaff on p. 189 are removed first. In a run of k cover words that skips exactly k
   content words, they are paired in order; otherwise the run is recorded as a joint value.
5. Development half: the first half of the anchored occurrences of each spelling in print order. Its most frequent
   value is the proposed value. Test half: the rest. Reported once: agreements / test occurrences, over the spellings
   that have a development value.
6. Control: 1000 random permutations of the spellings over the same positions, same procedure.
7. A value is "supported" with at least 3 anchored occurrences of which at least two thirds agree;
   otherwise "proposed" (1 or 2 occurrences, or less agreement). No value: "open".
8. Letter key: for every sign, the share of aligned places where the print has the value in the key. A sign's value
   is questioned if another letter is more frequent there.
