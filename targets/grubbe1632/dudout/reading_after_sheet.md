# grubbe1632: Lars Grubbe to Gustav II Adolf, Torgau 30 October 1632: reading corrected after the archive's decipherment sheet (images 262-264, Riksarkivet R0000791)

**This is not an independent reading.** It is our reading of image 260 (`reading_30oct1632.md`, left as it was)
corrected and completed from the later decipherment sheet bound after the letter (images 262 right, 263, 264 left;
pencil folios "75a", "75b"; heading "Torgau d. 30 Oktober 1632"; 19th-century hand). The sheet is the prior solution
(credit: Riksarkivet). Our independent work and its count stay in `reading_30oct1632.md` and in `NOTES.md`.

How it was made (3 Dec 2026, Claude Opus 5.5 for Brice Dudout): the part of the sheet that covers image 260 was
transcribed in two passes (groups and letters) and aligned by script with `transcription_260.txt`: 762 groups
identical, 9 differences (below). Then our reading was compared with it word by word. Nothing here was measured: it is
a reading, not a test. The key (`key.tsv`) and the decode (`decryption.txt`) are unchanged.

Marks:
- `word°` = taken from the sheet: the value, the word division or the restoration of this word comes from the sheet,
  not from our own reading (the table below gives what we had).
- plain = read by our key and confirmed by the sheet (spelling apart: the sheet writes 64 as o, 61 as u, 52 as j, 14 as
  z where we write u, y/ü, i, s).
- `{och}` = our probable word where the sheet's own word is written and struck out (illegible).
- `[a]` inside a word = a letter with no cipher group; the sheet supplies the same letter.
- `t{+r}ouppar` = the r of the glossator's insertion mark on 259 (the figures 31); the sheet has the 31 too.
- `[9987]`, `[aa: ...]` = not read or not settled (see "Where the sheet reads nothing or is probably wrong").
Spelling is the cipher's as decoded by `key.tsv`; word division and punctuation follow the sheet.

## Reading (Swedish)
alla E.M:ts° t{+r}ouppar så mange som här ähre {och} uhr garnisonerna umbäras kunna, wid Magdeburg skola°
försambl[a]s, [9987].
Man efter een deel af° fotfolket ühr Brunswiich hemptas muste. Så gaa fuller widh° otta° dagar° siin° koos°, innan
wår general rendevous wid Magdeburg hollas kan.
Iag hopp[a]s wi kunna br[i]nga uthan garnisonerne fyra tusende knechtar och tu tysende hestar effective tillwaga.
The Churfyrstlige willia ej gerna mista oss; menar och° att° wii° stoor° hasard moste° uhtsta° och gaa.
Hans consilia therhän att Churfyrsten skulle allenast wäl förwara° siina° passar och gifwa hela sitt land till roof,
och att han ginge tilbakars° ath° Mehren° och E.M:t° aht Behmen, och att E.M:t° sigh [aa: medh? the sheet has nach]
honom widh° Koningzgretz° conjungradhe på thet wiiset; och elliest meenar han fienden swårligen hädan kunna bringas.
Han hafwer intet folck hoos sig; man wäntar sexton hundrade hestar och wid tu tusende knechtar efter sigh.
För thetta hafwer och Churfyrsten här i landet tu tysende hestar och temmeligen starcka° (besetningar: image 261).

