# Duke Rudolf August of Brunswick-Wolfenbüttel to Frandorff, Hedwigsburg, 23 May 1683 (catalogue 11856, contributed)

Status: read (40 of 41 words, 97.6%); key recovered from ciphertext-only.

Wolfenbüttel, Herzog August Bibliothek, Cod. Guelf. 236.10 Extrav., f. 55r. Image: https://diglib.hab.de/mss/236-10-extrav/start.htm?image=00129. Address on f. 55v: "An Hn Frandorffen itzo zu Quedlinburg".

A private slip in the duke's hand, 224 letters in two parts, signed with a monogram. He thanks for books, asks about "our Claius", is sorry for the Duke of Weimar, and asks for news from Dresden and Leipzig.

## The key

Not a substitution but a transposition in blocks of 28 letters. The plain text goes into a grid of 4 rows and 7 columns along a diagonal: from the lower left cell, each time one row up and one column to the right, round the edges. The grid is copied row by row. "47", underlined below the date, very probably names the grid. The end of each part is filled with the alphabet. `key.tsv` gives the order.

## How it was found

By tox5tox5 with Claude: simulated annealing over block transpositions of 2 to 28 letters found the period 28 and most of the order; the diagonal rule was then read off. The rule fitted on part 1 alone reads part 2 unchanged.

## Checks

- `decode.py --check`: the key gives the reading letter for letter; all 224 letters are used.
- The transcription was compared with the scan letter for letter (AI agent, 23 December 2026).
- Contributor's test, not repeated: the reading scores -2.57 a letter; the best of 20,000 random block orders -4.52.
- Two more readings were made separately and agree: Luca Di Santo (posted 23 December 2026, 17:40 UTC) and Jacob Houtrouw (21:53 UTC). All three used Claude models, so a mistake the models share would be in all three.
- The Duke of Weimar is most likely Johann Ernst II of Saxe-Weimar, who died on 15 May 1683, eight days before the slip (Deutsche Biographie).

The division "Sed nihilne de Claio nostro?" comes from the second and third readings; the first had left the sense open.

## Transcription doubts

- ÿ (last letter of line 3) - read: y with two dots; checked: image, decode; gives Waÿmar
- hetzog, without r - read: as it stands; checked: image, decode; every block is full, so the writer left the r out; counted as a hole

## Remaining gaps

Claius, Giersdorf and Frandorff are not identified. No letter is open.

## Escalation

Not needed: read.

## Prior art

None found: the catalogue vetting of 21 December 2026 (DECODE, Cryptiana, Lasry's list, the library's catalogue, Strasser 2017) and the contributors' web searches. The library's catalogue calls it a slip in secret writing and gives no reading.

## Provenance and licence

Transcription, key, reading and translation by tox5tox5, with Claude Opus (Claude Code), CC BY 4.0, stated in issue #3339. Filed by the maintainers. The library's images are not covered. The library publishes images of its own holdings as public domain (http://diglib.hab.de/nutzungshinweise.html, opened 24 December 2026); the page shows a crop of f. 55r. Of the second and third readings only the division of the Latin sentence is used here. No person is recorded as having compared the text with the image.
