# pinkerton1861: Allan Pinkerton's telegraph code, sent to Abraham Lincoln on 21 April 1861

Status: explained. This is a code list with its meanings written beside it, not an unread cipher. The whole list is given here from the
manuscript (226 code words: 197 with a meaning, 29 left blank by Pinkerton's office). Six telegrams of 22 and 23 February 1861 use it, and
their code phrases are set beside the list.

Two days after the Baltimore riot, the detective Allan Pinkerton offered Lincoln his services and sent him a "Copy of a Telegraph Cipher". It hides
secret words behind the goods of a railway store and a grocer: *Conspiracy* is Engine Oil, *Bridge* is Lumber, *Washington* is
Barley. The President is Nuts, and Pinkerton himself is Plums. So "Plums has Nuts" was the news that Pinkerton had Lincoln safe with him.

**What was known.** Norma B. Cuthbert had this list of April 1861 and applied it to Pinkerton's telegrams in *Lincoln and the Baltimore Plot, 1861* (1949). Cuthbert found
that Ten is missing from it and Lemons blank, gave Cotton as the Baltimore and Ohio Railroad, and offered a reading of the telegram with Lemons (T2). Mearns had printed the list in
1948, and Wilson and Davis repeated Cuthbert's explanations in 1998. So the telegrams were explained long before us.

**What we add.** Three blank code words that Mearns leaves out (Acorns, Pecans, Hazel-nuts), and three meanings in Mearns corrected on the images (Malt = Bush River, Spade = State,
Currants = N. B. J.). None of these six code words is found in the searchable extracts of Cuthbert's book; the book itself has not been seen. *State* and the J rest on sense.
Two readings of the initials W. S. are set side by side and left open.

Contributed by Andrew Beling, with AI agents (Claude Opus 5.6), 22 December 2026. No person has checked the list yet.

## The document

Library of Congress, Manuscript Division, Abraham Lincoln Papers, Series 1, General Correspondence: Allan Pinkerton to Abraham Lincoln, Chicago,
21 April 1861, https://www.loc.gov/item/mal0930700/

| Image | What it is |
|---|---|
| 1-2 | The letter. "The Bearer will hand you a Copy of a Telegraph Cipher which you may use if you desire to Telegraph me" |
| 3 | List, first leaf, front (58 entries) |
| 4 | List, first leaf, back (60) |
| 5 | List, second leaf, front (60) |
| 6 | List, second leaf, back (48) |

The item page shows three images. Images 4 to 6 are on the Library's image server (tile.loc.gov) under the same number. A full-text search of
the collection had already flagged this item for the word "cipher" (`research/us_loc/triage.tsv`, line 8). Nothing further was done with it there.

## How the code works

One code word stands for one word, name or place. Words that are not in the list stay in clear. There is no second step and no key. Pinkerton
grouped the meanings by subject and gave most groups their own kind of goods:

| Meanings | Hidden behind | Examples |
|---|---|---|
| Plotters and soldiers | oils and lamps | Secessionist = Coal Oil, Conspirator = Head Light Oil, Drilling = Arm Lamp |
| Trains, tools, sabotage | engine parts, rails, rivets, hand tools | Explode = Axle, Burn = Wheel, Destroy = Small Rivets, Train = Grindstone |
| Bridges, arms, troops, movement | timber | Bridge = Lumber, Troops = Spruce, Cannon = Tamarac |
| Judgements and messages | metals | Reliable = Sheet Copper, Unreliable = Round Copper |
| Days of the week | poultry | Sunday to Saturday = Turkey, Gobler, Goose, Gander, Chicken, Hen, Rooster |
| Cities and stations | crops and groceries | Philadelphia = Wheat, Baltimore = Corn, Washington = Barley, Richmond = Coffee |
| Railways and compass points | groceries and meats | B. & O. R. R. = Cotton, South = Pork |
| Railwaymen and agents, by initials | fruit | A. P. = Plums, T. W. = Peaches |
| Officials and telegraph men | nuts, mostly | Prest. = Nuts, Vice Prest. = Prunes, E. S. Sanford = Walnuts |

- Each word taken alone looks like trade. In a telegram the clear words round it look odd: "Nuts left at six".
- *Train* and *Trains* each have two code words. No code word stands twice.
- 29 code words have no meaning beside them: 14 on image 5 (paints, with Lard Oil among them) and 15 on image 6
  (meats, vegetables, nuts and fruits). They were probably spares to be filled in later. One of them, Lemons, seems to have been in use in February 1861.
- The only months in the list are March, February and April.

`code_list.tsv` gives every entry with image, column and line.

### How the list was made

The list was typed from the printed text in Mearns and then corrected on the images, entry by entry. A second AI reader then copied all four pages
from the images without seeing this list or the print, and compared the two. All 226 entries agree in code word and meaning, apart from 12
differences of spelling, spaces or stops. The positions in `code_list.tsv` come from the second copy.

### Where the images correct the print

Mearns, *The Lincoln Papers* (1948), vol. II, pp. 577-580, prints the whole list in another order. Everything else of substance agrees. So the images correct three meanings and add three code words.

| Code word | Print | Here | Rests on |
|---|---|---|---|
| Malt | Rush River | Bush River | the image: the first letter is the B of Baltimore and Beans |
| Currants | N. B. | N. B. J. | the image for a third letter, I or J by shape; J rests on sense (Norman B. Judd) |
| Spade | Slate | State | sense: it stands with Secede, Seceded and Secession. By shape it looks like Slate |
| Acorns, Pecans, Hazel-nuts | left out | blank code words | the image |

## Six telegrams in the code

Pinkerton kept a record of the days when he brought Lincoln through Baltimore. A copy of it went to Lincoln's biographer William Herndon in 1866 and is printed
in Wilson and Davis, *Herndon's Informants* (1998). The wording below is that of the copy. `telegrams.tsv` gives only the phrases with code words; the full texts are on the pages
named. `decoded_phrases.txt` is the output of `decode.py`.

| | Page | Date | From and to | Code phrase | With the list |
|---|---|---|---|---|---|
| T1 | 285 | headed Boston, no date (see below) | Sanford to Burns, Philadelphia | Tell Plums I had all Sumac messages | Tell Pinkerton I had all telegraph messages |
| T2 | 288 | 22 Feb., 12.18 p.m. | Pinkerton, signed McCullough, to Babcock, New York | Plums is here | Pinkerton is here |
| T3 | 289 | 22 Feb., about 8.30 p.m. | Pinkerton, signed Hutcheson, to Burns, Harrisburg | Where is Nuts | Where is the President |
| T4 | 289 | 22 Feb., received 9.15 p.m. | Burns, Harrisburg, to Hutcheson, Philadelphia | Nuts left at six | The President left at six |
| T5 | 291 | 23 Feb. | Pinkerton, Washington, signed E. I. Allen, to Sanford, New York | Plums arrived here with Nuts this morning | Pinkerton arrived here with the President this morning |
| T6 | 292 | 23 Feb. | Pinkerton, Washington, signed E. I. Allen, to Bangs, Chicago | Plums has Nuts; arri'd at Barley | Pinkerton has the President; arrived at Washington |

- **Count, in words and not phrases.** The six telegrams have 16 words that are in the list. 14 have a meaning there, and 13 of those give plain sense. *Cotton* is the B. & O.
  Railroad in the list, but "as sure as cotton ever had Ten" (T2) stays obscure, and the print has it with a small c, so it may not be code at all. *Lemons* (twice in T2) is blank in the list. *Ten* (T2) looks like code and
  is not in the list; if it is counted, 14 of 17 have a meaning.
- **T1 has no date in the copy;** it is headed "Boston x x 11. N.D." Pinkerton's account places it on 22 February, after his first call on Felton and before 1 p.m.
- **Names.** The print has I. H. Hutcheson. Pinkerton's own pamphlet and his book *The Spy of the Rebellion* have J. H. Hutchinson.
- **Support for T4.** H. E. Thayer, manager of the telegraph office in Philadelphia, wrote on 3 November 1867 that a despatch for "J. H. Hutchinson" came
  from Harrisburg early that evening, he thought from Burns, "announcing the departure" (1907 reprint of the pamphlet, p. 40).
  That fits "Nuts left at six", and shows that he knew its sense by 1867. The hours differ a little: the record has the telegram received at 9.15 p.m.
- The other telegrams of 23 February in the record, to Judd, Franciscus and Felton, are in clear.
- The original record is at the Huntington Library. We have not seen it.

## When it was made

- **Seen:** Plums, Sumac, Nuts and Barley were in use on 22 and 23 February 1861, and Cotton and Lemons probably. So that part of the code existed by then, and Nuts, "Prest."
  in the list, meant Lincoln before he took office.
- **Seen in print:** on 13 February 1861 Pinkerton's agent W. H. S. (William H. Scott) told Judd in Cincinnati that he had "a Cipher" with him for telegraphing to Pinkerton.
  Judd wanted to take it, but Scott could not spare it (*Herndon's Informants*, p. 272). So Pinkerton's people carried a cipher by that day. **That it was this code is our inference;** the report does not describe it.
- **Seen:** the copy sent to Lincoln has "Cameron, Sec of War", in the same hand and spacing as its neighbours. So this copy was
  written out after Cameron took office in March 1861.
- **Said later:** William Stearns, master machinist of the Philadelphia, Wilmington and Baltimore Railroad, wrote on 4 December 1867 that he, the railway's president S. M. Felton
  and Pinkerton "arranged for a cypher" (1907 reprint, p. 24). He gives no date. He tells it after Pinkerton was established in
  Baltimore and before a letter of his own of 9 February.
- **Inference:** that cypher is this code. Pinkerton left Chicago on 1 February and then set himself up in Baltimore (1907 reprint, pp. 8-9), so it would have been made
  between 1 and 9 February 1861. That would fit the three months in it; and Cameron's line was added when the list was copied again.

## Who the initials are

Certain from use: A. P. is Allan Pinkerton. The rest are graded here, and marked in `code_list.tsv`:

- S. M. F. (Pears): Samuel M. Felton. Inference; Stewart reads J. M. F. and suggests John Fox.
- **W. S. (Fruit): open.** Three men have been thought of or fit, and no source we have seen decides.
  - *William Stearns*, master machinist of the Philadelphia, Wilmington and Baltimore Railroad. For him: the list runs S. M. F., W. S., G. S., A. P., so W. S. stands next to Felton of the same
    railway and to a G. S.; he writes that he, Felton and Pinkerton "arranged for a cypher" (1907 reprint, p. 24); he names Felton, himself and "my brother George" as acting
    together on 22 February (p. 25); and Pinkerton's record has both brothers in the plan of that day (*Herndon's Informants*, pp. 285, 288). Against him: nobody says that the initials are his.
  - *W. S. Wood*, who managed Lincoln's journey. For him: the initials are exact, and he was arranging the route by 28 January 1861 (Mearns, pp. 425, 431). Against him:
    he explains nothing about G. S., and neither Pinkerton's pamphlet nor *The Spy of the Rebellion* mentions him.
  - *William H. Scott*, a Pinkerton agent, is the choice of Stewart (2019), p. 189. Pinkerton's record calls Scott W. H. S.
- **G. S. (Apples): open.** George Stearns fits for the reasons above. Stewart names nobody.
  The link of either Stearns to these initials is not found in the searchable extracts of Cuthbert's book, which name both brothers; the book itself has not been seen.
- T. W. (Peaches): Timothy Webster (Recko 2013, p. 69).
- M. B. (Raisins): probably "Mrs. M. Barley", which Cuthbert (p. 21) gives as the alias of Pinkerton's "Lady Superintendent". That was Kate Warne. Pinkerton's record of 22 February has a woman agent M. B.
- H. L. (Cranberries): probably Hattie Lawton. Pinkerton's own book calls her Carrie Lawton.
- G. H. B. (Hickory-nuts): open between two men with these initials, G. H. Burns, who got T1 from Sanford and sent T4, and G. H. Bangs of Pinkerton's Chicago
  office, who got T6. For Burns: the entry follows Sanford directly and stands apart from the agents, and Thayer calls Burns the "Confidential Agent" of Sanford
  (1907 reprint, p. 39). For Bangs: he was Pinkerton's general superintendent, Stewart counts G. H. B. among ten Pinkerton operatives, and
  Cuthbert's index gives "G.H.B." to an operative, pp. 3, 20 and 84. The name is cut off in the search extract, but it stands just before "Barley", where Bangs fits and Burns does not, and T6, on
  Cuthbert's p. 84, went to Bangs. So for Cuthbert the initials seem to be those of Bangs; whether the list means the same man is not proved.
  Hickory-nuts itself is in none of the telegrams.
- N. B. J. (Currants): Norman B. Judd, Lincoln's friend, who knew of the plan. Inference; the J itself is read from this name.
- A. C., C. W. and "Stans." are not settled. Stewart suggests Alfred Cridge, with doubt, for A. C. and Charles Williams for C. W.; he adds that Cuthbert (p. 20)
  has Harry Davies for the A. T. C. of Pinkerton's record. "Sct." is perhaps General Scott and "Lin." perhaps Lincoln.

## What was happening

On 11 February 1861 Lincoln left Springfield for Washington to take office (*The Spy of the Rebellion*, ch. II). Samuel Felton feared for his railway and had hired Pinkerton
(1907 reprint, pp. 7-9). Pinkerton came to believe that men in Baltimore meant to kill Lincoln as he crossed the city from one station to the other (reprint, p. 9;
*Spy*, ch. III). Whether there was a real plot has been disputed: Lanis (1950, p. 13) calls the danger "largely imaginary", and quotes Cuthbert (p. xxii) as leaving the
question open. On the evening of 22 February Lincoln left Harrisburg in secret, met Pinkerton in Philadelphia and passed through Baltimore at night. He reached
Washington at about six in the morning (*Herndon's Informants*, pp. 286, 289-291). T3 to T6 follow that night: where is he, he has left, he has arrived.

Fort Sumter fell in the middle of April (Mearns, p. 552). On 19 April a crowd in Baltimore attacked Massachusetts soldiers on their way to Washington, and that night railway bridges
north of the city were burned, among them those over the Bush and Gunpowder rivers (*Spy*, ch. VI). Both rivers are in the list. Pinkerton wrote to Lincoln two days later.

### What became of the letter

By Pinkerton's own account, printed in 1883, Timothy Webster carried the letters from Chicago. Lincoln received him, and next day told him to telegraph Pinkerton "to come to
Washington at once". Webster had the message sent from Perryville, Maryland (he spells it Perrysville), and Pinkerton received it and came (*Spy*, chs. VI-VIII). So Lincoln did answer by
telegraph, if this late story is right. Pinkerton did reach Washington: on 6 May 1861 he wrote to McClellan that he had just returned from there and had heard from the President on the 3rd
(McClellan Papers, reel 5, images 298-299; known to Sears, 1988). The book does not say whether that telegram was in the code. We know of no message from Lincoln in it.

## Search for other messages

- Searched by script: 71,019 transcribed pages of the Lincoln Papers and the Joseph Holt Papers. Nothing but receipts, price lists, newspapers, regulations and pamphlets came up.
- **Limit:** the script lists only pages with three or more different code words, and would have missed four of the six telegrams above. The second reader
  also looked at the pages of 1861-65 under 150 words that have a fruit, nut or grain word: 11 pages, none a coded message.
- Looked through on contact sheets, not read line by line: 919 images of the George B. McClellan Papers (Library of Congress, mss31898), for whom Pinkerton worked from May 1861: letters of about 29 April to
  21 June 1861 (reel 5, images 240-643; reel 6, images 17-340) and the telegram books of 28 May to 5 June and 5 to 19 July 1861 (reel 63, images 329-349 and 351-520). No message in the code was seen. The rest of June to August 1861 was not looked at, nor were other collections.
- *The Spy of the Rebellion* and the 1868 pamphlet print no message in the code.

## Who read it before

- The people who got the telegrams very likely read them, but there is evidence only for the sense of T4 (Thayer).
- David C. Mearns printed the list in 1948.
- Norma B. Cuthbert, *Lincoln and the Baltimore Plot, 1861* (Huntington Library, 1949), **had the list of April 1861 and applied it to these telegrams.** Seen in extracts from the
  full-text search at archive.org (item `lincolnbaltimore0000norm`), Cuthbert describes the letter and its code of nearly two hundred words, says where it is kept, and
  explains Plums, Sumac, Nuts and T6. Cotton is given as the Baltimore and Ohio Railroad; Ten is not in the list, and Lemons has a blank beside it. Cuthbert
  concludes that Pinkerton often revised the code and that the April version does not fully serve for these telegrams, and then offers a reading of T2 as a guess. The extracts do not show that reading.
- Wilson and Davis (1998) repeat her explanations. Recko (2013), p. 57, explains T6. According to Stewart he reproduces Pinkerton's letter on pp. 70-71, which we did not see and
  which may have part of the list. Stewart (2019), p. 189, quotes fourteen entries of the list.

**Not found in the searchable extracts of Cuthbert's book; the book itself has not been seen:** the code words Acorns, Pecans, Hazel(-nuts), Malt, Currants, Spade, Millet and Peaches, the initials G. S., and
any link of W. S. to a person other than W. S. Wood, Lincoln's courier, who is named there under his full surname. *Bush River* is found, but in a passage on railway bridges. The search reads machine text and shows a few lines for each word, so it can miss things.
The same one-word search does find Barley, Nuts, Sumac, Lemons and Cotton, all words of the telegrams. So a word that is not found is probably not quoted by Cuthbert; it does not show that
Cuthbert missed the point.

## Sources

- Library of Congress, item mal0930700, images 1-6, seen in full. The images are linked, not included. The rights statement on the item page was not recorded.
- D. C. Mearns, *The Lincoln Papers* (Garden City, 1948), vol. II, pp. 577-580, seen in full.
- E. S. Lanis, "Allen Pinkerton and the Baltimore 'Assassination' Plot against Lincoln", *Maryland Historical Magazine* 45 (1950), pp. 1-13.
- D. L. Wilson and R. O. Davis, *Herndon's Informants* (Urbana, 1998), pp. 271-272 and 285-292, page images seen in a preview.
- Allan Pinkerton, *History and Evidence of the Passage of Abraham Lincoln from Harrisburg to Washington* (1868), in the reprint of 1907, seen in full.
- Allan Pinkerton, *The Spy of the Rebellion* (1883), Project Gutenberg text 34973.
- J. Stewart, *Pinkertons, Prostitutes and Spies* (2019), p. 189, seen in a preview.
- G. B. McClellan Papers, Library of Congress, mss31898, reels 5, 6 and 63: the images named above.
- S. W. Sears, *George B. McClellan: The Young Napoleon* (1988), search extract only.
- C. Recko, *A Spy for the Union* (2013), pp. 57 and 69, and Cuthbert 1949 (archive.org, full-text search): search extracts only.

## Transcription doubts

- Spade (image 5, right, line 4 of the upper block) - read: State; checked: image; by shape Slate, so the reading rests on its neighbours Secede, Seceded, Secession.
- Currants (image 6, right, line 8 of the lower block) - read: N. B. J.; checked: image; the third letter is I or J by shape.
- Malt (image 5, right, line 6 of the lower block) - read: Bush River; checked: image, transcription; the first letter matches Baltimore, Beans and Beef and not Red, Reward or River.
- Twine (image 5, left, line 24) - read: Twine; checked: image, transcription; the first letters are cramped; it follows Rope and Cord, and Mearns prints it.
- Rope and Oats (image 5) - read: Terachery, Stenomer's Run; checked: image, transcription; kept as written, for Treachery and Stemmers Run.
- *Ten* and *Lemons* (T2) - read: as printed in 1998; checked: transcription; the original record was not seen.

## Remaining gaps

- 29 code words without a meaning, among them Lemons - blocker: no-key-material; they are blank in the only copy known to us. Another copy of the list would settle them. Place to look:
  Library of Congress, Pinkerton's National Detective Agency Records (MSS36301), box 23, "Cipher example and analysis, undated". Not online as far as we found.
- *Ten* and the sentence with *Cotton* in T2 - blocker: no-key-material; another version of the list could settle them. Cuthbert had only the April list.
- The six telegrams against the original record - blocker: needs-physical-access; Huntington Library. The digital library gave no hit for it.
- Cuthbert 1949, pp. 20, 73-76, 84 and 143, to be looked up on paper - blocker: needs-physical-access; the book can be searched online but its pages are not shown. They would show Cuthbert's
  reading of T2 and whether the three code words, the three corrected meanings or the initials W. S. and G. S. are already there, and who G. H. B. is (p. 20).
- Initials A. C., C. W., "Stans.", and the identity of W. S., G. S. and G. H. B. - blocker: needs-physical-access; agency records of 1861 in the same collection.

## Escalation

- [x] siblings: the six images of the item; no other target, catalogue entry or lead here has this list.
- [x] clear-pages: the meanings stand beside the code words.
- [x] known-keys: the list is the key.
- [x] print: Mearns, Wilson and Davis, Stewart; Cuthbert and Recko in extracts only.
- [n/a] key-rebuild: nothing is rebuilt; blank code words stay blank.
- [x] retry: every entry looked at twice on the images, by two readers.

## Files

- `code_list.tsv`: the list. `telegrams.tsv`: the code phrases. `decoded_phrases.txt`: the output of `decode.py`, unedited.
- `python targets/pinkerton1861/decode.py --check` repeats the counts.
