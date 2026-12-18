# maynard1657: Consul Maynard to Thurloe, Lisbon, 20 February 1657 N.S. (catalogue 4724)

Status: read in part. 2 of 4 cipher words read with nothing supplied (Bucer twice); the place, Cadiz, and the first name, Nathaniel, are probable.

## What it is

Thomas Maynard, English consul at Lisbon, to John Thurloe, Cromwell's Secretary of State and head of intelligence. Printed in Birch, *A Collection of the State Papers of John Thurloe*, vol. VI (London, 1742), p. 49, from Bodleian MS. Rawl. A. 47, p. 140 ("Vol. xlvii. p. 140"); text on British History Online (double-rekeyed). The manuscript was not seen.

In 1657 England was at war with Spain, and Blake's fleet was blockading Cadiz (in April it destroyed the Spanish treasure fleet at Santa Cruz de Tenerife). Maynard reports that a Dutch ship is about to sail for a place written 158, carrying his earlier agent and an English merchant whose name is written in numbers; the merchant has lived sixteen years "in that place", will meet a friend at Faro and come back to the Algarve in three weeks. The numbers hide the two things Thurloe needed kept secret: where the spy was going and who he was.

Maynard's own later letters give the name away in clear and point to the place: on 16/26 March 1657 "Mr. Bucer is departed, from whome I expect some certinge intelligence very speedilly" (Birch VI p. 118, Vol. xlviii p. 181), and on 18/28 April "Gen. Blake would not permit mr. Brucer to goe into Cadiz, which puts me nowe on seekinge another for that imploiment" (Birch VI p. 210, Vol. xlix p. 191). So the plan failed: Blake, blockading the port, would not let the merchant in.

## The system and the key

One number for each letter (2 to 96), and a three-digit number for a place (158). The numbers are printed with spaces; there are no word breaks inside the name.

- run3, `22 50 21 30 75`, after "Mr." and repeating the end of run2, is the surname. The later letters name the merchant "Mr. Bucer": b u c e r, five letters for five numbers.
- run2 is the full name, 14 numbers ending with the same five. Its first nine numbers repeat in a pattern: the 1st and 6th are the same (96), the 2nd and 5th the same (20), and the 8th is 30 = e from Bucer. control.py checks a list of 172 English male given names of the period: only Nathaniel fits.
- 158 is a code number. Maynard's April letter says Blake would not let Bucer "goe into Cadiz", and Bucer had lived sixteen years in the place he was sent to 158 = Cadiz.

The key is partial: 11 letters and one code number (key.tsv). It is not alphabetical (a 20, b 22, c 21, e 30), so the numbers are a table, not a sum.

## Transcription doubts

- none: the text is Birch's 1742 print (British History Online, double-rekeyed), with every number legible; the manuscript was not seen, so a misprint in Birch cannot be ruled out. The 14 numbers of run2 end with the same five as run3, and both agree with the name in Maynard's later letters.

## Remaining gaps

- The code number 158 (Cadiz) - blocker: too-short; it occurs once in this letter; inferred from context, not printed as an equivalence.

- The given name Nathaniel - blocker: too-short; its letters n, a, t, h, i, l occur only in this name in the letter; it rests on the name pattern (control.py) and no clear source gives Bucer's first name.
- The manuscript, Bodleian MS. Rawl. A. 47 p. 140 - blocker: needs-physical-access; Birch's print only.

## Escalation

- [x] siblings: Maynard's letters of March and April 1657 in Birch VI read (pp. 118-119, 210-211); they give Bucer and Cadiz in clear. His other 1657 letters, which the Gemini agent reports to carry the code numbers 158, 160 and 282, were not checked here.
- [x] clear-pages: the later letters are the clear evidence for the surname and the place.
- [x] known-keys: the other Thurloe ciphers in the repository (targets/thurloe and its splits) are different systems.
- [x] print: Birch (1742) and the BHS Portugal abstract on Maynard (Jayne 1940): no decipherment (PRIOR_ART.md).
- [x] key-rebuild: the key is the 11 letters of the name; no other ciphered text of this letter is left.
- [x] retry: every number of the letter is read.

## Checks

- `python3 targets/maynard1657/decode.py` (writes decryption.txt), `python3 docs/_replay.py maynard1657 --check`
- `python3 targets/maynard1657/control.py`: 172 names, only Nathaniel fits.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the reading and the later letters. Anthropic Claude Opus 5.5 checked the numbers and the later letters against Birch on British History Online, ran the name test and wrote this folder.
