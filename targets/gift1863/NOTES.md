# gift1863: George W. Gift's "Key to Secret cypher", 1863 (catalogue 1291)

Status: in progress. Key only: no message in this key is known to us, so there is nothing to decipher.

This folder holds a key copied from the page on which its author wrote it out. We have no message written
in it, so there is nothing here to decipher.

## The document

- **Holder.** Wilson Special Collections Library, UNC-Chapel Hill, George W. Gift Papers #01152, folder 3, page 28 of
  the 88-page PDF the library made for us. Finding aid: https://finding-aids.lib.unc.edu/catalog/01152
- **Images.** The library sent the scans free of charge. We use them for research and do not republish them; no image
  is in this folder.
- **The writer.** Gift was a Confederate naval officer. The folder holds his correspondence of 1863 with Ellen A.
  Shackelford, whose name is the example on the page.
- **Date.** The page itself carries no date in ink. A pencil note, turned by a quarter, reads "63 / Oct 6 / 2" (the last
  figure is doubtful); it may be by another hand. The page before it is Gift's letter of 6 October 1863, on a sheet of
  the same size. The key probably went with that letter; this is not established.
- **Catalogue 1291** quotes the finding aid, "a letter containing a substitution cipher, evidently devised by Gift", and
  says that the leaf had not been seen and that it was not known whether it gave a key. This page is probably the one meant.

## What the page says

> Key to Secret cypher - Use any letter or figure under the one [struck out: desired] required [struck out: to spell]
> for instance for E use Either "g", "1", "2", or "3", for "h" use j or 8 &c

Below the table come the example and its clear text, then: "Copy this on another sheet and put it in your desk".

## The key

The alphabet is shifted by two letters, and nine letters have one or more alternative signs. `key.tsv` has one line
per sign.

| clear | a | b | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| letter | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | w | x | y | z | a | b |
| other signs | 4 | | | | 1 2 3 | | | 8 | 5 | | | × | = | | 6 | | | 9 | | | 7 | | | | | |

## The example

`3n×gp C. Uj4em1nhq9f` = "Ellen A Shackelford", both written by the author.

We checked it against the table by script: all 17 signs stand in the expected column. It tests only part of the key. It
uses 12 of the 26 letters (a c d e f h k l n o r s), and none of the alternative signs 2, 5, 6, 7, 8 and =. The written
rule also confirms g, 1, 2, 3 for e and j, 8 for h.

## How it was read

Two AI agents (Claude) copied the page separately on 29 December 2026. The second did not have the first copy, but it had
been told the page number and the title; its copy was frozen before the two were compared. They agree in all 52 cells of
the table (26 letters, two rows), 35 of them filled. The shifted alphabet is so regular that agreement on it says little;
agreement on the alternative signs says more. **No person has checked either copy.**

## Transcription doubts

- w (under u) - read: w; checked: image; it looks like an n followed by a stroke, and its value comes from the run of the
  alphabet, between v and x
- × (under l) - read: a small cross; checked: image; it may simply be the letter x, which stands for v. In a message, an
  x-shaped sign could be l or v
- 3 (first sign of the example) - read: 3; checked: image, example; a looped form close to the z of the clear alphabet;
  3 gives the E of Ellen

## Limits

- We saw no enciphered message on the other 87 pages of folder 3. Some cross-written pages and pages with ink showing
  through were looked at but not transcribed in full, so a single enciphered word could have been missed.
- The folder's five letters by Gift dated after 6 October 1863 are all in clear.

## Next steps

- The other folders of the collection (1, 2 and 4 to 7) were not received and we have not seen them. A message in this
  key would most likely be in Gift's later letters.
- A check of the page by a person.

## Credits

Wilson Special Collections Library, UNC-Chapel Hill, for the scans. Copied by Claude agents for Brice Dudout.
