# Spens 1626, nomenclator: protocol, written before any reader is started (22 Dec 2026)

Question: do the unvalued three-digit codes of spens1626 follow the alphabetical order of Latin headwords, and which values can be proposed?

1. The 70 codes are replaced by random labels W01-W70 (seed 20261222). Three readers (Claude Opus 5.6 sub-agents, no contact with each other) see only the masked Latin text. They are told the letters' date and writer, not that a code number exists, nor any ordering.
2. For each label a reader gives one Latin headword (nominative, or infinitive for a verb), one alternative, and a confidence: high, medium, low.
3. Agreement on a label: at least two readers of three give the same headword, or the same referent under another Latin word (decided before the code numbers are put back; the file of decisions is hashed).
4. Test: Spearman correlation between code number and alphabetical rank (letters i/j and u/v merged) of the agreed headwords; when the readers use different words for the referent, the word given by most readers, else reader 1's. Codes 250 and 687 are left out (known). Controls: 100,000 permutations of the code numbers. PASS if p < 0.001 and rho >= 0.5 with at least 20 agreed labels.
5. Secondary, same test on the headwords of each reader alone (all high and medium).
6. If PASS: an agreed value is "proposed, supported" when its headword also fits between the agreed neighbours in the order (it belongs to the longest increasing subsequence); agreed but out of order: "proposed, order against". A value chosen after looking at the order is marked "from order" and never counted as a word read.
7. Not independent: the author of this protocol had seen the codes with their numbers and the context notes of Viktor Kvant's reading.md before writing it. The readers had not. The masked text contains the Latin already read by Kvant.
8. Result stays "decoded, not read" or "read in part" as the strict word count decides. No value here is attested by a gloss of the time.