## English translation
[By Your Royal Majesty's most gracious command I now write with all diligence that] all Your Majesty's troops, as many
as are here and can be spared from the garrisons, shall be assembled at Magdeburg, [9987 unread]. Part of the foot must
be fetched from Brunswick. So it will probably be eight days before our general rendezvous at Magdeburg can be held.
I hope we can bring together, without the garrisons, four thousand foot and two thousand horse, effective.
The Elector's people would not gladly lose us; [they] think also that we must stand and run a great hazard.
His counsels tend to this: that the Elector should only keep his passes well guarded and give his whole land up to
plunder, and that he should go back towards Moravia, and Your Majesty towards Bohemia, and that Your Majesty should
join [with? the sheet: "nach"] him at Königgrätz in this way; and otherwise he thinks the enemy can hardly be driven
from here.
He has no troops with him; sixteen hundred horse and about two thousand foot are expected after him.
Besides, the Elector has here in the country two thousand horse and fairly strong [garrisons (image 261)] ...

## What changed from our independent reading
Numbers are the word numbers of our 158-word split (`measure/FICHE-LECTURE-grubbe.md`).

The six places where we were wrong (all word division or restoration, none a key value):

| no. | ours | after the sheet | why the sheet is right |
|---|---|---|---|
| 16 | skul[l]e (restored) | skola° | `17 44 64 27 74` = s k o l a with the first values of the key, nothing to restore; plural "alla ... trouppar ... skola" |
| 32 | {dagars} | dagar° (+ s to "siin") | "så gåå fuller widh otta dagar sijn koos, innan ..." (it will be eight days before ...); the 17 opens "siin" |
| 84-85 | förwaras / i | förwara° / siina° | we used the 15 twice (s of förwaras and of sina); the sheet uses each group once |
| 99 | tilbaka | tilbakars° | the groups `30 15` (r s) belong to the word (old form "tillbakars"); we had left them in "rsathmehren" |
| 157 | starck | starcka° | the final 74 (our "a...", no. 158) ends the word; the sheet goes on "besetningar" (image 261) |

The unresolved words the sheet reads (15 of our 17):

| no. | ours (unresolved) | after the sheet | note |
|---|---|---|---|
| 2, 102, 107 | 1253 | E.M:ts° / E.M:t° | written "E. M:tz", "E. M:tt" on the sheet; also glossed so on image 254 and printed in Arkiv II no. 847 (in `key.tsv` since 3 Dec) |
| 21 | uu | af° | the sheet writes the German "vom" (with "tt" above the group); af is the Salvius 1633 value uu. = af, same sense |
| 31 | hotta | widh° otta° | the 66 = h closes "widh" (our conjecture, now confirmed) |
| 33 | iin | siin° | with the 17 of "dagars" |
| 34 | kousin | koos° | "sijn koos" (gå sin kos); the rest "in" belongs to "innan", which needs no restoration |
| 67 | blotted group | och° | the sheet has rr here |
| 69 | twiistour | att° wii° stoor° | "menär och att wij stoor hazard moste uhtstå och gåå" (the t was ours, in "at") |
| 71-72 | mosteuht / sta | moste° / uhtsta° | "moste uhtstå" |
| 100 | rsathmehren | (tilbakars°) ath° Mehren° | towards Moravia |
| 112 | hkoningz | widh° Koningzgretz° | Königgrätz: the sheet puts the margin column `75 30 25 82 12` (g r e t z) inside the line, at our mark F |
| 158 | a... | (starcka°) | end of "starcka" |

Also from the sheet: the second blotted group of line L20 (our "[...]" after "och gaa") has no group on the sheet and
is dropped; our probable words that the sheet confirms ("{gaa}", "{fuller}", "{[in]nan}", "{uthan}" ...) are written
plain.

Group differences found by the alignment (762 identical, 9 differences): the glossator's 31 in "t{+r}ouppar" (already
in our reading); 9987 not copied (dots); the interlinear 25 of "efter" and the 57 of "wiiset" (both as the blind sign
plate decided); rr where we have a blot (no. 67); no group for our blot at the end of L20 nor for the blot in
"k?nechtar" (L34); the margin column inside the line; one more 24 in "conjung(e)radhe" (we keep our groups:
"conjungradhe").

## Where the sheet reads nothing or is probably wrong (left open)
- **aa** (no. 109): the sheet writes "nach" ("sigh nach honom ... conjungeradhe"), which reads badly in Swedish; the
  Salvius 1633 word code aa. = medh gives "sigh medh honom ... conjungera" (join with him) and fits better. **Not
  settled**: the Salvius key is not validated on this letter. Left as `[aa: ...]`.
- **9987** (no. 13): the sheet does not copy it (a row of dots) and does not read it. Unresolved.
- **97** (L12, after "kan"): not valued in our key and left "...?..." on the sheet; it carries no word in our split.
- The sheet's word under the first rr (our no. 9, `{och}`) is written and struck out; we keep our probable "och".
- The sheet writes several word codes in German (rr "und" once, ee "nicht", dg "zu", uu "vom", aa "nach"); where the
  Swedish is clear we write the Swedish word (och, ej, till, af).
- Clear text copied by the sheet, not part of the count and **not rechecked on images 259/260**: "Så hastigt som nogon
  sijn skee kan" (our earlier reading of that clear line: "Thu hastigt som någon här skickas") and "Felldtmarskalcken
  Arnheimb ähr här igåår ankommen" (Field Marshal Arnim arrived here yesterday; our earlier reading: "(Saltman? ...
  Bernheim?) här ... j går ankommes"). Arnim fits the printed letters of the same week (Arkiv II nos. 850, 855).

## Count (after the sheet; not our independent count)
With the sheet's word division (and "efter een deel" as three words) the cipher of image 260 has 159 words. 2 stay
unread or unsettled (9987, aa): 157/159 = 98.7 % read by sense **after the sheet**. Of the 159, 24 are marked °
(taken from the sheet); 3 carry a letter with no cipher group (försambl[a]s, hopp[a]s, br[i]nga). **Our own reading, without the sheet, stays as counted in
`reading_30oct1632.md`: 141/158 = 89.2 % (144/158 = 91.1 % with 1253), 114 sure.** Of the 141 words we read, 134 are
confirmed by the sheet, 6 were wrong (the table above) and 1 cannot be checked (no. 9).
