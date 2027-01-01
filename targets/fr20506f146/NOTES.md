# BnF Français 20506, f. 146r: an unsigned letter in Scots, wholly in cipher, 12 April, no year

Gallica ark:/12148/btv1b525047581, view 295. Source gallica.bnf.fr / BnF. The image is not included here.

## What was known
- **The cipher is not a new break.** Torbjörn Andersson solved it in 2017 on BnF Français 2988, f. 1 (comment on Klaus Schmeh's blog, https://scienceblogs.de/klausis-krypto-kolumne/2016/05/17/wer-loest-diesen-verschluesselten-brief-aus-dem-franzoesischen-nationalarchiv/).
- Satoshi Tomokiyo printed that letter, dated 20 April, completed the key, and wrote that "Another letter in the same cipher is found in BnF fr.20506, f.146" (https://cryptiana.web.fc2.com/code/misplaced.htm). He suggested Mary, Queen of Scots, as the possible recipient; his page also still names Henry VIII as a candidate.
- We found these pages only after our own key had been frozen and measured. We found no published reading of f. 146. The article by Lasry, Biermann and Tomokiyo (Cryptologia, 2023) could not be opened, so a reading there is not ruled out.

## Key against the sister letter
`sister_letter.tsv` compares every value. The twenty letters of Andersson's key all agree with ours. Tomokiyo's additions, checked by us on the image of that letter, settle three points (he gives the first two with a question mark):
- T is q and also b: "be" is a regular reading.
- The open omega is i and also a: "sal" and "mai" are regular readings, not slips.
- The sign at 8.23 is x, not c as in our frozen key: "axtiome", still with a letter too many.

The person addressed (`a:`), that person's son (`i:`) and the writer (the crossed square) have the same functions in both letters. The words themselves (Majesty, King, I) remain probable. In the sister letter the crossed square takes third-person verbs, so "the writer" may be nearer than "I". `quhilk` and `with` fit two places each there; for `with` a third place is unclear. The sister letter says nothing about `=:`, `t:`, `m` and the first two unread drawn signs.

## Same writer, same affair
By eye the hand is the same, and so is the plan: gather in France the nobles who are banished or about to be, then make their peace with the son. On 20 April the writer says that he was refused leave to kiss the hand of the person addressed, that he has asked her pardon in public, and that enemies work against her son "under colour of religion". He speaks of "this realme" in a way that suggests he was in England. So the two letters are very probably eight days apart.

## Year and writer: a hypothesis, not an attribution
**For April 1584 and Archibald Douglas, then in London.** Two letters of Mary to the French ambassador Castelnau de Mauvissière are in print (Labanoff, *Lettres, instructions et mémoires de Marie Stuart*, vol. 5, letters of 26 and 30 April 1584):
- 26 April: she does not want Douglas to go to Scotland now; the overtures he made to the ambassador in favour of the rebels come too late; she is content with his declaration of innocence.
- 30 April: Douglas had proposed to deal with the earls of Angus, Mar and Gowrie to win them back to her; against her advice he persists in going to Scotland.

That is the plan of f. 146: the nobles' peace, and the writer's journey to Scotland. The ambassador would suit the person who informs her (`5`). The writer's wish that the King should send him "hither" would also suit Douglas, later the King's envoy in London.

**Against, or open.**
- Neither letter names its writer, a noble or a place other than Scotland and France, and we have not compared the hand with a letter by Douglas.
- Printed calendars put the open rising later than "about the first of this moneth": Gowrie was taken in mid-April and Stirling seized after that. Labanoff does mention an assembly called at St Johnston (Perth) for the end of March.
- Other years were weighed only in summaries: 1578 (Morton's fall, with Stirling taken in late April) and 1583 (the King in the hands of the Ruthven lords, hardly "strongar partie") fit less well; we found no rising in April 1585.

Neither letter was found in Thorpe's *Calendar of State Papers relating to Scotland*, in the *Hatfield Calendar*, vol. 3, or in the *Spanish Calendar*, vol. 3, by keyword and by date. The *Calendar of Scottish Papers*, vol. 7, for April 1584 is behind a paywall and was not read; nor was the *Foreign Calendar*, vol. 18.

## Blind copy
Another agent, given only line images and a sheet of sign shapes, agreed with our copy on 1,085 of 1,110 signs (97.7%), every doubt counted as a disagreement. Seven places stay open on the image, and two words went down to probable because of them. Rule, copy and review are in `blind/`.

## Unread
The first four signs; `m` (18); `=:` and `t:` (21), perhaps persons who are to intercede with "your auin frendis"; `$` (23), blotted, but also present in the sister letter; the five struck signs at the end.

## Places on the image worth a second reader
4 or = at 3.26 and 4.10 (monet4e, t4e); 8.22-8.24 (axiome); `=:` and `t:` at 21. From the blind copy, ranks as in `blind/`: 9.34 (abld or able: the sign is cut by the edge of the leaf), 13.7 (that), 33.4 (declar), 34.31 (realme, blotted), 21.4 and the struck signs of line 36.

## Transcription doubts

The seven places that the review of the blind copy left open (`blind/review.tsv`). Two of them touch a word that would be read; both words are counted as probable, not sure.

- line 9, sign 34, cut by the edge of the leaf - read: o (abld), perhaps e (able); checked: image, decode, blind copy; open, the word is restored
- line 13, sign 7, an ink dot under the curve - read: t (that), perhaps another sign; checked: image, decode, blind copy; open, the word is probable
- line 21, sign 4 - read: x, perhaps another sign; checked: image, decode, blind copy; open, the word is unread
- line 33, sign 4, an almost closed ring - read: e (declar), perhaps o-shaped; checked: image, decode, blind copy; open, the word is probable
- line 34, sign 31, filled with ink - read: m (realme); checked: image, decode, blind copy; open, the word is restored
- line 36, signs 17 and 18, struck through at the end - read: o and v; checked: image, decode, blind copy; open, unread
