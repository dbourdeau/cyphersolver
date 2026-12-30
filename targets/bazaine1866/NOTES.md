# Bazaine and Castelnau to Napoleon III, Mexico, 3 December 1866 (catalogue 633)

Status: attempted, open (decoded, not read): 46 of 85 numbers solid (54%), 23 probable, 16 open. The clear text was already in print; the work here is the transcription and a partial key.

## What it is

A French coded telegram: 85 numbers, with "Campbell & Sherman" in clear. It went by courier from Mexico to New Orleans and by cable to Paris on 9 December 1866. Charles A. Keefer, General Sheridan's cipher clerk, copied it in New Orleans. He wrote on 17 December that he had tried "to work it out but it is impossible" (Papers of Ulysses S. Grant 16, pp. 407-408).

## Sources

- Cipher: photographs of all five pages in Edwin C. Fishel, "A Precursor of Modern Communications Intelligence", NSA Technical Journal, July 1958, pp. 21-23: https://media.defense.gov/2021/Jul/02/2002755773/-1/-1/0/A-PRECURSOR.PDF . US government release; linked, not copied here.
- French text, 1874: G. Niox, Expedition du Mexique, p. 659, "une depeche chiffree ainsi concue": https://archive.org/details/expditiondume00niox (`texts/niox1874.txt`, spelling checked in two scans by their OCR)
- French text, 1930: G. Girard, La vie et les souvenirs du general Castelnau, pp. 117-118, as quoted by Fishel, "A Cable from Napoleon": https://www.cia.gov/resources/csi/static/A-Cable-from-Napoleon.pdf (`texts/girard1930.txt`; the book itself was not seen)

## Prior work

The caption on p. 21 of Fishel's 1958 article says that the French clear text, "with its successive terms matched against their assumed code equivalents, appears on pages 109 and 110" of the same issue. Those pages are not in the released PDF and were not found. So a matching was printed in 1958, and this one is not the first. How far the two agree is unknown.

## Transcription

`groups.tsv`, one line per page. Every number is written twice in the original, in words and in figures. They agree except in two places: "five hundred and eighty" beside a circled figure that looks like 504 or 584 (page 1), and "twenty six" beside 2076 (page 5). The files use 580 and 2076. One reading by an AI model from the photographs.

## System and key

A code with numbers from 3 to 2324, mostly one number for one word. `scripts/make_key.py` writes `key.tsv` from the matching, with three levels:

- **A, solid (46):** between fixed points the count of numbers equals the count of words.
- **B, probable (23):** the count fits if some neighbouring words share a number (il est, que les, le 29, le 3, pas moins, gouvernement federal). No repeat checks these values.
- **C, open (16):** more numbers than words.

Four words of the text seem to have two numbers: etre 350 (B) and 884, aux 69 and 89, ne 301 and 604 (B), la 642 and 87 (C). They may be real variants or signs that the matching is one place off there.

No order was found in the book: `scripts/structure.py` (simple rules, 98 of 300 shuffles as good) and `scripts/cycles.py` (repeated alphabets, lowest p = 0.044 in 24 tests, so nothing).

## Checks

- Before pages 2 to 4 were seen, pages 1 and 5 gave devant 572, aux 89, Mexique 2214. On pages 2 to 4 they stand in "arrivee devant Vera Cruz" and "aux corps mexicains". The values then given for etre (350), la (642), peut (419) and on (232) did not come back.
- 260 stands for both arrivent and arrivee.
- `scripts/shuffle_test.py` asks whether the four repeated numbers can all stand on repeated words. With the 1930 text, 2 of 3,000 shuffled orders fit as well as the real one.
- With Niox's text exactly as printed the test fails (799 of 3,000), because he has "au president Juarez" where the number is that of "aux". With "aux" there, 0 of 3,000. The coded text probably had "aux Juaristes" as in 1930, and the shorter wording of 1874 before it. This mixed text was made after seeing the numbers.

## Remaining gaps

- 16 numbers on pages 3 and 4, `1521 764 954 66 1967 35 1115 1114 64 3 809 30 207 571 87 919`: blocker no-key-material. None of them occurs elsewhere in the message.
- 23 level-B values: blocker no-key-material. The clear text is known, but not which number carries which word.

## Escalation

- siblings: none found online. Others existed: P. Gaulot, Fin d'Empire, prints a War Ministry letter that cites Bazaine's coded telegrams of September 1866, and Keefer wrote that the French "have sent several telegrams through this office". Places to ask: the army archives at Vincennes, Bazaine's papers at Princeton (C0865), baron Saillard's papers (catalogue 11618).
- clear-pages: done, the two printed texts.
- known-keys: the two Napoleon III codes of 1859 in `targets/eugenie1859` do not fit.
- print: done, Niox 1874, Girard 1930 (as quoted), Gaulot (online edition), Papers of Grant 16. Missing: NSA Technical Journal, July 1958, pp. 109-110.
- key-rebuild: done as far as one message allows.

## Commands

```
python scripts/make_key.py .
python scripts/shuffle_test.py groups.tsv 3000 1930      # or 1874, 1874aux; under a minute each
python scripts/cycles.py .
python scripts/structure.py .
```

Work of 30 December 2026 by an AI agent, Claude Code (Claude Opus 5.6), for chikchikchak. No person has checked it. Text CC BY 4.0, code MIT.
