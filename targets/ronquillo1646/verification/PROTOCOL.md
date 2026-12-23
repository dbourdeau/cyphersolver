# OSUNA C.3456 D.102 and D.104 (Ronquillo to Arcos, 1646): protocol, written before any alignment (22 Dec 2026)

Material: two blind sign transcriptions (Claude Opus 5.6 sub-agents readerA, readerB; neither saw the clear pages); reader B is the base text because it separates the signs X- and F. Clear text: the decipherments of the time D.103 and D.105, transcribed from the images by the author of this protocol.
Key K0: `targets/ronquillo1645/key.tsv` at c2583d09dda9 (160 values, impossiblebearclaw, with values of Kvant and Dudout), unchanged.
Learning set: D.104 with D.105. Held-out set: D.102 with D.103. No value may be taken from D.102 before the measurement.
Step 1: align D.104 to D.105 (dynamic programming, known values cost their edit distance, unknown signs free). A new or corrected value enters K1b when the sign occurs at least twice in D.104 with the same aligned string in at least two thirds of its occurrences; single occurrences are listed apart as "one witness" and also used in K1b when both neighbours are matched exactly.
Step 2: freeze K1b (SHA-256), then one measurement on D.102: decode, compare with D.103 (letters only, u=v, i=j=y, double letters single): agreement = 1 - edit distance / longer length.
Controls: 200 keys with the values of K1b shuffled among signs of the same class (letters, syllables, codes). PASS: agreement >= 0.85 and >= best control + 0.30. K0 is measured the same way, for the gain.
Step 3, after the measurement: values from D.102 may be added as witnesses, marked as such.
Not independent: the author had looked at all pages, clear and cipher, before writing this, without aligning them. An earlier test in our notes (28 Oct 2026, another key, KV2) read 0.569 on the first lines of D.104.
