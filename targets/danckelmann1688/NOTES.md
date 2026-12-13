# Danckelmann to Bentinck, Cologne, 1/11 October 1688

Status: no write-up

Contributed by minimumnz with OpenAI Codex (GPT-6); the AI use is disclosed in the text of PR #2007.

[Catalogue 4730](https://cyphersolver.com/solve/4730.html) covers only the omission in
[Nottingham Pw A 351/1–2][351]. **Not solved.** No key, 0/9 groups read, no confirmed nulls.

    640 809 167 290 851 199 781 209 838
     ?   ?   ?   ?   ?   ?   ?   ?   ?

I checked the printed pages of N. Japikse (ed.), *Correspondentie van Willem III en
van Hans Willem Bentinck*, first series II, KS 24 (1928), no. 133,
[141][141]–[142][142]. The manuscripts were unavailable for collation.
The Nottingham descriptions draw on Japikse. Counting them again would give
a false impression of independent support. Searches by correspondent, date
and reference including Cryptiana and DECODE turned up no reading of the nine.

On p. 141 n. 1 the editor follows a deciphered copy as for the preceding letter.
Note 2 places the figures between “espéroit mesme que” and “dans l’affaire de
Duc de Holst. Gottorff”. The Danish king hopes for restraint over the duke.
The sentence works without an insertion. The editor considers the figures
dispensable and reports their omission from the decipherment. Neither observation
tells us why the decipherer passed over them. The general account of editorial
supplementation on [121 n. 1][121] supplies no value here.

## Transcription doubts

- none: All digits legible in the enlarged printed note, including 838 on the next line. The single-space transcription matches the catalogue SHA-256. Original grouping and any cancellations remain unchecked.

## When did the cipher change hands?

| Witness | Evidence and consequence |
| --- | --- |
| [Pw A 335][335], no. 121, [124 n. 5][124], 22 June | Bentinck to Danckelmann, partly enciphered with readings above. Useful for alignment, but the direction is reversed and the next letter warns against projecting its key forward. |
| Pw A 336, no. 122, [126][126], 13/23 June | Danckelmann's postscript says “Mr. Hamm ne m’a pas donné encor le chiffre”. He was still waiting. |
| Pw A 340 and 341, nos. 125–126, [130][130]–[132][132] | In his reply to the letter of 4/14 July Bentinck says Ham had supplied Danckelmann but forgotten to send Bentinck his copy. He had understood only approximately. The reply is undated. [131 n. 6][131] infers about 20 July and explains that spaced passages here represent underlining for intended encryption. They cannot supply number pairs. |
| No. 127, [133][133] and no. 128, [135 n. 1][135] | Bentinck offers to leave his cipher. Ham's discussion of N and X concerns ambiguous names. Neither identifies the October table. |

The July reply establishes delivery to one party by then. It leaves open when
Bentinck obtained a matching copy and whether it served in October.

## Testing a repeated passage

Run `python3 check.py` with Python 3 and assertions enabled. This tests a
possible copying error in which the nine groups repeat the immediately
preceding or following text. It assumes the wording of the edition, folds
case and accents, and discards punctuation. All groups differ. Both adjacent
nine-letter strings have six distinct letters, ruling out an immediate
repeat under a one-to-one letter alphabet.

For variable units impose an **assumed** ascending or descending alphabetical
order on group values. Use ordinary string order with a prefix before its
extensions. No historical evidence yet establishes either order.

* Ignoring spaces and requiring distinct units of length 1–4 gives four cuts
  out of 4^9 on the left ascending and zero for the other three tests.
  All four split words and require a single unit spanning the end of *espéroit*
  and the start of *mesme* (itm).
* Keeping units inside whitespace-delimited words with no length cap gives
  zero strict matches. Allowing ties gives one descending match on the left,
  `et | e | speroit | m | e | sm | e | qu | e`. This requires four codes for
  e and a single code for speroit. No value from this fit enters the key.
* The script checks a synthetic nine-group example from both sides in both
  directions and independently enumerates cuts and permutations within tied
  blocks. Of 362,880 possible orders, 50,022 (13.8%) admit at least one
  word-contained match with ties on either side in either direction. This
  is a chance baseline under uniform ranks for that test alone.

An unordered table with nine unconstrained entries could fit arbitrary
units. A language score would choose among guesses without testing a
single reused value. These checks leave other repetitions, spelling variants,
ordinary omitted text and filler open.

## Remaining gaps

All nine assignments. Two nearby witnesses serve different purposes.

1. [Pw A 350][350], no. 132, [140][140]–[141][141], is the first comparison
   for **numbers**. The editor treats 25 September as probably old style.
   Obtain the originals and decipherments of 350 and 351 together. Check
   line breaks, insertions and cancellations at the gap before aligning.
   Use *Roy de Suède* in both letters to test for shared groups, then check
   a second passage independently before transferring any values.
2. [Pw A 349][349], no. 130, Berlin 15/25 September, [137][137]–[138][138],
   supplies **context**. Lente gave a preliminary answer before consulting
   his court. The October letter reports the king's answer. Page 138 n. 1
   identifies Johann Hugo Lente. The two accounts give a reason to look
   for a Danish parallel report, without assuming identical wording.

## Escalation

The next decisive evidence would be images of the Nottingham pairs or a
dated key sent through Ham. [Nationaal Archief 3.12.13, p. 49][na] reports
no traces of the edition project in that collection. Other holdings remain open.

[na]: https://www.nationaalarchief.nl/onderzoeken/archief/3.12.13/download/pdf#page=49
[121]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0121.jpg?size=1200x
[124]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0124.jpg?size=1200x
[126]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0126.jpg?size=1200x
[130]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0130.jpg?size=1200x
[131]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0131.jpg?size=1200x
[132]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0132.jpg?size=1200x
[133]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0133.jpg?size=1200x
[135]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0135.jpg?size=1200x
[137]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0137.jpg?size=1200x
[138]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0138.jpg?size=1200x
[140]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0140.jpg?size=1200x
[141]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0141.jpg?size=1200x
[142]: https://resources.huygens.knaw.nl/retroapp/service_willemiii/willemiii_1_2/images/willemIII_deel1_2egedeelte_ks24_0142.jpg?size=1200x
[335]: https://mss-cat.nottingham.ac.uk/CalmView/Record.aspx?id=PwA%2F335&src=CalmView.Catalog
[349]: https://mss-cat.nottingham.ac.uk/CalmView/Record.aspx?id=PwA%2F349&src=CalmView.Catalog
[350]: https://mss-cat.nottingham.ac.uk/CalmView/Record.aspx?id=PwA%2F350&src=CalmView.Catalog
[351]: https://mss-cat.nottingham.ac.uk/CalmView/Record.aspx?id=PwA%2F351&src=CalmView.Catalog
