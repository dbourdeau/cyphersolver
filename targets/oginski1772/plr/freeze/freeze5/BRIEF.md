AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# Solver brief: break the code of the Ogiński "p.l.r." French cipher letters (training data only)

You are an independent cryptanalyst. Your aim: recover as much of the code book as you can, so that the training text reads as connected eighteenth-century French.

## Material in this folder (nothing else exists for you)

- groups.txt: about 11,700 cipher groups from 24 training sheets of AGAD Zbiór Popielów 317 (French letters headed "p.l.r.", 1772-1774, connected with the Polish envoy Ogiński and Polish diplomatic correspondence; the content seems to involve Vienna and Turkish affairs: the Porte, the Grand Vezir and the like). Groups are numbers separated by spaces; a few non-digit tokens are symbols or doubtful readings. Lines repeat across sheets where the same slip was photographed twice; they are already de-duplicated.
- no1_wordlist.tsv: word<TAB>codes for a DIFFERENT, related code of the same cabinet ("No I", ZbPop 453), read from the archive. It is a one-part alphabetical code numbered cyclically (it starts at "H" near 11 and wraps from 2499 to the A-words at the low numbers). '?' means torn. Use it only as a crib for vocabulary and alphabetical order; its numbers are NOT the p.l.r. numbers.
- anchors_v1.1.tsv and status_v1.2.md: the previous analyst's findings and hypotheses. Treat every value as a hypothesis you may overturn.
- corpus/: French texts (fr-gutenberg.txt, Saint-Simon, 16th-century diplomatic dispatches) for language models.

## Current picture (hypotheses)

- 250-999 then 2000-3299: one alphabetical list A-Z (one-part), position ≈ 0.75-0.80 × No I position (No I position = code-1490 if code ≥ 1490, else code+1020). Candidate fits: 2267 "LL. MM. Imp. et Roy.", 537 "comme j'ai eu l'honneur de", 987 Grand, 2501 on, 2568/2569 pas, 2617 point, 3019 tout, 3125 Votre, 2299 Majesté, 2888 Sire.
- 1000-1999 and 3300-4899: probably nulls (but 219 often comes just before them).
- 10-249: frequent words, apparently alphabetical with homophones (à 12-14, ce 107, de 113, il 135, la/le/les 145-147, ne 158, que 171-173, qui 178).
- 1-9: punctuation or endings (1 = comma likely; digits after big codes may select a variant or ending).
- 4900-5299 and 5900-6299: names (145 before the 5000s; 146/147 before the 6000s).

## Rules (binding; your run is audited)

1. Work ONLY inside this folder. Do not open, list, read or write any path outside it. Do not use any web, network or fetch tool.
2. You may write and run your own Python scripts inside this folder, always as `python -I -B -X utf8 script.py`. Install nothing.
3. Do not invent: mark every value S (sure: several independent contexts agree), P (plausible) or leave it out.
4. Save as you go (the run may be cut off): progress notes in NOTES.md.

## Deliverables (in this folder)

- KEY_CANDIDATE.tsv: code<TAB>value<TAB>S|P<TAB>evidence (one line per code).
- READING.md: (a) the decode of groups 1000-1099 of groups.txt (counting digit groups in file order, all rows) with your key, word by word, and a French rendering where it reads; (b) your honest verdict: does the training text read as connected French? Give the share of those 100 groups you think are right.
- NOTES.md: method and what failed.

Finish with a short summary (under 200 words) of your verdict and the share.

The checks were done with AI tools and no person checked each record by hand.
