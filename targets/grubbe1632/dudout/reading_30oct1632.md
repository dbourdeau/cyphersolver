# grubbe1632: Lars Grubbe to Gustav II Adolf, (Torgau) 30 October 1632: reading of the cipher (images 259 and 260)

Base text: image 260 (the "Doublett", 744 groups, `transcription_260.txt`), decoded line by line in `decryption.txt`.
Image 259 (the original) carries the contemporary glosses over its first three cipher rows; its page stops at about
line 36 of 260. The letter goes on past the last line of 260 (the end, probably on 259 verso, was not seen).

Key (`key.tsv`): 28 codes from the glosses of 259 (validated on this passage, see `measure/`), plus 75 = g and 17 = s
after the sign plate; for the other codes, the Salvius 1633 key (`targets/oxenstierna1633/key.tsv`, PR #1141) taken as
a **hypothesis** (not validated on this letter); seven codes inferred from the sense of this letter only:
44 = k, 23 = f, 61 = y/ü, 55 = p, 33 = y, 37 = x, 18 = m.

Marks: plain = sure; `{probable}`; `[x]` inside a word = restored letter(s); `[unread: raw]` = unresolved, with the raw
decode; `[1253]`, `[9987]` = nomenclator codes not identified; `[...]` = blotted group. `t{+r}ouppar`: the r is supplied
by the glossator's own insertion mark on 259 (the figures 31 written between 83 and 65), not by us.
Spelling is the cipher's (u/v, w, ä/a as the key gives them); punctuation and sentence division are ours.

## Clear text around the cipher
- Before line 1: "Effter E. K. M:ts nådigste befallning skrifver jag nu med all flijt oppå, at ..."
- After line 5 ("9987"): "Thu hastigt som någon här skickas." (clear) then cipher again.
- After line 18: "(Saltman? ... Bernheim?) här ... j går ankommes," (clear, partly read) then cipher again.

## Reading (Swedish)
alla [1253] t{+r}ouppar så mange som här ähre {och} uhr garnisonerna umbäras kunna, wid Magdeburg skul[l]e
försambl[a]s, [9987] {man}; {efter een deel} [unread: uu] fotfolket ühr Brunswiich hemptas muste.
Så {gaa} {fuller} wid [unread: hotta] {dagars} [unread: iin] [unread: kousin] {[in]nan} {wår} general rendevous wid
Magdeburg hollas kan.
Iag hopp[a]s wi kunna br[i]nga {uthan} garnisonerne {fyra} tusende knechtar och tu tysende hestar effective tillwaga.
The Churfyrstlige willia {ej} gerna mista {uss}; menar [...] at [unread: twiistour] hasard [unread: mosteuht]
[unread: sta] och {gaa} [...].
Hans consilia {therhän} at Churfyrsten skulle allenast wäl förwaras i sina passar och gifwa hela sitt land {till}
rouf, och at han ginge tilbaka [unread: rsathmehren] och [1253] aht Behmen, och at [1253] sigh [unread: aa] honom wid
[unread: hkoningz] {conjungrade} på thet {wiiset}; och elliest meenar han fienden swårligen {hädan} kunna bringas.
Han hafwer intet folck hos sigh; man wäntar {sexton} hundrade hestar och {wid} tu tusende {knechtar} {efter} sigh.
För thetta hafwer och Churfyrsten här i landet tu tysende hestar och {temmeligen} starck [unread: a…]

## English translation (same holes)
[By Your Royal Majesty's most gracious command I now write with all diligence that] all [1253] troops, as many as are
here and can be spared from the garrisons, should be assembled at Magdeburg, [9987] men; part [of?] the foot must be
fetched from Brunswick.
So it will probably take [some (eight?)] days [unread] before our general rendezvous at Magdeburg can be held.
I hope we can bring together, without the garrisons, four thousand foot and two thousand horse, effective.
The Elector's people would not gladly lose us; [they] think [...] that [unread] hazard [unread] and go [...].
His counsels tend to this: that the Elector should only keep his passes well guarded and give his whole land up to
plunder, and that he should go back [unread] and [1253] towards Bohemia, and that [1253] [unread] him at [unread]
should join in this way; and otherwise he thinks the enemy can hardly be driven from here.
He has no troops with him; sixteen hundred horse and about two thousand foot are expected after him.
Besides, the Elector has here in the country two thousand horse and fairly strong [unread] ...

## Count (Daniel Bourdeau's rule: 95 % of words read by sense, on at least 300 characters)
158 cipher words (about 805 letters), with the word split of the reading sheet frozen before the plate
(`measure/FICHE-LECTURE-grubbe.md`; "efter een deel" stays one token, as the plate's rule fixed in advance):

| | sure | {probable} | [restored] | unresolved | read by sense |
|---|---|---|---|---|---|
| reading sheet, 2 Dec (before the plate) | 114 | 21 | 4 | 19 | 139/158 = 88.0 % |
| **after the blind sign plate, 2 Dec** | **114** | **23** | **4** | **17** | **141/158 = 89.2 %** |

- The four restored words: skul[l]e, försambl[a]s, hopp[a]s, br[i]nga.
- The 17 unresolved: 1253 (three times), 9987, uu, aa, hotta, iin, kousin, two blotted groups, twiistour, mosteuht,
  sta, rsathmehren, hkoningz, and the final a… (cut by the end of the page).
- Sure words alone: 114/158 = 72.2 % (`read_share`). **Below 95 %: read in part.**
- Caveat: many "sure" words rest on Salvius values or on the seven values inferred from the sense, not on the glosses
  alone. Their sense is clear, but the key outside the 28 glossed codes is a hypothesis.

## Not counted (conjectures, for the next pass)
- `uu` and `aa` as the Salvius 1633 word codes (uu. = af, aa. = medh) give "efter een deel **af** fotfolket" and
  "sigh **medh** honom": both read well. Not counted, because the Salvius key is not validated on this letter.
- "hotta" and "hkoningz" both start with 66 = h, which may close the word before: "widh otta dagars" (within eight
  days) and "widh Koningz..."; the left margin of line 28 has "75 30 25 82 12" (g r e t z), probably to insert at the
  mark F: "Koningzgretz" (Königgrätz). Word-split questions, not settled; at best 143/158 = 90.5 %.
- 1253 is glossed "Gallits?" or "Cellits?" on 259: the troops of Celle (Duke Georg of Lüneburg's), or Gallas. Open.

## Context (from the printed letters of the same weeks, not from this letter)
*Arkiv till upplysning om svenska krigens historia* II prints Grubbe's letters of 28 October (no. 850), 31
October (no. 854) and 4 November 1632 (no. 855), with their cipher passages in italics. They report the same
situation: Duke Georg of Lüneburg's Swedish cavalry at Torgau, the foot near Magdeburg, the Brunswick foot not yet
arrived, Arnheim coming with 1,600 horse and over 2,000 foot, the Elector of Saxony's 2,000 horse. Our letter of
30 October is not among them (see NOTES.md). The figures of the last sentences fit nos. 850 and 855.


## Addendum, 3 Dec 2026: 1253 and the decipherment sheet
- 1253 = "E. M:t(s)" (Your Majesty['s]): written so five times on a later decipherment sheet of this letter bound after
  it (images 262-264), glossed "E. M:tz" over the cipher of Grubbe's letter of 21 Oct 1632 (image 254) and printed
  "Allt E. M:ts fotfolk" in that letter's ciphered passage (Arkiv II no. 847). So: "alla E. M:ts trouppar" (all Your
  Majesty's troops), "och E. M:t aht Behmen" (and Your Majesty towards Bohemia), "och at E. M:t sigh ... honom wid ...
  conjungrade" (and that Your Majesty should join him at ...). The three 1253 become read: 144/158 = 91.1 % by sense.
- The sheet deciphers the whole letter, including the words we left unresolved. The letter is therefore already
  solved in the archive; this reading and count are kept as our independent work, not as a first reading.
- The end of the letter is on image 261 (left page): cipher, then "Datum Torgau den 30 Octobris A:o 1632", a clear
  postscript and the signature.
